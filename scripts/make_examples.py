"""Create synthetic offline examples using the same public CLI/core contracts."""
import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src/shared/scripts"))
from mdp_core.commands import initialize, merge  # noqa: E402
from mdp_core.reporting import export, render  # noqa: E402
from mdp_core.scoring import WEIGHTS  # noqa: E402
from mdp_core.storage import atomic_text, read_tables, safe, write_json  # noqa: E402
from mdp_core.validation import RESOURCES  # noqa: E402
from mdp_core.validation import dictionary  # noqa: E402

DATE = "2026-11-30T00:00:00Z"


def ref(id, version=1):
    return dict(id=id, version=version)


def configuration(workflow="competitor-only", name="SYNTHETIC AI wearable"):
    return dict(schema_version="1.0", project_id="MDP-SYNTHETIC", name=name,
                objective="SYNTHETIC FIXTURE ONLY — compare hypothetical products, not real market evidence",
                locale="zh-CN", geography="US", as_of="2026-11-30", workflow=workflow, depth="standard",
                extensions=["hardware", "software", "ai", "wearable", "agent", "subscription"],
                limits=dict(max_products=8, max_feedback_rounds=2, max_retries=2, max_sources_per_product=20),
                opportunity_weights=WEIGHTS, outputs=["markdown", "json", "xlsx"], thresholds={}, approval_owners=[])


def fixture_tables():
    entities = [dict(id=f"PROD-DEMO{i}", version=1, type="product", name=name,
                     attributes=dict(synthetic=True), evidence_refs=[])
                for i, name in [(1, "Synthetic wearable A"), (2, "Synthetic wearable B")]]
    evidence = [dict(id=f"EVD-DEMO{i}", version=1, source_type="provided_fixture",
                     title=f"Synthetic source {i}", publisher="Demo only", url=None,
                     local_path="evidence/originals/synthetic.txt", locator=f"line {i}", excerpt=excerpt,
                     published_at=None, collected_at=DATE, access="public_fixture", origin_group=f"demo-origin-{1 if i == 4 else i}")
                for i, excerpt in [(1, "A list price USD99; official claim: long-term memory"),
                                   (2, "A reseller list price USD129, same date and region; unresolved"),
                                   (3, "B list price USD149"), (4, "Repost of A official claim")]]
    def fact(id, product, field, value, refs, status="confirmed", **kwargs):
        return dict(id=id, version=1, entity_id=product, field_id=field, value=value,
                    unit="currency" if field in {"base.pricing.hardware_price", "base.revenue"} else None,
                    currency="USD" if field in {"base.pricing.hardware_price", "base.revenue"} else None,
                    region="US", period="2026-11-30", product_version="v1", observed_at="2026-11-30",
                    status=status, evidence_refs=[ref(e) for e in refs], updated_at=DATE, **kwargs)
    facts = [fact("FACT-A1", "PROD-DEMO1", "base.pricing.hardware_price", 99, ["EVD-DEMO1"]),
             fact("FACT-A2", "PROD-DEMO1", "base.pricing.hardware_price", 129, ["EVD-DEMO2"]),
             fact("FACT-A-CONFLICT", "PROD-DEMO1", "base.pricing.hardware_price", None, [], "conflicting",
                  candidate_fact_refs=[ref("FACT-A1"), ref("FACT-A2")], adjudication="unresolved"),
             fact("FACT-A-REV", "PROD-DEMO1", "base.revenue", None, [], "not_disclosed"),
             fact("FACT-A-MEM", "PROD-DEMO1", "agent.memory", "Officially claimed; performance untested", ["EVD-DEMO1"]),
             fact("FACT-B1", "PROD-DEMO2", "base.pricing.hardware_price", 149, ["EVD-DEMO3"]),
             fact("FACT-B-REV", "PROD-DEMO2", "base.revenue", None, [], "unknown")]
    claims = [dict(id="CLM-MEMORY", version=1, statement="[SYNTHETIC] A's vendor claims memory; no observed accuracy or demand validation.",
                   kind="source", fact_refs=[ref("FACT-A-MEM")],
                   support=[dict(evidence_id="EVD-DEMO1", version=1, grade="E2", reason="Supports only that the vendor makes the claim.")],
                   counterevidence=[], scope="PROD-DEMO1, US v1, synthetic fixture only",
                   limitations="Promotional source; independent testing absent.",
                   falsifier="An authentic fixture revision retracts the official claim; performance requires separate experiments.", status="supported")]
    hypotheses = [dict(id="HYP-DEMO", version=1, statement="[SYNTHETIC hypothesis] Memory might reduce retrieval effort for a defined user segment.",
                       category="desirability", importance=5, uncertainty=5, concept_refs=[], evidence_refs=[],
                       success_criteria="Pre-register task benefit threshold and sampling before execution.",
                       failure_criteria="No measurable task benefit in the defined sample.", experiment_refs=[], status="pending")]
    fields = dictionary(configuration()["extensions"])
    for product in entities:
        present = {f["field_id"] for f in facts if f["entity_id"] == product["id"]}
        for index, (field_id, field) in enumerate(fields.items()):
            if field["priority"] == "P0" and field_id not in present and field_id not in {"base.market_size", "base.growth_rate"}:
                facts.append(fact(f"FACT-MISSING-{product['id']}-{index}", product["id"], field_id, None, [], "unknown"))
    return dict(entities=entities, evidence=evidence, facts=facts, claims=claims, hypotheses=hypotheses)


