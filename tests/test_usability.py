"""Behaviour an agent driving the CLI depends on: actionable errors, recovery, less hand-written JSON."""
import argparse
import json
import os
import subprocess
import sys
from copy import deepcopy
from pathlib import Path

import pytest
import yaml

from make_examples import DATE, configuration, create
from mdp_core.commands import execute, initialize, merge, scaffold
from mdp_core.reporting import render
from mdp_core.review import comparison_table, render_page, watch_signature
from mdp_core.status import status
from mdp_core.storage import MDPError, lock_holder, locked, read_json, read_tables, unlock, write_json
from mdp_core.validation import dictionary, gaps, required_fields, validate
from mdp_core.workflow import load_state, transition

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "src/shared/scripts/mdp.py"


@pytest.fixture
def project(tmp_path):
    return create(tmp_path / "research")


def new_project(tmp_path, **overrides):
    cfg = configuration("competitor-only", "SYNTHETIC usability")
    cfg.update(overrides)
    config_file = tmp_path / "config.yaml"
    config_file.write_text(yaml.safe_dump(cfg, allow_unicode=True, sort_keys=False), encoding="utf-8")
    return config_file, tmp_path / "ws"


def args(project, command, **extra):
    return argparse.Namespace(project=project, command=command, **extra)


def dead_pid():
    process = subprocess.Popen([sys.executable, "-c", "pass"])
    process.wait()
    return process.pid


# --- files and encodings -------------------------------------------------

def test_json_with_byte_order_mark_is_accepted(tmp_path):
    path = tmp_path / "batch.json"
    path.write_bytes(b"\xef\xbb\xbf" + json.dumps(dict(a=1)).encode())
    assert read_json(path) == dict(a=1)


def test_invalid_json_and_missing_file_are_named(tmp_path):
    path = tmp_path / "batch.json"
    path.write_text('{"a": }', encoding="utf-8")
    with pytest.raises(MDPError) as broken:
        read_json(path)
    assert broken.value.detail["error_code"] == "invalid_json" and "line 1" in broken.value.detail["message"]
    with pytest.raises(MDPError) as missing:
        read_json(tmp_path / "absent.json")
    assert missing.value.detail["error_code"] == "file_missing"


# --- init ----------------------------------------------------------------

def test_init_accepts_an_empty_folder_and_refuses_a_used_one(tmp_path):
    config_file, ws = new_project(tmp_path)
    ws.mkdir()
    assert initialize(ws, config_file)["revision"] == 0
    with pytest.raises(MDPError, match="existing project"):
        initialize(ws, config_file)


def test_failed_init_leaves_nothing_behind(tmp_path):
    config_file, ws = new_project(tmp_path, extensions=["no-such-extension"])
    with pytest.raises(MDPError):
        initialize(ws, config_file)
    assert not ws.exists()
    config_file, ws = new_project(tmp_path, workflow="no-such-workflow")
    with pytest.raises((MDPError, OSError)):
        initialize(ws, config_file)
    assert not ws.exists()


# --- locks ---------------------------------------------------------------

def test_lock_left_by_a_dead_process_is_reported_and_removable(project):
    (project / ".mdp.lock").write_text(str(dead_pid()), encoding="utf-8")
    with pytest.raises(MDPError) as held:
        with locked(project):
            pass
    assert held.value.detail["error_code"] == "stale_lock"
    assert unlock(project)["removed"] is True
    with locked(project):
        pass


def test_lock_of_a_live_process_needs_force(project):
    (project / ".mdp.lock").write_text(str(os.getpid()), encoding="utf-8")
    assert lock_holder(project)[2] is True
    with pytest.raises(MDPError) as held:
        unlock(project)
    assert held.value.detail["error_code"] == "writer_busy"
    assert unlock(project, force=True)["forced"] is True
    assert unlock(project) == dict(ok=True, removed=False, reason="no lock present")


def test_read_only_commands_do_not_take_the_lock(project):
    with locked(project):
        assert execute(args(project, "validate", stage=None))["ok"]
        assert "ready" in execute(args(project, "next"))
        with pytest.raises(MDPError, match="writer"):
            execute(args(project, "checkpoint"))


def test_next_does_not_change_the_revision(project):
    before = (project / "state.json").read_bytes()
    result = execute(args(project, "next"))
    assert result["revision"] == load_state(project)["revision"]
    assert (project / "state.json").read_bytes() == before


# --- errors --------------------------------------------------------------

