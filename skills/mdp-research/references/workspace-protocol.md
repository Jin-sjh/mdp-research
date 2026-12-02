# Workspace protocol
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
