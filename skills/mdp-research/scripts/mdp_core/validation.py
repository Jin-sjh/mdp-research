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
EXTENSIONS = {"hardware", "software", "ai", "wearable", "agent", "subscription"}
# Market-level fields are not required per product.
NOT_PER_PRODUCT = {"base.market_size", "base.growth_rate"}
MAX_PROBLEMS = 50
_SCHEMAS = {}


def _validator(kind):
    if kind not in _SCHEMAS:
        schema = json.loads((RESOURCES / "schemas" / f"{kind}.schema.json").read_text(encoding="utf-8"))
        _SCHEMAS[kind] = Draft202012Validator(schema, format_checker=FormatChecker())
    return _SCHEMAS[kind]


def schema_errors(kind, obj):
    return sorted(_validator(kind).iter_errors(obj), key=lambda e: str(list(e.path)))


def check(kind, obj):
    errors = schema_errors(kind, obj)
    if errors:
        e = errors[0]
        raise MDPError("schema", e.message, f"{kind}/{'/'.join(map(str, e.path))}",
                       f"Fix the {kind} record against assets/schemas/{kind}.schema.json.",
                       problems=[dict(field="/".join(map(str, x.path)), message=x.message) for x in errors[:MAX_PROBLEMS]])


def dictionary(extensions):
    root = RESOURCES / "field-dictionary"
    if len(set(extensions)) != len(extensions):
        raise MDPError("extensions", "Duplicate extension names.")
    out = {}
    for name in ["base", *extensions]:
        p = root / f"{name}.json"
        if name != "base" and name not in EXTENSIONS:
            raise MDPError("extensions", "Unknown extension.", name, f"Use any of: {', '.join(sorted(EXTENSIONS))}.")
        for field in json.loads(p.read_text(encoding="utf-8")):
            if field["field_id"] in out:
                raise MDPError("field_conflict", "Duplicate field definition.", field["field_id"])
            out[field["field_id"]] = field
    return out


def check_config(obj):
    check("project", obj)
    dictionary(obj["extensions"])
    opportunity_score(obj["opportunity_weights"], dict.fromkeys(obj["opportunity_weights"]))
    return obj


def config(project):
    return check_config(yaml.safe_load(safe(project, "project.yaml").read_text(encoding="utf-8-sig")))


def product_extensions(product, cfg):
    """Extensions that apply to one product: attributes.extensions if given, else the project's."""
    declared = product.get("attributes", {}).get("extensions")
    if declared is None:
        return list(cfg["extensions"])
    if not isinstance(declared, list) or set(declared) - set(cfg["extensions"]):
        raise MDPError("product_extensions", "attributes.extensions must list extensions enabled in project.yaml.",
                       f"entities/{product['id']}", f"Enabled in this project: {cfg['extensions'] or 'none'}.")
    return declared


def required_fields(fields, product, cfg):
    """Required (P0) field ids for one product, limited to the extensions that apply to it."""
    applies = {"base", *product_extensions(product, cfg)}
    return {k for k, f in fields.items()
            if f["priority"] == "P0" and k not in NOT_PER_PRODUCT and f["applicability"] in applies}


def gaps(tables, cfg, fields=None):
    """Non-raising completeness report for products: missing required fields and unrecorded conflicts."""
    fields = fields or dictionary(cfg["extensions"])
    current = latest(tables["facts"])
    missing = {}
    for product in (r for r in latest(tables["entities"]) if r["type"] == "product"):
        present = {f["field_id"] for f in current if f["entity_id"] == product["id"]}
        lacking = sorted(required_fields(fields, product, cfg) - present)
        if lacking:
            missing[product["id"]] = lacking
    scoped = {}
    for fact in current:
        key = tuple(fact[k] for k in ["entity_id", "field_id", "region", "period", "product_version", "unit", "currency"])
        scoped.setdefault(key, []).append(fact)
    conflicts = []
    for key, candidates in scoped.items():
        known = [f for f in candidates if f["status"] in {"confirmed", "estimated"}]
        if len({json.dumps(f["value"], sort_keys=True) for f in known}) > 1:
            refs = {(f["id"], f["version"]) for f in known}
            if not any(f["status"] == "conflicting" and refs <= {(r["id"], r["version"]) for r in f.get("candidate_fact_refs", [])}
                       for f in candidates):
                conflicts.append(dict(entity_id=key[0], field_id=key[1], fact_ids=sorted(f["id"] for f in known)))
    return dict(missing_required=missing, unrecorded_conflicts=conflicts)


