<p align="center"><img src="docs/assets/logo.svg" width="72" height="72" alt="MDP Research monogram" /></p>

<h1 align="center">MDP Research</h1>

<p align="center"><strong>Twelve composable Agent Skills for evidence-led product research, from an open question to a product decision.</strong></p>

<p align="center"><a href="README.zh-CN.md">中文说明</a> · <a href="#install">Install</a> · <a href="#first-task">First task</a> · <a href="#skills">12 Skills</a> · <a href="#architecture">Architecture</a> · <a href="docs/skills-guide.md">Detailed guide</a></p>

<p align="center">
  <img src="https://visitor-badge.laobi.icu/badge?page_id=Jin-sjh.mdp-research&amp;left_text=visitors&amp;left_color=gray&amp;right_color=blue" alt="Third-party README badge views" />
  <a href="https://github.com/Jin-sjh/mdp-research/stargazers"><img src="docs/assets/badges/stars.svg" alt="Stars, dated snapshot" /></a>
  <a href="LICENSE"><img src="docs/assets/badges/license.svg" alt="PolyForm Noncommercial 1.0.0" /></a>
  <a href="https://github.com/Jin-sjh/mdp-research/commits/main"><img src="docs/assets/badges/last-commit.svg" alt="Last commit, dated snapshot" /></a>
  <a href="CONTRIBUTING.md"><img src="docs/assets/badges/prs.svg" alt="PRs welcome" /></a>
  <a href="#skills"><img src="docs/assets/badges/skills.svg" alt="12 MDP Skills" /></a>
  <a href="pyproject.toml"><img src="docs/assets/badges/python.svg" alt="Python 3.11+ for deterministic tools" /></a>
</p>

<p align="center"><img src="docs/assets/cover.png" width="1200" alt="MDP Research — Evidence to decisions." /></p>

**MDP = Market → Demand → Product.** The suite gives your existing Agent research methods,
input/output contracts, templates and evidence rules. It helps product managers, founders and
innovation teams investigate markets, competing solutions, user needs and product opportunities.

**Your Agent performs the research. Skills explain the method. Python performs fixed operations
when called.** Install the packages in `skills/`, then describe a task in natural language.
This is not a standalone chat application or an LLM server; you do not start a Python process
to make it think or search. The complete structured workflow uses bundled tools for state,
validation and derived reports.

> **Status:** `0.1.0-alpha.1`; private repository, authorized GitHub access required.
> Search, models, file access and tool permissions come from your host Agent. No model API,
> search service, web UI or always-running Agent Runtime is bundled.

## What it helps you decide

| Your question | Entry | Expected result |
|---|---|---|
| Which direction deserves research? | `mdp-research` | Scoped plan, workflow and evidence gaps |
| What do these products actually do? | `competitor-research` | Dossiers, comparable capabilities and supply-side hypotheses |
| Do users really have this problem? | `user-research` | Scoped JTBD, scenarios, current behavior and demand evidence |
| Which unmet needs deserve an experiment? | `opportunity-discovery` | Coverage, score bounds, evidence and hard risks |
| Should we commit to development? | `feasibility-analysis` + `mvp-validation` | Feasibility, experiment records and a human-review brief |

A narrow product comparison can start directly at its specialist; it does not require all nine stages.

<a id="install"></a>
## Install the Skills

### Ask your Agent to install them

Paste this into your Agent. It requests **Skill installation**, not merely a source clone:

```text
Install the MDP Research Skill suite from https://github.com/Jin-sjh/mdp-research
for this project using the host's supported Skill installation mechanism.
Installable packages are the 12 directories under skills/; src/ is authoring source.
Install all 12 for the complete workflow, and confirm their names and locations.
Cloning alone is not installation. If private-repository access is missing, report
the authentication requirement without asking for passwords or tokens in chat.
Then use mdp-research for this task: [my research objective].
```

For one specialist, ask to install `competitor-research` from the same source, then give it
the product-comparison task. Repository access must already be available through Git,
GitHub CLI or SSH. Review the installed instructions and permissions like any repository-sourced skill.

### Or use Skills CLI

Run from the project where you want the skills available; Node.js/npm is needed for `npx`:

