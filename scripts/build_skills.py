#!/usr/bin/env python3
"""Reproducible, offline build. Never resolves resources outside manifest roots."""
import argparse
import json
import shutil
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FRAGMENTS = ROOT / "src/shared/fragments"
INCLUDE = "{{> "


def expand(source):
    """Replace `{{> name}}` lines with src/shared/fragments/name.md (authoring-time include)."""
    out = []
    for line in source.splitlines():
        if line.startswith(INCLUDE) and line.endswith("}}"):
            name = line[len(INCLUDE):-2].strip()
            if not name or any(c not in "abcdefghijklmnopqrstuvwxyz0123456789-" for c in name):
                raise ValueError(f"Invalid fragment name: {name}")
            out.extend((FRAGMENTS / f"{name}.md").read_text(encoding="utf-8").strip().splitlines())
        else:
            out.append(line)
    text = "".join(line + "\n" for line in out)
    if INCLUDE in text:
        raise ValueError("Unexpanded or nested fragment include")
    return text


def contained(root, relative):
    p = Path(relative)
    if p.is_absolute() or ".." in p.parts:
        raise ValueError(f"Unsafe manifest path: {relative}")
    target = root / p
    if target.is_symlink() or not target.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"Unsafe resource: {relative}")
    if target.is_dir() and any(f.is_symlink() for f in target.rglob("*")):
        raise ValueError("Symlinks are forbidden in packages")
    return target


def build(destination):
    manifest = json.loads((ROOT / "packaging/skills-manifest.json").read_text(encoding="utf-8"))
    destination.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".mdp-build-", dir=destination) as tmp:
        staging = Path(tmp)
        for name, spec in manifest.items():
            if not name or any(c not in "abcdefghijklmnopqrstuvwxyz0123456789-" for c in name):
                raise ValueError("Invalid skill name")
            src = contained(ROOT, spec["source"])
            package = staging / name
            shutil.copytree(src, package)
            template = package / "SKILL.md.in"
            (package / "SKILL.md").write_text(expand(template.read_text(encoding="utf-8")),
                                              encoding="utf-8", newline="\n")
            template.unlink()
            for resource in spec["shared"]:
                origin = contained(ROOT / "src/shared", resource)
                target = package / resource
                if origin.is_dir():
                    shutil.copytree(origin, target, dirs_exist_ok=True,
                                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
                else:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(origin, target)
            (package / ".mdp-generated").write_text("Generated from mdp-research v0.1.0a1\n", encoding="utf-8", newline="\n")
            # Only replace known generated packages; never delete unknown user files.
            output = destination / name
            if output.exists() and not (output / ".mdp-generated").exists():
                # Fresh init_skill directories can be populated without deleting anything.
                allowed = {"SKILL.md", "agents", "references", "scripts", "assets"}
                if set(p.name for p in output.iterdir()) - allowed:
                    raise ValueError(f"Refuse to overwrite unknown directory {output}")
                shutil.copytree(package, output, dirs_exist_ok=True)
            else:
                if output.exists():
                    shutil.rmtree(output)
                shutil.copytree(package, output)
        return list(manifest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", type=Path, default=ROOT / "skills")
    args = parser.parse_args()
    print(json.dumps(dict(built=build(args.target)), indent=2))
