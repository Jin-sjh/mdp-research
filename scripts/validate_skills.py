#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


def validate(target):
    names = set()
    for path in sorted(target.glob("*/SKILL.md")):
        content = path.read_text(encoding="utf-8")
        if not content.startswith("---\n"):
            raise ValueError(f"Missing frontmatter: {path}")
        front = yaml.safe_load(content.split("---", 2)[1])
        if front["name"] != path.parent.name or not front["description"]:
            raise ValueError("Invalid skill metadata")
        if front["name"] in names:
            raise ValueError("Duplicate skill name")
        names.add(front["name"])
        for required in ["references/sop.md", "references/evidence-policy.md", "references/workspace-protocol.md", "assets/schemas/project.schema.json", "scripts/mdp.py"]:
            if not (path.parent / required).is_file():
                raise ValueError(f"Missing resource {required}")
        for match in re.findall(r"(?:references|assets|scripts)/[A-Za-z0-9_./-]+", content):
            if ".." in Path(match).parts or not (path.parent / match.rstrip(".,")).exists():
                raise ValueError(f"Broken dependency: {match}")
        for f in path.parent.rglob("*"):
            if f.is_symlink():
                raise ValueError("Symlink in skill")
        for schema in (path.parent / "assets/schemas").glob("*.schema.json"):
            Draft202012Validator.check_schema(json.loads(schema.read_text(encoding="utf-8")))
        metadata = yaml.safe_load((path.parent / "agents/openai.yaml").read_text(encoding="utf-8"))
        if "$" + front["name"] not in metadata["interface"]["default_prompt"]:
            raise ValueError("Agent metadata out of sync")
    expected = set(json.loads((ROOT / "packaging/skills-manifest.json").read_text(encoding="utf-8")))
    if names != expected:
        raise ValueError(f"Expected 12 skills; missing {expected - names}, unexpected {names - expected}")
    if list((ROOT / "src").rglob("SKILL.md")):
        raise ValueError("Discoverable source duplicates")
    return sorted(names)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", type=Path, default=ROOT / "skills")
    print(json.dumps(dict(validated=validate(parser.parse_args().target)), indent=2))