```bash
# Discover names without installing
npx skills add Jin-sjh/mdp-research --list

# Install the suite; select a host when prompted
npx skills add Jin-sjh/mdp-research --skill '*'

# Or only one skill
npx skills add Jin-sjh/mdp-research --skill competitor-research
```

Explicit host targets:

```bash
npx skills add Jin-sjh/mdp-research --skill '*' --agent qoder
npx skills add Jin-sjh/mdp-research --skill '*' --agent codex
npx skills add Jin-sjh/mdp-research --skill '*' --agent claude-code
```

Default scope is the current project. Add `-g` for user-wide installation; use `--copy` for
copies instead of symlinks. Qoder CN uses `qoder-cn`. See the official [CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)
and [host targets](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).
Installing makes instructions/resources discoverable; it does not supply a model or network tools.
Python dependencies are only needed when the bundled utilities are used; full structured runs use them.

<a id="first-task"></a>
## Give the Agent its first research task

Replace the brackets and send. Evidence rules and human reviews are written into the Skills,
so the prompt only needs your direction.

**Not sure which research you need:**

```text
Use mdp-research: I want to [one sentence on what you need to find out]. Pick the right kind of research for me.
```

The Agent replies with a one-screen recommendation and starts after you confirm.

**You know the task.** The Skills form a pipeline and each task runs part of it:

```text
industry definition → industry research → segmentation → competitors + users → opportunities → concept → feasibility → validation
```

```text
Use mdp-research to tell me whether [direction] is worth pursuing.
```

```text
Use mdp-research to find opportunities in [segment]: what existing products deliver and what users still lack.
```

```text
Use competitor-research to compare [product A] and [product B].
```

Templates for every task, single steps and optional add-on sentences (your own material, a
plan first, Excel, continuing a workspace): [Prompt templates](docs/prompt-templates.md).

The Agent loads the skill, uses available search/read tools, records evidence, reasons and
writes the analysis. It calls utilities when appropriate. Missing tools or evidence must
produce an explicit gap/partial result, not fabricated experiments or completed checks.

### What should happen next

By default a skill works in **quick mode**: it researches with the host's tools and answers in
the chat, conclusion first, with sources, unknowns and next steps, and writes a single Markdown
report only when the content does not fit or you ask for a file. When a route chains two or more
research steps, or you ask for traceable records, Excel, a report or review materials, it
recommends the structured workspace described below, whose results dashboard gathers every
step, source and review brief in one auto-refreshing page; you decide. A quick-mode session can
be upgraded midway without redoing the research.

The Agent should clarify the decision, scope, materials, intended outputs and workspace;
choose a specialist or complete workflow; then read/search and analyze. Creating a folder
or running init alone is not completed research. You can ask it to present a short plan first.

Ask for the actual output paths. Structured outputs live in the research workspace, not the
Skill installation: `deliverables/stage-04/products/`, `deliverables/stage-04/synthesis.md`,
`deliverables/competitors.xlsx`, `evidence/`, `data/facts.jsonl`, `analysis/` and `state.json`.
Only actually generated files count as delivery; manual-mode paths must be reported explicitly.

```text
Use mdp-research to continue the research at [workspace path].
```

For a change, say “Add product C in the same scope, refresh affected comparisons and claims,
and preserve prior revisions.” You can constrain the work to desktop research and keep
unverified needs hypothetical instead of running interviews or paid experiments.

## See the deliverables

<img src="docs/assets/outputs.svg" width="1200" alt="Synthetic outputs: conflicting USD99/129 prices, unknown revenue, score bounds 61–77 and 80% scored-weight coverage" />

This is an illustrative view of committed synthetic fixtures and the scoring test vector,
not an app screenshot or real market evidence.

