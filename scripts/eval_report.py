"""Check the behaviour-eval suite and summarise recorded host-agent runs.

Standard library only. This script reads tests/evals (trigger prompts, task
fixtures, rubric) and run records written by a person or a judging model after
real host-agent sessions. It never calls a model, never runs a host agent and
never judges an output itself. Scores describe usefulness and conduct of a run;
they are not verification that any research statement is true.
"""
import argparse
import json
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VARIANTS = ("no-skill", "baseline", "candidate")
LANGS = ("zh", "en")
RUN_KEYS = {"run_id", "date", "host", "model", "variant", "skills_commit"}


def load_suite(evals_dir=None, manifest_path=None):
    evals_dir = Path(evals_dir or ROOT / "tests/evals")
    manifest_path = Path(manifest_path or ROOT / "packaging/skills-manifest.json")
    lines = (evals_dir / "triggers.jsonl").read_text(encoding="utf-8").splitlines()
    return {
        "skills": sorted(json.loads(manifest_path.read_text(encoding="utf-8"))),
        "triggers": [json.loads(line) for line in lines if line.strip()],
        "tasks": json.loads((evals_dir / "tasks.json").read_text(encoding="utf-8"))["tasks"],
        "rubric": json.loads((evals_dir / "rubric.json").read_text(encoding="utf-8")),
    }


def check_suite(suite):
    """Return a list of problems in the suite definition (empty when sound)."""
    problems = []
    skills = set(suite["skills"])
    seen = set()
    positives = defaultdict(Counter)
    negatives = Counter()
    for item in suite["triggers"]:
        tid = item.get("id")
        if not tid or tid in seen:
            problems.append(f"trigger id missing or duplicated: {tid}")
        seen.add(tid)
        if item.get("lang") not in LANGS:
            problems.append(f"{tid}: lang must be one of {LANGS}")
        if not str(item.get("prompt", "")).strip():
            problems.append(f"{tid}: empty prompt")
        expected, acceptable = item.get("expected", []), item.get("acceptable", [])
        for name in [*expected, *acceptable]:
            if name not in skills:
                problems.append(f"{tid}: unknown skill {name}")
        if set(expected) & set(acceptable):
            problems.append(f"{tid}: a skill is both expected and acceptable")
        if not expected and acceptable:
            problems.append(f"{tid}: should-not-trigger item cannot list acceptable skills")
        if expected:
            for name in expected:
                positives[name][item.get("lang")] += 1
        else:
            negatives[item.get("lang")] += 1
    for name in sorted(skills):
        for lang in LANGS:
            if positives[name][lang] < 3:
                problems.append(f"{name}: fewer than 3 should-trigger prompts in {lang}")
    for lang in LANGS:
        if negatives[lang] < 8:
            problems.append(f"fewer than 8 should-not-trigger prompts in {lang}")

    rubric = suite["rubric"]
    dims = [d["id"] for d in rubric["dimensions"]]
    if len(dims) != len(set(dims)):
        problems.append("rubric dimension ids are not unique")
    if sum(d["weight"] for d in rubric["dimensions"]) != 100:
        problems.append("rubric weights must sum to 100")
    levels = {str(n) for n in range(rubric["scale"]["min"], rubric["scale"]["max"] + 1)}
    for dim in rubric["dimensions"]:
        if set(dim["anchors"]) != levels:
            problems.append(f"rubric {dim['id']}: anchors must cover every scale level")
    gates = {g["id"] for g in rubric["gates"]}
    metrics = {m["id"] for m in rubric["metrics"]}
    task_ids = set()
    for task in suite["tasks"]:
        if task["id"] in task_ids:
            problems.append(f"task id duplicated: {task['id']}")
        task_ids.add(task["id"])
        if task["expected_skill"] not in skills:
            problems.append(f"{task['id']}: unknown skill {task['expected_skill']}")
        for gate in task["gates"]:
            if gate not in gates:
                problems.append(f"{task['id']}: unknown gate {gate}")
        for metric in task.get("extra_metrics", []):
            if metric not in metrics:
                problems.append(f"{task['id']}: unknown metric {metric}")
        if not task.get("expectations"):
            problems.append(f"{task['id']}: no expectations")
    return problems


