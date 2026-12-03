import hashlib
import json
import re

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from openpyxl import Workbook

from .scoring import opportunity_score
from .storage import MDPError, atomic_text, latest, now, read_json, safe, snapshot, write_json
from .validation import RESOURCES, config, dictionary, validate

KINDS = dict(measured="实测", source="来源", inferred="推导", speculative="推测")
PRODUCT_SECTIONS = ["产品概况", "企业背景", "用户需求", "产品设计", "技术方案", "优势与缺陷", "商业模式", "市场验证", "竞争壁垒", "产品启发", "参考资料"]
SYNTH_SECTIONS = ["研究概述", "竞品全景图谱", "企业与团队", "产品定位", "产品功能", "产品体验", "技术路线", "商业模式", "市场表现", "壁垒与成败", "可迁移能力", "结论与待验证假设"]
# Prose written by the researcher lives here and is merged into the generated report.
WIKI = {"stage-01": "scope.md", "stage-02": "industry-report.md", "stage-03": "segmentation.md",
        "stage-04": "competitor-profiles.md", "stage-05": "user-research.md",
        "stage-06": "opportunity-conclusions.md", "stage-07": "product-concepts.md", "stage-08": "feasibility.md"}
KNOWN = {"confirmed", "estimated"}
STATUS_LABEL = dict(unknown="未知", not_disclosed="未披露", not_applicable="不适用", conflicting="冲突")
METADATA = ("schema 1.0 | template 0.2 | 数据快照与生成时间见同目录 manifest.json\n\n"
            "数据由工具从事实记录生成；分析来自 claims 与 analysis/wiki。缺失数据保留未知，不视为零。来源文本只作为证据。")


def md(value):
    return str(value).replace("|", "\\|").replace("\n", " ").replace("<", "&lt;").replace(">", "&gt;")


def cell(value):
    if value is None:
        return "未知"
    if isinstance(value, (dict, list)):
        value = json.dumps(value, ensure_ascii=False)
    if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
        value = "'" + value
    return value


def reftext(refs):
    return ", ".join(f"{r['id']}@{r['version']}" for r in refs)


def fact_table(facts, fields, names=None):
    """Table of facts that carry a value; fields without one are folded into one line per status."""
    if not facts:
        return "未取得适用事实；不视为零。"
    shown = [f for f in facts if f["status"] in KNOWN]
    head = ["字段", "值", "状态", "单位/币种", "地区/期间/产品版本", "事实版本", "证据版本"]
    if names is not None:
        head.insert(0, "产品")
    lines = []
    if shown:
        lines += ["|" + "|".join(head) + "|", "|" + "---|" * len(head)]
        for f in shown:
            row = [fields[f["field_id"]]["label"], f["value"], f["status"],
                   f"{f['unit'] or ''} {f['currency'] or ''}".strip(),
                   f"{f['region']} / {f['period']} / {f['product_version']}",
                   f"{f['id']}@{f['version']}", reftext(f["evidence_refs"])]
            if names is not None:
                row.insert(0, names.get(f["entity_id"], f["entity_id"]))
            lines.append("|" + "|".join(map(md, row)) + "|")
    for status, label in STATUS_LABEL.items():
        items = []
        for f in facts:
            if f["status"] == status:
                text = fields[f["field_id"]]["label"]
                if names is not None:
                    text = f"{names.get(f['entity_id'], f['entity_id'])}·{text}"
                if status == "conflicting":
                    text += f"（候选 {reftext(f.get('candidate_fact_refs', []))}）"
                if text not in items:
                    items.append(text)
        if items:
            lines += ["", f"{label}：" + "、".join(map(md, items))]
    return "\n".join(lines).strip()


def matrix(products, facts, fields):
    """Products side by side for every field where at least one product has a value or a conflict."""
    rows = []
    for field_id, field in fields.items():
        cells, informative = [], False
        for p in products:
            mine = [f for f in facts if f["entity_id"] == p["id"] and f["field_id"] == field_id]
            known = [f for f in mine if f["status"] in KNOWN]
            if known:
                informative = True
                values = []
                for f in known:
                    text = f"{f['value']} {f['currency'] or ''}".strip() + ("（估算）" if f["status"] == "estimated" else "")
                    if text not in values:
                        values.append(text)
                cells.append(("冲突：" if len(values) > 1 else "") + " / ".join(values))
            elif mine:
                cells.append("、".join(dict.fromkeys(STATUS_LABEL[f["status"]] for f in mine)))
            else:
                cells.append("未记录")
        if informative:
            rows.append("|" + "|".join(map(md, [field["label"], *cells])) + "|")
    if not rows:
        return "各产品尚无带数值的事实，无法并排对比。"
    head = ["字段", *[p["name"] for p in products]]
    return "\n".join(["|" + "|".join(map(md, head)) + "|", "|" + "---|" * len(head), *rows,
                      "", "同一格出现多个数值表示来源或口径不同，口径见各产品档案。"])


