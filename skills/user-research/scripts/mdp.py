#!/usr/bin/env python3
"""Portable entry point. Paths resolve relative to this installed package."""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REQUIREMENTS = HERE.parent / "requirements.txt"

HELP = {
    "status": "Show dependencies, revision, stage states, missing required fields and the next step. Read-only; works without the optional libraries.",
    "init": "Create a new workspace from a project.yaml. The folder must be absent or empty.",
    "scaffold": "Write a starter batch (products and/or unknown placeholders for missing required fields) to edit before merging.",
    "merge": "Validate and merge staging/TASK/batch.json into the workspace.",
    "validate": "Check structure, references and scope rules; with --stage also check completion requirements. Read-only. Does not verify facts.",
    "transition": "Change a stage status (running, partial, blocked, failed, completed).",
    "next": "List stages that are ready or blocked. Read-only.",
    "render": "Generate Markdown reports for a stage from facts, claims and analysis/wiki.",
    "export": "Generate an Excel workbook (competitors or opportunities view).",
    "score": "Compute the score interval and scored-weight coverage of one opportunity. Read-only.",
    "checkpoint": "Record a manifest of the current revision and hashes.",
    "review": "Rewrite the results dashboard (deliverables/review/index.html): conclusions, progress, every report and "
              "file in one page. Write commands already refresh it; use this for another --out. --watch starts a local "
              "server and does not return.",
    "feedback": "Record or resolve a supply/demand feedback item.",
    "import-approval": "Human-run only: import an actual human decision for a gate.",
    "recover": "Roll back an interrupted write.",
    "unlock": "Remove a lock left by a process that is no longer running.",
}


def parser():
    p = argparse.ArgumentParser(
        description="MDP offline workspace tools. Output is JSON on stdout; errors are JSON on stderr with exit code 2. "
                    "These tools check structure and derive reports; verifying sources remains human/model work.")
    subs = p.add_subparsers(dest="command", required=True, metavar="COMMAND")
    for cmd, text in HELP.items():
        sub = subs.add_parser(cmd, help=text, description=text)
        sub.add_argument("--project", type=Path, required=True, help="Workspace folder (outside the skill folder).")
        if cmd == "init":
            sub.add_argument("--config", type=Path, required=True, help="Edited copy of assets/templates/project.yaml.")
        if cmd in {"validate", "render"}:
            sub.add_argument("--stage", required=cmd == "render", help="Stage id such as stage-04.")
        if cmd == "merge":
            sub.add_argument("--task", required=True, help="Folder name under staging/ holding batch.json.")
        if cmd == "scaffold":
            sub.add_argument("--task", required=True, help="New folder name under staging/; must not exist yet.")
            sub.add_argument("--product", action="append", default=[], metavar="NAME",
                             help="Add a product entity with this name. Repeatable.")
            sub.add_argument("--extensions", default=None, metavar="LIST",
                             help="Comma-separated extensions that apply to the new products (subset of the project's). "
                                  "Default: all project extensions.")
            sub.add_argument("--result", default=None, metavar="STAGE",
                             help="Add the stage-result record for this stage: sections, output references and "
                                  "rendered artifacts filled in, review fields left for you.")
            sub.add_argument("--fill-missing", action="store_true",
                             help="Add 'unknown' placeholder facts for every missing required field, for new and existing products.")
        if cmd == "transition":
            sub.add_argument("--stage", required=True)
            sub.add_argument("--to", required=True, choices=["running", "partial", "blocked", "failed", "completed", "stale"])
            sub.add_argument("--expected-revision", type=int, required=True, help="Current revision from status or state.json.")
            sub.add_argument("--reason", help="Required for blocked, failed or partial status.")
        if cmd == "score":
            sub.add_argument("--opportunity", required=True, help="Opportunity record id.")
        if cmd in {"render", "export"}:
            sub.add_argument("--format", choices=["markdown"] if cmd == "render" else ["xlsx"], required=True)
        if cmd == "export":
            sub.add_argument("--view", choices=["competitors", "opportunities"], required=True)
        if cmd == "review":
            sub.add_argument("--out", type=Path, default=None,
                             help="Snapshot path; default <project>/deliverables/review/index.html")
            sub.add_argument("--watch", action="store_true",
                             help="Local live view: rebuild on data change, browser auto-refresh. Blocks until interrupted.")
            sub.add_argument("--port", type=int, default=8765)
        if cmd == "import-approval":
            sub.add_argument("--file", type=Path, required=True, help="Human-run only; import the actual decision, never an agent-generated approval.")
        if cmd == "feedback":
            sub.add_argument("--file", type=Path, required=True)
            sub.add_argument("--expected-revision", type=int, required=True)
        if cmd == "unlock":
            sub.add_argument("--force", action="store_true",
                             help="Remove the lock even if its holder may be running. Only after the user confirms no writer is active.")
    return p


def fail(detail):
    print(json.dumps(detail, ensure_ascii=False), file=sys.stderr)
    sys.exit(2)


def main(argv=None):
    # Keep JSON output readable on Windows even when the legacy console uses cp1252.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    args = parser().parse_args(argv)
    from mdp_core.storage import MDPError  # standard library only
    try:
        if args.command == "status":
            from mdp_core.status import status
            result = status(args.project.resolve())
        elif args.command == "unlock":
            from mdp_core.storage import unlock
            result = unlock(args.project.resolve(), args.force)
        else:
            try:
                from mdp_core.commands import execute
            except ImportError as exc:
                fail(dict(error_code="missing_dependency", path=str(REQUIREMENTS), message=str(exc),
                          repair_hint=f"Ask the user before installing, then run: {Path(sys.executable).name} -m pip install -r "
                                      f"\"{REQUIREMENTS}\". Without consent, continue in quick mode and mark outputs as not "
                                      "structurally validated. The status command works without these libraries."))
            result = execute(args)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except MDPError as exc:
        fail(exc.detail)
    except KeyError as exc:
        fail(dict(error_code="missing_key", path="", message=f"Required key {exc} is missing from a record or file.",
                  repair_hint="Add the key. Record fields are listed in assets/schemas; use null for an empty nullable value."))
    except PermissionError as exc:
        fail(dict(error_code="file_in_use", path=str(exc.filename or ""), message=str(exc),
                  repair_hint="The file is open in another program (for example Excel or an editor) or is read-only. Close it and retry."))
    except OSError as exc:
        fail(dict(error_code="io_error", path=str(getattr(exc, "filename", "") or ""), message=str(exc),
                  repair_hint="Check that the path exists and is readable or writable, and that the port is free for review --watch."))
    except (ValueError, TypeError) as exc:
        fail(dict(error_code="invalid_input", path="", message=str(exc),
                  repair_hint="Check JSON/YAML syntax and value types against assets/schemas."))


if __name__ == "__main__":
    main()
