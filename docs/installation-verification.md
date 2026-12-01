# Installation verification — 2026-12-01

Installer: **Vercel Skills CLI 1.9.1**, Linux task environment. The source repository is private.
These tests check discovery, target directories, copied resources and script execution.
They do not establish that an actual Qoder/Codex model will reliably trigger or complete research.

| Check | Actual invocation | Observed result |
|---|---|---|
| Authenticated GitHub discovery | `npx skills add Jin-sjh/mdp-research --list` | Repository cloned by the installer; exactly 12 names discovered, no src/ duplicates |
| Single-skill Qoder project install | `npx skills add /path/to/mdp-research --skill competitor-research --agent qoder --copy --yes` | One package copied to `.qoder/skills/competitor-research/` |
| Whole-suite Codex project install | `npx skills add /path/to/mdp-research --skill '*' --agent codex --copy --yes` | All 12 packages copied to `.agents/skills/` |

The two copy tests used separate disposable project folders and the local source checkout,
not user-wide installation. Paths above replace the task-local checkout with a portable
placeholder; the flags and results are the ones executed. The Qoder package retained LICENSE,
NOTICE, COMMERCIAL-LICENSE.md, requirements.txt, scripts and references. The full suite retained
the same independent package layout. Runtime validation is checked separately after copying.

## Keep the claims separate

- **Verified:** the CLI can discover the private repository and install packages into the
  documented Qoder/Codex project targets.
- **Not inferred:** Qoder UI detection, model selection, natural-language triggering quality,
  full host research, external-host recovery or Windows installation behavior.
- **Separately verified:** deterministic code CI on Linux/Windows and Python3.11/3.12; two
  earlier host-agent tasks, described in tests/evals/recorded-runs.md.

For a new user, installation succeeds when the target host can read the selected SKILL.md
and bundled resources. A cloned repository alone is not that verification. If private
repository access is unavailable, configure authorized Git/GitHub CLI/SSH access; do not
embed a token in the source URL or paste one into a chat.

Official installer semantics and target IDs were checked against:

- https://github.com/vercel-labs/skills/blob/main/docs/commands.md
- https://github.com/vercel-labs/skills/blob/main/docs/agents.md