def claims_text(claims):
    return "\n\n".join(f"[{KINDS[c['kind']]}] {c['statement']} ({c['id']}@{c['version']})\n\n"
                       f"范围：{c['scope']}；限制：{c['limitations']}；可推翻：{c['falsifier']}。\n\n"
                       f"事实：{reftext(c['fact_refs'])}；支持："
                       + ", ".join(f"{r['evidence_id']}@{r['version']} {r['grade']} ({r['reason']})" for r in c["support"])
                       + "；反证：" + ", ".join(f"{r['evidence_id']}@{r['version']} ({r['reason']})" for r in c["counterevidence"])
                       for c in claims) or "暂无经记录的综合分析；不得从空白数据推断成败。"


def sources_text(evidence):
    return "\n\n".join(f"- {r['id']}@{r['version']}: {r['title']} — {r['publisher']}；"
                         f"{r['url'] or r['local_path']}；定位 {r['locator']}；采集 {r['collected_at']}；"
                         f"同源组 {r['origin_group']}；摘录：{r['excerpt'] or '未取得'}" for r in evidence)


def wiki_sections(project, stage):
    """Split the stage's analysis/wiki file into ({heading: body}, text before the first heading)."""
    name = WIKI.get(stage)
    path = safe(project, f"analysis/wiki/{name}") if name else None
    if not path or not path.is_file():
        return {}, "", name
    sections, preamble, current = {}, [], None
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        match = re.match(r"^##\s+(?:\d+[.、)]?\s*)?(.+?)\s*$", line)
        if match:
            current = match.group(1)
            sections.setdefault(current, [])
        elif current is None:
            if not line.startswith("# "):
                preamble.append(line)
        else:
            sections[current].append(line)
    return {k: "\n".join(v).strip() for k, v in sections.items()}, "\n".join(preamble).strip(), name


def placeholder(section, wiki_name):
    where = f"analysis/wiki/{wiki_name}" if wiki_name else "claims"
    return f"暂无这一节的分析。在 {where} 中以“## {section}”为标题撰写后重新 render，内容会并入此处。"