def test_validation_reports_every_problem_with_table_and_id(project):
    tables = read_tables(project)
    tables["facts"][0]["status"] = "sure"
    del tables["facts"][1]["updated_at"]
    with pytest.raises(MDPError) as raised:
        validate(project, tables)
    problems = raised.value.detail["problems"]
    assert {(p["table"], p["id"]) for p in problems} == {("facts", tables["facts"][0]["id"]), ("facts", tables["facts"][1]["id"])}
    assert "more" in raised.value.detail["message"]

    tables = read_tables(project)
    known = [f for f in tables["facts"] if f["status"] == "confirmed"][:2]
    known[0]["region"] = None
    known[1]["evidence_refs"] = []
    with pytest.raises(MDPError) as raised:
        validate(project, tables)
    assert {p["error_code"] for p in raised.value.detail["problems"]} == {"scope", "unsupported_fact"}
    assert {p["id"] for p in raised.value.detail["problems"]} == {known[0]["id"], known[1]["id"]}


def test_batch_rows_without_id_or_version_are_located(project):
    revision = load_state(project)["revision"]
    write_json(project / "staging/TASK-BAD/batch.json",
               dict(task_id="TASK-BAD", expected_revision=revision, tables=dict(facts=[dict(id="FACT-X")], claimz=[])))
    with pytest.raises(MDPError, match="claimz"):
        merge(project, "TASK-BAD")
    write_json(project / "staging/TASK-BAD2/batch.json",
               dict(task_id="TASK-BAD2", expected_revision=revision, tables=dict(facts=[dict(id="FACT-X")])))
    with pytest.raises(MDPError) as raised:
        merge(project, "TASK-BAD2")
    assert raised.value.detail["error_code"] == "batch_row"
    assert raised.value.detail["problems"] == [dict(table="facts", row=1, message="each record needs a string id and an integer version")]


def test_stale_revision_message_gives_both_numbers(project):
    write_json(project / "staging/TASK-OLD/batch.json", dict(task_id="TASK-OLD", expected_revision=0, tables={}))
    with pytest.raises(MDPError) as raised:
        merge(project, "TASK-OLD")
    current = load_state(project)["revision"]
    assert f"at {current}" in raised.value.detail["message"] and str(current) in raised.value.detail["repair_hint"]


def test_budget_overrun_is_a_warning_not_a_failure(tmp_path):
    cfg = configuration()
    cfg["limits"]["max_products"] = 1
    config_file = tmp_path / "c.yaml"
    config_file.write_text(yaml.safe_dump(cfg, allow_unicode=True, sort_keys=False), encoding="utf-8")
    ws = tmp_path / "ws"
    initialize(ws, config_file)
    with locked(ws):
        scaffold(ws, "T1", ["One", "Two"], None, False)
    report = merge(ws, "T1")
    assert report["ok"] and any("max_products" in w for w in report["warnings"])


# --- required fields and scaffolding -------------------------------------

def test_required_fields_follow_the_extensions_that_apply_to_a_product():
    cfg = configuration()
    fields = dictionary(cfg["extensions"])
    everything = required_fields(fields, dict(id="PROD-A", attributes={}), cfg)
    base_only = required_fields(fields, dict(id="PROD-A", attributes=dict(extensions=[])), cfg)
    wearable = required_fields(fields, dict(id="PROD-A", attributes=dict(extensions=["wearable"])), cfg)
    assert base_only < wearable < everything
    assert all(f.startswith("base.") for f in base_only)
    assert not {"base.name", "base.strengths", "base.transferable", "base.market_size"} & base_only
    with pytest.raises(MDPError, match="enabled in project.yaml"):
        required_fields(fields, dict(id="PROD-A", attributes=dict(extensions=["robotics"])), cfg)


def test_scaffold_generates_placeholders_that_merge_and_close_the_gap(tmp_path):
    config_file, ws = new_project(tmp_path)
    initialize(ws, config_file)
    with locked(ws):
        result = scaffold(ws, "T1", ["Synthetic A", "合成产品 B"], "wearable", True)
        with pytest.raises(MDPError, match="already exists"):
            scaffold(ws, "T1", ["Again"], None, False)
    assert result["written"] and len(result["products"]) == 2 and result["placeholder_facts"] > 0
    batch = read_json(ws / "staging/T1/batch.json")
    assert all(e["attributes"] == dict(extensions=["wearable"]) for e in batch["tables"]["entities"])
    assert all(f["status"] == "unknown" and f["value"] is None for f in batch["tables"]["facts"])
    assert not any(f["field_id"].startswith(("agent.", "hardware.")) for f in batch["tables"]["facts"])
    merge(ws, "T1")
    tables = read_tables(ws)
    assert gaps(tables, configuration())["missing_required"] == {}
    with locked(ws):
        assert scaffold(ws, "T2", [], None, True)["written"] is False


