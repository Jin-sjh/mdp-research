import argparse
import json
import shutil
import subprocess
import sys
from copy import deepcopy
from pathlib import Path

import pytest
import yaml
from openpyxl import load_workbook

from make_examples import DATE, create, ref
from mdp_core.commands import execute, initialize, merge
from mdp_core.reporting import cell, export, render
from mdp_core.scoring import WEIGHTS, opportunity_score
from mdp_core.storage import (MDPError, atomic_text, digest, locked, read_json,
                              read_tables, safe, write_json)
from mdp_core.validation import RESOURCES, config, dictionary, validate
from mdp_core.workflow import (gate_snapshot, import_approval, load_state, ready,
                               refresh, signature, transition)


@pytest.fixture
def project(tmp_path):
    return create(tmp_path / "research")


def test_scoring_vector():
    result = opportunity_score(WEIGHTS, dict(zip(WEIGHTS, [4, 4, 3, 3, None, None])))
    assert (result["min"], result["max"], result["coverage_pct"], result["score"]) == (61, 77, 80, None)


@pytest.mark.parametrize("scores,expected", [(dict.fromkeys(WEIGHTS), (20, 100)),
                                            (dict.fromkeys(WEIGHTS, 5), (100, 100)),
                                            (dict.fromkeys(WEIGHTS, 1), (20, 20))])
def test_score_boundaries(scores, expected):
    result = opportunity_score(WEIGHTS, scores)
    assert (result["min"], result["max"]) == expected


@pytest.mark.parametrize("bad", [0, 6, True, 2.5, "3", -1])
def test_invalid_scores(bad):
    scores = dict.fromkeys(WEIGHTS)
    scores["user_value"] = bad
    with pytest.raises(MDPError):
        opportunity_score(WEIGHTS, scores)


@pytest.mark.parametrize("weights", [{**WEIGHTS, "user_value": 24}, {**WEIGHTS, "user_value": True},
                                    {**WEIGHTS, "extra": 0}, {**WEIGHTS, "market_space": -1}])
def test_invalid_weights(weights):
    with pytest.raises(MDPError):
        opportunity_score(weights, dict.fromkeys(WEIGHTS))


def test_fixture_e2e(project):
    tables = read_tables(project)
    assert validate(project)["ok"]
    assert len(tables["entities"]) == 2
    reports = list((project / "deliverables/stage-04/products").glob("*.md"))
    assert len(reports) == 2
    assert all(p.read_text(encoding="utf-8").count("\n## ") == 11 for p in reports)
    assert (project / "deliverables/stage-04/synthesis.md").read_text(encoding="utf-8").count("\n## ") == 12
    wb = load_workbook(project / "deliverables/competitors.xlsx")
    assert len(wb.sheetnames) == 5
    assert "not_disclosed" in str(list(wb["商业与市场表现"].values))
    assert "conflicting" in str(list(wb["商业与市场表现"].values))
    assert "Officially claimed" in str(list(wb["技术能力"].values))
    assert tables["hypotheses"][0]["status"] == "pending"


def test_unknown_not_zero(project):
    tables = read_tables(project)
    tables["facts"][3]["value"] = 0
    with pytest.raises(MDPError, match="must be null"):
        validate(project, tables)


def test_confirmed_needs_evidence(project):
    tables = read_tables(project)
    tables["facts"][0]["evidence_refs"] = []
    with pytest.raises(MDPError, match="require value and evidence"):
        validate(project, tables)


def test_missing_exact_version(project):
    tables = read_tables(project)
    tables["facts"][0]["evidence_refs"][0]["version"] = 99
    with pytest.raises(MDPError, match="exact reference"):
        validate(project, tables)


def test_wrong_reference_type(project):
    tables = read_tables(project)
    tables["facts"][0]["evidence_refs"] = [ref("PROD-DEMO1")]
    with pytest.raises(MDPError, match="reference to evidence"):
        validate(project, tables)


def test_duplicate_revision(project):
    tables = read_tables(project)
    tables["facts"].append(deepcopy(tables["facts"][0]))
    with pytest.raises(MDPError, match="Duplicate"):
        validate(project, tables)