| Deliverable | Contents | Actual example/template |
|---|---|---|
| Product dossier | 11 modules: overview, company, needs, design, tech, strengths/limits, business, market validation, moat, ideas, sources | [Synthetic A](examples/synthetic-ai-wearable/deliverables/stage-04/products/PROD-DEMO1.md) |
| Competitor workbook | Five sheets: basics; positioning/functions; technology; business/market; advantages/ideas | [XLSX](examples/synthetic-ai-wearable/deliverables/competitors.xlsx) |
| Synthesis | 12 sections covering supply, tradeoffs, mechanisms, transfer and hypotheses | [Synthetic synthesis](examples/synthetic-ai-wearable/deliverables/stage-04/synthesis.md) |
| Opportunities | Requirement coverage, score bounds, independent evidence/risks and four export views | [Method card with a worked scoring example](skills/opportunity-discovery/references/methods.md) |
| Validation | Concepts, feasibility, pre-registered experiments and Gate briefs | [Experiment template](skills/mvp-validation/assets/templates/experiment.md) |

## Use cases

Cases run on real markets. Each shows the prompt, the conclusion and every file produced. The entrant company is fictional and its profile and constraints are assumptions.

<table>
<tr>
<td width="56%" valign="top"><a href="showcase/ai-smart-glasses/deliverables/decision-summary.md"><img src="showcase/ai-smart-glasses/deliverables/dashboard.png" alt="Results dashboard of the AI smart glasses case: eight of nine stages complete, five ranked opportunities with score ranges, first review pending" /></a></td>
<td valign="top">
<sub>Hardware · full flow · flagship</sub><br />
<b>AI smart glasses: enter or not</b><br /><br />
<b>Prompt</b><br />
<i>“We make portable imaging devices and have no eyewear channel. Should we enter AI smart glasses in 2027? In what form, for whom, and in which market first?”</i><br /><br />
<b>Result</b><br />
Do not enter with hardware now; run four low-cost tests over about four months, then review hardware. Confidence: medium.<br /><br />
<sub>8 research stages · 94 public sources · about 185 user reviews · data as of 2026-12-04</sub><br /><br />
<a href="showcase/ai-smart-glasses/deliverables/summary.en.md">English summary</a> · <a href="showcase/ai-smart-glasses/deliverables/decision-summary.md">Decision summary</a> · <a href="showcase/ai-smart-glasses/deliverables/full-report.md">Full report</a> · <a href="showcase/ai-smart-glasses/deliverables/gate1-materials.md">Review brief</a> · <a href="showcase/ai-smart-glasses/deliverables/competitors.xlsx">Competitor workbook</a> · <a href="showcase/ai-smart-glasses/benchmark.md">Benchmark</a>
</td>
</tr>
</table>

<table>
<tr>
<td width="33%" valign="top"><sub>Hardware · through product concept</sub><br /><b>Smart ring</b><br /><br /><i>“Beyond the market leader, which user group is worth targeting?”</i><br /><br /><b>Result:</b> women tracking cycles, with an ODM ring whose membership includes replacement when the battery degrades. The shift-worker segment ranked first at the start, until reviews showed a competitor already serves it.<br /><br /><sub>7 stages · 266 public user statements · data cut-off 2026-12-04</sub><br /><a href="showcase/smart-ring/deliverables/summary.en.md">Summary</a> · <a href="showcase/smart-ring/deliverables/full-report.md">Full report (Chinese)</a></td>
<td width="33%" valign="top"><sub>Hardware plus subscription · competitors and feasibility</sub><br /><b>AI recorder and note hardware</b><br /><br /><i>“Does hardware plus subscription add up?”</i><br /><br /><b>Result:</b> only just. Base case needs about 30,000 units against 10,000–40,000 obtainable; the subscription adds only about USD 3 per device. Test price and acquisition cost before tooling; skip mainland China.<br /><br /><sub>8 stages · 322 public user statements · data cut-off 2026-12-04</sub><br /><a href="showcase/ai-recorder/deliverables/summary.en.md">Summary</a> · <a href="showcase/ai-recorder/deliverables/full-report.md">Full report (Chinese)</a> · <a href="showcase/ai-recorder/deliverables/gate1-materials.md">Review brief (Chinese)</a></td>
<td width="33%" valign="top"><sub>Software · segmentation to opportunity ranking</sub><br /><b>AI meeting-notes software</b><br /><br /><i>“Which customer segment should we go after next?”</i><br /><br /><b>Result:</b> not a standalone notes app. Turn notes from Tencent Meeting, DingTalk or uploads into tracked tasks; small-business sales follow-up ranks second. The brief's preferred sales segment found no Chinese user evidence, so interviews come before development.<br /><br /><sub>6 stages · 307 public user statements · data cut-off 2026-12-04</sub><br /><a href="showcase/ai-meeting-notes/deliverables/summary.en.md">Summary</a> · <a href="showcase/ai-meeting-notes/deliverables/full-report.md">Full report (Chinese)</a> · <a href="showcase/ai-meeting-notes/deliverables/opportunities.xlsx">Opportunity workbook</a></td>
</tr>
</table>

