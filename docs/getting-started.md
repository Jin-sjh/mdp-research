# Quick start

Use an explicit workspace outside this source repository for real research. All examples
in this repository are synthetic and safe for offline inspection.

1. Install the desired self-contained folder from skills/ using your host's installer.
2. Structured mode needs Python 3.11+ and the libraries in that folder's requirements.txt:
   `python -m pip install -r SKILL/requirements.txt`. Quick mode needs neither. Working on this
   source repository instead? Use `python -m pip install -e ".[dev]"`.
3. Copy assets/templates/project.yaml from that folder, edit objective, geography, date,
   workflow, extensions, budgets, approval owners and precommitted thresholds.
4. Run `python SKILL/scripts/mdp.py init --project PATH --config CONFIG`.
5. Ask the host to follow the skill. Run `status` before each resumed task: it reports
   dependencies, stage states, required fields still missing and the next step, and changes nothing.

## Structured task submission

Start a batch with `scaffold --project PATH --task TASK-ID --product "Name" --fill-missing`; it
writes the product records, the current revision and `unknown` placeholders for required fields.
`scaffold --task TASK-ID --result stage-04` writes the stage-result record. Edit the generated
file, which has this shape:

```json
{"task_id":"TASK-ID","expected_revision":0,"tables":{"entities":[],"evidence":[],"facts":[],"claims":[]}}
```

Use the package assets/schemas for exact record fields. Tables may be omitted when unchanged.
Save source originals in evidence/originals before merging references to local files.
Run `merge --project PATH --task TASK-ID`. Same task+content replays do nothing; reused task IDs
with different content fail. On another writer's revision, re-read current data and reconcile.

`transition --project PATH --stage stage-04 --to running --expected-revision N` begins a stage.
For partial/blocked/failed, also provide `--reason`. Completion requires a reviewed stage-result,
expected sections, versioned output refs, actual artifacts, and applicable P0 fields with explicit
missing states. A review is recorded honestly as model/human review; do not invent human reviewers.

## Reporting and scoring

```bash
python SKILL/scripts/mdp.py validate --project PATH
python SKILL/scripts/mdp.py render --project PATH --stage stage-04 --format markdown
python SKILL/scripts/mdp.py export --project PATH --view competitors --format xlsx
python SKILL/scripts/mdp.py score --project PATH --opportunity OPP-ID
```

Other stages render structured data and already recorded analysis. They do not automatically
write comprehensive prose. Store source-grounded reasoning in claims and analysis/wiki, then use
the stage template to compose the substantive report. Generic render sections visibly show when
analysis is missing. Exports preserve unknown statuses, units, scope, and reference versions.

## Reviews and approvals

`next` shows a Gate snapshot only after relevant dependencies are fresh. Prepare the gate-brief
template as a recommendation. The actual human decision must specify decision ID, gate,
decision, person/time, authorization_ref, snapshot_hash, conditions, resource limit and review date.
Only the human may execute `import-approval --project PATH --file DEC.json` for their actual decision.
The tool cannot verify identity. Never treat a synthetic DEC example as real authorization.

No experiment observations means planned/blocked, not completed. No Gate1 means no resource-consuming
MVP execution. Hard Fail blocks approval; unresolved risks require bounded Conditional Go and follow-up.

## Recovery

Run status first. If it reports an interrupted write, confirm no writer is active and run
recover. If it reports a lock whose holder is gone, run unlock; a lock whose holder may still be
running is removed only with `unlock --force` after a person confirms no writer is active.
Use checkpoint manifests for revision/hash inspection and separately back up originals.
