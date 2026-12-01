# Implementation record — 2026-11-30

Version: **0.1.0-alpha.1**. Baseline: supplied Implementation Plan v1.0 and MDP V2.0.
This is implementation plus offline verification; it is not a stable/public release.

| Task | Implemented scope and actual status |
|---|---|
| T01 | Python project, local source tree, ignore rules, contributor instructions and bilingual README |
| T02 | Supplied methodology preserved; D01–D08, nine stage SOPs, evidence policy, appendix mapping migrated |
| T03 | 15 self-contained Draft2020-12 schemas, stage contracts, exact-version cross-file checks |
| T04 | Base plus six extensions; original grouped fields split into atomic facts; P0/P1, units and evidence requirements |
| T05 | init/merge/validate; exclusive lock, revision checks, rollback journal, conflict retention and task idempotency |
| T06 | Offline deterministic manifest build, .in source templates, self-contained installable packages, resource checks |
| T07 | Six-step competitor SOP; 11-module product/12-section synthesis templates and renderer; five-sheet export; two-product synthetic example |
| T08 | Sampling/JTBD/scenario SOP, raw-expression and requirement/hypothesis contracts; synthetic demand integration |
| T09 | Coverage/OPP SOP, six-dimensional scoring, null bounds, independent evidence/risk review and four-sheet export |
| T10 | Industry boundary, macro/value-chain, segmentation/TAM-SAM-SOM skills and contracts/templates |
| T11 | CON/HYP/EXP/DEC contracts; concept, feasibility, experiment and Gate briefs; no-result experiment rejection |
| T12 | Evidence-verification skill; derived Markdown/XLSX, exact references, report/source hashes, edit protection |
| T13 | Six workflows, next/transition/checkpoint, stale propagation, human-decision import, bounded feedback/resolution |
| T14 | Coordinator with routing, capability detection, fallback nine-stage SOP and recovery instructions |
| T15 | Local regression tests and lint passed; CI matrix configured but GitHub CI has not executed |
| T16 | Two host-agent behavior tasks and isolated-package CLI tested; external Claude Code/Codex CLI installation/trigger/resume NOT tested |
| T17 | Docs and synthetic source candidate prepared; license decision, public remote/tag/Release NOT executed |
| T18–19 | Optional native plugin, broad host/model Evals and advanced concurrency deferred |

## Commands actually executed

- `python3 -m pip install -e ".[dev]"`: succeeded; dependencies installed in the task environment.
- `python3 scripts/author_resources.py`: authored schemas, dictionaries, templates and SOP sources.
- `python3 scripts/build_skills.py --target <personal-skill-checkout>`: 12 packages built.
- Bundled `quick_validate.py` on each canonical personal-skill directory: 12 passed.
- `python3 scripts/validate_skills.py --target <personal-skill-checkout>`: 12 passed.
- Rebuilt again and compared SHA256 of every package file: byte-identical.
- `python3 -m ruff check .`: passed.
- `python3 -m pytest -q`: **70 passed**, Python3.12/Linux, 9.70s in the final run.
- One non-failing deprecation warning comes from the environment's anyio pytest plugin and pytest9.
- Both `make_examples.py` invocations succeeded; produced two synthetic products, Markdown reports and five-sheet workbooks per example.

## Behavior tasks actually executed

Details are in tests/evals/recorded-runs.md. A fresh task using competitor-research preserved
unpublished revenue, price conflicts and vendor-only memory claims. A fresh mvp-validation
task returned a validation plan without fabricating observations or a formal approval.
These are two observed tasks, not a statistical success rate. Plan cases E01–E10 are retained
as a future evaluation suite; no claim is made that all ten were executed.

## Release blockers and practical limits

1. Actual Claude Code and external Codex CLI install/trigger/resume tests, plus Skills CLI discovery.
2. Windows/Python3.11 and remote CI execution; current evidence is Linux/Python3.12 only.
3. Rights holder license selection and explicit authorization for public publication.
4. A real project pilot with original-source/human review; synthetic fixtures cannot validate market conclusions.

The deterministic renderer intentionally does not invent substantive analysis. Non-competitor
stage reports include structured data and recorded claims plus visible missing-analysis notices;
the host must compose the research argument using the stage SOP/template. A complete section
heading checklist is not proof of analytical quality. Reviewer/approval names are assertions in
local files, not authenticated identities. An organization needing enforced approvals needs a
trusted service. Checkpoint manifests are not backups of source originals.

If actual projects repeatedly lose provenance, fail recovery, or require more coordination than
the host can reliably perform, the present skills+files design should be revised or supplemented
with a lightweight executor. This is the condition that would overturn the first-version design.


## 2026-12-01 — Private hosting and Windows encoding correction

Private repository created at https://github.com/Jin-sjh/mdp-research and the full source history uploaded.
Initial GitHub Actions passed on Ubuntu/Python3.11 and3.12. Windows/Python3.12 failed while
reading Chinese agents/openai.yaml using cp1252. All Path text reads/writes now declare UTF-8;
the runtime CLI emits UTF-8, and tests decode CLI output explicitly. Added an encoding-contract
regression test, rebuilt the twelve distribution packages, and ran local lint and tests:
**71 passed** on Linux/Python3.12. The corrective CI matrix is tracked in repository Actions.
Public release, license selection and external host installation Evals remain pending.


## 2026-12-01 — Skill-first onboarding, visuals and commercial terms

Rebuilt English/Chinese READMEs around installation and natural-language use, with complete per-skill contracts,
first-task/output/resume/troubleshooting guidance and detailed Skills guides. Added an original generated cover,
editable logo, architecture/workflow/synthetic-output diagrams and truthful dated metric badges. Hallmark was
used as an information-organization reference, without copying its artwork or code.

The owner explicitly requested commercial authorization terms: adopted the unchanged official PolyForm
Noncommercial 1.0.0 text, NOTICE and a separate commercial-licensing route. All twelve distribution packages
now carry the terms, notice, commercial guide and runtime requirements. The earlier license-selection blocker
is resolved; public visibility/release authorization is separate and has not been given.

Skills CLI 1.9.1 discovered exactly twelve skills from authenticated GitHub access; isolated local source tests
installed one skill to the Qoder target and all twelve to the Codex target. The copied Qoder package validated
the synthetic workspace successfully. Actual Qoder/Codex model triggering is not inferred from installation.
Local deterministic validation, lint and tests passed: 72 tests. See installation-verification.md and visual-design.md.
