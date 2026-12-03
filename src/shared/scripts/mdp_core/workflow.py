import hashlib

import yaml

from .storage import MDPError, digest, latest, now, read_json, safe, snapshot, write_json
from .validation import RESOURCES, check, config, validate


def graph(cfg):
    return yaml.safe_load((RESOURCES / "workflows" / f"{cfg['workflow']}.yaml").read_text(encoding="utf-8"))["nodes"]


def load_state(project):
    state = read_json(safe(project, "state.json"))
    check("state", state)
    return state


def signature(project, tables, stage):
    rows = {(r["id"], r["version"]): r for values in tables.values() for r in values}
    current = {r["id"]: r for values in tables.values() for r in latest(values)}
    selected = {}

    def collect(ref):
        key = (ref["id"], ref["version"])
        if str(key) in selected:
            return
        row = rows.get(key)
        selected[str(key)] = [row, current.get(ref["id"])]
        if row:
            if row.get("local_path"):
                source = safe(project, row["local_path"])
                selected[str(key)].append(hashlib.sha256(source.read_bytes()).hexdigest() if source.is_file() else None)
            for field, value in row.items():
                if field.endswith("_refs"):
                    for r in value:
                        collect(r)
            for field in ["support", "counterevidence"]:
                for r in row.get(field, []):
                    collect(dict(id=r["evidence_id"], version=r["version"]))

    artifacts = {}
    for row in latest(tables["results"]):
        if row["stage"] == stage:
            collect(dict(id=row["id"], version=row["version"]))
            for name in row["artifacts"]:
                path = safe(project, name)
                artifacts[name] = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
    return digest(dict(records=selected, artifacts=artifacts))


def refresh(project, state, tables):
    cfg = config(project)
    nodes = graph(cfg)
    config_hash = digest(cfg)
    for name, node in state["nodes"].items():
        if node["status"] == "completed":
            if node.get("config_hash") != config_hash:
                node["status"] = "stale"
            elif name.startswith("stage-") and node.get("output_hash") != signature(project, tables, name):
                node["status"] = "stale"
            elif name.startswith("gate-"):
                path = safe(project, f"decisions/{node['approval_id']}.json")
                if (not path.exists() or digest(read_json(path)) != node.get("approval_hash")
                        or read_json(path).get("snapshot_hash") != gate_snapshot(project, state, tables, name)):
                    node["status"] = "stale"
    changed = True
    while changed:
        changed = False
        for name, spec in nodes.items():
            if state["nodes"][name]["status"] in {"completed", "running", "partial"}:
                if any(state["nodes"][d]["status"] != "completed" for d in spec["depends_on"]):
                    state["nodes"][name]["status"] = "stale"
                    changed = True
    return state


def gate_snapshot(project, state, tables, gate):
    cfg = config(project)
    specs = graph(cfg)
    dependencies = {}

    def visit(name):
        for parent in specs[name]["depends_on"]:
            if parent not in dependencies:
                dependencies[parent] = (signature(project, tables, parent) if parent.startswith("stage-")
                                         else state["nodes"][parent].get("approval_hash"))
                visit(parent)
    visit(gate)
    return digest(dict(config=cfg, dependencies=dependencies,
                       risks=[(r["id"], r["version"], r["hard_gates"])
                              for r in latest(tables["opportunities"])]))


def ready(project, state, tables):
    state = refresh(project, state, tables)
    nodes = graph(config(project))
    result = dict(ready=[], blocked=[], stopped=False)
    for name, spec in nodes.items():
        current = state["nodes"][name]
        missing = [d for d in spec["depends_on"] if state["nodes"][d]["status"] != "completed"]
        if current.get("decision") in {"No-Go", "Pivot"}:
            result["stopped"] = True
        if current["status"] != "completed":
            item = dict(node=name, status=current["status"], missing=missing,
                        blockers=current.get("blockers", []))
            if name.startswith("gate-"):
                item["approval_snapshot"] = gate_snapshot(project, state, tables, name)
                item["requires"] = "actual human decision imported by the human"
            result["blocked" if missing or name.startswith("gate-") or current.get("blockers") else "ready"].append(item)
    if result["stopped"]:
        result["ready"] = []
    result["state"] = state
    return result


