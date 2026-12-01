"""Standalone Skill distribution must retain terms and dependency instructions."""
import json
from pathlib import Path


def test_every_skill_carries_terms_and_runtime_requirements():
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "packaging/skills-manifest.json").read_text(encoding="utf-8"))
    for name in manifest:
        for filename in ["LICENSE", "NOTICE", "COMMERCIAL-LICENSE.md", "requirements.txt"]:
            assert filename in manifest[name]["shared"]
            assert (root / "skills" / name / filename).read_bytes() == (root / "src/shared" / filename).read_bytes()
        assert (root / "skills" / name / "LICENSE").read_bytes() == (root / "LICENSE").read_bytes()
        assert (root / "skills" / name / "NOTICE").read_bytes() == (root / "NOTICE").read_bytes()