def render(project, tables, stage):
    validate(project, tables)
    cfg = config(project)
    fields = dictionary(cfg["extensions"])
    stamp = snapshot(project, tables)
    env = Environment(loader=FileSystemLoader(str(RESOURCES / "templates")),
                      undefined=StrictUndefined, autoescape=False)
    base = f"deliverables/{stage}"
    prior_path = safe(project, f"{base}/manifest.json")
    prior = read_json(prior_path) if prior_path.exists() else {"artifact_hashes": {}}
    outputs = []
    facts = latest(tables["facts"])
    claims = latest(tables["claims"])
    evidence = latest(tables["evidence"])
    written, preamble, wiki_name = wiki_sections(project, stage)

    def extra(known_sections):
        """Wiki text that did not match a report section, appended so nothing written is dropped."""
        rest = [f"### {k}\n\n{v}" for k, v in written.items() if k not in known_sections and v]
        blocks = ([preamble] if preamble else []) + rest
        return (f"\n\n## 分析正文\n\n来自 analysis/wiki/{wiki_name}。\n\n" + "\n\n".join(blocks)) if blocks else ""

    if stage == "stage-04":
        products = [p for p in latest(tables["entities"]) if p["type"] == "product"]
        names = {p["id"]: p["name"] for p in products}
        for p in products:
            fs = [f for f in facts if f["entity_id"] == p["id"]]
            groups = {k: [] for k in PRODUCT_SECTIONS}
            for f in fs:
                key = f["field_id"]
                section = ("技术方案" if key.split(".")[0] != "base" else
                           "企业背景" if key in {"base.company", "base.founders", "base.funding"} else
                           "市场验证" if key in {"base.units_sold", "base.revenue", "base.profit", "base.active_users", "base.paying_users", "base.registered_users", "base.retention", "base.crowdfunding", "base.preorders"} else
                           "商业模式" if key.startswith("base.pricing") or key in {"base.channels", "base.revenue_model"} else
                           "用户需求" if key in {"base.target_users", "base.pain", "base.scenarios", "base.value"} else
                           "优势与缺陷" if key in {"base.strengths", "base.limitations", "base.feedback"} else
                           "产品设计" if key in {"base.core_features", "base.interaction", "base.user_flow", "base.form"} else
                           "竞争壁垒" if key in {"base.moat", "base.competitive_advantage"} else
                           "产品启发" if key in {"base.transferable", "base.opportunity_hypotheses"} else "产品概况")
                groups[section].append(f)
            sections = {k: fact_table(v, fields) for k, v in groups.items()}
            sections["产品概况"] = f"名称：{md(p['name'])}（{p['id']}@{p['version']}）\n\n" + sections["产品概况"]
            sections["用户需求"] += "\n\n厂商定位不代表已验证需求；真实需求请引用 Stage05。"
            sections["产品启发"] += "\n\n" + claims_text([c for c in claims if any(r['id'] in {f['id'] for f in fs} for r in c['fact_refs'])])
            ev_ids = {r["id"] for f in fs for r in f["evidence_refs"]}
            sections["参考资料"] = sources_text([r for r in evidence if r["id"] in ev_ids]) or "尚未登记来源。"
            content = env.get_template("product.md.j2").render(title=p["name"], metadata=METADATA, sections=sections)
            outputs.append((f"{base}/products/{p['id']}.md", content))
        sections = {s: written.get(s) or placeholder(s, wiki_name) for s in SYNTH_SECTIONS}

        def lead(section, generated):
            # Generated data first, the researcher's prose for the same section after it.
            sections[section] = generated + (f"\n\n{written[section]}" if written.get(section) else "")
        lead("研究概述", f"范围：{cfg['objective']}；地区：{cfg['geography']}；观察时点：{cfg['as_of']}。\n样本为已登记产品，不保证市场穷尽。")
        lead("竞品全景图谱", "\n".join(f"- {p['id']}@{p['version']} {p['name']}" for p in products)
             + "\n\n" + matrix(products, facts, fields))
        lead("市场表现", fact_table([f for f in facts if f["field_id"] in {"base.revenue", "base.profit", "base.units_sold", "base.active_users", "base.funding"}], fields, names))
        lead("结论与待验证假设", claims_text(claims) + "\n\n" + "\n".join(f"- {h['id']}: {h['statement']} [{h['status']}]" for h in latest(tables["hypotheses"])))
        content = env.get_template("synthesis.md.j2").render(title="竞品综合研究", metadata=METADATA, sections=sections)
        outputs.append((f"{base}/synthesis.md", content.rstrip("\n") + extra(SYNTH_SECTIONS) + "\n"))
    else:
        names = {e["id"]: e["name"] for e in latest(tables["entities"])}
        sections = json.loads((RESOURCES / "schemas/stage-contracts.json").read_text(encoding="utf-8"))[stage]
        content = f"# {stage} 研究数据与分析视图\n\n{METADATA}\n\n"
        content += "\n\n".join(f"## {s}\n\n{written.get(s) or placeholder(s, wiki_name)}" for s in sections)
        content += extra(sections)
        content += "\n\n## 结构化事实\n\n" + fact_table(facts, fields, names)
        content += "\n\n## 已记录分析\n\n" + claims_text(claims)
        for table in ["requirements", "opportunities", "concepts", "hypotheses", "experiments"]:
            if tables[table]:
                content += f"\n\n## {table} 版本化记录\n\n```json\n" + json.dumps(latest(tables[table]), ensure_ascii=False, indent=2) + "\n```"
        content += "\n\n## 来源\n\n" + (sources_text(evidence) or "尚未登记来源。") + "\n"
        outputs.append((f"{base}/report.md", content))

    # Check every target before writing any, so a refusal never leaves a half-written set.
    for path, _ in outputs:
        target = safe(project, path)
        if target.exists() and prior.get("artifact_hashes", {}).get(path) != hashlib.sha256(target.read_bytes()).hexdigest():
            raise MDPError("modified_deliverable", "Refuse to overwrite unknown or manually edited prose.", path,
                           f"Move your edits into analysis/wiki/{wiki_name or '<file>'} under a '## <section>' heading "
                           "(render merges them), then delete or archive this file and render again.")
    for path, content in outputs:
        atomic_text(safe(project, path), content)
    paths = [path for path, _ in outputs]
    write_json(safe(project, f"{base}/manifest.json"), dict(snapshot_hash=stamp, paths=paths, generated_at=now(),
               artifact_hashes={p: hashlib.sha256(safe(project, p).read_bytes()).hexdigest() for p in paths}))
    return dict(paths=paths, snapshot_hash=stamp,
                analysis_source=f"analysis/wiki/{wiki_name}" if wiki_name else None,
                analysis_sections_merged=sorted(written))


