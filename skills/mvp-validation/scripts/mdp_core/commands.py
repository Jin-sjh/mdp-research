import json
import re
import shutil
from copy import deepcopy
from uuid import uuid4

import yaml

from .reporting import export, render
from .review import refresh_dashboard, serve, write_snapshot
from .scoring import opportunity_score
from .storage import (TABLES, MDPError, atomic_text, commit, digest, latest, locked, now, read_json, read_tables, restore, safe, write_json)
from .validation import RESOURCES, check, check_config, config, dictionary, required_fields, validate
from .workflow import (checkpoint, graph, import_approval, load_state, ready, refresh,
                       transition)

TASK_ID = r"[A-Za-z0-9][A-Za-z0-9-]{0,100}"


def initialize(project, config_file):
    cfg = yaml.safe_load(config_file.read_text(encoding="utf-8-sig"))
    # Check everything that can be wrong with the config before touching the disk.
    check_config(cfg)
    nodes = graph(cfg)
    created = not project.exists()
    if not created and (not project.is_dir() or any(project.iterdir())):
        raise MDPError("project_exists", "Refuse to overwrite an existing project.", project,
                       "Choose a folder that does not exist yet or is empty.")
    project.mkdir(parents=True, exist_ok=True)
    try:
        atomic_text(safe(project, "project.yaml"), yaml.safe_dump(cfg, sort_keys=False, allow_unicode=True))
        for path in TABLES.values():
            atomic_text(safe(project, path), "")
        for directory in ["evidence/originals", "analysis/wiki", "decisions", "checkpoints", "staging", "logs"]:
            safe(project, directory).mkdir(parents=True, exist_ok=True)
        state = dict(schema_version="1.0", project_id=cfg["project_id"], workflow=cfg["workflow"], revision=0,
                     merged_tasks={}, feedback=[], nodes={name: dict(status="pending", attempts=0, blockers=[], updated_at=None)
                                                       for name in nodes})
        write_json(safe(project, "state.json"), state)
    except Exception:
        # The folder was absent or empty when we started, so everything in it is ours to remove.
        for child in project.iterdir():
            shutil.rmtree(child) if child.is_dir() else child.unlink()
        if created:
            project.rmdir()
        raise
    return dict(project=str(project), revision=0, nodes=list(state["nodes"]),
                next="Run transition --stage <stage> --to running --expected-revision 0, or scaffold to start a batch.")


def load_batch(project, task):
    if not re.fullmatch(TASK_ID, task):
        raise MDPError("task_path", "Use a safe task ID: letters, digits and hyphens.", task)
    path = f"staging/{task}/batch.json"
    batch = read_json(safe(project, path))
    if not isinstance(batch, dict) or set(batch) != {"task_id", "expected_revision", "tables"}:
        raise MDPError("batch", "A batch has exactly three keys: task_id, expected_revision, tables.", path)
    if batch["task_id"] != task:
        raise MDPError("batch", f"task_id {batch['task_id']!r} must equal the folder name {task!r}.", path)
    if not isinstance(batch["tables"], dict):
        raise MDPError("batch", "tables must be an object mapping table names to lists of records.", path)
    unknown = sorted(set(batch["tables"]) - set(TABLES))
    if unknown:
        raise MDPError("table", f"Unknown table(s) in batch: {', '.join(unknown)}.", path,
                       f"Use any of: {', '.join(TABLES)}. Stage results go in 'results'.")
    problems = []
    for table, rows in batch["tables"].items():
        if not isinstance(rows, list):
            problems.append(dict(table=table, message="must be a list of records"))
            continue
        for index, row in enumerate(rows):
            if not isinstance(row, dict) or not isinstance(row.get("id"), str) or type(row.get("version")) is not int:
                problems.append(dict(table=table, row=index + 1, message="each record needs a string id and an integer version"))
    if problems:
        raise MDPError("batch_row", f"{len(problems)} record(s) lack id or version; first: {problems[0]['table']} "
                       f"row {problems[0].get('row', '?')}.", path, "Fix the records listed in problems.", problems=problems)
    return batch