Single-skill cases, run in the skills' default quick mode (one sourced report, no workspace):

- **Evidence check** · [“Meta AI glasses sold 7 million in 2025”](showcase/glasses-market-size-check/deliverables/summary.en.md): the company figure holds, but Chinese re-quotes changed brand, period and metric, and the “tripled” claim uses a cumulative base.
- **Review clustering** · [Smart-ring reviews without keyword steering](showcase/ring-review-clustering/deliverables/summary.en.md): 420 statements put durability, after-sales and app updates first; segment needs (shift work, cycles, apnea) almost vanish.
- **Market sizing** · [Bottom-up TAM/SAM/SOM for Chinese AI meeting notes](showcase/meeting-notes-tam/deliverables/summary.en.md): SAM about CNY 240M a year (16M–1.97B); paid conversion is the least reliable step.

Method demonstrations, not investment or purchasing advice. Sources are free and public, no interviews or experiments were run, and review approvals are left blank for a human. Rules and all cases: [`showcase/`](showcase/README.md).

## Nine stages, with scoped entry points

<img src="docs/assets/workflow.svg" width="1200" alt="Nine-stage workflow, independent supply/demand tracks and two human Gates" />

04/05 keep independent data and exchange hypotheses or substitutes; 06 joins reviewed snapshots.
The host may run tracks serially if parallelism is unavailable. The diagram shows logical
relationships, not Python automatically launching Agents. Gate 1 authorizes bounded exploration;
Gate 2 authorizes formal development. A score cannot override hard Fail; insufficient evidence
calls for further validation. Actual decisions belong to humans.

<a id="skills"></a>
## The 12 Skills and their contracts

One coordinator selects scope, nine specialists own stages, two shared skills verify and present.
Every package is independently installable; these are not twelve always-running Agents.

| Skill | When / inputs | Work it owns | Outputs / handoff |
|---|---|---|---|
| [mdp-research](skills/mdp-research/SKILL.md) | Objective or existing workspace | Route, inspect state, resume, checkpoint and coordinate | Plan, stage status and next tasks; specialists do the research |
| [industry-definition](skills/industry-definition/SKILL.md) | Unclear industry; idea/problem | Perspectives, inclusions/exclusions, geography, time and decision | Scope and industry records → 02/03 |
| [industry-research](skills/industry-research/SKILL.md) | Need context; defined scope | PEST, actual/forecast size, industry/value chains, trends and risk | Industry report and scoped market facts → 03/08 |
| [market-segmentation](skills/market-segmentation/SKILL.md) | Need a track; market context/resources | Segments, TAM/SAM/SOM, attractiveness and capability fit | Tracks, selection rationale and samples → 04/05 |
| [competitor-research](skills/competitor-research/SKILL.md) | Compare solutions; scope/candidates | Discover substitutes, extract facts, compare compatible metrics, synthesize supply | Dossiers, five sheets, synthesis, capabilities and demand hypotheses → 05/06/07 |
| [user-research](skills/user-research/SKILL.md) | Need demand evidence; users/materials/question | Sampling, feedback/interviews, JTBD, behavior, costs and counterexamples | Scoped requirements/scenarios/status → 06; substitutes → 04 |
| [opportunity-discovery](skills/opportunity-discovery/SKILL.md) | Need a shortlist; supply + demand | Coverage, gaps, value scores, independent evidence and hard risks | Opportunity pool, intervals, validation priorities → 07/08 |
| [product-concept](skills/product-concept/SKILL.md) | Need a concept; opportunities/requirements | ICP, value proposition, competing forms, interactions, MVP boundary | Concepts, alternatives and hypotheses → 08/09 |
| [feasibility-analysis](skills/feasibility-analysis/SKILL.md) | Need feasibility; concepts/resources | Architecture/PoC, engineering/BOM, economics, sensitivity and risk | Feasibility, assumptions and Gate 1 brief → authorized validation |
| [mvp-validation](skills/mvp-validation/SKILL.md) | Need experiment/initiation evidence; concepts/hypotheses | Pre-register, analyze actual observations, update assumptions, prepare Gate 2 | Experiment plans/results and recommendations; no fabricated approval |
| [evidence-verification](skills/evidence-verification/SKILL.md) | Any important fact/claim | Original support, independence, scope, contradictions, grades and falsifiers | Verification findings, limits and evidence-gap tasks |
| [research-reporting](skills/research-reporting/SKILL.md) | Need outputs; facts/analysis | Derive data views, preserve provenance and protect edited reports | Versioned Markdown/XLSX linked to source snapshots |

