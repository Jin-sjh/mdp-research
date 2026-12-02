#!/usr/bin/env python3
"""Portable entry point. Paths resolve relative to this installed package."""
import argparse
import json
import sys
from pathlib import Path

try:
    from mdp_core.commands import execute
    from mdp_core.storage import MDPError
except ImportError as exc:
    print(json.dumps(dict(error_code="missing_dependency", message=str(exc),
                          repair_hint="Install documented dependencies with approval, or use manual Markdown.")))
    sys.exit(2)


def parser():
    p = argparse.ArgumentParser(description="MDP offline workspace tools; source verification remains human/model work.")
    subs = p.add_subparsers(dest="command", required=True)
    for cmd in ["init", "next", "validate", "merge", "transition", "checkpoint", "score", "render", "export", "import-approval", "recover", "feedback", "review"]:
        sub = subs.add_parser(cmd)
        sub.add_argument("--project", type=Path, required=True)
        if cmd == "init":
            sub.add_argument("--config", type=Path, required=True)
        if cmd in {"validate", "render"}:
            sub.add_argument("--stage", required=cmd == "render")
        if cmd == "merge":
            sub.add_argument("--task", required=True)
        if cmd == "transition":
            sub.add_argument("--stage", required=True)
            sub.add_argument("--to", required=True, choices=["running", "partial", "blocked", "failed", "completed", "stale"])
            sub.add_argument("--expected-revision", type=int, required=True)
            sub.add_argument("--reason", help="Required for blocked, failed or partial status.")
        if cmd == "score":
            sub.add_argument("--opportunity", required=True)
        if cmd in {"render", "export"}:
            sub.add_argument("--format", choices=["markdown"] if cmd == "render" else ["xlsx"], required=True)
        if cmd == "export":
            sub.add_argument("--view", choices=["competitors", "opportunities"], required=True)
        if cmd == "review":
            sub.add_argument("--out", type=Path, default=None,
                             help="Snapshot path; default <project>/deliverables/review/index.html")
            sub.add_argument("--watch", action="store_true",
                             help="Local live view: rebuild on data change, browser auto-refresh")
            sub.add_argument("--port", type=int, default=8765)
        if cmd == "import-approval":
            sub.add_argument("--file", type=Path, required=True, help="Human-run only; import the actual decision, never an agent-generated approval.")
        if cmd == "feedback":
            sub.add_argument("--file", type=Path, required=True)
            sub.add_argument("--expected-revision", type=int, required=True)
    return p


if __name__ == "__main__":
    # Keep JSON output readable on Windows even when the legacy console uses cp1252.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    try:
        print(json.dumps(execute(parser().parse_args()), ensure_ascii=False, indent=2))
    except MDPError as exc:
        print(json.dumps(exc.detail, ensure_ascii=False), file=sys.stderr)
        sys.exit(2)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(json.dumps(dict(error_code="invalid_input", path="", message=str(exc),
                              repair_hint="Check paths, JSON/YAML syntax, required keys and installed dependencies.")), file=sys.stderr)
        sys.exit(2)
