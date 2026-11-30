# Development rules

Maintain src/skills/*/SKILL.md.in and src/shared as authoritative sources. Rebuild
skills/ with scripts/build_skills.py; never hand edit generated packages.
Keep real research, interview transcripts, credentials and paid third-party reports
outside this repository. Use synthetic fixtures for tests and examples.
Run build, validate, ruff, pytest after material changes. Never describe schema
checks as verification of factual truth. Never forge experiments or human approvals.
Do not create a public remote, publish, or choose a license on behalf of the owner.
