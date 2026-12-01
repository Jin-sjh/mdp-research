# MDP Research Skills

Evidence-led 0→1 product research: **one coordinator, nine stage skills, two shared skills**.
This is a working **0.1.0-alpha.1** implementation, not a hosted agent or an autonomous research service.

[中文说明](README.zh-CN.md) · [Quick start](docs/getting-started.md) · [Status](docs/progress.md)

Private source repository: https://github.com/Jin-sjh/mdp-research

```bash
gh repo clone Jin-sjh/mdp-research
cd mdp-research
```

Repository access requires an authorized GitHub account. Public release and license selection remain pending.

The host agent performs research and analysis. Portable Python tools preserve evidence,
validate structured records, calculate opportunity scores, manage file state and derive reports.
Missing evidence remains unknown. Supply-side hypotheses never become validated demand automatically.

## Installation

Python 3.11+ is required for deterministic tools. Review and install dependencies explicitly:

```bash
python -m pip install -e ".[dev]"
```

Each `skills/<name>` is self-contained. Install the chosen folder through your host's skill
installation mechanism. `src/skills` contains authoring templates and is not an installation target.
After a remote repository is published, Skills CLI distribution can be checked with
`npx skills add OWNER/mdp-research --list`; OWNER is a placeholder. This distribution path has
**not** been tested here. No public repository has been created.

## First task

```text
Use competitor-research to compare these two products. Preserve unknown revenue,
conflicting prices and vendor-only claims. Produce product reports and a comparison
view. Keep inferred demand separate from user evidence.
```

For a fresh workspace, edit a copy of `skills/mdp-research/assets/templates/project.yaml`, then:

```bash
python skills/mdp-research/scripts/mdp.py init --project ../my-research --config my-config.yaml
python skills/mdp-research/scripts/mdp.py next --project ../my-research
```

An existing offline synthetic example can be inspected without calling any model:

```bash
python skills/competitor-research/scripts/mdp.py validate --project examples/synthetic-ai-wearable
python skills/competitor-research/scripts/mdp.py export --project examples/synthetic-ai-wearable --view competitors --format xlsx
```

All example products, user statements, observations and approvals are **synthetic** and cannot
support real-world investment, market or product conclusions.

## Skills

| Skill | Responsibility |
|---|---|
| mdp-research | Scope, route, resume, coordinate and checkpoint |
| industry-definition | Industry and research boundaries |
| industry-research | Macro market, PEST, industry and value chains |
| market-segmentation | Segments, TAM/SAM/SOM and capability fit |
| competitor-research | Product discovery, 11-section reports, five sheets, synthesis |
| user-research | Sampling, original feedback, JTBD and scoped requirements |
| opportunity-discovery | Supply/demand gaps, scores, evidence and hard risks |
| product-concept | ICP, value propositions, alternative forms and boundaries |
| feasibility-analysis | Technical/engineering/business models and Gate 1 preparation |
| mvp-validation | Pre-registered experiments, actual results and Gate 2 recommendations |
| evidence-verification | Original-source support, provenance, contradictions and falsifiers |
| research-reporting | Derived Markdown and Excel with versioned provenance |

## Workflow

Six entry points: full research, market research, competitor only, user only,
opportunity discovery and product validation. Stage 04 and 05 are independent branches,
joining at Stage 06. Feedback does not create circular DAG dependencies.

Gate 1 authorizes bounded exploration; Gate 2 authorizes full development. Skills prepare
recommendations. Humans make and import actual decisions. Local file checks cannot authenticate
human identity or prevent a host from editing files directly.

## Data and tools

Evidence → versioned facts → claims/analysis → derived deliverables. JSONL facts remain the
metric source of truth; Excel is a view. Unknown, not disclosed, conflicting and N/A values are null.
Exact reference versions, source scope, counterevidence and falsifiers are retained.

`mdp.py --help` lists init, next, validate, merge, transition, checkpoint, score, render,
export, import-approval, recover and feedback. Runtime has no model or network calls.
Resource paths resolve from the installed skill, not from the current working directory.

## Development and limitations

```bash
python scripts/build_skills.py
python scripts/validate_skills.py
python -m ruff check .
python -m pytest -q
```

Only generated packages under `skills/` contain discoverable SKILL.md files. The offline
build uses the manifest and rejects path traversal/symlinks. See [architecture](docs/architecture.md).

Verified here: local Linux/Python 3.12 deterministic tests, isolated package execution and two
host-agent behavior tasks. GitHub CI has now passed on Linux/Python 3.11 and 3.12. Its initial Windows run exposed
a legacy-encoding issue; explicit UTF-8 handling and a regression test have been added.
Check the repository Actions results for the current Windows matrix status. Skills CLI and
external Claude Code/Codex CLI installation/trigger/resume tests remain unverified.
Schema validation is not verification of factual truth. The renderer emits deterministic data and
recorded claims; the host must write substantive synthesis into the analysis layer.

## License and publication

No public publication or license grant has been authorized. MIT is a proposal in the implementation
plan, **not** an applied license. See LICENSE and the release blockers in docs/progress.md.