def merge(project, task):
    batch = load_batch(project, task)
    with locked(project):
        state = load_state(project)
        fingerprint = digest(batch)
        if task in state["merged_tasks"]:
            if state["merged_tasks"][task] != fingerprint:
                raise MDPError("task_collision", "Task ID reused with different content.", task,
                               "Stage the new records under a new task ID.")
            return dict(ok=True, duplicate=True, revision=state["revision"])
        if batch["expected_revision"] != state["revision"]:
            raise MDPError("stale_revision", f"Batch is based on an outdated revision: it expects "
                           f"{batch['expected_revision']} but the project is at {state['revision']}.",
                           f"staging/{task}/batch.json",
                           f"Set expected_revision to {state['revision']} after checking nothing you rely on changed.")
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
                        raise MDPError("content_conflict", f"{row['id']}@{row['version']} already exists with different "
                                       "content; preserved for adjudication.", path,
                                       "To revise a record, write the whole record again with a higher version.")
                    continue
                versions = [v for i, v in existing if i == row["id"]]
                if versions and row["version"] <= max(versions):
                    raise MDPError("version_order", f"{row['id']} is at version {max(versions)}; a new revision must be higher.",
                                   f"{table}/{row['id']}")
                merged[table].append(row)
                existing[key] = row
        report = validate(project, merged)
        state = refresh(project, state, merged)
        state["merged_tasks"][task] = fingerprint
        state["revision"] += 1
        commit(project, merged, state)
        audit(project, "merge", state["revision"])
        result = checkpoint(project, state, merged)
        return dict(ok=True, revision=state["revision"], checkpoint=result, warnings=report["warnings"])


def scaffold(project, task, product_names, extensions, fill_missing, result_stage=None):
    """Write a starter batch so required placeholders are generated instead of typed by hand."""
    if not re.fullmatch(TASK_ID, task):
        raise MDPError("task_path", "Use a safe task ID: letters, digits and hyphens.", task)
    target = safe(project, f"staging/{task}/batch.json")
    if target.parent.exists():
        raise MDPError("task_exists", "This task folder already exists.", target.parent, "Choose a new task ID.")
    if not product_names and not fill_missing and not result_stage:
        raise MDPError("scaffold", "Nothing to scaffold.", "",
                       "Pass --product NAME, --fill-missing and/or --result STAGE.")
    cfg = config(project)
    fields = dictionary(cfg["extensions"])
    state = load_state(project)
    tables = read_tables(project)
    taken = {row["id"] for rows in tables.values() for row in rows}

    def fresh(prefix, hint):
        slug = re.sub(r"[^A-Za-z0-9]+", "-", hint).strip("-").upper()[:40] or uuid4().hex[:8].upper()
        candidate, n = f"{prefix}-{slug}", 1
        while candidate in taken:
            n += 1
            candidate = f"{prefix}-{slug}-{n}"
        taken.add(candidate)
        return candidate

    attributes = {}
    if extensions is not None:
        chosen = [e.strip() for e in extensions.split(",") if e.strip()]
        if set(chosen) - set(cfg["extensions"]):
            raise MDPError("product_extensions", "--extensions must be a subset of the project's extensions.", extensions,
                           f"Enabled in this project: {cfg['extensions'] or 'none'}.")
        attributes = dict(extensions=chosen)
    entities = [dict(id=fresh("PROD", name), version=1, type="product", name=name, attributes=dict(attributes),
                     evidence_refs=[]) for name in product_names]
    facts = []
    if fill_missing:
        current = latest(tables["facts"])
        products = [r for r in latest(tables["entities"]) if r["type"] == "product"] + entities
        for product in products:
            present = {f["field_id"] for f in current if f["entity_id"] == product["id"]}
            for field_id in sorted(required_fields(fields, product, cfg) - present):
                facts.append(dict(id=fresh("FACT", f"{product['id'].split('-', 1)[1]}-{field_id}"), version=1,
                                  entity_id=product["id"], field_id=field_id, value=None, unit=None, currency=None,
                                  region=None, period=None, product_version=None, observed_at=None, status="unknown",
                                  evidence_refs=[], updated_at=now()))
    results = []
    if result_stage:
        contracts = json.loads((RESOURCES / "schemas/stage-contracts.json").read_text(encoding="utf-8"))
        previous = [r for r in latest(tables["results"]) if r["stage"] == result_stage]
        folder = safe(project, f"deliverables/{result_stage}")
        artifacts = sorted(f"deliverables/{result_stage}/{p.name}" for p in folder.glob("*.md")) if folder.is_dir() else []
        outputs = [dict(id=r["id"], version=r["version"]) for name, rows in tables.items() if name != "results"
                   for r in latest(rows)] + [dict(id=r["id"], version=1) for r in entities + facts]
        results = [dict(id=previous[0]["id"] if previous else fresh("RESULT", result_stage),
                        version=previous[0]["version"] + 1 if previous else 1, stage=result_stage, input_refs=[],
                        output_refs=outputs, sections=contracts[result_stage], artifacts=artifacts, quality="partial",
                        provisional=True, limitations="State what was not verified.", reviewer=None, reviewed_at=None)]
    batch = dict(task_id=task, expected_revision=state["revision"],
                 tables={k: v for k, v in dict(entities=entities, facts=facts, results=results).items() if v})
    if not batch["tables"]:
        return dict(ok=True, written=False, reason="No products to add and no required fields missing.")
    write_json(target, batch)
    return dict(ok=True, written=True, path=f"staging/{task}/batch.json", expected_revision=state["revision"],
                products=[dict(id=e["id"], name=e["name"]) for e in entities], placeholder_facts=len(facts),
                field_labels={f["field_id"]: fields[f["field_id"]]["label"] for f in facts},
                result=(dict(id=results[0]["id"], version=results[0]["version"], artifacts=results[0]["artifacts"],
                             to_complete="After the content has been reviewed, set quality to passed and fill reviewer "
                                         "and reviewed_at truthfully (a model review is recorded as a model review). "
                                         "Edit limitations. Render before scaffolding so artifacts are listed.")
                        if results else None),
                next="Edit the batch: add evidence, replace placeholders you can answer (status confirmed needs value, "
                     "evidence_refs, region, product_version, observed_at; numbers also unit and period), add claims. "
                     f"Then run merge --task {task}.")


