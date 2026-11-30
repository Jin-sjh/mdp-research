# Architecture

Framework contains the supplied MDP V2.0 baseline; src holds authored skill templates
and shared resources; a user-selected workspace holds project facts. The package build
copies shared resources intentionally so each installed skill operates independently.
No runtime dependency points back at the development repository.

JSON Schema Draft 2020-12 files are self-contained and offline. validation.py checks
cross-file exact-version references, missing states, scopes, sample statuses and quality
requirements. It does not infer whether a quoted page supports a claim.

All writers use an exclusive project lock. Merge checks expected_revision, validates a
combined snapshot, journals old JSONL/state files, replaces files atomically and removes
the journal. An interrupted transaction requires recover under a writer lock; recovery
restores the previous generation. A stale lock is never removed automatically.
This is a single-host coordinator protocol, not a distributed database.

Current records are selected by ID with highest version. Same ID+version differences are
retained in a conflict file and rejected. Different IDs and metric scopes coexist.
Explicit conflicting facts point to both candidates; a researcher must adjudicate meaning.
Independent source counts require origin_group review, not URL counting.

The dependency graph handles one iteration; feedback records bridge 04 and 05 without
cyclic dependencies. State signatures include referenced record versions, current revisions,
artifact hashes, source-file bytes and project config. Changes invalidate downstream results.
Approval records bind to dependency/config/risk snapshots; their own file hashes are tracked.
No-Go/Pivot stops the iteration; initialize a new project iteration for a revised plan.

Reports are derived views with hashes. Manually edited generated reports/workbooks are
not overwritten; preserve analysis under analysis/wiki or claims and then regenerate.
Checkpoint manifests retain state and data/source hashes, not original file backups.
Neither validation nor locally stored reviewer names authenticate identities or prove truth.
