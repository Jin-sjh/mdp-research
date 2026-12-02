import json
import re
from copy import deepcopy

import yaml

from .reporting import export, render
from .review import serve, write_snapshot
from .scoring import opportunity_score
from .storage import (TABLES, MDPError, atomic_text, commit, digest, latest, locked, now, read_json, read_tables, restore, safe, write_json)
from .validation import check, config, validate
from .workflow import (checkpoint, graph, import_approval, load_state, ready, refresh,
                       transition)


def initialize(project, config_file):
    cfg = yaml.safe_load(config_file.read_text(encoding="utf-8"))
    check("project", cfg)
    if project.exists():
        raise MDPError("project_exists", "Refuse to overwrite an existing project.", project)
    project.mkdir(parents=True)
    try:
        atomic_text(safe(project, "project.yaml"), yaml.safe_dump(cfg, sort_keys=False, allow_unicode=True))
        config(project)
        for path in TABLES.values():
            atomic_text(safe(project, path), "")
        for directory in ["evidence/originals", "analysis/wiki", "decisions", "checkpoints", "staging", "logs"]:
            safe(project, directory).mkdir(parents=True, exist_ok=True)
        state = dict(schema_version="1.0", project_id=cfg["project_id"], workflow=cfg["workflow"], revision=0,
                     merged_tasks={}, feedback=[], nodes={name: dict(status="pending", attempts=0, blockers=[], updated_at=None)
                                                       for name in graph(cfg)})
        write_json(safe(project, "state.json"), state)
    except Exception:
        # Preserve partial output for inspection; never remove an unknown directory.
        raise
    return dict(project=str(project), revision=0, nodes=list(state["nodes"]))


def merge(project, task):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,100}", task):
        raise MDPError("task_path", "Use a safe task ID.")
    batch = read_json(safe(project, f"staging/{task}/batch.json"))
    if set(batch) != {"task_id", "expected_revision", "tables"} or batch["task_id"] != task:
        raise MDPError("batch", "Require task_id, expected_revision and tables.")
    if set(batch["tables"]) - set(TABLES):
        raise MDPError("table", "Unknown table in batch.")
    with locked(project):
        state = load_state(project)
        fingerprint = digest(batch)
        if task in state["merged_tasks"]:
            if state["merged_tasks"][task] != fingerprint:
                raise MDPError("task_collision", "Task ID reused with different content.")
            return dict(ok=True, duplicate=True, revision=state["revision"])
        if batch["expected_revision"] != state["revision"]:
            raise MDPError("stale_revision", "Batch based on an outdated project revision.")
        tables = read_tables(project)
        merged = deepcopy(tables)
        for table, rows in batch["tables"].items():
            existing = {(r["id"], r["version"]): r for r in merged[table]}
            for row in rows:
                key = (row["id"], row["version"])
                if key in existing:
                    if existing[key] != row:
                        path = f"staging/{task}/conflict.json"
                        write_json(safe(project, path), dict(table=table, existing=existing[key], incoming=row))
                        raise MDPError("content_conflict", "Same revision has different content; preserved for adjudication.", path)
                    continue
                versions = [v for i, v in existing if i == row["id"]]
                if versions and row["version"] <= max(versions):
                    raise MDPError("version_order", "New revisions must increase monotonically.")
                merged[table].append(row)
                existing[key] = row
        validate(project, merged)
        state = refresh(project, state, merged)
        state["merged_tasks"][task] = fingerprint
        state["revision"] += 1
        commit(project, merged, state)
        audit(project, "merge", state["revision"])
        result = checkpoint(project, state, merged)
        return dict(ok=True, revision=state["revision"], checkpoint=result)


def audit(project, operation, revision):
    path = safe(project, "logs/operations.jsonl")
    previous = path.read_text(encoding="utf-8") if path.exists() else ""
    atomic_text(path, previous + json.dumps(dict(operation=operation, revision=revision, at=now())) + "\n")


def execute(args):
    project = args.project.resolve()
    cmd = args.command
    if cmd == "init":
        return initialize(project, args.config)
    if not safe(project, "project.yaml").is_file():
        raise MDPError("project_missing", "Initialize a project first.", project)
    if cmd == "recover":
        with locked(project):
            journal = safe(project, ".transaction.json")
            if not journal.exists():
                return dict(ok=True, recovered=False)
            restore(project, read_json(journal))
            journal.unlink()
            return dict(ok=True, recovered=True)
    if cmd == "merge":
        return merge(project, args.task)
    if cmd == "review":
        out = args.out if getattr(args, "out", None) else safe(project, "deliverables/review/index.html")
        if getattr(args, "watch", False):
            return serve(project, out, args.port)
        with locked(project):
            return write_snapshot(project, out)
    # Serialize even reads requiring a consistent cross-file snapshot.
    with locked(project):
        tables = read_tables(project)
        if cmd == "validate":
            return validate(project, tables, args.stage)
        if cmd == "score":
            validate(project, tables)
            matches = [r for r in latest(tables["opportunities"]) if r["id"] == args.opportunity]
            if not matches:
                raise MDPError("opportunity_missing", "Opportunity not found.")
            row = matches[0]
            return dict(opportunity=row["id"], **opportunity_score(config(project)["opportunity_weights"], row["scores"]),
                        evidence_grade=row["evidence_grade"], hard_gates=row["hard_gates"],
                        advancement="blocked" if "Fail" in row["hard_gates"].values() else "requires evidence/risk review; no automatic recommendation")
        if cmd == "render":
            return render(project, tables, args.stage)
        if cmd == "export":
            return export(project, tables, args.view)
        state = load_state(project)
        if state["workflow"] != config(project)["workflow"] or set(state["nodes"]) != set(graph(config(project))):
            raise MDPError("workflow_changed", "Workflow topology changed; create a new iteration.")
        if cmd == "next":
            before = digest(state)
            result = ready(project, state, tables)
            if before != digest(result["state"]):
                result["state"]["revision"] += 1
                write_json(safe(project, "state.json"), result["state"])
            return result
        if cmd == "transition":
            state = transition(project, args.stage, args.to, args.expected_revision, tables, args.reason)
        elif cmd == "import-approval":
            state = import_approval(project, read_json(args.file), state, tables)
        elif cmd == "checkpoint":
            return checkpoint(project, state, tables)
        elif cmd == "feedback":
            if state["revision"] != args.expected_revision:
                raise MDPError("stale_revision", "Feedback based on an old revision.")
            item = read_json(args.file)
            if set(item) != {"id", "from_stage", "to_stage", "message", "round", "status"}:
                raise MDPError("feedback", "Invalid feedback fields.")
            if {item["from_stage"], item["to_stage"]} != {"stage-04", "stage-05"}:
                raise MDPError("feedback", "Only supply/demand feedback supported in v0.1.")
            if item["round"] > config(project)["limits"]["max_feedback_rounds"]:
                item["status"] = "unresolved"
            existing = next((r for r in state["feedback"] if r["id"] == item["id"]), None)
            if existing:
                if any(existing[k] != item[k] for k in item if k != "status"):
                    raise MDPError("feedback_collision", "Existing feedback content cannot be overwritten.")
                if item["status"] != "resolved":
                    raise MDPError("feedback_transition", "Existing feedback may only be explicitly resolved.")
                existing["status"] = "resolved"
            else:
                state["feedback"].append(item)
            state["revision"] += 1
            check("state", state)
        else:
            raise MDPError("command", "Unknown command.")
        write_json(safe(project, "state.json"), state)
        audit(project, cmd, state["revision"])
        return dict(ok=True, revision=state["revision"], state=state,
                    checkpoint=checkpoint(project, state, tables))