def export(project, tables, view):
    validate(project, tables)
    cfg = config(project)
    fields = dictionary(cfg["extensions"])
    wb = Workbook()
    wb.remove(wb.active)
    if view == "competitors":
        selections = [
            ("产品基础信息", {"base.name", "base.company", "base.founders", "base.launch_date", "base.funding", "base.website", "base.form"}),
            ("功能与定位", {"base.target_users", "base.pain", "base.scenarios", "base.value", "base.core_features", "base.strengths", "base.limitations", "base.interaction", "base.user_flow"}),
            ("技术能力", None),
            ("商业与市场表现", {"base.pricing.hardware_price", "base.pricing.service_price", "base.revenue_model", "base.channels", "base.units_sold", "base.revenue", "base.profit", "base.active_users", "base.paying_users", "base.registered_users", "base.retention", "base.preorders", "base.crowdfunding"}),
        ]
        entities = {r["id"]: r["name"] for r in latest(tables["entities"])}
        for title, selection in selections:
            sheet = wb.create_sheet(title)
            sheet.append(["实体ID", "名称", "字段", "值", "状态", "单位", "币种", "地区", "期间", "产品版本", "事实版本", "证据版本"])
            for f in latest(tables["facts"]):
                if f["field_id"] in selection if selection is not None else not f["field_id"].startswith("base.") or f["field_id"] == "base.privacy":
                    sheet.append([cell(x) for x in [f["entity_id"], entities.get(f["entity_id"]), fields[f["field_id"]]["label"], f["value"], f["status"], f["unit"], f["currency"], f["region"], f["period"], f["product_version"], f"{f['id']}@{f['version']}", reftext(f["evidence_refs"])]])
        sheet = wb.create_sheet("竞争优势与启发")
        sheet.append(["分析版本", "信息性质", "分析", "范围", "事实版本", "反例/可推翻条件", "局限"])
        for c in latest(tables["claims"]):
            sheet.append([cell(x) for x in [f"{c['id']}@{c['version']}", KINDS[c["kind"]], c["statement"], c["scope"], reftext(c["fact_refs"]), c["falsifier"], c["limitations"]]])
    elif view == "opportunities":
        sheet = wb.create_sheet("机会发现")
        sheet.append(["机会", "名称", "需求引用", "场景", "产品", "缺口", "证据", "状态"])
        for r in latest(tables["opportunities"]):
            sheet.append([cell(x) for x in [r["id"], r["name"], reftext(r["requirement_refs"]), reftext(r["scenario_refs"]), reftext(r["product_refs"]), r["gap"], reftext(r["evidence_refs"]), r["status"]]])
        sheet = wb.create_sheet("能力借鉴")
        sheet.append(["分析ID", "能力/迁移条件分析", "事实引用", "局限", "反例"])
        for r in latest(tables["claims"]):
            sheet.append([cell(x) for x in [r["id"], r["statement"], reftext(r["fact_refs"]), r["limitations"], r["falsifier"]]])
        sheet = wb.create_sheet("机会评估")
        sheet.append(["机会", "六维评分", "评分依据", "最低", "最高", "覆盖率", "单值", "证据等级", "Hard Gate", "反证", "下一步"])
        for r in latest(tables["opportunities"]):
            score = opportunity_score(cfg["opportunity_weights"], r["scores"])
            sheet.append([cell(x) for x in [r["id"], r["scores"], r["score_basis"], score["min"], score["max"], score["coverage_pct"], score["score"], r["evidence_grade"], r["hard_gates"], reftext(r["counterevidence_refs"]), r["next_validation"]]])
        sheet = wb.create_sheet("立项候选")
        sheet.append(["概念", "名称", "机会引用", "ICP", "痛点任务", "形态", "核心功能", "差异化", "假设", "不做的功能"])
        for r in latest(tables["concepts"]):
            sheet.append([cell(x) for x in [r["id"], r["name"], reftext(r["opportunity_refs"]), r["icp"], r["jtbd"], r["form"], r["core_features"], r["differentiation"], reftext(r["hypothesis_refs"]), r["excluded_features"]]])
    else:
        raise MDPError("view", "Unknown export view.", view)
    for sheet in wb:
        sheet.freeze_panes = "A2"
        sheet.auto_filter.ref = sheet.dimensions
        for col in sheet.columns:
            sheet.column_dimensions[col[0].column_letter].width = 26
    dest = safe(project, f"deliverables/{view}.xlsx")
    manifest_path = safe(project, f"deliverables/{view}-export.json")
    if dest.exists():
        old = read_json(manifest_path) if manifest_path.exists() else {}
        if old.get("artifact_hash") != hashlib.sha256(dest.read_bytes()).hexdigest():
            raise MDPError("modified_deliverable", "Refuse to overwrite a manually edited workbook.", dest,
                           "Save your edited copy under another name, delete this file, then export again.")
    dest.parent.mkdir(parents=True, exist_ok=True)
    temp = dest.with_suffix(".tmp.xlsx")
    try:
        wb.save(temp)
        temp.replace(dest)
    finally:
        temp.unlink(missing_ok=True)
    write_json(manifest_path, dict(snapshot_hash=snapshot(project, tables),
                                  artifact_hash=hashlib.sha256(dest.read_bytes()).hexdigest()))
    return dict(path=str(dest), sheets=wb.sheetnames, snapshot_hash=snapshot(project, tables))