@pytest.mark.parametrize("value", ["../outside", "/etc/passwd", "a/../../outside"])
def test_path_traversal(project, value):
    with pytest.raises(MDPError):
        safe(project, value)


def test_symlink_traversal(project, tmp_path):
    try:
        (project / "escape").symlink_to(tmp_path, target_is_directory=True)
    except OSError:
        pytest.skip("Host cannot create symlinks")
    with pytest.raises(MDPError):
        safe(project, "escape/private")


def test_source_path_traversal(project):
    tables = read_tables(project)
    tables["evidence"][0]["local_path"] = "../private"
    with pytest.raises(MDPError):
        validate(project, tables)


def test_scope_preserved(project):
    tables = read_tables(project)
    extra = deepcopy(tables["facts"][0])
    extra.update(id="FACT-OTHER-REGION", region="EU", period="2025", value=80)
    tables["facts"].append(extra)
    validate(project, tables)
    assert len([r for r in tables["facts"] if r["field_id"] == "base.pricing.hardware_price"]) == 5


def test_merge_idempotent(project):
    before = read_tables(project)
    state = load_state(project)
    assert merge(project, "TASK-DEMO")["duplicate"]
    assert before == read_tables(project)
    assert load_state(project)["revision"] == state["revision"]


def test_conflict_preserved_and_no_write(project):
    before = read_tables(project)
    fact = deepcopy(before["facts"][0])
    fact["value"] = 150
    write_json(project / "staging/TASK-CONFLICT/batch.json", dict(task_id="TASK-CONFLICT", expected_revision=2, tables=dict(facts=[fact])))
    with pytest.raises(MDPError, match="preserved"):
        merge(project, "TASK-CONFLICT")
    assert before == read_tables(project)
    assert (project / "staging/TASK-CONFLICT/conflict.json").exists()


def test_optimistic_revision(project):
    write_json(project / "staging/TASK-OLD/batch.json", dict(task_id="TASK-OLD", expected_revision=0, tables={}))
    with pytest.raises(MDPError, match="outdated"):
        merge(project, "TASK-OLD")


def test_second_writer_rejected(project):
    with locked(project), pytest.raises(MDPError, match="writer"):
        with locked(project):
            pass


def test_init_no_overwrite(project):
    with pytest.raises(MDPError, match="overwrite"):
        initialize(project, project / "project.yaml")


def test_fields_and_illegal_extensions():
    fields = dictionary(["hardware", "software", "ai", "wearable", "agent", "subscription"])
    assert len(fields) >= 70
    assert "base.privacy" in fields and "agent.memory" in fields
    with pytest.raises(MDPError):
        dictionary(["../../secret"])
    with pytest.raises(MDPError):
        dictionary(["ai", "ai"])


def test_unknown_field(project):
    tables = read_tables(project)
    tables["facts"][0]["field_id"] = "ai.hallucinated_metric"
    with pytest.raises(MDPError, match="Field"):
        validate(project, tables)


def test_estimates_need_method(project):
    tables = read_tables(project)
    tables["facts"][0]["status"] = "estimated"
    with pytest.raises(MDPError, match="method"):
        validate(project, tables)


def test_conflict_candidates_required(project):
    tables = read_tables(project)
    tables["facts"][2]["candidate_fact_refs"] = []
    with pytest.raises(MDPError, match="two conflict"):
        validate(project, tables)


def test_source_groups_not_independent(project):
    tables = read_tables(project)
    assert tables["evidence"][0]["origin_group"] == tables["evidence"][3]["origin_group"]


def test_promo_not_measured_in_output(project):
    doc = (project / "deliverables/stage-04/products/PROD-DEMO1.md").read_text(encoding="utf-8")
    assert "[来源]" in doc and "performance untested" in doc and "实测]" not in doc


def test_partial_result_cannot_complete(project):
    tables = read_tables(project)
    state = transition(project, "stage-04", "running", 2, tables)
    write_json(project / "state.json", state)
    with pytest.raises(MDPError, match="passed quality"):
        transition(project, "stage-04", "completed", 3, tables)


def test_dependencies_block_stage6(tmp_path):
    project = create(tmp_path / "full", workflow="full-research")
    with pytest.raises(MDPError, match="dependencies"):
        transition(project, "stage-06", "running", 2, read_tables(project))
    result = ready(project, load_state(project), read_tables(project))
    assert [r["node"] for r in result["ready"]] == ["stage-01"]


