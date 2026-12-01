"""Refresh private-repository metrics through gh without reading its credential."""
import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def api(path):
    return json.loads(subprocess.check_output(["gh", "api", path], text=True, encoding="utf-8"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", default="Jin-sjh/mdp-research")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", args.repo):
        parser.error("Use owner/repo, not a URL or credential.")
    repo = api(f"repos/{args.repo}")
    commit = api(f"repos/{args.repo}/commits/{repo['default_branch']}")
    data = dict(repository=repo["full_name"], stars=repo["stargazers_count"],
                private=repo["private"], commit_date=commit["commit"]["committer"]["date"][:10],
                commit_sha=commit["sha"], as_of=datetime.now(timezone.utc).date().isoformat(),
                note="Authenticated GitHub snapshot; not a live public metric badge.")
    path = ROOT / "docs/assets/badges/snapshot.json"
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
    subprocess.run([sys.executable, str(ROOT / "scripts/build_readme_visuals.py")], check=True)
    print("Updated dated metrics and rebuilt badges; no credentials copied.")
