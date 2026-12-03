# Workspace protocol

Read this before using structured mode. Quick mode does not need a workspace.

## Quick start

Research first, record second: finish reading and analysis, then write what you found as
records. Commands below use `mdp.py` for the bundled scripts/mdp.py and `WS` for the workspace.

1. **Check first.** `mdp.py status --project WS` works on any folder, with or without the
   libraries. It reports missing dependencies, the revision, stage states, required fields
   that have no fact yet, and the next step. Run it whenever you are unsure what to do next.
   Tools need Python 3.11+ with jsonschema, PyYAML, Jinja2 and openpyxl (Markdown is optional,
   for the review page). If they are missing, tell the user what is needed and ask before
   installing; without consent, stay in quick mode and mark outputs as not structurally
   validated. `--help`, `status` and `unlock` work without them.
2. **Configure.** Copy assets/templates/project.yaml next to the future workspace and edit it:
   `objective`, `geography`, `as_of`, `workflow` (use the smallest that fits, e.g.
   `competitor-only`) and `extensions`. The template enables none. Add only those that apply
   to the products (hardware, software, ai, wearable, agent, subscription): each adds required
   fields. When products differ, give a product `"attributes": {"extensions": ["wearable"]}`
   to say which of the project's extensions apply to it.
3. **Initialize.** `mdp.py init --project WS --config project.yaml`. `WS` must be absent or
   empty, and outside the skill folder. A failed init leaves nothing behind. Init also writes
   the results dashboard `WS/deliverables/review/index.html`; give the user that path now and
   ask them to keep it open (see "Results dashboard" below).
4. **Start the stage.** `mdp.py transition --project WS --stage stage-04 --to running --expected-revision 0`.
   Read the current revision from `status` before every write; `transition` and `merge`
   increase it. `status`, `validate`, `next` and `score` never change anything.
5. **Save originals** you rely on under `WS/evidence/originals/`, or keep the URL.
6. **Start a batch with scaffold.**
   `mdp.py scaffold --project WS --task T1 --product "Name A" --product "Name B" --fill-missing`
   writes `WS/staging/T1/batch.json` with the product records, the current revision and an
   `unknown` placeholder for every required field. Edit that file: add evidence, replace the
   placeholders you can answer, add claims (format below). Then
   `mdp.py merge --project WS --task T1`. Later, `scaffold --task T2 --fill-missing` alone adds
   placeholders for whatever is still missing.
7. **Write the analysis** as claim records and as prose in `WS/analysis/wiki/` (file names
   below). Use `## <section name>` headings that match the report's sections; render places
   each under its section and appends anything else under "分析正文".
8. **Render and export.** `mdp.py render --project WS --stage stage-04 --format markdown` and
   `mdp.py export --project WS --view competitors --format xlsx`. Do not hand-edit rendered
   files; the tool refuses to overwrite edited ones. Rendering again with unchanged data gives
   an identical file.
9. **Close the stage.** `mdp.py scaffold --project WS --task T9 --result stage-04` writes the
   `results` record with sections, output references and rendered artifacts filled in. Review
   the content, then set `quality` to "passed" and fill `reviewer`, `reviewed_at` and
   `limitations`. Merge it, then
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

`validate` and `merge` report every structural problem at once: the error's `problems` list
names the table, record id and field for each. Budget limits (`limits.max_products`,
`limits.max_sources_per_product`) are reported as `warnings`, not errors.

## Where prose goes

`render` fills data tables from facts and claims, and merges your prose from one wiki file per
stage. Put written analysis in `WS/analysis/wiki/`: scope.md, industry-report.md, segmentation.md, competitor-profiles.md,
user-research.md, opportunity-conclusions.md, product-concepts.md, feasibility.md,
gate1-brief.md and hypothesis-backlog.md. The dashboard shows a stage's rendered report once
it exists, and the wiki draft before that. In the competitor
stage, products appear side by side in the synthesis for every field where at least one has a
value; fields with no value are listed in one line per status instead of a row each.

## Upgrading from quick mode

When a quick-mode session has already finished some stages and the user then wants
traceable records, Excel, a report or review materials, offer to upgrade instead of writing a
separate file. With the user's consent:

1. Pick the smallest workflow that covers the stages already done plus the ones still
   planned (for example `opportunity-discovery` or `product-validation`), and initialize as in
   the quick start. Open the dashboard for the user.
2. Backfill one completed stage at a time, in dependency order: transition it to running,
   scaffold a batch, record the sources actually consulted as evidence (URL and access date;
   no originals you did not save), the facts with their real status, and the conclusions as
   claims marked source, inferred or speculative as they were in the conversation. Put the
   prose into the stage's wiki file, merge, render and complete it before the next stage.