def transition(project, stage, target, revision, tables, reason=None):
    state = refresh(project, load_state(project), tables)
    if revision != state["revision"]:
        raise MDPError("stale_revision", "Expected revision does not match.")
    specs = graph(config(project))
    if stage not in specs:
        raise MDPError("node", "Node is not in this workflow.", stage)
    if stage.startswith("gate-"):
        raise MDPError("approval_required", "Only human-imported decisions may change a Gate.")
    if ready(project, state, tables)["stopped"]:
        raise MDPError("stopped", "Current iteration ended by No-Go/Pivot; initialize a new iteration.")
    current = state["nodes"][stage]
    allowed = {
        "pending": {"running", "blocked"}, "running": {"partial", "blocked", "failed", "completed"},
        "partial": {"running", "blocked", "failed"}, "blocked": {"running", "failed"},
        "failed": {"running"}, "stale": {"running", "blocked"}, "completed": {"stale"},
    }
    if target not in allowed[current["status"]]:
        raise MDPError("transition", f"Illegal transition {current['status']} -> {target}.")
    if target in {"partial", "blocked", "failed"} and not reason:
        raise MDPError("blocker_reason", "Partial/blocked/failed transitions require a concrete reason.")
    current["blockers"] = [reason] if reason else []
    if target in {"running", "completed"}:
        missing = [d for d in specs[stage]["depends_on"] if state["nodes"][d]["status"] != "completed"]
        if missing:
            raise MDPError("dependencies", "Incomplete or stale dependencies.", missing)
    if target == "running":
        if current["attempts"] >= config(project)["limits"]["max_retries"] + 1:
            raise MDPError("retry_limit", "Retry budget exhausted; revise the project plan.", stage,
                           "The stage was restarted more often than limits.max_retries allows without completing.")
        current["attempts"] += 1
    if target == "completed":
        validate(project, tables, stage)
        current["output_hash"] = signature(project, tables, stage)
        current["config_hash"] = digest(config(project))
        # The retry budget guards one run of failed attempts; a later refresh starts a new run.
        current["attempts"] = 0
    current["status"] = target
    current["updated_at"] = now()
    current["input_refs"] = {d: state["nodes"][d].get("output_hash", state["nodes"][d].get("approval_id"))
                             for d in specs[stage]["depends_on"]}
    state["revision"] += 1
    return state


def import_approval(project, decision, state, tables):
    check("decision", decision)
    validate(project, tables)
    state = refresh(project, state, tables)
    gate = decision["gate"]
    specs = graph(config(project))
    if gate not in specs or any(state["nodes"][d]["status"] != "completed" for d in specs[gate]["depends_on"]):
        raise MDPError("approval_dependencies", "Complete fresh dependencies first.")
    if decision["snapshot_hash"] != gate_snapshot(project, state, tables, gate):
        raise MDPError("approval_stale", "Approval applies to a different snapshot.")
    approving = decision["decision"] in {"Go", "Conditional Go"}
    if approving and not tables["opportunities"]:
        raise MDPError("risk_review_missing", "Import scoped opportunities and risk reviews before approval.")
    if approving and any("Fail" in r["hard_gates"].values() for r in latest(tables["opportunities"])):
        raise MDPError("hard_gate", "A confirmed hard Fail cannot be approved.")
    unknown = any(v in {"Unknown", "Conditional"} for r in latest(tables["opportunities"])
                  for v in r["hard_gates"].values())
    if approving and unknown and decision["decision"] != "Conditional Go":
        raise MDPError("unknown_risk", "Unresolved risks require conditional bounds and follow-up.")
    if decision["decision"] == "Conditional Go" and not decision["conditions"]:
        raise MDPError("approval_conditions", "Conditional Go requires conditions.")
    if approving and (not decision["resource_limit"] or not decision["review_at"]):
        raise MDPError("approval_bounds", "Approved resources and review date must be explicit.")
    dest = safe(project, f"decisions/{decision['id']}.json")
    if dest.exists() and read_json(dest) != decision:
        raise MDPError("approval_collision", "Decision ID already exists with different content.")
    write_json(dest, decision)
    state["nodes"][gate].update(status="completed" if approving else "blocked",
                                approval_id=decision["id"], decision=decision["decision"],
                                approval_hash=digest(decision),
                                config_hash=digest(config(project)), updated_at=now())
    state["revision"] += 1
    return state


def checkpoint(project, state, tables):
    manifest = dict(project_id=state["project_id"], revision=state["revision"],
                    snapshot_hash=snapshot(project, tables), state=state, created_at=now(),
                    note="Manifest only; research originals must be backed up separately.")
    name = f"checkpoints/rev-{state['revision']}-{manifest['snapshot_hash'][:12]}.json"
    write_json(safe(project, name), manifest)
    return dict(path=name, snapshot_hash=manifest["snapshot_hash"])