def test_standalone_no_fake_earlier_stages(project):
    state = load_state(project)
    assert list(state["nodes"]) == ["stage-04"]
    assert ready(project, state, read_tables(project))["ready"][0]["node"] == "stage-04"


def test_direct_gate_transition_blocked(tmp_path):
    p = create(tmp_path / "validation", workflow="product-validation")
    with pytest.raises(MDPError, match="human-imported"):
        transition(p, "gate-01", "completed", 2, read_tables(p))


def opportunity():
    scores = dict(zip(WEIGHTS, [4, 4, 3, 3, None, None]))
    return dict(id="OPP-DEMO", version=1, name="Synthetic opportunity", requirement_refs=[], product_refs=[ref("PROD-DEMO1")], scenario_refs=[],
                gap="Hypothetical retrieval gap", scores=scores, score_basis={k: "CLM-MEMORY@1: illustrative basis, not empirical value" for k, v in scores.items() if v is not None},
                evidence_grade="E2", evidence_refs=[ref("EVD-DEMO1")], counterevidence_refs=[], hard_gates=dict.fromkeys(["demand", "engineering", "business", "privacy_safety", "strategy_resources", "ip"], "Unknown"),
                falsifier="No task benefit in real user research", next_validation="Independent behavioral study", status="Hypothesized")


def test_risk_independent_from_score(project):
    tables = read_tables(project)
    r = opportunity()
    r["hard_gates"]["privacy_safety"] = "Fail"
    r["status"] = "Shortlisted"
    tables["opportunities"] = [r]
    with pytest.raises(MDPError, match="Hard Fail"):
        validate(project, tables)
    assert opportunity_score(WEIGHTS, r["scores"])["max"] == 77


def test_opportunity_export(project):
    tables = read_tables(project)
    tables["opportunities"] = [opportunity()]
    out = export(project, tables, "opportunities")
    wb = load_workbook(out["path"])
    assert len(wb.sheetnames) == 4
    row = list(wb["机会评估"].values)[1]
    assert row[3:7] == (61, 77, 80, "未知")


def test_empty_experiment_rejected(project):
    tables = read_tables(project)
    tables["experiments"] = [dict(id="EXP-DEMO", version=1, hypothesis_refs=[ref("HYP-DEMO")], method="PoC", sample="none",
                                 pre_registered_at=DATE, success_criteria="accuracy >90%", failure_criteria="accuracy <70%", resource_limit="0", stop_conditions="budget",
                                 authorization_ref=None, status="completed", observations=[], evidence_refs=[], outcome="supported", limitations="no actual experiment")]
    with pytest.raises(MDPError, match="observations"):
        validate(project, tables)


@pytest.mark.parametrize("text", ["=1+1", "+SUM(A1)", "-cmd", "@evil", "  =SUM(A1)"])
def test_formula_injection(text):
    assert cell(text).startswith("'")


def test_actual_excel_formula_safety(project):
    tables = read_tables(project)
    tables["claims"][0]["statement"] = "=HYPERLINK(\"bad\")"
    out = export(project, tables, "competitors")
    wb = load_workbook(out["path"])
    c = wb["竞争优势与启发"].cell(2, 3)
    assert c.data_type == "s" and c.value.startswith("'")


def test_revision_and_stale_fact(project):
    tables = read_tables(project)
    state = load_state(project)
    result = tables["results"][0]
    result.update(quality="passed", reviewer="synthetic fixture review", reviewed_at=DATE)
    state["nodes"]["stage-04"].update(status="completed", output_hash=signature(project, tables, "stage-04"), config_hash=digest(config(project)))
    f = deepcopy(tables["facts"][4])
    f.update(version=2, value="Official claim updated")
    tables["facts"].append(f)
    state = refresh(project, state, tables)
    assert state["nodes"]["stage-04"]["status"] == "stale"