def budget_warnings(tables, cfg):
    warnings = []
    products = [r for r in latest(tables["entities"]) if r["type"] == "product"]
    if len(products) > cfg["limits"]["max_products"]:
        warnings.append(f"{len(products)} products exceed limits.max_products ({cfg['limits']['max_products']}).")
    for product in products:
        sources = {r["id"] for f in latest(tables["facts"]) if f["entity_id"] == product["id"]
                   for r in f["evidence_refs"]}
        if len(sources) > cfg["limits"]["max_sources_per_product"]:
            warnings.append(f"{product['id']} uses {len(sources)} sources, above limits.max_sources_per_product "
                            f"({cfg['limits']['max_sources_per_product']}).")
    return warnings


def _raise_all(found):
    """Raise the first problem's code and message, carrying every problem found."""
    table, row_id, first = found[0]
    problems = [dict(table=t, id=i, error_code=e.detail["error_code"], message=e.detail["message"],
                     path=e.detail["path"]) for t, i, e in found[:MAX_PROBLEMS]]
    more = f" (+{len(found) - 1} more; see problems)" if len(found) > 1 else ""
    raise MDPError(first.detail["error_code"], first.detail["message"] + more,
                   first.detail["path"] or f"{table}/{row_id}",
                   "Fix every item listed in problems, then retry. Each item names the table and record id.",
                   problems=problems)