def test_scaffold_fills_only_what_is_missing_for_existing_products(project):
    tables = read_tables(project)
    removed = [f for f in tables["facts"] if f["field_id"] == "base.company"]
    assert removed
    (project / "data/facts.jsonl").write_text(
        "".join(json.dumps(f, ensure_ascii=False) + "\n" for f in tables["facts"] if f["field_id"] != "base.company"),
        encoding="utf-8")
    with locked(project):
        result = scaffold(project, "T-FILL", [], None, True)
    assert result["placeholder_facts"] == len(removed)
    assert set(result["field_labels"]) == {"base.company"}


# --- status --------------------------------------------------------------

def test_status_explains_an_uninitialised_folder(tmp_path):
    report = status(tmp_path / "nowhere")
    assert report["workspace"] == "not initialized" and any("init" in step for step in report["next"])


def test_status_reports_gaps_stages_and_next_step(tmp_path):
    config_file, ws = new_project(tmp_path)
    initialize(ws, config_file)
    with locked(ws):
        scaffold(ws, "T1", ["Synthetic A"], "", False)
    merge(ws, "T1")
    report = status(ws)
    assert report["revision"] == 1 and report["stages"]["stage-04"]["status"] == "pending"
    assert report["products"][0]["missing_required"] == len(report["missing_required"][report["products"][0]["id"]]) > 0
    assert all({"field_id", "label"} == set(item) for items in report["missing_required"].values() for item in items)
    assert any("--fill-missing" in step for step in report["next"])
    assert any("stage-04 is ready" in step for step in report["next"])
    (ws / ".mdp.lock").write_text(str(dead_pid()), encoding="utf-8")
    assert any("run unlock" in step for step in status(ws)["next"])


def test_status_survives_a_broken_workspace(project):
    (project / "data/facts.jsonl").write_text('{"id": "FACT-BROKEN", "version": 1}\n', encoding="utf-8")
    report = status(project)
    assert report["structure"]["error_code"] == "schema" and report["structure"]["problems"][0]["id"] == "FACT-BROKEN"


# --- rendering -----------------------------------------------------------

def test_render_is_repeatable_and_survives_later_merges(project):
    tables = read_tables(project)
    render(project, tables, "stage-04")
    first = {p.name: p.read_bytes() for p in (project / "deliverables/stage-04").rglob("*.md")}
    render(project, tables, "stage-04")
    assert first == {p.name: p.read_bytes() for p in (project / "deliverables/stage-04").rglob("*.md")}
    row = deepcopy(tables["results"][0])
    row.update(version=2, quality="passed", reviewer="Synthetic fixture review", reviewed_at=DATE)
    write_json(project / "staging/TASK-REVIEW/batch.json",
               dict(task_id="TASK-REVIEW", expected_revision=2, tables=dict(results=[row])))
    merge(project, "TASK-REVIEW")
    tables = read_tables(project)
    for target, revision in [("running", 3), ("completed", 4)]:
        write_json(project / "state.json", transition(project, "stage-04", target, revision, tables))
    assert load_state(project)["nodes"]["stage-04"]["attempts"] == 0
    render(project, tables, "stage-04")
    assert execute(args(project, "next"))["state"]["nodes"]["stage-04"]["status"] == "completed"


def test_render_merges_written_analysis_and_compares_products(project):
    tables = read_tables(project)
    text = (project / "deliverables/stage-04/synthesis.md").read_text(encoding="utf-8")
    assert "以“## 产品定位”为标题撰写" in text and "analysis/wiki/competitor-profiles.md" in text
    assert "|字段|Synthetic wearable A|Synthetic wearable B|" in text
    assert "冲突：99 USD / 129 USD" in text and "|149 USD|" in text
    (project / "analysis/wiki/competitor-profiles.md").write_text(
        "# 竞品画像\n\n开头的总述。\n\n## 产品定位\n\nA 走低价入门。\n\n## 04 产品功能\n\n功能分析正文。\n\n## 额外观察\n\n不在章节表里的内容。\n",
        encoding="utf-8")
    result = render(project, tables, "stage-04")
    assert result["analysis_sections_merged"] == ["产品功能", "产品定位", "额外观察"]
    text = (project / "deliverables/stage-04/synthesis.md").read_text(encoding="utf-8")
    assert "A 走低价入门。" in text and "功能分析正文。" in text
    assert "以“## 产品定位”为标题撰写" not in text and "以“## 技术路线”为标题撰写" in text
    assert "## 分析正文" in text and "开头的总述。" in text and "### 额外观察" in text
    product = (project / "deliverables/stage-04/products/PROD-DEMO1.md").read_text(encoding="utf-8")
    assert "名称：Synthetic wearable A" in product
    assert product.count("未知/待核验") == 0 and "未知：" in product and "未披露：营收" in product