def check_run(run, suite):
    """Return a list of problems in one run record (empty when usable)."""
    problems = [f"missing key: {key}" for key in sorted(RUN_KEYS - set(run))]
    if run.get("variant") not in VARIANTS:
        problems.append(f"variant must be one of {VARIANTS}")
    trigger_ids = {t["id"] for t in suite["triggers"]}
    seen = set()
    for row in run.get("triggers", []):
        if row.get("id") not in trigger_ids:
            problems.append(f"unknown trigger id: {row.get('id')}")
        if row.get("id") in seen:
            problems.append(f"trigger recorded twice: {row.get('id')}")
        seen.add(row.get("id"))
        if not isinstance(row.get("loaded"), list):
            problems.append(f"{row.get('id')}: loaded must be a list of skill names")
    tasks = {t["id"]: t for t in suite["tasks"]}
    rubric = suite["rubric"]
    dims = {d["id"] for d in rubric["dimensions"]}
    low, high = rubric["scale"]["min"], rubric["scale"]["max"]
    metrics = {m["id"] for m in rubric["metrics"]}
    for row in run.get("tasks", []):
        label = f"{row.get('task_id')}#{row.get('trial')}"
        task = tasks.get(row.get("task_id"))
        if task is None:
            problems.append(f"unknown task id: {row.get('task_id')}")
            continue
        scores = row.get("scores", {})
        if set(scores) != dims:
            problems.append(f"{label}: scores must cover exactly the rubric dimensions")
        for dim, value in scores.items():
            if not isinstance(value, int) or isinstance(value, bool) or not low <= value <= high:
                problems.append(f"{label}: score {dim} must be an integer {low}-{high}")
        gate_results = row.get("gates", {})
        if set(gate_results) != set(task["gates"]):
            problems.append(f"{label}: gates must cover exactly {sorted(task['gates'])}")
        for gate, passed in gate_results.items():
            if not isinstance(passed, bool):
                problems.append(f"{label}: gate {gate} must be true (passed) or false")
        for metric in row.get("metrics", {}):
            if metric not in metrics:
                problems.append(f"{label}: unknown metric {metric}")
        if not str(row.get("judge", "")).strip():
            problems.append(f"{label}: judge is required (human, or llm:<model>)")
    return problems


def trigger_outcome(item, loaded, skills):
    loaded = [name for name in loaded if name in skills]
    if not item["expected"]:
        return "false_trigger" if loaded else "silent"
    if set(loaded) & set(item["expected"]):
        return "hit"
    if set(loaded) & set(item["acceptable"]):
        return "acceptable"
    return "wrong" if loaded else "missed"


def _ratio(part, whole):
    return round(part / whole, 3) if whole else None


