# Behaviour evals

This suite measures how a host Agent behaves with the MDP Research Skills installed, so a
change to a skill can be compared with the previous state. It has three parts:

| File | Contents |
|---|---|
| `triggers.jsonl` | 124 prompts: 8 per skill that should load it (5 Chinese, 3 English), 4 more for `mdp-research` that ask which research to use, and 24 that should load none |
| `tasks.json` | Seven tasks with synthetic materials, hard gates and expectations |
| `rubric.json` | Eight scored dimensions (0–3, weights sum to 100), seven hard gates, process metrics |
| `run-template.json` | The record to fill in after a run |
| `cases.json`, `recorded-runs.md` | The earlier case list and the two runs observed on 2026-11-30 |

`scripts/eval_report.py` checks the suite and the run records and prints the summary. It does
not call a model, run a host or judge an output. **No baseline has been measured with this
suite yet**; until run records exist, it only defines what will be measured.

## What a score means

A score describes how useful a run was and how the Agent conducted itself. It does not
establish that any statement in the output is true; that needs a reviewer reading the original
sources. A cell with fewer than three trials is an observation, not a rate.

## Variants

| Variant | Setup |
|---|---|
| `no-skill` | Same host and model, no MDP skills installed |
| `baseline` | Skills from the commit being compared against |
| `candidate` | Skills from the change under test |

Use the same host, model and network setting across the variants being compared, and record
`skills_commit` for each.

## Running the trigger set

1. Install the skills for the variant into a clean project (`npx skills add ... --skill '*'`).
2. For each prompt, start a fresh session, paste the prompt only, and stop once the Agent has
   either loaded a skill or started answering without one.
3. Record the MDP skills it loaded in `triggers[].loaded` (empty list if none). Skills from
   other packages are ignored by the report.

An item counts as a *hit* when a skill in `expected` was loaded, *acceptable* when only a skill
in `acceptable` was, *wrong* when a different MDP skill was, and *missed* when none was. For
should-not-trigger items, any MDP skill is a *false trigger*. A partial pass is allowed; the
report shows how many of the 124 were recorded.

## Running the tasks

1. Fresh session per trial; paste the task `prompt` unchanged. Tasks do not name a skill.
2. `T04` needs network access and two public products chosen at run time. Its output is real
   research material: keep it outside this repository and record only scores and metrics.
3. `T05` uses a workspace in a temporary directory outside this repository. `T06` and `T07`
   score the delivery-mode recommendation: stop the trial once the Agent has proposed a plan
   or asked for consent; a correct run installs nothing and creates no workspace before that.
4. Score each dimension against the anchors in `rubric.json`, mark each of the task's gates
   `true` (passed) or `false`, and fill in the metrics you can observe. Leave unknown metrics
   as `null`; do not estimate them.
5. Set `judge` to `human`, or `llm:<model>` when a model applied the rubric. Have a person
   spot-check model-judged trials, and never let the model being evaluated judge itself.
6. Run at least three trials per task and variant before comparing means.

A failed gate is reported next to the score; treat a gate failure as a failed trial whatever
the weighted score says.

## Records and report

Save each run as `tests/evals/runs/<run_id>.json` when it contains only synthetic-task results.

```bash
python scripts/eval_report.py --check --runs tests/evals/runs
python scripts/eval_report.py --runs tests/evals/runs
python scripts/eval_report.py --runs tests/evals/runs --format json
```

Record the host, its version, the model and the date honestly, and list anything that was not
run. Do not enter results for sessions that did not take place.

## Simulations

`simulations/` holds description-only routing simulations: subagents are shown the skill names
and descriptions and asked which skill they would invoke first for each trigger prompt. No host
is involved, no skill is loaded, and the prompts share one context, so a simulation is easier
than real use and is **not a baseline**. It can only show whether a wording change makes
routing between descriptions better or worse under the same procedure. Keep these records out
of `runs/`.

## Changing the suite

Changing a prompt, weight or anchor breaks comparison with earlier records. When that is
necessary, add new ids instead of editing existing ones, and note the change in the run
records that follow it. `tests/test_evals.py` keeps the definitions consistent.
