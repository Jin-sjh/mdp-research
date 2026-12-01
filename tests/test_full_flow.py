"""Offline synthetic execution, including simulated approvals; never real authorization."""
from copy import deepcopy

from make_examples import DATE, configuration, fixture_tables, ref
from mdp_core.commands import initialize, merge
from mdp_core.storage import atomic_text, read_tables, safe, write_json
from mdp_core.validation import RESOURCES, config
from mdp_core.workflow import gate_snapshot, import_approval, load_state, ready, transition
from test_core import opportunity


def test_nine_stages_two_synthetic_gates(tmp_path):
    import json

    import yaml
    project = tmp_path / "full-synthetic-flow"
    cfg = configuration("full-research")
    config_path = tmp_path / "config.yaml"
    config_path.write_text(yaml.safe_dump(cfg), encoding="utf-8")
    initialize(project, config_path)
    atomic_text(project / "evidence/originals/synthetic.txt", "SYNTHETIC data, not real product/user/approval evidence")
    contracts = json.loads((RESOURCES / "schemas/stage-contracts.json").read_text(encoding="utf-8"))

    def finish(stage, new_tables):
        tables = read_tables(project)
        state = load_state(project)
        write_json(project / "state.json", transition(project, stage, "running", state["revision"], tables))
        artifact = f"deliverables/{stage}/synthetic-review.md"
        atomic_text(safe(project, artifact), "SYNTHETIC fixture review; no real research or authorization.\n")
        outputs = [ref(r["id"], r["version"]) for rows in new_tables.values() for r in rows]
        result = dict(id=f"RESULT-{stage}", version=1, stage=stage, input_refs=[], output_refs=outputs,
                      sections=contracts[stage], artifacts=[artifact], quality="passed", provisional=True,
                      limitations="Synthetic state-machine demonstration only", reviewer="SYNTHETIC TEST FIXTURE",
                      reviewed_at=DATE)
        new_tables = deepcopy(new_tables)
        new_tables.setdefault("results", []).append(result)
        task = f"TASK-{stage}"
        write_json(project / f"staging/{task}/batch.json", dict(task_id=task,
                   expected_revision=load_state(project)["revision"], tables=new_tables))
        merge(project, task)
        state = load_state(project)
        write_json(project / "state.json", transition(project, stage, "completed", state["revision"], read_tables(project)))

    for stage, kind, id in [("stage-01", "industry", "IND-SYN"), ("stage-02", "industry", "IND-MACRO"), ("stage-03", "segment", "SEG-SYN")]:
        finish(stage, dict(entities=[dict(id=id, version=1, type=kind, name="Synthetic scope", attributes={}, evidence_refs=[])]))
    finish("stage-04", fixture_tables())
    req = dict(id="REQ-SYN", version=1, user_segment="Synthetic user", scenario_refs=[],
               raw_expression="Synthetic task difficulty, not an interview", jtbd="Find notes", pain="Retrieval time",
               frequency="Unknown", intensity="Unknown", current_solution="Phone", payment_behavior=None,
               sampling="Synthetic fixture only", status="pending", scope="Synthetic", limitations="Not real behavior",
               evidence_refs=[ref("EVD-DEMO1")], hypothesis_refs=[ref("HYP-DEMO")])
    finish("stage-05", dict(requirements=[req]))
    opp = opportunity()
    opp.update(requirement_refs=[ref("REQ-SYN")], hard_gates=dict.fromkeys(opp["hard_gates"], "Pass"))
    finish("stage-06", dict(opportunities=[opp]))
    concept = dict(id="CON-SYN", version=1, name="Synthetic concept", opportunity_refs=[ref("OPP-DEMO")],
                   requirement_refs=[ref("REQ-SYN")], icp="Synthetic ICP", jtbd="Find notes", value_proposition="Test retrieval",
                   form="Software first", core_features=["Retrieval"], excluded_features=["New hardware"],
                   alternatives=["Phone search"], differentiation="Hypothetical only", hypothesis_refs=[ref("HYP-DEMO")], evidence_refs=[])
    finish("stage-07", dict(concepts=[concept]))
    claim = dict(id="CLM-FEASIBILITY", version=1, statement="Synthetic feasibility hypothesis only", kind="speculative",
                 fact_refs=[], support=[], counterevidence=[], scope="Synthetic", limitations="No real PoC",
                 falsifier="A real PoC fails targets", status="inconclusive")
    finish("stage-08", dict(claims=[claim]))

    def synthetic_decision(gate, id):
        state = load_state(project)
        tables = read_tables(project)
        d = dict(id=id, version=1, gate=gate, decision="Go", approved_by="SYNTHETIC HUMAN FIXTURE",
                 approved_at=DATE, conditions=[], snapshot_hash=gate_snapshot(project, state, tables, gate),
                 authorization_ref="SYNTHETIC TEST—not a real approval", resource_limit="Synthetic zero-resource budget",
                 review_at="2026-12-01", evidence_refs=[], rationale="Offline state-machine test only")
        write_json(project / "state.json", import_approval(project, d, state, tables))
    synthetic_decision("gate-01", "DEC-SYN-G1")
    exp = dict(id="EXP-SYN", version=1, hypothesis_refs=[ref("HYP-DEMO")], method="Synthetic trace", sample="Fixture only",
               pre_registered_at=DATE, success_criteria="Fixture check", failure_criteria="Fixture mismatch",
               resource_limit="0 synthetic", stop_conditions="No real execution", authorization_ref="DEC-SYN-G1",
               status="completed", observations=["SYNTHETIC observation only"], evidence_refs=[ref("EVD-DEMO1")],
               outcome="inconclusive", limitations="Not a real experiment; no PMF inference")
    finish("stage-09", dict(experiments=[exp]))
    synthetic_decision("gate-02", "DEC-SYN-G2")
    status = ready(project, load_state(project), read_tables(project))
    assert all(n["status"] == "completed" for n in status["state"]["nodes"].values())
    assert status["ready"] == [] and config(project)["workflow"] == "full-research"
