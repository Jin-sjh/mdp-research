# Platform verification

| Surface | Actual status |
|---|---|
| Linux, Python 3.12 | Offline regression suite and isolated copied-package CLI executed |
| Host-agent skill reading | Two independent tasks executed with competitor and MVP skills |
| ChatGPT personal skill install | See final installation verification; not equivalent to external CLI compatibility |
| Codex CLI installation/trigger/resume | Not executed |
| Claude Code installation/trigger/resume | Not executed; CLI unavailable in this environment |
| Vercel Skills CLI 1.9.1 | Private GitHub discovery found 12; Qoder single-skill/Codex suite copied into isolated project targets |
| Linux / Python 3.11 and 3.12 | GitHub CI passed on the initial upload |
| Windows / Python 3.11 and 3.12 | Initial legacy-encoding failure patched; see current Actions results |
| GitHub CI / release | CI active in a private repository; no public release |

Do not advertise general cross-platform or host compatibility based on these local tests.

Installer details: [installation-verification.md](installation-verification.md). File installation does not imply actual host/model behavior verification.
