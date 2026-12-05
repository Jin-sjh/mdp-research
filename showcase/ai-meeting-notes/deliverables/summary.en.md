# AI meeting-notes software: where should a Chinese collaboration-software company charge for AI notes? (English summary)

> Method demonstration, not investment or purchasing advice. The entrant ("Zhanqiao Collaboration") is fictional and its profile and constraints are assumptions. Market, competitor and review material is real, free and public. Data cut-off 2026-12-04; no updates promised.
>
> Produced by running the skills in structured mode from industry definition to opportunity ranking; this case stops there, with no concept, feasibility or experiment design. No interviews were held, no experiments were run, and no human has approved anything. Passing schema validation means the records are well-formed, not that they are true.

## The question

A fictional Hangzhou company (about 180 people; project-management and documents SaaS; about 8,000 paying teams at roughly CNY 6,000 a team a year; a free AI notes feature with about 20,000 monthly users) wants to turn AI meeting notes into paid revenue within 12 months. It has 12 people and CNY 5M. Strengths: notes already flow into its tasks, online acquisition of small businesses, data stored in China. Weaknesses: no own speech or language models, no video meetings, no enterprise or private deployment, no overseas compliance. Constraints: no head-on fight with the free notes bundled into Feishu, DingTalk and Tencent Meeting; no regulated medical or legal features; data stays in China.

## Recommendation

**Do not build a standalone notes app. Focus on "notes into tasks": notes exported from Tencent Meeting or DingTalk, or uploaded recordings, become tasks in Zhanqiao with an owner and a due date that can be tracked. "Follow-up after sales meetings for small businesses" is the sales version of the same capability and ranks second; test both in one round of interviews. Before any development, interview 8 to 12 team leads and 6 to 8 sales leads, and add an "upload a recording, get tasks" entry for existing customers to measure two-week usage.** Confidence: low.

- **The demand evidence is overseas.** Almost all behavioural evidence for the two shortlisted opportunities comes from users of overseas products. Chinese reviews talk about quotas and accuracy, not follow-up.
- **Existing customers cannot pay back the budget.** Selling only to the current 8,000 teams yields about CNY 0.7M to 2.3M in year one, below the CNY 5M budget, so new customers are required.
- **The brief's preferred segment (small-business sales) was neither supported nor refuted.** All 12 sales-related statements among 307 public reviews came from overseas. After user research the segment claim gained counterevidence, and the segmentation and competitor stages were closed again.

## Why

1. **Overseas standalone products do get paid**: Otter reports over USD 100M ARR, Gong (sales) over USD 300M; Superhuman acquired Fathom.
2. **Chinese willingness to pay is low and the platforms own the meeting**: DingTalk had 700M users but only 120,000 paying enterprises at the end of 2023; Feishu, Tencent Meeting and DingTalk all build notes into the meeting itself.
3. **Technology is no barrier either way**: Chinese transcription APIs cost about CNY 0.6 an hour.
4. **Platform notes stay inside each suite**: Feishu links to its own tasks, Tencent Meeting to Yuanbao, DingTalk to its recorder card. Overseas users push action items to Todoist, ClickUp or Trello, or complain that to-dos stay trapped in each call.
5. **In Chinese reviews the nearest substitute is a free platform**: when iFlyrec failed, reviewers recommended free Feishu Minutes, Yuanbao or WeChat; one Feishu AI subscriber was told to buy a separate Doubao membership to see smart minutes.
6. **Overseas bot backlash comes mainly from people recorded by someone else's bot**; Otter faces a class action. Chinese platforms do not admit third-party bots, so Zhanqiao would rely on uploads or imported notes.

## Ranking

| Rank | Opportunity | Model score | Outcome |
|---|---|---|---|
| 1 | Notes into tasks | 68 | Shortlisted |
| 2 | Small-business sales follow-up | 61 | Shortlisted, tested with rank 1 |
| 3 | Reliable transcripts for interview and research teams | 55 | Backup |
| — | Standalone notes app with clear quotas | 55–63 | Rejected: head-on with free platforms |
| — | Bot-free capture | 49–57 | Folded into rank 1 as the capture method |
| — | Mixed Chinese-English notes for teams working overseas | 48 | Rejected: data must stay in China |

## Comparison with published material (read after the summary was fixed)

No organisation publishes free market-size or share data for AI meeting notes. Two adjacent sources were used. iiMedia found that 57.27% of white-collar workers name office AI assistants (Feishu AI, DingTalk AI, WPS AI) among their most-used AI tools, against 9.91% for meeting-collaboration AI. This agrees that the platforms own the entry point, and it corrects the industry stage's claim that using AI for meetings is already widespread. IDC puts China's whole 2024 cloud-conferencing market at about CNY 2.2B, so the study's sales-segment SAM midpoint of CNY 700M (range CNY 160M–1.8B) is probably high and its upper bound implausible. The ranking and recommendation are unchanged; the second opportunity's market score should come down.

## Approval

Reviewer, decision and date: pending human approval.