def test_stale_propagation(tmp_path):
    project = create(tmp_path / "full", workflow="full-research")
    tables = read_tables(project)
    state = load_state(project)
    for name, node in state["nodes"].items():
        node.update(status="completed", config_hash=digest(config(project)),
                    output_hash=signature(project, tables, name))
        if name.startswith("gate-"):
            node["status"] = "pending"
    state["nodes"]["stage-03"]["output_hash"] = "changed"
    state = refresh(project, state, tables)
    assert state["nodes"]["stage-04"]["status"] == "stale"
    assert state["nodes"]["stage-05"]["status"] == "stale"
    assert state["nodes"]["stage-06"]["status"] == "stale"


def approval_setup(tmp_path):
    p = create(tmp_path / "validation", workflow="product-validation")
    tables = read_tables(p)
    state = load_state(p)
    for name in ["stage-07", "stage-08"]:
        state["nodes"][name].update(status="completed", output_hash=signature(p, tables, name), config_hash=digest(config(p)))
    decision = dict(id="DEC-DEMO", version=1, gate="gate-01", decision="Go", approved_by="SYNTHETIC HUMAN FIXTURE",
                    approved_at=DATE, conditions=[], snapshot_hash=gate_snapshot(p, state, tables, "gate-01"),
                    authorization_ref="SYNTHETIC ONLY—not a real approval", resource_limit="Synthetic budget zero", review_at="2026-12-01",
                    evidence_refs=[], rationale="Fixture only")
    return p, tables, state, decision


def test_stale_approval_rejected(tmp_path):
    p, tables, state, d = approval_setup(tmp_path)
    d["snapshot_hash"] = "old"
    with pytest.raises(MDPError, match="different snapshot"):
        import_approval(p, d, state, tables)


def test_hard_fail_approval_rejected(tmp_path):
    p, tables, state, d = approval_setup(tmp_path)
    r = opportunity()
    r["hard_gates"]["privacy_safety"] = "Fail"
    tables["opportunities"] = [r]
    d["snapshot_hash"] = gate_snapshot(p, state, tables, "gate-01")
    with pytest.raises(MDPError, match="hard Fail"):
        import_approval(p, d, state, tables)


def test_unknown_risk_requires_conditional(tmp_path):
    p, tables, state, d = approval_setup(tmp_path)
    tables["opportunities"] = [opportunity()]
    d["snapshot_hash"] = gate_snapshot(p, state, tables, "gate-01")
    with pytest.raises(MDPError, match="Unresolved risks"):
        import_approval(p, d, state, tables)
    d.update(decision="Conditional Go", conditions=["Validate demand before spending"])
    updated = import_approval(p, d, state, tables)
    assert updated["nodes"]["gate-01"]["status"] == "completed"


def test_feedback_limit(project):
    file = project / "feedback.json"
    write_json(file, dict(id="TASK-FEEDBACK", from_stage="stage-04", to_stage="stage-05", message="Research substitute", round=3, status="pending"))
    result = execute(argparse.Namespace(command="feedback", project=project, file=file, expected_revision=2))
    assert result["state"]["feedback"][0]["status"] == "unresolved"


def test_journal_recovery(project):
    old = (project / "state.json").read_text(encoding="utf-8")
    from mdp_core.storage import TABLES
    journal = {p: safe(project, p).read_text(encoding="utf-8") for p in [*TABLES.values(), "state.json"]}
    write_json(project / ".transaction.json", journal)
    atomic_text(project / "state.json", "broken")
    with pytest.raises(MDPError, match="interrupted"):
        read_tables(project)
    result = execute(argparse.Namespace(command="recover", project=project))
    assert result["recovered"] and (project / "state.json").read_text(encoding="utf-8") == old


def test_isolated_package(tmp_path, project):
    source = Path(__file__).resolve().parents[1] / "skills/competitor-research"
    package = tmp_path / "isolated"
    shutil.copytree(source, package)
    result = subprocess.run([sys.executable, str(package / "scripts/mdp.py"), "validate", "--project", str(project)],
                            cwd=tmp_path, capture_output=True, text=True, encoding="utf-8")
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["ok"]


def test_cli_structured_error(tmp_path):
    script = Path(__file__).resolve().parents[1] / "src/shared/scripts/mdp.py"
    result = subprocess.run([sys.executable, str(script), "validate", "--project", str(tmp_path / "missing")], capture_output=True, text=True, encoding="utf-8")
    assert result.returncode == 2
    assert json.loads(result.stderr)["error_code"] == "project_missing"


