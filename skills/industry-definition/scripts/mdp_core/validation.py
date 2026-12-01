import json
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

from .scoring import opportunity_score
from .storage import MDPError, latest, read_tables, safe

RESOURCES = Path(__file__).resolve().parents[2] / "assets"
SCHEMA_TABLE = dict(entities="entity", evidence="evidence", facts="fact", relations="relation",
                    requirements="requirement", opportunities="opportunity", concepts="concept",
                    hypotheses="hypothesis", experiments="experiment", claims="claim",
                    results="stage-result", tasks="task")


def check(kind, obj):
    schema = json.loads((RESOURCES / "schemas" / f"{kind}.schema.json").read_text(encoding="utf-8"))
    errors = sorted(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(obj),
                    key=lambda e: str(list(e.path)))
    if errors:
        e = errors[0]
        raise MDPError("schema", e.message, f"{kind}/{'/'.join(map(str, e.path))}")


def dictionary(extensions):
    root = RESOURCES / "field-dictionary"
    if len(set(extensions)) != len(extensions):
        raise MDPError("extensions", "Duplicate extension names.")
    out = {}
    for name in ["base", *extensions]:
        p = root / f"{name}.json"
        if name not in {"base", "hardware", "software", "ai", "wearable", "agent", "subscription"}:
            raise MDPError("extensions", "Unknown extension.", name)
        for field in json.loads(p.read_text(encoding="utf-8")):
            if field["field_id"] in out:
                raise MDPError("field_conflict", "Duplicate field definition.", field["field_id"])
            out[field["field_id"]] = field
    return out


def config(project):
    obj = yaml.safe_load(safe(project, "project.yaml").read_text(encoding="utf-8"))
    check("project", obj)
    dictionary(obj["extensions"])
    opportunity_score(obj["opportunity_weights"], dict.fromkeys(obj["opportunity_weights"]))
    return obj