def validate(project, tables=None, stage=None):
    cfg = config(project)
    tables = tables if tables is not None else read_tables(project)
    fields = dictionary(cfg["extensions"])

    # Pass 1: structure of every record, reported together.
    found = []
    for table, rows in tables.items():
        for index, row in enumerate(rows):
            label = row.get("id", f"row {index + 1}") if isinstance(row, dict) else f"row {index + 1}"
            for e in schema_errors(SCHEMA_TABLE[table], row):
                field = "/".join(map(str, e.path))
                found.append((table, label, MDPError("schema", e.message, f"{table}/{label}/{field}".rstrip("/"))))
    if found:
        _raise_all(found)

    versions = {}
    ids = {}
    for table, rows in tables.items():
        for row in rows:
            key = (row["id"], row["version"])
            if key in versions:
                found.append((table, row["id"], MDPError("duplicate_revision", "Duplicate ID+version.", f"{table}/{row['id']}@{row['version']}")))
            versions[key] = row
            if row["id"] in ids and ids[row["id"]] != table:
                found.append((table, row["id"], MDPError("id_collision", f"ID already used in table {ids[row['id']]}.", f"{table}/{row['id']}")))
            ids[row["id"]] = table
    if found:
        _raise_all(found)

    def ref(r, table=None):
        if (r["id"], r["version"]) not in versions:
            raise MDPError("reference", f"Missing exact reference version {r['id']}@{r['version']}.", r)
        if table and ids.get(r["id"]) != table:
            raise MDPError("reference_type", f"Expected reference to {table}; {r['id']} is not in that table.", r)

    def row_checks(table, row):
        for key, value in row.items():
            if key.endswith("_refs"):
                for r in value:
                    ref(r)
        for r in row.get("evidence_refs", []):
            ref(r, "evidence")
        for r in row.get("fact_refs", []):
            ref(r, "facts")
        if "entity_id" in row and ids.get(row["entity_id"]) != "entities":
            raise MDPError("entity_ref", f"Missing entity {row['entity_id']}.", row["id"])
        if table == "entities" and row["type"] == "product":
            product_extensions(row, cfg)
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
                raise MDPError("unknown_field", f"Field {row['field_id']} is not in the project dictionary.", row["field_id"],
                               "Use a field id from assets/field-dictionary for base or an enabled extension.")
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
                    raise MDPError("scope", "Known facts require region, version and observation date.", row["id"])
                if type(value) in {int, float} and (not row["unit"] or not row["period"]):
                    raise MDPError("metric_scope", "Numeric values require unit and period/date.", row["id"])
                if field["unit"] == "currency" and not row["currency"]:
                    raise MDPError("currency", "Monetary facts require currency.", row["id"])
                if status == "estimated" and not row.get("estimation_method"):
                    raise MDPError("estimate_method", "Estimated facts require a method.", row["id"])
            elif row["value"] is not None:
                raise MDPError("missing_value", "Missing/conflicting/N/A values must be null.", row["id"])
            if status == "conflicting" and len(row.get("candidate_fact_refs", [])) < 2:
                raise MDPError("conflict_candidates", "Preserve at least two conflict candidates.", row["id"])
        if table == "claims":
            for direction in ["support", "counterevidence"]:
                for r in row[direction]:
                    ref(dict(id=r["evidence_id"], version=r["version"]), "evidence")
            if row["kind"] in {"source", "measured"} and not row["support"]:
                raise MDPError("claim_support", "Source/measured claim requires direct evidence.", row["id"])
            if row["kind"] == "inferred" and not (row["support"] or row["fact_refs"]):
                raise MDPError("inference_basis", "Inference needs an explicit evidence/fact basis.", row["id"])
            if row["kind"] == "speculative" and row["status"] == "supported":
                raise MDPError("hypothesis_as_fact", "Speculation cannot be a supported conclusion.", row["id"])
        if table == "experiments" and row["status"] == "completed":
            if not row["observations"] or not row["evidence_refs"] or not row["authorization_ref"]:
                raise MDPError("unobserved_experiment", "Completed experiments need observations, evidence and authorization.", row["id"])
        if table == "requirements" and row["status"] == "validated" and not row["evidence_refs"]:
            raise MDPError("unvalidated_demand", "Validated requirements need scoped real evidence.", row["id"])
        if table == "hypotheses" and row["status"] in {"supported", "refuted"} and not row["evidence_refs"]:
            raise MDPError("hypothesis_evidence", "Evaluated hypotheses require evidence.", row["id"])
        if table == "opportunities":
            opportunity_score(cfg["opportunity_weights"], row["scores"])
            for dimension, score in row["scores"].items():
                if score is not None and not row["score_basis"].get(dimension):
                    raise MDPError("score_basis", "Every known score needs analysis/evidence basis.", dimension)
            if "Fail" in row["hard_gates"].values() and row["status"] in {"Shortlisted", "Validating", "Approved"}:
                raise MDPError("hard_gate", "Hard Fail blocks opportunity advancement.", row["id"])
        if table == "relations":
            ref(row["from_ref"])
            ref(row["to_ref"])

    # Pass 2: references and scope rules of every record, reported together.
    for table, rows in tables.items():
        for row in rows:
            try:
                row_checks(table, row)
            except MDPError as exc:
                found.append((table, row["id"], exc))
    if found:
        _raise_all(found)

    if stage:
        results = [r for r in latest(tables["results"]) if r["stage"] == stage]
        if len(results) != 1:
            raise MDPError("stage_result", f"Require exactly one current stage result; found {len(results)}.", stage,
                           "Merge one record in the results table for this stage (revise it with a higher version).")
        result = results[0]
        if result["quality"] != "passed" or not result["output_refs"]:
            raise MDPError("quality_gate", "Stage must have outputs and passed quality checks.", stage)
        for path in result["artifacts"]:
            if not safe(project, path).is_file():
                raise MDPError("artifact_missing", "Expected deliverable is missing.", path,
                               "Run render or export first, or correct the artifact path.")
        expected = json.loads((RESOURCES / "schemas" / "stage-contracts.json").read_text(encoding="utf-8"))[stage]
        if set(expected) - set(result["sections"]):
            raise MDPError("stage_sections", "Missing required stage sections.", stage,
                           f"sections must include: {', '.join(expected)}")
        if not result["reviewer"] or not result["reviewed_at"]:
            raise MDPError("stage_review", "Record factual/semantic review separately from structure checks.", stage,
                           "Fill reviewer and reviewed_at truthfully (a model review is recorded as a model review).")
        if not result["artifacts"]:
            raise MDPError("stage_artifacts", "Completion requires reviewable deliverables.", stage)
        needed = {"stage-04": "entities", "stage-05": "requirements", "stage-06": "opportunities",
                  "stage-07": "concepts", "stage-08": "concepts", "stage-09": "experiments"}
        if stage in needed and not tables[needed[stage]]:
            raise MDPError("stage_records", f"Completion requires {needed[stage]} records.", stage)
        if stage == "stage-09" and not any(r["status"] == "completed" for r in latest(tables["experiments"])):
            raise MDPError("unobserved_stage", "MVP completion requires at least one actual completed experiment.", stage)
        if stage == "stage-04":
            if not any(r["type"] == "product" for r in latest(tables["entities"])):
                raise MDPError("product_missing", "Competitor completion requires product entities.", stage)
            report = gaps(tables, cfg, fields)
            if report["missing_required"]:
                raise MDPError("p0_missing", "Retain every applicable P0 field, using explicit unknown/N/A statuses.",
                               sorted(report["missing_required"]),
                               "Run scaffold --fill-missing to generate unknown placeholders, or record the facts.",
                               problems=[dict(table="entities", id=k, missing_fields=v)
                                         for k, v in report["missing_required"].items()])
            if report["unrecorded_conflicts"]:
                raise MDPError("unrecorded_conflict", "Record scoped contradictory candidates explicitly before completion.",
                               report["unrecorded_conflicts"][0]["field_id"],
                               "Add a fact with status conflicting whose candidate_fact_refs lists both facts.",
                               problems=report["unrecorded_conflicts"])
    return dict(ok=True, records=sum(map(len, tables.values())), warnings=budget_warnings(tables, cfg),
                scope="structure/references/semantics only; source truth needs review")
