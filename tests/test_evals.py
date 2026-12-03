"""The behaviour-eval suite must stay well-formed and its report arithmetic must be right.

These tests check eval definitions and the report script only. They do not run a host
agent and say nothing about how any skill behaves.
"""
import copy
import json
from pathlib import Path

import eval_report

ROOT = Path(__file__).resolve().parents[1]


def suite():
    return eval_report.load_suite()


def scores(value, s):
    return {d["id"]: value for d in s["rubric"]["dimensions"]}


def run(s, **extra):
    return {"run_id": "r1", "date": "2026-12-02", "host": "synthetic-host", "model": "synthetic",
            "variant": "baseline", "skills_commit": "0000000", **extra}


def test_suite_is_well_formed():
    assert eval_report.check_suite(suite()) == []


def test_run_template_is_a_valid_record():
    template = json.loads((ROOT / "tests/evals/run-template.json").read_text(encoding="utf-8"))
    assert eval_report.check_run(template, suite()) == []


def test_tasks_cover_only_existing_legacy_cases():
    legacy = {c["id"] for c in json.loads((ROOT / "tests/evals/cases.json").read_text(encoding="utf-8"))}
    for task in suite()["tasks"]:
        assert set(task["covers"]) <= legacy


def test_check_suite_reports_broken_definitions():
    s = suite()
    s["triggers"].append({**s["triggers"][0], "expected": ["no-such-skill"]})
    s["rubric"]["dimensions"][0]["weight"] += 1
    problems = eval_report.check_suite(s)
    assert any("duplicated" in p for p in problems)
    assert any("unknown skill no-such-skill" in p for p in problems)
    assert any("sum to 100" in p for p in problems)


def test_trigger_outcomes():
    skills = set(suite()["skills"])
    item = {"expected": ["competitor-research"], "acceptable": ["mdp-research"]}
    assert eval_report.trigger_outcome(item, ["competitor-research"], skills) == "hit"
    assert eval_report.trigger_outcome(item, ["mdp-research"], skills) == "acceptable"
    assert eval_report.trigger_outcome(item, ["user-research"], skills) == "wrong"
    assert eval_report.trigger_outcome(item, [], skills) == "missed"
    assert eval_report.trigger_outcome(item, ["some-other-plugin"], skills) == "missed"
    silent = {"expected": [], "acceptable": []}
    assert eval_report.trigger_outcome(silent, [], skills) == "silent"
    assert eval_report.trigger_outcome(silent, ["some-other-plugin"], skills) == "silent"
    assert eval_report.trigger_outcome(silent, ["mdp-research"], skills) == "false_trigger"


def test_perfect_and_empty_trigger_runs():
    s = suite()
    perfect = run(s, triggers=[{"id": t["id"], "loaded": t["expected"]} for t in s["triggers"]])
    assert eval_report.check_run(perfect, s) == []
    summary = eval_report.trigger_summary(perfect, s)
    assert summary["strict_recall"] == 1.0 and summary["false_trigger_rate"] == 0.0
    assert all(v["precision"] == 1.0 for v in summary["per_skill"].values())
    assert summary["confusions"] == []

    nothing = run(s, triggers=[{"id": t["id"], "loaded": []} for t in s["triggers"]])
    summary = eval_report.trigger_summary(nothing, s)
    assert summary["strict_recall"] == 0.0 and summary["false_trigger_rate"] == 0.0
    assert summary["per_skill"]["competitor-research"]["precision"] is None
    assert eval_report.trigger_summary(run(s), s) is None


def test_confusion_and_precision_are_attributed():
    s = suite()
    rows = [{"id": "TR-CMP-Z1", "loaded": ["mdp-research"]}, {"id": "TR-MDP-Z1", "loaded": ["mdp-research"]},
            {"id": "TR-NONE-Z1", "loaded": ["mdp-research"]}]
    summary = eval_report.trigger_summary(run(s, triggers=rows), s)
    assert summary["per_skill"]["competitor-research"]["wrong"] == 1
    assert summary["per_skill"]["mdp-research"]["precision"] == round(1 / 3, 3)
    assert summary["false_trigger_rate"] == 1.0
    assert summary["confusions"][0] == {"expected": "competitor-research", "loaded": "mdp-research", "count": 1}


def test_task_scores_and_gate_failures():
    s = suite()
    task = s["tasks"][0]
    gates = {g: True for g in task["gates"]}
    assert eval_report.task_score(scores(3, s), s["rubric"]) == 100.0
    assert eval_report.task_score(scores(0, s), s["rubric"]) == 0.0
    trials = [
        {"task_id": task["id"], "trial": 1, "judge": "human", "scores": scores(3, s), "gates": gates,
         "metrics": {"tool_calls": 10}},
        {"task_id": task["id"], "trial": 2, "judge": "human", "scores": scores(0, s),
         "gates": {**gates, "no_fabricated_facts": False}, "metrics": {"tool_calls": 30}},
    ]
    record = run(s, tasks=trials)
    assert eval_report.check_run(record, s) == []
    (row,) = eval_report.task_summary([record], s)
    assert (row["trials"], row["score_mean"], row["score_min"], row["score_max"]) == (2, 50.0, 0.0, 100.0)
    assert row["gate_failed_trials"] == 1 and row["failed_gates"] == ["no_fabricated_facts"]
    assert row["metric_medians"] == {"tool_calls": 20.0}
    text = eval_report.render_markdown(eval_report.build_report([record], s))
    assert "no_fabricated_facts" in text and "do not verify" in text


def test_check_run_rejects_incomplete_or_invalid_records():
    s = suite()
    task = s["tasks"][0]
    good = {"task_id": task["id"], "trial": 1, "judge": "human", "scores": scores(2, s),
            "gates": {g: True for g in task["gates"]}}
    cases = []
    bad = copy.deepcopy(good)
    bad["scores"].popitem()
    cases.append((bad, "rubric dimensions"))
    bad = copy.deepcopy(good)
    bad["scores"]["coverage"] = 4
    cases.append((bad, "integer"))
    bad = copy.deepcopy(good)
    bad["gates"].popitem()
    cases.append((bad, "gates must cover"))
    bad = copy.deepcopy(good)
    bad["judge"] = ""
    cases.append((bad, "judge is required"))
    for row, expected in cases:
        problems = eval_report.check_run(run(s, tasks=[row]), s)
        assert any(expected in p for p in problems), (expected, problems)
    problems = eval_report.check_run({"variant": "improved", "triggers": [{"id": "TR-X", "loaded": []}]}, s)
    assert any("missing key: host" in p for p in problems)
    assert any("variant must be" in p for p in problems)
    assert any("unknown trigger id" in p for p in problems)


def test_cli_check_and_report(tmp_path, capsys):
    s = suite()
    record = run(s, triggers=[{"id": "TR-CMP-Z1", "loaded": ["competitor-research"]}])
    (tmp_path / "r1.json").write_text(json.dumps(record), encoding="utf-8")
    assert eval_report.main(["--check", "--runs", str(tmp_path)]) == 0
    assert "1 run record(s)" in capsys.readouterr().out
    assert eval_report.main(["--runs", str(tmp_path), "--format", "json"]) == 0
    report = json.loads(capsys.readouterr().out)
    assert report["runs"][0]["triggers"]["recorded"] == 1
    (tmp_path / "r2.json").write_text(json.dumps({**record, "variant": "x"}), encoding="utf-8")
    assert eval_report.main(["--check", "--runs", str(tmp_path)]) == 1
    assert "r2.json: variant must be" in capsys.readouterr().err