def test_refused_render_writes_nothing(project):
    tables = read_tables(project)
    synthesis = project / "deliverables/stage-04/synthesis.md"
    before = synthesis.read_bytes()
    (project / "analysis/wiki/competitor-profiles.md").write_text("## 产品定位\n\n新的分析。\n", encoding="utf-8")
    edited = project / "deliverables/stage-04/products/PROD-DEMO2.md"
    edited.write_text(edited.read_text(encoding="utf-8") + "\nhand edit\n", encoding="utf-8")
    with pytest.raises(MDPError) as raised:
        render(project, tables, "stage-04")
    assert raised.value.detail["error_code"] == "modified_deliverable" and "analysis/wiki" in raised.value.detail["repair_hint"]
    assert synthesis.read_bytes() == before
    untouched = project / "deliverables/stage-04/products/PROD-DEMO1.md"
    assert json.loads((project / "deliverables/stage-04/manifest.json").read_text(encoding="utf-8"))["artifact_hashes"]
    edited.unlink()
    render(project, tables, "stage-04")
    assert "新的分析。" in synthesis.read_text(encoding="utf-8") and untouched.exists()


# --- review page ---------------------------------------------------------

def test_review_page_escapes_script_end_and_compares_products(project):
    page = render_page(dict(sections={}, progress={}, note="</script><script>alert(1)</script>"))
    assert page.count("</script>") == 1 and "<\\/script>" in page
    tables = read_tables(project)
    html = comparison_table(tables["entities"], tables["facts"])
    assert "Synthetic wearable A" in html and "冲突：99 USD / 129 USD" in html and "149 USD" in html
    assert "尚无产品记录" in comparison_table([], [])


def test_review_watcher_sees_a_workspace_under_a_folder_named_review(tmp_path):
    ws = create(tmp_path / "product-review" / "checkpoints-2026" / "ws")
    watched = {Path(path).name for path, _ in watch_signature(str(ws))}
    assert {"state.json", "facts.jsonl", "project.yaml"} - watched == {"project.yaml"}
    assert not any("staging" in Path(path).parts for path, _ in watch_signature(str(ws)))


# --- command line --------------------------------------------------------

def run(*argv, env=None):
    return subprocess.run([sys.executable, str(CLI), *map(str, argv)], capture_output=True, text=True,
                          encoding="utf-8", env=env)


def test_help_lists_every_command_with_a_description():
    result = run("--help")
    assert result.returncode == 0
    for command in ["status", "scaffold", "merge", "validate", "render", "unlock", "recover"]:
        assert command in result.stdout
    assert "placeholders" in run("scaffold", "--help").stdout


def test_help_and_status_work_without_the_libraries(tmp_path, project):
    stub = tmp_path / "stub"
    stub.mkdir()
    (stub / "yaml.py").write_text("raise ImportError(\"No module named 'yaml'\")\n", encoding="utf-8")
    env = dict(os.environ, PYTHONPATH=str(stub))
    assert run("--help", env=env).returncode == 0
    failed = run("validate", "--project", project, env=env)
    detail = json.loads(failed.stderr)
    assert failed.returncode == 2 and detail["error_code"] == "missing_dependency"
    assert "pip install -r" in detail["repair_hint"] and "requirements.txt" in detail["path"]
    unlocked = run("unlock", "--project", project, env=env)
    assert unlocked.returncode == 0 and json.loads(unlocked.stdout)["removed"] is False


def test_cli_errors_are_json_with_a_hint(project):
    result = run("render", "--project", project, "--stage", "stage-4", "--format", "markdown")
    detail = json.loads(result.stderr)
    assert result.returncode == 2 and detail["error_code"] == "stage" and "stage-04" in detail["repair_hint"]
    report = json.loads(run("status", "--project", project).stdout)
    assert report["dependencies"]["ready"] and report["structure"].startswith("ok")


def test_scaffold_result_record_completes_a_stage(project):
    with locked(project):
        report = scaffold(project, "T-RESULT", [], None, False, "stage-04")
    assert report["result"] == dict(id="RESULT-DEMO", version=2, artifacts=["deliverables/stage-04/synthesis.md"],
                                    to_complete=report["result"]["to_complete"])
    batch = read_json(project / "staging/T-RESULT/batch.json")
    row = batch["tables"]["results"][0]
    assert row["quality"] == "partial" and row["reviewer"] is None
    tables = read_tables(project)
    assert {r["id"] for r in row["output_refs"]} == {r["id"] for name, rows in tables.items() if name != "results" for r in rows}
    row.update(quality="passed", provisional=False, reviewer="model review (synthetic test)", reviewed_at=DATE,
               limitations="Synthetic fixture.")
    write_json(project / "staging/T-RESULT/batch.json", batch)
    revision = merge(project, "T-RESULT")["revision"]
    tables = read_tables(project)
    write_json(project / "state.json", transition(project, "stage-04", "running", revision, tables))
    assert transition(project, "stage-04", "completed", revision + 1, tables)["nodes"]["stage-04"]["status"] == "completed"