def create(destination, config_name="wearable", workflow="competitor-only"):
    cfg = configuration(workflow, f"SYNTHETIC {config_name}")
    config_file = destination.parent / f"{destination.name}-config.yaml"
    config_file.parent.mkdir(parents=True, exist_ok=True)
    config_file.write_text(yaml.safe_dump(cfg, allow_unicode=True, sort_keys=False), encoding="utf-8")
    initialize(destination, config_file)
    config_file.unlink()
    atomic_text(safe(destination, "evidence/originals/synthetic.txt"),
                "A list price USD99; vendor claims memory\nA other list price USD129\nB price USD149\nRepost of line1\nSYNTHETIC ONLY\n")
    tables = fixture_tables()
    if config_name == "saas":
        for r in tables["entities"]:
            r["name"] = r["name"].replace("wearable", "SaaS")
        for r in tables["facts"]:
            if r["field_id"] == "base.pricing.hardware_price":
                r["field_id"] = "base.pricing.service_price"
                r["period"] = "Monthly subscription, 2026-11-30"
            elif r["field_id"] == "base.pricing.service_price":
                r["field_id"] = "base.pricing.hardware_price"
                r["status"] = "not_applicable"
    batch = dict(task_id="TASK-DEMO", expected_revision=0, tables=tables)
    write_json(safe(destination, "staging/TASK-DEMO/batch.json"), batch)
    merge(destination, "TASK-DEMO")
    tables = read_tables(destination)
    render(destination, tables, "stage-04")
    export(destination, tables, "competitors")
    sections = json.loads((RESOURCES / "schemas/stage-contracts.json").read_text(encoding="utf-8"))["stage-04"]
    # Example is deliberately partial: no researcher has completed semantic review.
    result = dict(id="RESULT-DEMO", version=1, stage="stage-04", input_refs=[],
                  output_refs=[ref(r["id"]) for rows in tables.values() for r in rows], sections=sections,
                  artifacts=["deliverables/stage-04/synthesis.md"], quality="partial", provisional=True,
                  limitations="Synthetic demonstration; not source truth or real market research.", reviewer=None, reviewed_at=None)
    write_json(safe(destination, "staging/TASK-RESULT/batch.json"),
               dict(task_id="TASK-RESULT", expected_revision=1, tables=dict(results=[result])))
    merge(destination, "TASK-RESULT")
    return destination


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--destination", type=Path, required=True)
    parser.add_argument("--kind", choices=["wearable", "saas"], default="wearable")
    args = parser.parse_args()
    print(create(args.destination, args.kind))