def validate(project, tables=None, stage=None):
    cfg = config(project)
    tables = tables if tables is not None else read_tables(project)
    fields = dictionary(cfg["extensions"])
    versions = {}
    ids = {}
    for table, rows in tables.items():
        for row in rows:
            check(SCHEMA_TABLE[table], row)
            key = (row["id"], row["version"])
            if key in versions:
                raise MDPError("duplicate_revision", "Duplicate ID+version.", key)
            versions[key] = row
            if row["id"] in ids and ids[row["id"]] != table:
                raise MDPError("id_collision", "ID used in different tables.", row["id"])
            ids[row["id"]] = table
    products = [r for r in latest(tables["entities"]) if r["type"] == "product"]
    if len(products) > cfg["limits"]["max_products"]:
        raise MDPError("product_budget", "Product count exceeds the configured research budget.")
    for product in products:
        sources = {r["id"] for f in latest(tables["facts"]) if f["entity_id"] == product["id"]
                   for r in f["evidence_refs"]}
        if len(sources) > cfg["limits"]["max_sources_per_product"]:
            raise MDPError("source_budget", "Source count exceeds the per-product budget.", product["id"])

    def ref(r, table=None):
        if (r["id"], r["version"]) not in versions:
            raise MDPError("reference", "Missing exact reference version.", r)
        if table and ids.get(r["id"]) != table:
            raise MDPError("reference_type", f"Expected reference to {table}.", r)

    for table, rows in tables.items():
        for row in rows:
            for key, value in row.items():
                if key.endswith("_refs"):
                    for r in value:
                        ref(r)
            for r in row.get("evidence_refs", []):
                ref(r, "evidence")
            for r in row.get("fact_refs", []):
                ref(r, "facts")
            if "entity_id" in row and ids.get(row["entity_id"]) != "entities":
                raise MDPError("entity_ref", "Missing entity.", row["id"])
            if table == "evidence":
                if not row["url"] and not row["local_path"]:
                    raise MDPError("source_location", "Provide URL or controlled local path.", row["id"])
                if row["local_path"]:
                    p = safe(project, row["local_path"])
                    if not p.is_file():
                        raise MDPError("source_missing", "Local evidence file is absent.", p)
            if table == "facts":
                field = fields.get(row["field_id"])
                if field is None:
                    raise MDPError("unknown_field", "Field not selected in project dictionary.", row["field_id"])
                status = row["status"]
                if status in {"confirmed", "estimated"}:
                    if row["value"] is None or not row["evidence_refs"]:
                        raise MDPError("unsupported_fact", "Known facts require value and evidence.", row["id"])
                    value = row["value"]
                    typ = field["value_type"]
                    if typ == "number" and (type(value) not in {int, float}):
                        raise MDPError("field_type", "Expected numeric value.", row["id"])
                    if typ == "string" and not isinstance(value, str):
                        raise MDPError("field_type", "Expected text value.", row["id"])
                    if typ == "array" and not isinstance(value, list):
                        raise MDPError("field_type", "Expected array value.", row["id"])
                    if not row["region"] or not row["product_version"] or not row["observed_at"]:
                        raise MDPError("scope", "Known facts require region, version and observation date.")
                    if type(value) in {int, float} and (not row["unit"] or not row["period"]):
                        raise MDPError("metric_scope", "Numeric values require unit and period/date.")
                    if field["unit"] == "currency" and not row["currency"]:
                        raise MDPError("currency", "Monetary facts require currency.")
                    if status == "estimated" and not row.get("estimation_method"):
                        raise MDPError("estimate_method", "Estimated facts require a method.")
                elif row["value"] is not None:
                    raise MDPError("missing_value", "Missing/conflicting/N/A values must be null.", row["id"])
                if status == "conflicting" and len(row.get("candidate_fact_refs", [])) < 2:
                    raise MDPError("conflict_candidates", "Preserve at least two conflict candidates.")
            if table == "claims":
                for direction in ["support", "counterevidence"]:
                    for r in row[direction]:
                        ref(dict(id=r["evidence_id"], version=r["version"]), "evidence")
                if row["kind"] in {"source", "measured"} and not row["support"]:
                    raise MDPError("claim_support", "Source/measured claim requires direct evidence.")
                if row["kind"] == "inferred" and not (row["support"] or row["fact_refs"]):
                    raise MDPError("inference_basis", "Inference needs an explicit evidence/fact basis.")
                if row["kind"] == "speculative" and row["status"] == "supported":
                    raise MDPError("hypothesis_as_fact", "Speculation cannot be a supported conclusion.")
            if table == "experiments" and row["status"] == "completed":
                if not row["observations"] or not row["evidence_refs"] or not row["authorization_ref"]:
                    raise MDPError("unobserved_experiment", "Completed experiments need observations, evidence and authorization.")
            if table == "requirements" and row["status"] == "validated" and not row["evidence_refs"]:
                raise MDPError("unvalidated_demand", "Validated requirements need scoped real evidence.")
            if table == "hypotheses" and row["status"] in {"supported", "refuted"} and not row["evidence_refs"]:
                raise MDPError("hypothesis_evidence", "Evaluated hypotheses require evidence.")
            if table == "opportunities":
                opportunity_score(cfg["opportunity_weights"], row["scores"])
                for dimension, score in row["scores"].items():
                    if score is not None and not row["score_basis"].get(dimension):
                        raise MDPError("score_basis", "Every known score needs analysis/evidence basis.", dimension)
                if "Fail" in row["hard_gates"].values() and row["status"] in {"Shortlisted", "Validating", "Approved"}:
                    raise MDPError("hard_gate", "Hard Fail blocks opportunity advancement.")
            if table == "relations":
                ref(row["from_ref"])
                ref(row["to_ref"])
    if stage:
        results = [r for r in latest(tables["results"]) if r["stage"] == stage]
        if len(results) != 1:
            raise MDPError("stage_result", "Require exactly one current stage result.", stage)
        result = results[0]
        if result["quality"] != "passed" or not result["output_refs"]:
            raise MDPError("quality_gate", "Stage must have outputs and passed quality checks.", stage)
        for path in result["artifacts"]:
            if not safe(project, path).is_file():
                raise MDPError("artifact_missing", "Expected deliverable is missing.", path)
        expected = json.loads((RESOURCES / "schemas" / "stage-contracts.json").read_text(encoding="utf-8"))[stage]
        if set(expected) - set(result["sections"]):
            raise MDPError("stage_sections", "Missing required stage sections.", stage)
        if not result["reviewer"] or not result["reviewed_at"]:
            raise MDPError("stage_review", "Record factual/semantic review separately from structure checks.")
        if not result["artifacts"]:
            raise MDPError("stage_artifacts", "Completion requires reviewable deliverables.")
        needed = {"stage-04": "entities", "stage-05": "requirements", "stage-06": "opportunities",
                  "stage-07": "concepts", "stage-08": "concepts", "stage-09": "experiments"}
        if stage in needed and not tables[needed[stage]]:
            raise MDPError("stage_records", f"Completion requires {needed[stage]} records.")
        if stage == "stage-09" and not any(r["status"] == "completed" for r in latest(tables["experiments"])):
            raise MDPError("unobserved_stage", "MVP completion requires at least one actual completed experiment.")
        if stage == "stage-04":
            products = [r for r in latest(tables["entities"]) if r["type"] == "product"]
            if not products:
                raise MDPError("product_missing", "Competitor completion requires product entities.")
            for product in products:
                present = {f["field_id"] for f in latest(tables["facts"]) if f["entity_id"] == product["id"]}
                required = {k for k, f in fields.items() if f["priority"] == "P0" and k not in {"base.market_size", "base.growth_rate"}}
                if required - present:
                    raise MDPError("p0_missing", "Retain every applicable P0 field, using explicit unknown/N/A statuses.", sorted(required - present))
            scoped = {}
            current_facts = latest(tables["facts"])
            for fact in current_facts:
                key = tuple(fact[k] for k in ["entity_id", "field_id", "region", "period", "product_version", "unit", "currency"])
                scoped.setdefault(key, []).append(fact)
            for key, candidates in scoped.items():
                known = [f for f in candidates if f["status"] in {"confirmed", "estimated"}]
                if len({json.dumps(f["value"], sort_keys=True) for f in known}) > 1:
                    refs = {(f["id"], f["version"]) for f in known}
                    if not any(f["status"] == "conflicting" and refs <= {(r["id"], r["version"]) for r in f.get("candidate_fact_refs", [])} for f in candidates):
                        raise MDPError("unrecorded_conflict", "Record scoped contradictory candidates explicitly before completion.", key)
    return dict(ok=True, records=sum(map(len, tables.values())),
                scope="structure/references/semantics only; source truth needs review")
