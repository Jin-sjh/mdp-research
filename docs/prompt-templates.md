# Prompt templates: fill in the direction only

[README](../README.md) · [中文](prompt-templates.zh-CN.md) · [Skills guide](skills-guide.md)

Copy a template, replace the brackets and send it to your Agent. Evidence rules, the handling
of unknown values and human reviews are written into the Skills, so the prompt does not need
to repeat them. Every example below is a made-up direction.

## Not sure which one: start with this sentence

```text
Use mdp-research: I want to [one sentence on what you need to find out]. Pick the right kind of research for me.
```

Example: `Use mdp-research: I want to know whether a meeting-notes device for remote workers has a chance. Pick the right kind of research for me.`

The Agent first replies with a recommendation that fits on one screen: which steps it will
run, what each one produces, what it needs from you, and a prompt you can send directly next
time. It starts the research after you confirm.

## You know the task: pick one

The Skills form a pipeline, and each task runs a different part of it. These templates all
enter through `mdp-research`, which chains the later steps.

```text
industry definition → industry research → segmentation → competitors + users → opportunities → concept → feasibility → validation
```

| Your task | Template | Steps it runs |
|---|---|---|
| Judge a direction | `Use mdp-research to tell me whether [direction] is worth pursuing.` | The two or three steps your question needs |
| Understand a market and choose a segment | `Use mdp-research to research the [industry or direction] market and pick the segments worth entering.` | Industry definition → industry research → segmentation |
| Find opportunities | `Use mdp-research to find opportunities in [segment]: what existing products deliver and what users still lack.` | Competitors and users (separately) → opportunities |
| Take an idea to a testable plan | `Use mdp-research to take [opportunity or idea] to a testable plan: what to build, whether it can be built, and how to test it.` | Concept → feasibility → validation |
| Run everything | `Use mdp-research to run complete research on [direction], from the industry through to a validation plan.` | All steps |

Filled-in examples:

- `Use mdp-research to tell me whether a smart pillbox for older people living alone is worth pursuing.`
- `Use mdp-research to research the pet smart-hardware market and pick the segments worth entering.`
- `Use mdp-research to find opportunities in cycling helmets: what existing products deliver and what users still lack.`
- `Use mdp-research to take a voice-navigation earpiece for delivery riders to a testable plan: what to build, whether it can be built, and how to test it.`
- `Use mdp-research to run complete research on English-practice hardware for children, from the industry through to a validation plan.`

Two reviews stay with you: whether to fund a small exploration, and whether to start the
project. The Agent prepares material and a recommendation only.

## You want one step only

| What you want to know | Template |
|---|---|
| Which industry it belongs to and what to research | `Use industry-definition to define which industry [idea or field] belongs to and what the research should cover.` |
| Market size and trends | `Use industry-research to research the size, trends and value chain of [industry].` |
| Which segment to choose | `Use market-segmentation to segment [market] and compare which segment is most worth entering.` |
| How one product is doing | `Use competitor-research to analyze [product].` |
| How several products compare | `Use competitor-research to compare [product A] and [product B].` |
| What users need | `Use user-research to find the needs and pain points of [people] when [situation].` |
| What these reviews or interviews show | `Use user-research to analyze these [reviews or interviews].` |
| Which needs are unmet | `Use opportunity-discovery to find the unmet needs in [direction] and rank them.` |
| What the product should be | `Use product-concept to propose and compare several product concepts for [opportunity or need].` |
| Whether it can be built and make money | `Use feasibility-analysis to assess whether [concept] can be built and can make money.` |
| How to test it cheaply | `Use mvp-validation to design the cheapest experiments that test [concept].` |
| Whether a claim holds up | `Use evidence-verification to check this claim: [conclusion or number].` |
| Turn results into a report or table | `Use research-reporting to turn [existing research results] into [a report or a table].` |

Filled-in examples:

- `Use competitor-research to compare [product A] and [product B].` (replace with the two real products you want compared)
- `Use user-research to find the needs and pain points of night-shift nurses when handing over a shift.`
- `Use feasibility-analysis to assess whether a recording card with offline transcription can be built and can make money.`
- `Use evidence-verification to check this claim: shipments in this category doubled last year.`

## Sentences you can add to any template

| Situation | Add this sentence |
|---|---|
| You have material | `The material is at [path, or paste it]; rely on it first.` |
| Earlier steps are done | `[Competitor research / user research / …] is already done and the results are at [path]; continue from the next step.` |
| You want a plan first | `Give me a short plan first; start after I confirm.` |
| You want part of it | `Stop after [a step].` |
| You want traceable records or Excel | `I need traceable records and Excel; put the workspace at [path].` |

To continue an earlier workspace, send this sentence alone:

```text
Use mdp-research to continue the research at [workspace path].
```

## Add one sentence for a sharper result

None of these is required. Without them the Agent starts from reasonable assumptions and
tells you what it assumed.

- **Region and period**: `US market only, last two years.`
- **Your own position**: `We already have [product, technology or channel].`
- **Budget and deadline**: `The budget is [amount] and I need a conclusion within [time].`
- **Narrower scope**: `Compare features and pricing only.`
- **Limited effort**: `Desk research only this round; no interviews or paid experiments.`

## After you send it

By default the Agent answers in the chat: the conclusion first, then sources, unknowns and
next steps. It sets up a workspace when you ask for files, traceable records or Excel.
Without network access or material, it should say what is missing, which conclusions that
affects, and complete the part it can.