3. Do not redo the research and do not add facts the conversation did not establish. Values
   that were unknown stay unknown. The stage result records a model review, with a limitation
   noting that it was backfilled from a quick-mode session.
4. Write review materials into `analysis/wiki/gate1-brief.md` from
   assets/templates/gate-brief.md, render, and point the user to the dashboard.

## Results dashboard

`WS/deliverables/review/index.html` is the one place the user reads results. Do not hand-write
HTML or a separate summary page; the tool maintains this one. If the host has a built-in browser
or preview pane, open the page there right after `init` instead of only printing the path.

- Every write command (`init`, `merge`, `render`, `export`, `transition`, `import-approval`,
  `feedback`, `checkpoint`, `recover`) rewrites it and returns its path as `dashboard`.
  `status` also reports the path.
- Its navigation is the chosen workflow drawn as a flow: "问题与结论" first, then one node
  per stage or human review in dependency order (parallel stages stacked in one column),
  each marked done, running, failed or waiting. Clicking a node opens that step: its status,
  review and limitations, its records, and its rendered reports, with product profiles
  folded. "结论与来源" and "全部文件" sit at the end; the latter links every report and workbook.
- While any stage is not completed, the saved page reloads itself every 20 seconds and keeps
  the open tab and scroll position; the user can pause it. Once all stages are completed it
  stops reloading.
- Work stage by stage so the page moves: transition a stage to running when you start it,
  and merge, render and close it as soon as it is done, instead of recording everything at
  the end.
- `review --out PATH` writes a copy elsewhere. `review --watch` serves the same page from a
  local server that also serves the linked files; it blocks, so run it only when the user
  asks for it.

## If something goes wrong

- `stale_lock`: a command was interrupted and its process is gone. Run `mdp.py unlock`, then
  `recover` if `status` reports an interrupted write.
- `writer_busy`: another command holds the workspace lock and may still be running. Wait and
  retry. Use `unlock --force` only after the user confirms no other writer is active. Never
  delete `.mdp.lock` by hand.
- `stale_revision`: re-read state.json and use the current revision.
- `project_exists`: choose a folder that is absent or empty.
- `file_in_use`: close the file in Excel or the editor and retry.
- `modified_deliverable`: a generated file was edited by hand. Move the edits into the wiki
  file under a matching heading, delete the generated file, render again.
- `retry_limit`: a stage was restarted more often than `limits.max_retries` allows without
  completing. Completing a stage resets the count.
- `missing_dependency`: see step 1.
- `dashboard` in a command result starts with "not refreshed": the command itself succeeded;
  run `review` to see the page error.

## Reference rules

Use an explicit project path outside the skill/repository. Run status first.
Dependencies: jsonschema, PyYAML, Jinja2, openpyxl; Markdown is optional and only improves the
review page. If absent, explain which operation cannot run; use manual Markdown and mark
validation/export incomplete. Do not install without the user's consent.
Use stable PREFIX-UUID IDs, append new ID+version revisions, exact {id,version} references.
Evidence is immutable; facts are the sole metric maintenance point; claims hold analysis.
Facts confirmed/estimated require value, evidence and scope. Unknown/not_disclosed/conflicting/
not_applicable require value=null. Estimates need estimation_method. Conflicts keep candidate refs.
Save task data at staging/TASK-ID/batch.json: {task_id, expected_revision, tables:{...}}.
Merge is serialized and idempotent. A same-ID/version content collision writes a conflict file
and rejects the transaction. Different fact IDs for the same scoped metric remain candidates;
explicit conflicting adjudication is required before stage completion.
Run scripts/mdp.py --help for CLI. next lists stages whose inputs are fresh. transition requires
the expected revision. completed needs a reviewed stage-result and expected artifacts. A review is
an assertion, not proof that a human identity was authenticated. Record a model review as a model
review; never record a human reviewer or an authorization that did not happen.
Only a human may import their actual DEC; local file checks are not a security boundary.
checkpoint saves a manifest; it is not a backup of originals. recover rolls back an interrupted
transaction after the user confirms no writer remains. Never delete a lock file by hand: unlock
removes a lock whose holder is gone, and --force needs the user's confirmation.
One-off helper scripts created at the workspace root during a session are archived to
_archive/ (e.g. _archive/scripts) when work converges; staging/, checkpoints/, data/ and
evidence/ are tool dependencies and are never archived or removed.
The results dashboard (deliverables/review/index.html) is rewritten after every write command;
review writes it on demand or to --out, and --watch serves a local live view. It writes only that
page and never mutates tables, state, gates, staging or checkpoints.
Stage04/05 feedback uses feedback command, bounded by max_feedback_rounds; excess unresolved.
Use [实测]/[来源]/[推导]/[推测] for claims, [待核验] for unresolved status; record one falsifier
for each material claim. Keep subjective weights separate from facts; the user decides values.