Competitor research cannot certify demand; reporting cannot manufacture facts; the coordinator
cannot approve a budget. Full prompts, inputs, boundaries and handoffs: [Skills guide](docs/skills-guide.md)
and [中文详解](docs/skills-guide.zh-CN.md).

<a id="architecture"></a>
## Who does what

<img src="docs/assets/architecture.svg" width="1200" alt="The host Agent reads Skills, calls Python and requests human review; evidence, facts, analysis and deliverables remain separate" />

| Owner | Responsibility | Boundary |
|---|---|---|
| **Agent** | Search, read, reason, compare, compose and choose steps | Uses the host's actual tools/permissions |
| **Skills** | Methods, contracts, templates and review criteria | Instructions/resources, not an executable Agent |
| **Python** | Initialize, validate, compute, merge, track state and export | No model calls or automatic source-truth judgment |
| **Human** | Values/weights, review, actual experiments and Gate decisions | Local approval records do not authenticate identity |

The Agent judges a score from evidence; Python computes its bounds. Python checks that a
reference exists; a reviewer checks whether it supports the claim. `mdp.py next` lists eligible
work; it does not call the next Skill or start research.

## Six workflow modes

| Mode | Included work |
|---|---|
| `full-research` | 01–03 → 04/05 → 06–08 → Gate 1 → 09 → Gate 2 |
| `market-research` | 01–03 |
| `competitor-only` | 04; explicit scope, no fictitious prior-stage completion |
| `user-only` | 05 |
| `opportunity-discovery` | 04/05 → 06 |
| `product-validation` | Valid external opportunity inputs → 07/08 → Gate 1 → 09 → Gate 2 |

## Evidence before polish

- Preserve original evidence → versioned facts → analysis → derived reports.
- Record region, period, version, units/currency and exact references; do not mix incompatible metrics.
- Keep unknown, not disclosed, conflicting and N/A explicit; none is an invented zero.
- Separate vendor claims, measurements, inferences and hypotheses; give material claims limits and falsifiers.
- Keep value, E0–E5 evidence and hard risks independent. Bounds are not confidence intervals.
- Never fabricate interviews, paid behavior, experiments or human approval.

Revision checks, conflict retention, checkpoints and stale flags help preserve a structured
workspace. They do not establish factual truth. [Architecture details](docs/architecture.md).

## Tool setup for structured work

Fixed utilities need Python 3.11+. Each installed package includes a `requirements.txt`;
ask the Agent to inspect it and, with appropriate approval, install those dependencies
into the Python environment it actually uses. A source-project clone is not required.

An independently installed skill carries its own scripts, schemas and templates; no neighboring
source clone is required. If dependencies are missing, use the documented manual fallback and
mark validation/export incomplete. Full structured workflow checks still require the tools.
See the [workspace guide](docs/getting-started.md) for configuration, state and recovery.

<details>
<summary>Python reference — file/data tools, not research startup commands</summary>

