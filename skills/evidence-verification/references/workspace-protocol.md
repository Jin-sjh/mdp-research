# Workspace protocol

Read this before using structured mode. Quick mode does not need a workspace.

## Quick start

Research first, record second: finish reading and analysis, then write what you found as
records. Commands below use `mdp.py` for the bundled scripts/mdp.py and `WS` for the workspace.

1. **Dependencies.** Python 3.11+ with jsonschema, PyYAML, Jinja2 and openpyxl (Markdown is
   optional, for the review page). Every command needs them, including `--help`. If they are
   missing, tell the user what is needed and ask before installing; without consent, stay in
   quick mode and mark outputs as not structurally validated.
2. **Configure.** Copy assets/templates/project.yaml next to the future workspace and edit it:
   `objective`, `geography`, `as_of`, `workflow` (use the smallest that fits, e.g.
   `competitor-only`) and `extensions`. Keep only the extensions that apply to the products
   (hardware, software, ai, wearable, agent, subscription). Each enabled extension adds
   required fields to every product.
3. **Initialize.** `mdp.py init --project WS --config project.yaml`. `WS` must not exist yet,
   not even as an empty folder, and must be outside the skill folder.
4. **Start the stage.** `mdp.py transition --project WS --stage stage-04 --to running --expected-revision 0`.
   Read the current revision from state.json before every write; `transition`, `merge` and
   `next` all increase it.
5. **Save originals** you rely on under `WS/evidence/originals/`, or keep the URL.
6. **Write a batch** at `WS/staging/TASK-ID/batch.json` (see below), then
   `mdp.py merge --project WS --task TASK-ID`.
7. **Write the analysis** as claim records and as prose in `WS/analysis/wiki/` (file names below).
8. **Render and export.** `mdp.py render --project WS --stage stage-04 --format markdown` and
   `mdp.py export --project WS --view competitors --format xlsx`. Do not hand-edit rendered
   files; the tool refuses to overwrite edited ones.
9. **Close the stage.** Merge one `results` record for the stage, then
   `mdp.py transition --project WS --stage stage-04 --to completed --expected-revision N`.
   If evidence is incomplete, transition to `partial` with `--reason` instead.

## Batch format

```json
{
  "task_id": "TASK-ID",
  "expected_revision": 1,
  "tables": {
    "entities": [
      {"id": "PROD-A", "version": 1, "type": "product", "name": "Product A", "attributes": {}, "evidence_refs": []}
    ],
    "evidence": [
      {"id": "EVD-A1", "version": 1, "source_type": "official_site", "title": "Pricing page",
       "publisher": "Vendor A", "url": "https://example.com/pricing", "local_path": null,
       "locator": "pricing table", "excerpt": "Pro USD 99", "published_at": null,
       "collected_at": "2026-12-01T00:00:00Z", "access": "public", "origin_group": "vendor-a-site"}
    ],
    "facts": [
      {"id": "FACT-A-PRICE", "version": 1, "entity_id": "PROD-A", "field_id": "base.pricing.hardware_price",
       "value": 99, "unit": "currency", "currency": "USD", "region": "US", "period": "2026-12-01",
       "product_version": "Pro", "observed_at": "2026-12-01", "status": "confirmed",
       "evidence_refs": [{"id": "EVD-A1", "version": 1}], "updated_at": "2026-12-01T00:00:00Z"}
    ],
    "claims": [
      {"id": "CLM-A-POSITION", "version": 1, "statement": "A competes on a low entry price.", "kind": "inferred",
       "fact_refs": [{"id": "FACT-A-PRICE", "version": 1}],
       "support": [{"evidence_id": "EVD-A1", "version": 1, "grade": "E2", "reason": "List price only."}],
       "counterevidence": [], "scope": "US, 2026-12", "limitations": "One source.",
       "falsifier": "A lower-priced comparable product in the same region.", "status": "supported"}
    ]
  }
}
```

Rules that most often cause a rejected batch:

- The envelope has exactly `task_id`, `expected_revision`, `tables`. `task_id` equals the folder name.
- Table names are fixed: `entities`, `evidence`, `facts`, `relations`, `requirements`,
  `opportunities`, `concepts`, `hypotheses`, `experiments`, `claims`, `results`, `tasks`.
  Stage results go in `results`. Omit tables you are not changing.
- IDs look like `PREFIX-name`: an uppercase-letter prefix, a hyphen, then letters, digits or
  hyphens. An ID is unique across all tables. References are exact `{"id", "version"}` pairs;
  claim `support` items use `evidence_id` instead of `id`.
