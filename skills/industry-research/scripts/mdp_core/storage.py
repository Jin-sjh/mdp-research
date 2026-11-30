import hashlib
import json
import os
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4


class MDPError(ValueError):
    def __init__(self, code, message, path="", hint="Correct the input and retry."):
        super().__init__(message)
        self.detail = dict(error_code=code, path=str(path), message=message, repair_hint=hint)


def now():
    return datetime.now(timezone.utc).isoformat()


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                    separators=(",", ":")).encode()).hexdigest()


def safe(root, relative):
    root = Path(root).resolve()
    p = Path(relative)
    if p.is_absolute() or ".." in p.parts:
        raise MDPError("unsafe_path", "Use a relative path inside the project.", p)
    target = (root / p).resolve()
    if not target.is_relative_to(root):
        raise MDPError("unsafe_path", "Symlink escapes the project.", p)
    return target


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, obj):
    atomic_text(path, json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def atomic_text(path, content):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + "." + uuid4().hex + ".tmp")
    try:
        with temp.open("w", encoding="utf-8", newline="\n") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


@contextmanager
def locked(project):
    lock = safe(project, ".mdp.lock")
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise MDPError("writer_busy", "Another writer or an interrupted lock exists.", lock,
                       "Confirm no writer is active before removing the lock.") from exc
    try:
        os.write(fd, str(os.getpid()).encode())
        os.close(fd)
        yield
    finally:
        lock.unlink(missing_ok=True)


TABLES = {
    "entities": "data/entities.jsonl", "evidence": "evidence/sources.jsonl",
    "facts": "data/facts.jsonl", "relations": "data/relations.jsonl",
    "requirements": "data/requirements.jsonl", "opportunities": "data/opportunities.jsonl",
    "concepts": "data/concepts.jsonl", "hypotheses": "data/hypotheses.jsonl",
    "experiments": "data/experiments.jsonl", "claims": "analysis/claims.jsonl",
    "results": "data/stage-results.jsonl", "tasks": "data/tasks.jsonl",
}


def read_tables(project):
    if safe(project, ".transaction.json").exists():
        raise MDPError("interrupted_write", "A transaction was interrupted.", project,
                       "Run recover while no other writer is active.")
    result = {}
    for table, filename in TABLES.items():
        p = safe(project, filename)
        result[table] = [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines()
                         if line.strip()] if p.exists() else []
    return result


def latest(rows):
    result = {}
    for row in rows:
        if row["id"] not in result or row["version"] > result[row["id"]]["version"]:
            result[row["id"]] = row
    return list(result.values())


def commit(project, tables, state):
    """Write-ahead rollback journal, serialized by caller. Recover restores old generation."""
    paths = list(TABLES.values()) + ["state.json"]
    journal = {p: safe(project, p).read_text(encoding="utf-8")
               if safe(project, p).exists() else None for p in paths}
    write_json(safe(project, ".transaction.json"), journal)
    try:
        for table, path in TABLES.items():
            atomic_text(safe(project, path), "".join(json.dumps(r, ensure_ascii=False) + "\n"
                                                   for r in tables[table]))
        write_json(safe(project, "state.json"), state)
    except Exception:
        restore(project, journal)
        raise
    safe(project, ".transaction.json").unlink()


def restore(project, journal):
    if set(journal) != set(TABLES.values()) | {"state.json"}:
        raise MDPError("invalid_journal", "Unexpected journal paths.")
    for path, content in journal.items():
        if content is None:
            safe(project, path).unlink(missing_ok=True)
        else:
            atomic_text(safe(project, path), content)


def snapshot(project, tables=None):
    import yaml
    config = yaml.safe_load(safe(project, "project.yaml").read_text(encoding="utf-8"))
    tables = tables if tables is not None else read_tables(project)
    files = {}
    for row in tables["evidence"]:
        if row["local_path"]:
            path = safe(project, row["local_path"])
            files[row["local_path"]] = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
    return digest({"config": config, "tables": tables, "evidence_files": files})
