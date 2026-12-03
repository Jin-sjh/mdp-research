import hashlib
import json
import os
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4


class MDPError(ValueError):
    def __init__(self, code, message, path="", hint="Correct the input and retry.", problems=None):
        super().__init__(message)
        self.detail = dict(error_code=code, path=str(path), message=message, repair_hint=hint)
        if problems:
            self.detail["problems"] = problems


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
    # utf-8-sig: Windows PowerShell writes a byte-order mark by default; accept it.
    path = Path(path)
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError as exc:
        raise MDPError("file_missing", "File not found.", path,
                       "Check the path; staged batches live at staging/TASK-ID/batch.json.") from exc
    except json.JSONDecodeError as exc:
        raise MDPError("invalid_json", f"Not valid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}.",
                       path, "Fix the JSON syntax at that position and retry.") from exc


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


def process_alive(pid):
    """True when a process with this id exists. Unknown counts as alive (never unlock on doubt)."""
    if not isinstance(pid, int) or pid <= 0:
        return True
    if os.name == "nt":
        # os.kill(pid, 0) terminates the process on Windows, so query it instead.
        import ctypes
        kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        handle = kernel.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
        if not handle:
            return ctypes.get_last_error() != 87  # 87: no such process; anything else, assume alive
        try:
            code = ctypes.c_ulong()
            return bool(kernel.GetExitCodeProcess(handle, ctypes.byref(code))) and code.value == 259
        finally:
            kernel.CloseHandle(handle)
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except OSError:
        return True
    return True


def lock_holder(project):
    """Return (lock path, holder pid or None, holder alive) for an existing lock, else None."""
    lock = safe(project, ".mdp.lock")
    if not lock.exists():
        return None
    try:
        pid = int(lock.read_text(encoding="utf-8").strip() or 0)
    except (OSError, ValueError):
        pid = None
    return lock, pid, process_alive(pid) if pid else True


@contextmanager
def locked(project):
    lock = safe(project, ".mdp.lock")
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        holder = lock_holder(project)
        if holder and holder[1] and not holder[2]:
            raise MDPError("stale_lock", f"A lock was left behind by process {holder[1]}, which is no longer running.",
                           lock, "Run the unlock command, then recover if a transaction was interrupted.") from exc
        raise MDPError("writer_busy", "Another writer or an interrupted lock exists.", lock,
                       "Wait for the other command to finish. If none is running, ask the user to confirm, "
                       "then run unlock --force.") from exc
    try:
        os.write(fd, str(os.getpid()).encode())
        os.close(fd)
        yield
    finally:
        lock.unlink(missing_ok=True)


def unlock(project, force=False):
    """Remove a lock whose holder is gone. A live or unknown holder needs force (a human decision)."""
    holder = lock_holder(project)
    if holder is None:
        return dict(ok=True, removed=False, reason="no lock present")
    lock, pid, alive = holder
    if alive and not force:
        raise MDPError("writer_busy", f"The lock holder (process {pid or 'unknown'}) may still be running.", lock,
                       "Wait for it to finish. Use --force only after the user confirms no other writer is active.")
    lock.unlink(missing_ok=True)
    return dict(ok=True, removed=True, holder_pid=pid, holder_alive=alive, forced=bool(alive and force),
                next="Run recover if a transaction was interrupted, then validate.")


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
        result[table] = [json.loads(line) for line in p.read_text(encoding="utf-8-sig").splitlines()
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