| Command | Fixed operation |
|---|---|
| `status` | Report dependencies, stage states, missing required fields and the next step; read-only, works without the libraries |
| `init` / `next` | Create a workspace / list eligible or blocked work |
| `scaffold` | Generate a starter batch: product records, `unknown` placeholders for required fields, or a stage-result record |
| `unlock` | Remove a lock left by a process that is no longer running |
| `validate` | Check schemas, exact references, scope and completion prerequisites |
| `merge` / `checkpoint` | Idempotently merge staged tasks / record state and hashes |
| `score` | Compute six-dimensional bounds and scored-weight coverage |
| `render` / `export` | Derive Markdown / Excel from existing records |
| `transition` / `recover` / `feedback` | Update state / roll back interrupted writes / manage bounded feedback |
| `import-approval` | Human-run import of an actual decision, never Agent-generated authorization |

Use the installed package's `scripts/mdp.py --help` and an explicit `--project` path.

</details>

## If you get stuck

| Symptom | Next step |
|---|---|
| Repository not found | Confirm access to this private repository, then check Git/gh/SSH authentication; never put a token in the URL. |
| Source cloned but skill not recognized | Install it into the host-supported location and verify the installed SKILL.md/resources are readable. |
| Coordinator cannot find specialists | Install the suite; the coordinator does not auto-install eleven other packages. |
| A Python command finishes without research | init/next/etc. are utilities; give the host Agent a natural-language task after installing. |
| ModuleNotFoundError | Review the installed requirements.txt and prepare the environment actually used by the host. |
| Plan only, partial or blocked | Read the specific evidence/tool/authorization gap; missing experiments cannot become completed results. |
| Unknown or conflicting values | Preserve them and seek evidence; never fill fabricated defaults. |
| Valid schema, doubtful conclusion | Ask evidence-verification to check original-source support and counterexamples. |

## Verification and development

Deterministic CI runs on **Linux/Windows × Python 3.11/3.12**. The tests cover contracts,
unknowns/conflicts, scope, scoring, state/approvals, paths, exports, isolation, encoding and CLI
recovery; run `python -m pytest -q` for the current count. Skill behaviour is measured separately:
[tests/evals](tests/evals/README.md) holds trigger prompts, task fixtures and a rubric. Results so
far are subagent simulations, not runs on a real host, and are not a success rate.
Latest scope/results: [Actions](https://github.com/Jin-sjh/mdp-research/actions),
[platform record](docs/platform-support.md), [installation verification](docs/installation-verification.md).

Skills CLI has found exactly 12 skills from the private repository. Installer file-copy tests
and actual host/model behavior tests are separate checks; do not infer one from the other.

<details>
<summary>Maintainers: clone and rebuild the source</summary>

```bash
gh repo clone Jin-sjh/mdp-research
cd mdp-research
python -m pip install -e ".[dev]"
python scripts/build_skills.py
python scripts/validate_skills.py
python scripts/check_generated.py
python -m ruff check .
python -m pytest -q
```

Author `src/skills/*/SKILL.md.in` and `src/shared/`; `skills/` is generated distribution output.
Keep real research in a separate workspace. See [contributing](CONTRIBUTING.md),
[progress](docs/progress.md), and [visual maintenance](docs/visual-design.md).

</details>

## License and publication

**Noncommercial use under [PolyForm Noncommercial 1.0.0](LICENSE). Commercial use outside
that license's permissions requires separate written authorization from the rights holder.**

Read the exact purpose/organization provisions in LICENSE. For commercial terms see
[COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md) and contact [Jin-sjh](https://github.com/Jin-sjh).
These are commercially restricted source terms, not MIT/Apache-2.0 or an unrestricted open-source
grant. Third-party materials retain their own terms. The repository remains private; no public
release is implied by the license change.

## Presentation and badge provenance

The cover is original AI-generated brand art. Diagrams are editable SVGs based on the actual
workflow and synthetic fixtures. The introduction → visual examples → installation → usage
structure was inspired by [Hallmark](https://github.com/Nutlope/hallmark); no Hallmark artwork,
screenshots or code were copied.

Stars/commit badges are [dated authenticated snapshots](docs/assets/badges/snapshot.json), not
live claims, so they work in this private repository. The visitors badge counts third-party
image requests from this integration, not GitHub's official unique visitors. Refresh instructions
and asset sources: [visual design](docs/visual-design.md).
