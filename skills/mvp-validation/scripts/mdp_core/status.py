"""Read-only workspace summary. Never raises for a broken workspace; reports what it finds.

Works with the standard library alone, so it can explain missing dependencies. With the
libraries present it adds structure checks, missing required fields and the next step.
"""
import importlib.util
import json
from pathlib import Path

from .storage import MDPError, lock_holder, safe

REQUIRED = dict(yaml="PyYAML", jsonschema="jsonschema", jinja2="Jinja2", openpyxl="openpyxl")
OPTIONAL = dict(markdown="Markdown")


def dependencies():
    def present(module):
        return importlib.util.find_spec(module) is not None
    missing = [name for module, name in REQUIRED.items() if not present(module)]
    return dict(ready=not missing, missing=missing,
                optional_missing=[name for module, name in OPTIONAL.items() if not present(module)],
                requirements=str(Path(__file__).resolve().parents[2] / "requirements.txt"))


def status(project):
    deps = dependencies()
    out = dict(project=str(project), dependencies=deps, next=[])
    steps = out["next"]
    if not deps["ready"]:
        steps.append(f"Missing libraries: {', '.join(deps['missing'])}. Ask the user before installing from "
                     f"{deps['requirements']}; other commands will not run until then.")
    if not safe(project, "project.yaml").is_file():
        out["workspace"] = "not initialized"
        steps.append("Run init --project <folder> --config <edited copy of assets/templates/project.yaml>.")
        return out
    out["workspace"] = "initialized"
    dashboard = safe(project, "deliverables/review/index.html")
    out["dashboard"] = str(dashboard) if dashboard.is_file() else "not generated yet (any write command creates it)"
    holder = lock_holder(project)
    if holder:
        out["lock"] = dict(holder_pid=holder[1], holder_alive=holder[2])
        steps.append("A lock is present. " + ("Its holder may still be running: wait, or ask the user before unlock --force."
                                              if holder[2] else "Its holder is gone: run unlock."))
    if safe(project, ".transaction.json").exists():
        out["interrupted_write"] = True
        steps.append("A write was interrupted: run recover once no other writer is active.")
    try:
        state = json.loads(safe(project, "state.json").read_text(encoding="utf-8-sig"))
        out.update(revision=state["revision"], workflow=state["workflow"],
                   stages={name: dict(status=node["status"], attempts=node["attempts"],
                                      **({"blockers": node["blockers"]} if node.get("blockers") else {}))
                           for name, node in state["nodes"].items()})
    except (OSError, ValueError, KeyError) as exc:
        out["state_error"] = str(exc)
        steps.append("state.json is unreadable; restore it from the latest file under checkpoints/.")
        return out
    if not deps["ready"] or out.get("interrupted_write"):
        return out

    from .storage import latest, read_tables
    from .validation import budget_warnings, config, dictionary, gaps, validate
    from .workflow import ready
    try:
        cfg = config(project)
        tables = read_tables(project)
        out["records"] = {table: len(rows) for table, rows in tables.items() if rows}
        out["extensions"] = cfg["extensions"]
        try:
            validate(project, tables)
            out["structure"] = "ok (structure and references only; this does not verify facts)"
        except MDPError as exc:
            out["structure"] = exc.detail
            steps.append("Fix the structure problems listed under structure, then run validate.")
            return out
        fields = dictionary(cfg["extensions"])
        report = gaps(tables, cfg, fields)
        products = [r for r in latest(tables["entities"]) if r["type"] == "product"]
        out["products"] = [dict(id=p["id"], name=p["name"], missing_required=len(report["missing_required"].get(p["id"], [])))
                           for p in products]
        if report["missing_required"]:
            out["missing_required"] = {pid: [dict(field_id=f, label=fields[f]["label"]) for f in ids]
                                       for pid, ids in report["missing_required"].items()}
            total = sum(map(len, report["missing_required"].values()))
            steps.append(f"{total} required field(s) have no fact yet. Run scaffold --task <new-id> --fill-missing to "
                         "generate unknown placeholders, then replace the ones you can answer.")
        if report["unrecorded_conflicts"]:
            out["unrecorded_conflicts"] = report["unrecorded_conflicts"]
            steps.append("Two known values disagree for the same metric and scope: add a fact with status conflicting "
                         "that references both.")
        warnings = budget_warnings(tables, cfg)
        if warnings:
            out["warnings"] = warnings
        plan = ready(project, state, tables)
        out["ready"] = [item["node"] for item in plan["ready"]]
        out["blocked"] = [dict(node=item["node"], status=item["status"], missing=item["missing"]) for item in plan["blocked"]]
        stale = [name for name, node in plan["state"]["nodes"].items() if node["status"] == "stale"]
        if stale:
            out["stale"] = stale
            steps.append(f"Results are out of date for: {', '.join(stale)}. Re-run render, then transition to running "
                         "and completed again.")
        for item in plan["ready"]:
            if item["status"] == "pending":
                steps.append(f"{item['node']} is ready: transition --stage {item['node']} --to running "
                             f"--expected-revision {state['revision']}.")
            elif item["status"] == "running":
                steps.append(f"{item['node']} is running: merge findings, render, merge a results record, then "
                             f"transition --to completed --expected-revision {state['revision']}.")
        if plan["stopped"]:
            steps.append("This iteration was stopped by a No-Go or Pivot decision.")
    except MDPError as exc:
        out["error"] = exc.detail
        steps.append("Fix the problem under error, then run status again.")
    return out
