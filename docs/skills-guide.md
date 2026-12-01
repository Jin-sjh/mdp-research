# Skills guide: inputs, outputs and handoffs

[README](../README.md) · [完整中文指南](skills-guide.zh-CN.md)

A Skill is a directory of instructions, references, templates and optional scripts. Install
it into the host's supported skill location; downloading/cloning alone does not establish
installation. Confirm the names, paths and ability to read bundled resources. The host Agent
performs the research, not Python. There is no assumed universal API for calling another Skill.

## Choose the coordinator or a specialist

Use `mdp-research` for a broad objective or a workspace to resume. It selects one of six
workflows, checks capabilities and dependency freshness, routes tasks and summarizes status.
It cannot authorize experiments. Install all twelve packages for the complete toolkit;
the coordinator's bundled reduced SOP is an explicitly degraded fallback, not equivalent to
having every specialist. A scoped comparison can use only `competitor-research`.

## Stage specialists

| Skill | Required starting context | Method and deliverable | Boundary / handoff |
|---|---|---|---|
| `industry-definition` | Idea/problem, geography, time, decision | Separate industry perspectives, inclusions/exclusions and assumptions; produce scope/industry records | Avoid premature form selection → 02/03 |
| `industry-research` | Defined scope | PEST, lifecycle, actual/forecast scale, value chain, competition and risks; produce market facts/report | Do not substitute a broad industry for target SAM → 03/08 |
| `market-segmentation` | Market context, team constraints | Need/user/form tags, TAM/SAM/SOM with assumptions, attractiveness/fit; produce candidate tracks and samples | Overlapping markets cannot simply be added → 04/05 |
| `competitor-research` | Scope, optional candidates | Discover/select → base/extensions → collect → archive → compare → synthesize; 11-module dossiers, five sheets, 12-section synthesis | Vendor claims ≠ measurements; funding ≠ revenue; demand hypotheses → 05, supply → 06, capabilities → 07 |
| `user-research` | Target users/question, actual feedback/interviews/observations or a plan | Preserve raw expressions, sampling, JTBD, context, current actions/costs/payment and counterexamples; requirements/scenarios | Never invent respondents or generalize raw comment proportions → 06; substitutes → 04 |
| `opportunity-discovery` | Supply and demand snapshots | Requirement coverage → gaps → opportunities → scores → evidence → risks → next validation | Missing demand yields provisional hypotheses. Unknown scores stay null; hard Fail blocks progress → 07/08 |
| `product-concept` | Opportunities, requirements and transferable capabilities | ICP/JTBD, value proposition, alternative forms, interactions, boundaries and MVP; concept cards/hypotheses | Compare an existing/no-new-hardware alternative; concept ≠ approved product → 08/09 |
| `feasibility-analysis` | Concepts, assumptions, budget/team/time | Architecture, measurable targets, PoC, engineering/BOM, unit economics, sensitivity and risk; Gate 1 brief | Estimates ≠ actuals; prepare a recommendation, not approval → authorized validation |
| `mvp-validation` | Concepts/hypotheses; actual authorization before resource/user work | Prioritize uncertainty, pre-register criteria/sample/budget, record observations and exceptions, evaluate; Gate 2 recommendation | No observations means planned/blocked, not completed. Interest ≠ payment; initiation ≠ PMF |

## Shared specialists

**evidence-verification** takes a concrete proposition, its facts and original sources. It
checks support, scope, independence, freshness, contradictions, limitations and a falsifier.
E0–E5 grades apply to the proposition, not to a website's reputation. An inaccessible source
stays unverified. Several copies of the same source are not independent confirmation.

**research-reporting** takes versioned facts and analysis, a stage/template and a target format.
It derives Markdown/XLSX while retaining provenance and unknown/conflict states. It does not
create facts or call a model to invent synthesis. Write substantive reasoning in analysis first.
Generated section headings alone do not establish research quality.

## Example instructions

```text
Use competitor-research for A and B, US v1. Preserve conflicting prices and unpublished
revenue. Produce dossiers, a comparison and supply-side hypotheses, not validated demand.
```

```text
Use user-research on these comments. Preserve originals, distinguish user statements
from inferred JTBD, show sampling bias and counterexamples, and leave weak needs pending.
```

```text
Use opportunity-discovery on these independent tracks. Report value bounds, scored-weight
coverage, evidence and hard risks separately. Do not invent precommitted thresholds.
```

```text
Use mvp-validation to design minimal tests for the three riskiest hypotheses. No actual
experiments have run; produce a pre-registered plan and authorization needs, not results.
```

## Workflows and completion

The full logical sequence is 01→02→03→(04/05)→06→07→08→Gate1→09→Gate2. The two tracks
exchange feedback without circular completion dependencies. A host without parallelism may
run them serially. Narrow modes preserve missing upstream evidence explicitly instead of
marking skipped research completed. Current snapshots and valid external inputs matter more
than rigidly replaying every stage.

Gate 1 authorizes bounded exploration; Gate 2 authorizes development. Human-imported local
records are not identity authentication. A confirmed hard Fail cannot be bypassed with
Conditional Go. Insufficient evidence calls for targeted validation, not an invented Go.

Unknown scores are bounded at 1/5, not silently assigned 0 or3. Default weights are
25/20/20/15/10/10. The vector 4/4/3/3/null/null gives61–77 with80% scored-weight coverage.
Evidence grades and risk decisions remain separate; the interval is not statistical confidence.

## Tools and host limits

Install bundled `requirements.txt` into the Python environment the host uses before complete
structured work. Utilities initialize, validate, merge, compute, track state and export. They
do not search, call models or invoke a next Skill. Missing capabilities require explicit
partial/manual status. Code tests, installer tests and actual model/host behavior are distinct.
