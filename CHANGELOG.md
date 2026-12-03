# Changelog

## Unreleased

Changes since 0.1.0-alpha.1. Nothing here has been run on a real host; see docs/progress.md.

- Multi-step routes and requests for reports or review materials now lead to a recommendation
  of structured mode and its results dashboard instead of a separate Markdown file; the user
  decides. workspace-protocol.md gains an "Upgrading from quick mode" backfill procedure, and
  hosts with a browser or preview pane open the dashboard there. Eval tasks T06 and T07 (cases
  E11, E12) score this delivery-mode recommendation; no runs are recorded yet.
- Skills default to a quick mode that answers in chat without a workspace. Structured mode is
  used on request. All twelve SKILL.md files are rewritten to a common shape with a shared
  working agreement (at most three questions, conclusion-first delivery, evidence rules).
- New references: search and source strategy, method cards for the nine stage skills, real SOPs
  for evidence-verification and research-reporting, two worked examples, guided templates, and
  an operating guide in workspace-protocol.md.
- CLI: new status, scaffold and unlock commands; all structural problems reported at once with
  record ids; --help, status and unlock work without the libraries; stale locks are detected;
  rendered Markdown is deterministic; render merges analysis/wiki prose and adds a product
  comparison matrix.
- Contract changes: required fields are computed per product from attributes.extensions; eight
  base fields move from P0 to P1; the project template enables no extensions; budget overruns are
  warnings.
- Behaviour eval suite under tests/evals with trigger prompts, task fixtures, a rubric and a
  report script. Recorded results are subagent simulations.
- Build: SKILL.md.in supports `{{> name}}` includes from src/shared/fragments.

## 0.1.0-alpha.1 — 2026-11-30

Implemented twelve self-contained research skills, source/build separation, versioned
JSONL contracts, field dictionaries, six workflows, deterministic CLI, synthetic examples
and offline regression tests. Publication and cross-host validation remain blocked as
recorded in docs/progress.md. No stable release has been made.