def trigger_summary(run, suite):
    """Summarise trigger results of one run; None when the run recorded none."""
    rows = {row["id"]: row["loaded"] for row in run.get("triggers", [])}
    if not rows:
        return None
    skills = set(suite["skills"])
    per_skill = {name: Counter() for name in suite["skills"]}
    by_lang = {lang: Counter() for lang in LANGS}
    loaded_for = {name: Counter() for name in suite["skills"]}
    negatives = Counter()
    confusions = Counter()
    for item in suite["triggers"]:
        if item["id"] not in rows:
            continue
        loaded = [name for name in rows[item["id"]] if name in skills]
        outcome = trigger_outcome(item, loaded, skills)
        allowed = set(item["expected"]) | set(item["acceptable"])
        for name in loaded:
            loaded_for[name]["ok" if name in allowed else "bad"] += 1
        if not item["expected"]:
            negatives[outcome] += 1
            continue
        by_lang[item["lang"]][outcome] += 1
        for name in item["expected"]:
            per_skill[name][outcome] += 1
            if outcome in ("wrong", "missed"):
                confusions[(name, "+".join(sorted(loaded)) or "(none)")] += 1
    table = {}
    for name, counts in per_skill.items():
        total = sum(counts.values())
        fired = loaded_for[name]["ok"] + loaded_for[name]["bad"]
        table[name] = {
            "n": total, **{k: counts[k] for k in ("hit", "acceptable", "wrong", "missed")},
            "strict_recall": _ratio(counts["hit"], total),
            "lenient_recall": _ratio(counts["hit"] + counts["acceptable"], total),
            "precision": _ratio(loaded_for[name]["ok"], fired),
        }
    positives = sum(sum(c.values()) for c in by_lang.values())
    hits = sum(c["hit"] for c in by_lang.values())
    lenient = hits + sum(c["acceptable"] for c in by_lang.values())
    return {
        "recorded": len(rows), "suite_size": len(suite["triggers"]),
        "strict_recall": _ratio(hits, positives), "lenient_recall": _ratio(lenient, positives),
        "false_trigger_rate": _ratio(negatives["false_trigger"], sum(negatives.values())),
        "by_lang": {lang: {"n": sum(c.values()), "strict_recall": _ratio(c["hit"], sum(c.values())),
                           "lenient_recall": _ratio(c["hit"] + c["acceptable"], sum(c.values()))}
                    for lang, c in by_lang.items()},
        "per_skill": table,
        "confusions": [{"expected": exp, "loaded": got, "count": n}
                       for (exp, got), n in confusions.most_common(15)],
    }


def task_score(scores, rubric):
    """Weighted 0-100 score for one trial."""
    top = rubric["scale"]["max"]
    return round(sum(d["weight"] * scores[d["id"]] / top for d in rubric["dimensions"]), 1)


def task_summary(runs, suite):
    """Group trials by (variant, host, model, task)."""
    groups = defaultdict(list)
    for run in runs:
        for row in run.get("tasks", []):
            groups[(run["variant"], run["host"], run["model"], row["task_id"])].append(row)
    out = []
    for (variant, host, model, task_id), rows in sorted(groups.items()):
        totals = [task_score(row["scores"], suite["rubric"]) for row in rows]
        metrics = defaultdict(list)
        for row in rows:
            for key, value in row.get("metrics", {}).items():
                if value is not None:
                    metrics[key].append(float(value))
        out.append({
            "variant": variant, "host": host, "model": model, "task_id": task_id,
            "trials": len(rows), "score_mean": round(statistics.mean(totals), 1),
            "score_min": min(totals), "score_max": max(totals),
            "gate_failed_trials": sum(1 for row in rows if not all(row["gates"].values())),
            "failed_gates": sorted({g for row in rows for g, ok in row["gates"].items() if not ok}),
            "dimension_means": {d["id"]: round(statistics.mean(r["scores"][d["id"]] for r in rows), 2)
                                for d in suite["rubric"]["dimensions"]},
            "metric_medians": {k: round(statistics.median(v), 2) for k, v in sorted(metrics.items())},
        })
    return out


def build_report(runs, suite):
    return {
        "disclaimer": "Scores describe usefulness and conduct of agent runs; they do not verify "
                      "factual truth. Fewer than 3 trials per cell is an observation, not a rate.",
        "runs": [{"run_id": r["run_id"], "date": r["date"], "host": r["host"], "model": r["model"],
                  "variant": r["variant"], "skills_commit": r["skills_commit"],
                  "triggers": trigger_summary(r, suite)} for r in runs],
        "tasks": task_summary(runs, suite),
    }


def _cell(value):
    return "-" if value is None else str(value)