def test_all_schemas_valid():
    from jsonschema import Draft202012Validator
    for f in (RESOURCES / "schemas").glob("*.schema.json"):
        Draft202012Validator.check_schema(read_json(f))


def test_all_workflows_acyclic():
    for path in (RESOURCES / "workflows").glob("*.yaml"):
        nodes = yaml.safe_load(path.read_text(encoding="utf-8"))["nodes"]
        seen = set()
        while len(seen) < len(nodes):
            newly = {n for n, spec in nodes.items() if set(spec["depends_on"]) <= seen} - seen
            assert newly, path
            seen |= newly


def test_frontmatter_and_build_path_guards(tmp_path):
    from build_skills import contained
    with pytest.raises(ValueError):
        contained(tmp_path, "../escape")
    with pytest.raises(ValueError):
        contained(tmp_path, "/absolute")


def test_user_prose_not_overwritten(project):
    file = project / "deliverables/stage-04/products/PROD-DEMO1.md"
    original = file.read_text(encoding="utf-8") + "\nHuman additions\n"
    file.write_text(original, encoding="utf-8")
    with pytest.raises(MDPError, match="manually edited"):
        render(project, read_tables(project), "stage-04")
    assert file.read_text(encoding="utf-8") == original


def test_workbook_edits_not_overwritten(project):
    file = project / "deliverables/competitors.xlsx"
    wb = load_workbook(file)
    wb.active["A1"] = "Human edit"
    wb.save(file)
    with pytest.raises(MDPError, match="manually edited"):
        export(project, read_tables(project), "competitors")


def test_raw_evidence_edit_invalidates_signature(project):
    tables = read_tables(project)
    first = signature(project, tables, "stage-04")
    atomic_text(project / "evidence/originals/synthetic.txt", "Changed original evidence")
    assert first != signature(project, tables, "stage-04")


def test_stage9_without_actual_experiment(tmp_path):
    p = create(tmp_path / "validation", workflow="product-validation")
    tables = read_tables(p)
    result = deepcopy(tables["results"][0])
    result.update(id="RESULT-MVP", stage="stage-09", quality="passed", reviewer="Synthetic review", reviewed_at=DATE,
                  sections=read_json(RESOURCES / "schemas/stage-contracts.json")["stage-09"])
    tables["results"].append(result)
    with pytest.raises(MDPError, match="experiments"):
        validate(p, tables, "stage-09")


def test_unknown_p0_fields_are_explicit(project):
    tables = read_tables(project)
    row = deepcopy(tables["results"][0])
    row.update(quality="passed", reviewer="Synthetic review", reviewed_at=DATE)
    tables["results"] = [row]
    assert validate(project, tables, "stage-04")["ok"]
    tables["facts"] = [r for r in tables["facts"] if r["field_id"] != "base.company"]
    # The result must stop referencing deliberately removed revisions.
    row["output_refs"] = [r for r in row["output_refs"] if "MISSING" not in r["id"]]
    with pytest.raises(MDPError, match="P0"):
        validate(project, tables, "stage-04")


def test_blocked_requires_reason(project):
    with pytest.raises(MDPError, match="reason"):
        transition(project, "stage-04", "blocked", 2, read_tables(project))
    state = transition(project, "stage-04", "blocked", 2, read_tables(project), "Missing private evidence")
    assert ready(project, state, read_tables(project))["ready"] == []


def test_stage4_can_complete_with_reviewed_unknowns(project):
    tables = read_tables(project)
    row = deepcopy(tables["results"][0])
    row.update(version=2, quality="passed", reviewer="Synthetic fixture review", reviewed_at=DATE)
    write_json(project / "staging/TASK-REVIEW/batch.json", dict(task_id="TASK-REVIEW", expected_revision=2, tables=dict(results=[row])))
    merge(project, "TASK-REVIEW")
    tables = read_tables(project)
    state = transition(project, "stage-04", "running", 3, tables)
    write_json(project / "state.json", state)
    state = transition(project, "stage-04", "completed", 4, tables)
    assert state["nodes"]["stage-04"]["status"] == "completed"