- Every key in the schema must be present; use `null` for an empty nullable value. No extra keys.
  Exact fields are in assets/schemas, field ids and value types in assets/field-dictionary.
- Fact `status` is one of confirmed, estimated, not_disclosed, unknown, conflicting,
  not_applicable. confirmed and estimated need a value, evidence, `region`, `product_version`
  and `observed_at`; numbers also need `unit` and `period`, money needs `currency`, estimates
  need `estimation_method`. Every other status needs `"value": null`.
- Evidence needs a `url` (http or https) or a `local_path` to a file that exists in the workspace.
- To revise a record, write the whole record again with a higher `version`.
- Write batch files as UTF-8 without a byte-order mark.

## Completing a stage

The `results` record needs `stage`, `input_refs`, `output_refs`, `sections`, `artifacts`,
`quality`, `provisional`, `limitations`, `reviewer` and `reviewed_at`. `sections` must list the
section names for that stage in assets/schemas/stage-contracts.json, and `artifacts` must be
files that exist. Completion needs `quality` "passed" with `reviewer` and `reviewed_at` filled:
record a model review as a model review. Never enter a human reviewer who did not review.

The competitor stage also needs, for every product, a fact for each required (P0) field of the
base dictionary and of each enabled extension. Where the value is not known, record the fact
with status `unknown`, `not_disclosed` or `not_applicable` and a null value. Two known values
for the same metric and scope need an explicit `conflicting` fact that references both.

`validate` reports one problem at a time. Fix it and run again.

## Where prose goes

`render` fills reports from facts and claims; it does not write analysis. Put written analysis in
`WS/analysis/wiki/`: scope.md, industry-report.md, segmentation.md, competitor-profiles.md,
user-research.md, opportunity-conclusions.md, product-concepts.md, feasibility.md,
gate1-brief.md and hypothesis-backlog.md. The review page shows these files.

## If something goes wrong

- `writer_busy`: another command holds the workspace lock, or an interrupted one left
  `.mdp.lock` behind. Do not delete it yourself. Tell the user, and continue only after they
  confirm no other writer is running and remove it.
- `stale_revision`: re-read state.json and use the current revision.
- `project_exists`: choose a path that does not exist yet.
- `missing_dependency`: see step 1.
- `review --watch` starts a local server and does not return; run it only when the user asks
  for a live view.

## Reference rules

Use an explicit project path outside the skill/repository. Read project.yaml and state.json first.
Python dependencies: jsonschema, PyYAML, Jinja2, openpyxl. If absent, explain which operation
cannot run; use manual Markdown and mark validation/export incomplete. Do not auto-install.
Use stable PREFIX-UUID IDs, append new ID+version revisions, exact {id,version} references.
Evidence is immutable; facts are the sole metric maintenance point; claims hold analysis.
Facts confirmed/estimated require value, evidence and scope. Unknown/not_disclosed/conflicting/
not_applicable require value=null. Estimates need estimation_method. Conflicts keep candidate refs.
Save task data at staging/TASK-ID/batch.json: {task_id, expected_revision, tables:{...}}.
Merge is serialized and idempotent. A same-ID/version content collision writes a conflict file
and rejects the transaction. Different fact IDs for the same scoped metric remain candidates;
explicit conflicting adjudication is required before stage completion.
Run scripts/mdp.py --help for CLI. next checks fresh dependencies. transition requires expected
revision. completed needs a reviewed stage-result and expected artifacts. Review is an assertion,
not proof that a human identity was authenticated. Do not generate a human review/authorization.
Only a human may import their actual DEC; local file checks are not a security boundary.
checkpoint saves a manifest; it is not a backup of originals. recover rolls back an interrupted
transaction after the user confirms no writer remains. Never remove another writer's lock.
One-off helper scripts created at the workspace root during a session are archived to
_archive/ (e.g. _archive/scripts) when work converges; staging/, checkpoints/, data/ and
evidence/ are tool dependencies and are never archived or removed.
The review command renders a read-only HTML approval snapshot (default
deliverables/review/index.html; --watch serves a local live view). It writes only that
snapshot and never mutates tables, state, gates, staging or checkpoints.
Stage04/05 feedback uses feedback command, bounded by max_feedback_rounds; excess unresolved.
Use [实测]/[来源]/[推导]/[推测] for claims, [待核验] for unresolved status; record one falsifier
for each material claim. Keep subjective weights separate from facts; the user decides values.