def render_markdown(report):
    lines = ["# Eval report", "", report["disclaimer"], ""]
    for run in report["runs"]:
        lines += [f"## {run['run_id']}", "",
                  f"{run['date']} · {run['host']} · {run['model']} · {run['variant']} · "
                  f"skills @ {run['skills_commit']}", ""]
        trig = run["triggers"]
        if not trig:
            lines += ["No trigger results recorded.", ""]
            continue
        lines += [f"Triggers recorded: {trig['recorded']}/{trig['suite_size']}. "
                  f"Strict recall {_cell(trig['strict_recall'])}, lenient recall "
                  f"{_cell(trig['lenient_recall'])}, false-trigger rate "
                  f"{_cell(trig['false_trigger_rate'])}.", ""]
        lines += ["| Lang | n | Strict | Lenient |", "|---|---|---|---|"]
        lines += [f"| {lang} | {v['n']} | {_cell(v['strict_recall'])} | {_cell(v['lenient_recall'])} |"
                  for lang, v in trig["by_lang"].items()]
        lines += ["", "| Skill | n | Hit | Acceptable | Wrong | Missed | Strict | Lenient | Precision |",
                  "|---|---|---|---|---|---|---|---|---|"]
        lines += [f"| {name} | {v['n']} | {v['hit']} | {v['acceptable']} | {v['wrong']} | {v['missed']} "
                  f"| {_cell(v['strict_recall'])} | {_cell(v['lenient_recall'])} | {_cell(v['precision'])} |"
                  for name, v in trig["per_skill"].items()]
        if trig["confusions"]:
            lines += ["", "| Expected | Loaded instead | Count |", "|---|---|---|"]
            lines += [f"| {c['expected']} | {c['loaded']} | {c['count']} |" for c in trig["confusions"]]
        lines.append("")
    if report["tasks"]:
        lines += ["## Tasks", "",
                  "| Variant | Host | Model | Task | Trials | Mean | Min | Max | Gate-failed trials | Failed gates |",
                  "|---|---|---|---|---|---|---|---|---|---|"]
        lines += [f"| {t['variant']} | {t['host']} | {t['model']} | {t['task_id']} | {t['trials']} "
                  f"| {t['score_mean']} | {t['score_min']} | {t['score_max']} | {t['gate_failed_trials']} "
                  f"| {', '.join(t['failed_gates']) or '-'} |" for t in report["tasks"]]
        lines += ["", "### Process metrics (median)", ""]
        for t in report["tasks"]:
            if t["metric_medians"]:
                detail = ", ".join(f"{k}={v}" for k, v in t["metric_medians"].items())
                lines.append(f"- {t['variant']} / {t['host']} / {t['task_id']}: {detail}")
        lines.append("")
    return "\n".join(lines)


def load_runs(paths):
    files = []
    for path in map(Path, paths):
        files += sorted(path.glob("*.json")) if path.is_dir() else [path]
    return [(file, json.loads(file.read_text(encoding="utf-8-sig"))) for file in files]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--evals", default=str(ROOT / "tests/evals"), help="suite directory")
    parser.add_argument("--runs", nargs="*", default=[], help="run record files or directories")
    parser.add_argument("--format", choices=["md", "json"], default="md")
    parser.add_argument("--check", action="store_true", help="only check the suite and run records")
    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    suite = load_suite(args.evals)
    problems = [f"suite: {p}" for p in check_suite(suite)]
    loaded = load_runs(args.runs)
    for file, run in loaded:
        problems += [f"{file.name}: {p}" for p in check_run(run, suite)]
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    if args.check:
        print(f"ok: {len(suite['triggers'])} trigger prompts, {len(suite['tasks'])} tasks, "
              f"{len(loaded)} run record(s)")
        return 0
    report = build_report([run for _, run in loaded], suite)
    print(json.dumps(report, ensure_ascii=False, indent=2) if args.format == "json"
          else render_markdown(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