def audit(project, operation, revision):
    path = safe(project, "logs/operations.jsonl")
    previous = path.read_text(encoding="utf-8") if path.exists() else ""
    atomic_text(path, previous + json.dumps(dict(operation=operation, revision=revision, at=now())) + "\n")


def score(project, tables, opportunity):
    validate(project, tables)
    matches = [r for r in latest(tables["opportunities"]) if r["id"] == opportunity]
    if not matches:
        raise MDPError("opportunity_missing", "Opportunity not found.", opportunity)
    row = matches[0]
    return dict(opportunity=row["id"], **opportunity_score(config(project)["opportunity_weights"], row["scores"]),
                evidence_grade=row["evidence_grade"], hard_gates=row["hard_gates"],
                advancement="blocked" if "Fail" in row["hard_gates"].values() else "requires evidence/risk review; no automatic recommendation")


# Commands that change the workspace or its deliverables; the results dashboard is rewritten after each.
DASHBOARD_REFRESH = {"init", "merge", "render", "export", "transition", "import-approval", "feedback",
                     "checkpoint", "recover"}


def execute(args):
    result = _execute(args)
    if args.command in DASHBOARD_REFRESH and isinstance(result, dict):
        result["dashboard"] = refresh_dashboard(args.project.resolve())
    return result


def _execute(args):
    project = args.project.resolve()
    cmd = args.command
    if cmd == "init":
        return initialize(project, args.config)
    if not safe(project, "project.yaml").is_file():
        raise MDPError("project_missing", "Initialize a project first.", project,
                       "Run init --project <folder> --config <project.yaml>.")
    stage = getattr(args, "stage", None)
    if stage is not None and stage not in graph(config(project)):
        known = ", ".join(graph(config(project)))
        raise MDPError("stage", f"{stage!r} is not a stage of this workflow.", stage, f"Use one of: {known}.")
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
    # Read-only commands take no lock, so they never block each other or leave a lock behind.
    # read_tables refuses to read while a write is in flight (transaction journal present).
    if cmd in {"validate", "score", "next"}:
        tables = read_tables(project)
        if cmd == "validate":
            return validate(project, tables, args.stage)
        if cmd == "score":
            return score(project, tables, args.opportunity)
        state = check_topology(project, load_state(project))
        result = ready(project, state, tables)
        result["revision"] = state["revision"]
        return result
    with locked(project):
        if cmd == "scaffold":
            return scaffold(project, args.task, args.product, args.extensions, args.fill_missing, args.result)
        tables = read_tables(project)
        if cmd == "render":
            return render(project, tables, args.stage)
        if cmd == "export":
            return export(project, tables, args.view)
        state = check_topology(project, load_state(project))
        if cmd == "transition":
            state = transition(project, args.stage, args.to, args.expected_revision, tables, args.reason)
        elif cmd == "import-approval":
            state = import_approval(project, read_json(args.file), state, tables)
        elif cmd == "checkpoint":
            return checkpoint(project, state, tables)
        elif cmd == "feedback":
            if state["revision"] != args.expected_revision:
                raise MDPError("stale_revision", f"Feedback expects revision {args.expected_revision} but the project is at "
                               f"{state['revision']}.")
            item = read_json(args.file)
            if set(item) != {"id", "from_stage", "to_stage", "message", "round", "status"}:
                raise MDPError("feedback", "Invalid feedback fields.", args.file,
                               "Use exactly: id, from_stage, to_stage, message, round, status.")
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
            raise MDPError("command", "Unknown command.", cmd)
        write_json(safe(project, "state.json"), state)
        audit(project, cmd, state["revision"])
        return dict(ok=True, revision=state["revision"], state=state,
                    checkpoint=checkpoint(project, state, tables))


def check_topology(project, state):
    cfg = config(project)
    if state["workflow"] != cfg["workflow"] or set(state["nodes"]) != set(graph(cfg)):
        raise MDPError("workflow_changed", "Workflow topology changed; create a new iteration.", project,
                       "project.yaml no longer matches state.json. Restore the workflow or initialize a new workspace.")
    return state
