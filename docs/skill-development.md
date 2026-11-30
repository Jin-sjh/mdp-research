# Skill development

Author SKILL.md.in in src/skills. Keep descriptions task-specific; keep execution rules concise
and load detailed SOPs progressively. Shared resources have one authored source under src/shared.
Use packaging/skills-manifest.json to include local resources. All runtime paths must resolve from
the installed scripts, with an explicit --project argument. Reject symlinks and paths leaving roots.

Run scripts/build_skills.py to recreate generated skills. Repeat the build and compare byte hashes;
generated resources must be deterministic. Do not add SKILL.md files to examples or src.
For authoring asset changes in this initial alpha, scripts/author_resources.py rebuilds the schema,
field dictionaries and authored templates; review its diff before running the package build.

Add offline regression tests and task-level behavior cases. Raw source verification and factual
research quality require a separate reviewer. Record tools, versions and unexecuted tests honestly.
