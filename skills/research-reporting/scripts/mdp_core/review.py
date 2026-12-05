"""Results dashboard: one offline HTML page that gathers everything a workspace has produced.

Read-only convergence layer. It shows conclusions and progress first, then each stage's
generated reports, records and files, in plain language. It is rewritten automatically after
every command that changes the workspace (see refresh_dashboard), and while stages are still
running the page reloads itself so an open browser tab follows the work. It never mutates
workspace state, tables, gates, staging or checkpoints; it writes only its own snapshot.
Source verification remains human/model work.
"""
import html
import json
import mimetypes
import os
import threading
import time
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote

try:
    import markdown as _markdown
except ImportError:
    _markdown = None

DEFAULT_OUT = "deliverables/review/index.html"
AUTO_RELOAD_SECONDS = 20

STAGE_SKILL = {
    "stage-01": "industry-definition", "stage-02": "industry-research",
    "stage-03": "market-segmentation", "stage-04": "competitor-research",
    "stage-05": "user-research", "stage-06": "opportunity-discovery",
    "stage-07": "product-concept", "stage-08": "feasibility-analysis",
    "stage-09": "mvp-validation",
}
STAGE_NAME = {
    "stage-01": "行业界定", "stage-02": "行业研究", "stage-03": "市场细分",
    "stage-04": "竞品研究", "stage-05": "用户研究", "stage-06": "机会排序",
    "stage-07": "产品概念", "stage-08": "可行性分析", "stage-09": "验证实验",
    "gate-01": "第一次评审：是否小规模探索", "gate-02": "第二次评审：是否正式立项",
}
WIKI = {
    "stage-01": "scope.md", "stage-02": "industry-report.md", "stage-03": "segmentation.md",
    "stage-04": "competitor-profiles.md", "stage-05": "user-research.md",
    "stage-06": "opportunity-conclusions.md", "stage-07": "product-concepts.md",
    "stage-08": "feasibility.md",
}

STATUS_TEXT = {
    "completed": "已完成", "running": "进行中", "pending": "未开始", "partial": "部分完成",
    "blocked": "受阻", "failed": "失败", "stale": "需要更新",
    # claims, hypotheses
    "supported": "有支持", "refuted": "被否定", "inconclusive": "未定", "conflicting": "有冲突",
    # requirements
    "validated": "已验证",
    # opportunities
    "Discovered": "已发现", "Hypothesized": "假设", "Researching": "研究中", "Evaluated": "已评估",
    "Shortlisted": "入围", "Validating": "验证中", "Approved": "已批准", "Pivoted": "已转向", "Rejected": "否决",
    # experiments
    "planned": "计划中",
}
REQ_STATUS = {"pending": "待验证", "partial": "部分验证", "validated": "已验证", "conflicting": "有冲突", "refuted": "已否定"}
GOOD = {"completed", "supported", "validated", "Evaluated", "Shortlisted", "Approved"}
BUSY = {"running", "Validating", "Researching"}
BAD = {"failed", "blocked", "stale", "refuted", "Rejected"}
CLAIM_KIND = {"measured": "实测", "source": "来源", "inferred": "推导", "speculative": "推测"}
GATE_TEXT = {"Pass": "通过", "Conditional": "有条件", "Unknown": "未知", "Fail": "不通过"}
GATE_NAME = {"demand": "需求", "engineering": "工程", "business": "商业", "privacy_safety": "隐私安全",
             "strategy_resources": "战略资源", "ip": "知识产权"}
DIMENSION = {"user_value": "用户价值", "demand_intensity": "需求强度", "differentiation": "差异化",
             "technical_feasibility": "技术可行性", "business_value": "商业价值", "market_space": "市场空间"}
GRADE_TEXT = {"E0": "无证据", "E1": "很弱", "E2": "较弱", "E3": "中", "E4": "强", "E5": "很强"}
REVIEWED = ("已完成", "部分完成")


def esc(s):
    return html.escape(str(s if s is not None else ""))


def rendering_mode():
    return "extended" if _markdown else "plain"


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def latest(rows):
    by = {}
    for r in rows:
        i = r.get("id")
        if i is None:
            continue
        if i not in by or r.get("version", 1) > by[i].get("version", 1):
            by[i] = r
    return list(by.values())


def md_text(text):
    if _markdown:
        return _markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    return ('<div class="note">markdown 库缺失：纯文本渲染，未校验排版</div>'
            f"<pre>{esc(text)}</pre>")


def md(path):
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as f:
        return md_text(f.read())


def table(headers, rows):
    if not rows:
        return '<p class="empty">（暂无记录）</p>'
    h = "".join(f"<th>{esc(x)}</th>" for x in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tblwrap"><table><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table></div>'


def badge(s, text=None):
    tone = "good" if s in GOOD else "busy" if s in BUSY else "bad" if s in BAD else "wait"
    return f'<span class="badge {tone}">{esc(text or STATUS_TEXT.get(s, s))}</span>'


def block(title, inner, note=None, open_=True):
    sub = f'<span class="bnote">{esc(note)}</span>' if note else ""
    return (f'<details class="block"{" open" if open_ else ""}><summary><h3>{esc(title)}</h3>{sub}</summary>'
            f'<div class="bbody">{inner}</div></details>')


def link(href, text):
    return f'<a href="{esc(href)}" target="_blank" rel="noopener">{esc(text)}</a>'


def when(stamp):
    if not stamp:
        return "—"
    try:
        return datetime.fromisoformat(str(stamp).replace("Z", "+00:00")).astimezone().strftime("%m-%d %H:%M")
    except ValueError:
        return esc(stamp)


def field_labels():
    labels = {}
    root = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                        "assets", "field-dictionary")
    if os.path.isdir(root):
        for name in sorted(os.listdir(root)):
            if name.endswith(".json"):
                with open(os.path.join(root, name), encoding="utf-8") as f:
                    for field in json.load(f):
                        labels[field["field_id"]] = field["label"]
    return labels


def weights(ws):
    try:
        import yaml
        with open(os.path.join(ws, "project.yaml"), encoding="utf-8-sig") as f:
            cfg = yaml.safe_load(f) or {}
        return cfg.get("opportunity_weights"), cfg
    except Exception:
        return None, {}


def opp_score(w, opp):
    if not w:
        return None
    try:
        from .scoring import opportunity_score
        return opportunity_score(w, opp.get("scores") or {})
    except Exception:
        return None


def score_text(sc):
    if not sc:
        return "—"
    if not sc["coverage_pct"]:
        return "未评分"
    if sc["score"] is not None:
        return f"{sc['score']:.0f}"
    return f"{sc['min']:.0f}–{sc['max']:.0f}"


def comparison_table(entities, facts):
    """Products side by side for every field where at least one product has a recorded value."""
    products = [e for e in entities if e.get("type") == "product"]
    if not products:
        return '<p class="empty">（尚无产品记录）</p>'
    labels = field_labels()
    status_text = {"unknown": "未知", "not_disclosed": "未披露", "not_applicable": "不适用", "conflicting": "冲突"}
    by_field = {}
    for f in facts:
        by_field.setdefault(f.get("field_id"), {}).setdefault(f.get("entity_id"), []).append(f)
    rows = []
    for field_id, per_product in by_field.items():
        if not any(f.get("status") in ("confirmed", "estimated") for fs in per_product.values() for f in fs):
            continue
        cells = [esc(labels.get(field_id, field_id))]
        for p in products:
            mine = per_product.get(p["id"], [])
            known = [f for f in mine if f.get("status") in ("confirmed", "estimated")]
            if known:
                scopes = {}
                for f in known:
                    key = (f.get("region"), f.get("period"), f.get("product_version"))
                    scopes.setdefault(key, set()).add(json.dumps(f.get("value"), sort_keys=True))
                clash = any(len(v) > 1 for v in scopes.values())  # same scope, different values
                many_scopes = len(scopes) > 1 and not clash
                values = list(dict.fromkeys(
                    f"{f.get('value')} {f.get('currency') or ''}".strip() + ("（估）" if f.get("status") == "estimated" else "")
                    + (f"〔{f.get('period')}〕" if many_scopes and f.get("period") else "") for f in known))
                cells.append(esc(("冲突：" if clash else "") + " / ".join(values)))
            elif mine:
                cells.append(f'<span class="muted">{esc("、".join(dict.fromkeys(status_text.get(f.get("status"), "?") for f in mine)))}</span>')
            else:
                cells.append('<span class="muted">未记录</span>')
        rows.append(cells)
    if not rows:
        return '<p class="empty">（各产品尚无带数值的事实）</p>'
    return table(["字段", *[p.get("name", p["id"]) for p in products]], rows)


def stage_reports(ws, stage, rel):
    """Rendered reports of one stage: main reports open, per-product profiles folded."""
    base = os.path.join(ws, "deliverables", stage)
    if not os.path.isdir(base):
        return []
    out = []
    for fn in sorted(os.listdir(base)):
        fp = os.path.join(base, fn)
        if os.path.isfile(fp) and fn.endswith(".md"):
            title = {"synthesis.md": "综合报告", "report.md": "阶段报告"}.get(fn, fn)
            out.append(block(f"{STAGE_NAME.get(stage, stage)} · {title}", md(fp),
                             note=f"由工具生成 · {when(datetime.fromtimestamp(os.path.getmtime(fp)).astimezone().isoformat())}"
                             f" · {rel(fp)}"))
    products = os.path.join(base, "products")
    if os.path.isdir(products):
        items = []
        for fn in sorted(os.listdir(products)):
            fp = os.path.join(products, fn)
            if fn.endswith(".md"):
                with open(fp, encoding="utf-8") as f:
                    first = next((ln.lstrip("# ").strip() for ln in f if ln.startswith("#")), fn)
                items.append(f'<details class="sub"><summary>{esc(first)}</summary>{md(fp)}</details>')
        if items:
            out.append(block(f"单品档案（{len(items)} 份，点开查看）", "".join(items)))
    return out


def build(project, out_dir=None):
    ws = str(project)
    with open(os.path.join(ws, "state.json"), encoding="utf-8") as f:
        state = json.load(f)
    rev = state.get("revision")
    nodes = state.get("nodes", {})
    order = [n for n in nodes if n.startswith(("stage-", "gate-"))]
    w, cfg = weights(ws)
    out_dir = str(out_dir) if out_dir else os.path.join(ws, *DEFAULT_OUT.split("/")[:-1])

    def rel(path):
        try:
            return os.path.relpath(path, out_dir).replace(os.sep, "/")
        except ValueError:  # Windows: page and workspace on different drives
            return Path(os.path.abspath(path)).as_uri()

    def data(name):
        return latest(load_jsonl(os.path.join(ws, name)))

    opps, hyps, exps = data("data/opportunities.jsonl"), data("data/hypotheses.jsonl"), data("data/experiments.jsonl")
    cons, reqs, results = data("data/concepts.jsonl"), data("data/requirements.jsonl"), data("data/stage-results.jsonl")
    entities, facts = data("data/entities.jsonl"), data("data/facts.jsonl")
    claims, sources = data("analysis/claims.jsonl"), data("evidence/sources.jsonl")
    wiki = os.path.join(ws, "analysis", "wiki")
    deliv = os.path.join(ws, "deliverables")
    result_of = {r.get("stage"): r for r in results}

    stage_ids = [n for n in order if n.startswith("stage-")]
    done_ct = sum(1 for n in stage_ids if nodes.get(n, {}).get("status") == "completed")
    total_ct = len(stage_ids)
    pct = round(done_ct / total_ct * 100) if total_ct else 0
    current = next((n for n in order if nodes.get(n, {}).get("status") != "completed"), None)
    active = any(nodes.get(n, {}).get("status") != "completed" for n in stage_ids)
    progress = {"done": done_ct, "total": total_ct, "pct": pct, "current": current,
                "current_name": STAGE_NAME.get(current, current) if current else None, "active": active}

    # ---- overview: conclusions first, then one card per stage ----
    ranked = []
    for o in opps:
        sc = opp_score(w, o)
        rejected = o.get("status") == "Rejected" or "Fail" in (o.get("hard_gates") or {}).values()
        mid = ((sc["min"] + sc["max"]) / 2) if sc else 0
        ranked.append((rejected, -mid, o, sc))
    ranked.sort(key=lambda x: (x[0], x[1]))
    conclusion = ""
    if ranked:
        items = []
        for rejected, _, o, sc in ranked:
            fails = [GATE_NAME.get(k, k) for k, v in (o.get("hard_gates") or {}).items() if v == "Fail"]
            tail = f"<span class='bad-t'>硬风险不通过：{esc('、'.join(fails))}</span>" if fails else \
                f"下一步：{esc(o.get('next_validation'))}"
            items.append(f"<li>{badge(o.get('status'))} <b>{esc(o.get('name'))}</b> · 分数 {esc(score_text(sc))}"
                         f" · 证据{esc(GRADE_TEXT.get(o.get('evidence_grade'), o.get('evidence_grade')))}<br><span class='muted'>{tail}</span></li>")
        conclusion = block("机会排序（按分数，否决的排最后）", f"<ol class='rank'>{''.join(items)}</ol>"
                           "<p class='muted'>分数为 100 分制；有维度未评分时显示区间。分数、证据强度和硬风险分开看，不合成一个数。</p>")
    elif claims:
        top = [c for c in claims if c.get("status") in ("supported", "inconclusive", "conflicting")][-5:]
        conclusion = block("最新结论", "<ul>" + "".join(
            f"<li>{badge(c.get('status'))} {esc(c.get('statement'))}</li>" for c in top) + "</ul>")

    # Workflow layout: nodes grouped into columns by dependency depth (parallel stages share a column).
    try:
        from .workflow import graph
        spec = graph(cfg)
    except Exception:
        spec = {}
    level = {}

    def depth(n, seen=()):
        if n not in level:
            if spec:
                deps = [d for d in (spec.get(n) or {}).get("depends_on", []) if d in nodes and d not in seen]
                level[n] = 1 + max((depth(d, seen + (n,)) for d in deps), default=-1)
            else:
                level[n] = order.index(n)
        return level[n]
    columns = {}
    for n in order:
        columns.setdefault(depth(n), []).append(n)

    def node_info(n):
        return {"id": n, "name": STAGE_NAME.get(n, n), "status": nodes.get(n, {}).get("status", "pending"),
                "gate": n.startswith("gate-"), "current": n == current}
    flow = {"start": {"id": "overview", "name": "问题与结论"},
            "columns": [[node_info(n) for n in columns[k]] for k in sorted(columns)],
            "end": [{"id": "evidence", "name": "结论与来源"}, {"id": "files", "name": "全部文件"}]}

    notes = []
    if any("模型" in (r.get("reviewer") or "") or "model" in (r.get("reviewer") or "").lower() for r in results):
        notes.append("部分阶段为模型评审，未经人工审阅。")
    if any(r.get("provisional") for r in results):
        notes.append("标为暂定的结论需要在后续验证后复核。")
    notes.append("结构校验只检查格式和引用，不代表事实已经核实。")
    head = (f"<div class='objective'><div class='muted small'>要回答的问题</div><div>{esc(cfg.get('objective'))}</div>"
            f"<div class='muted small'>{esc(cfg.get('geography') or '')} · 观察时点 {esc(cfg.get('as_of') or '')}</div></div>")
    prog = (f"<div class='progcard'><div class='prognum'><b>{done_ct}</b> / {total_ct} 个阶段完成"
            f"<span class='muted'> · 当前：{esc(progress['current_name'] or '全部完成')}</span></div>"
            f"<div class='progbar'><i style='width:{pct}%'></i></div>"
            "<p class='muted small'>点上方流程图里的任一节点，查看这一步的全部产出。</p></div>")
    overview = head + conclusion + prog + f"<div class='note'>{' '.join(notes)}</div>"

    # ---- one panel per workflow node ----
    panel = {n: [] for n in order}
    side = {"evidence": [], "files": []}
    for n in stage_ids:
        reports = stage_reports(ws, n, rel)
        if reports:
            panel[n].extend(reports)
        else:
            prose = md(os.path.join(wiki, WIKI.get(n, "")))
            if prose:
                panel[n].append(block(f"{STAGE_NAME.get(n, n)} · 分析正文", prose, note="报告尚未生成，先显示草稿"))

    def put(stage, html_):
        """Records go first in their stage's panel; without that stage in the workflow, under 结论与来源."""
        panel[stage].insert(0, html_) if stage in panel else side["evidence"].append(html_)

    if any(e.get("type") == "product" for e in entities):
        put("stage-04", block("产品事实对比", comparison_table(entities, facts), note="（估）为估算值；灰色为未知或未披露"))
    if reqs:
        put("stage-05", block("需求记录", table(
            ["用户群", "想完成的事", "痛点", "付费行为", "状态"],
            [[esc(r.get("user_segment")), esc(r.get("jtbd")), esc(r.get("pain")), esc(r.get("payment_behavior") or "未知"),
              badge(r.get("status"), REQ_STATUS.get(r.get("status")))] for r in reqs])))
    if cons:
        put("stage-07", block("产品概念", table(
            ["名称", "目标用户", "想完成的事", "形态"],
            [[esc(c.get("name")), esc(c.get("icp")), esc(c.get("jtbd")), esc(c.get("form"))] for c in cons])))
    opp_rows = []
    for rejected, _, o, sc in ranked:
        dims = "、".join(f"{DIMENSION.get(k, k)} {v}" for k, v in (o.get("scores") or {}).items() if v is not None) or "未评分"
        gates = "、".join(f"{GATE_NAME.get(k, k)}{GATE_TEXT.get(v, v)}" for k, v in (o.get("hard_gates") or {}).items()
                         if v != "Pass") or "全部通过"
        opp_rows.append([f"<b>{esc(o.get('name'))}</b>", badge(o.get("status")), esc(score_text(sc)),
                         esc(f"{sc['coverage_pct']}%" if sc else "—"), esc(dims),
                         esc(GRADE_TEXT.get(o.get("evidence_grade"), o.get("evidence_grade"))), esc(gates),
                         esc(o.get("next_validation"))])
    if opps:
        put("stage-06", block("机会评分", table(
            ["机会", "状态", "分数", "已评分权重", "各维度", "证据强度", "未通过或待查的风险", "下一步"], opp_rows)))
    if exps:
        put("stage-09", block("验证实验", table(
            ["方法", "预设成功标准", "状态", "结果"],
            [[esc(e.get("method")), esc(e.get("success_criteria")), badge(e.get("status")), esc(e.get("outcome"))] for e in exps])))
    brief = md(os.path.join(wiki, "gate1-brief.md"))
    if brief:
        put("gate-01", block("第一次评审简报", brief))

    src_rows = [[esc(s.get("title")), esc(s.get("publisher")), esc(s.get("published_at") or "—"),
                 link(s["url"], "打开") if s.get("url") else esc(s.get("local_path") or "—")] for s in sources]
    side["evidence"][:0] = [
        block("结论", table(["结论", "性质", "状态", "适用范围"],
                            [[esc(c.get("statement")), esc(CLAIM_KIND.get(c.get("kind"), c.get("kind"))), badge(c.get("status")),
                              esc(c.get("scope"))] for c in claims])),
        block("待验证的假设", table(["假设", "类别", "状态"],
                                   [[esc(h.get("statement")), esc(h.get("category")), badge(h.get("status"))] for h in hyps])),
        block(f"来源（{len(sources)} 条）", table(["标题", "发布方", "发布时间", "链接"], src_rows), open_=False)]
    backlog = md(os.path.join(wiki, "hypothesis-backlog.md"))
    if backlog:
        side["evidence"].append(block("假设清单", backlog))

    file_rows = []
    for root, label in [(deliv, "产出"), (wiki, "分析草稿")]:
        if not os.path.isdir(root):
            continue
        for dirpath, _, files in os.walk(root):
            for fn in sorted(files):
                fp = os.path.join(dirpath, fn)
                if fn.endswith(".json") or os.path.abspath(fp) == os.path.abspath(os.path.join(out_dir, "index.html")):
                    continue
                kind = {"xlsx": "Excel", "md": "报告", "html": "网页"}.get(fn.rsplit(".", 1)[-1], "文件")
                file_rows.append([esc(label), esc(kind), link(rel(fp), os.path.relpath(fp, ws).replace(os.sep, "/")),
                                  when(datetime.fromtimestamp(os.path.getmtime(fp)).astimezone().isoformat())])
    side["files"].append(block("全部文件（点击打开）", table(["类别", "类型", "文件", "更新"], file_rows),
                               note="过程文件（staging、checkpoints）是工具依赖，不在此列出"))

    def stage_head(n):
        node = nodes.get(n, {})
        res = result_of.get(n)
        deps = [STAGE_NAME.get(d, d) for d in (spec.get(n) or {}).get("depends_on", []) if d in nodes]
        bits = [f"<div class='chead'><b>{esc(STAGE_NAME.get(n, n))}</b>{badge(node.get('status', 'pending'))}</div>",
                f"<div class='muted small'>更新 {when(node.get('updated_at'))}"
                + (f" · 接在 {esc('、'.join(deps))} 之后" if deps else " · 流程起点") + "</div>"]
        if res:
            bits.append(f"<div class='small'>评审：{esc(res.get('reviewer') or '未评审')}"
                        + ("（暂定结论）" if res.get("provisional") else "") + "</div>"
                        f"<div class='small muted'>局限：{esc(res.get('limitations'))}</div>")
        elif n.startswith("gate-"):
            bits.append("<div class='small muted'>这一步由人决定，工具不代为批准。</div>")
        return f"<div class='stagehead'>{''.join(bits)}</div>"

    sections = {"overview": {"title": "问题与结论", "html": overview}}
    for n in order:
        body = "".join(panel[n]) or "<p class='empty'>这一步还没有产出。开始后，报告会自动出现在这里。</p>"
        sections[n] = {"title": STAGE_NAME.get(n, n), "html": stage_head(n) + body}
    sections["evidence"] = {"title": "结论与来源", "html": "".join(side["evidence"])}
    sections["files"] = {"title": "全部文件", "html": "".join(side["files"])}

    gen_at = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S")
    meta = f"第 {rev} 版记录 · 页面生成于 {gen_at}"
    if not _markdown:
        meta += " · markdown 库缺失：纯文本渲染未校验"
    return {"meta": meta, "title": cfg.get("name") or state.get("project_id", ""), "progress": progress,
            "flow": flow, "sections": sections}


CSS = """
:root{--bg:#f3f5f9;--card:#fff;--line:#e2e8f0;--ink:#1f2733;--muted:#64748b;--accent:#2563eb;--green:#15803d;--amber:#b45309;--red:#b91c1c}
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,'Segoe UI','Microsoft YaHei',sans-serif;color:var(--ink);background:var(--bg);line-height:1.65;-webkit-font-smoothing:antialiased}
header{background:#0f172a;color:#fff;padding:16px 24px 10px}
header h1{margin:0;font-size:18px}
header .meta{font-size:12px;color:#94a3b8;margin-top:4px;display:flex;gap:12px;flex-wrap:wrap;align-items:center}
.hprog{display:flex;align-items:center;gap:10px;font-size:12px;color:#cbd5e1;margin-top:8px}
.hprog .progbar{flex:1;max-width:320px;background:#334155}
.live{font-size:12px;color:#cbd5e1}.live button{background:none;border:1px solid #475569;color:#cbd5e1;border-radius:12px;padding:0 8px;cursor:pointer;font-size:11px}
nav{display:flex;align-items:center;gap:14px;background:#1e293b;padding:10px 24px;position:sticky;top:0;z-index:15;overflow-x:auto}
.flow{display:flex;align-items:center;gap:6px;flex:0 0 auto}
.col{display:flex;flex-direction:column;gap:6px}
.col.par{padding:4px;border:1px dashed #475569;border-radius:12px}
.arrow{color:#64748b;font-size:16px;flex:0 0 auto}
.endg{display:flex;gap:6px;margin-left:auto;padding-left:14px;border-left:1px solid #334155;flex:0 0 auto}
.node{display:flex;align-items:center;gap:6px;background:#0f172a;color:#cbd5e1;border:1px solid #334155;padding:5px 12px 5px 6px;border-radius:18px;cursor:pointer;font-size:13px;white-space:nowrap;max-width:220px}
.node span{overflow:hidden;text-overflow:ellipsis}
.node i{font-style:normal;width:20px;height:20px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-size:11px;background:#334155;color:#cbd5e1;flex:0 0 auto}
.node:hover{color:#fff;border-color:#64748b}
.node.completed i{background:var(--green);color:#fff}
.node.running i{background:var(--accent);color:#fff;animation:pulse 1.4s infinite}
.node.failed i,.node.blocked i,.node.stale i{background:var(--red);color:#fff}
.node.partial i{background:var(--amber);color:#fff}
.node.gate{border-style:dashed;border-color:#b45309}.node.gate i{background:#78350f;color:#fde68a}
.node.cur{border-color:#60a5fa}
.node.start i,.node.side i{display:none}.node.start,.node.side{padding-left:12px}
.node.active{background:var(--accent);color:#fff;border-color:var(--accent)}
@keyframes pulse{0%,100%{box-shadow:0 0 0 0 #3b82f680}50%{box-shadow:0 0 0 5px #3b82f600}}
.stagehead{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:12px;padding:12px 18px;margin-bottom:14px}
main{max-width:1120px;margin:0 auto;padding:22px 16px 80px}
section{display:none}section.active{display:block}
.tabprov{font-size:12px;color:var(--muted);margin:0 0 10px}
h1,h2,h3{line-height:1.3}h2{font-size:17px;margin:22px 0 10px;border-left:3px solid var(--accent);padding-left:8px}
h3{margin:0;font-size:15px;display:inline}
.block{background:var(--card);border:1px solid var(--line);border-radius:12px;margin:0 0 14px;box-shadow:0 1px 3px #0f172a0d}
.block>summary{cursor:pointer;padding:12px 18px;display:flex;gap:10px;align-items:baseline;flex-wrap:wrap;list-style:none}
.block>summary::-webkit-details-marker{display:none}
.block>summary::before{content:'▸';color:var(--muted);transition:transform .15s}
.block[open]>summary::before{transform:rotate(90deg)}
.block[open]>summary{border-bottom:1px solid var(--line)}
.bnote{font-size:12px;color:var(--muted)}
.bbody{padding:6px 20px 16px;overflow-x:auto}
details.sub{border:1px solid var(--line);border-radius:8px;margin:8px 0;padding:0 14px}
details.sub>summary{cursor:pointer;padding:8px 0;font-weight:600}
.tblwrap{overflow-x:auto;border:1px solid var(--line);border-radius:8px;margin:10px 0}
table{border-collapse:collapse;width:100%;font-size:13px}
th,td{padding:8px 10px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
th{background:#f8fafc;color:var(--muted);font-weight:600;white-space:nowrap}
tbody tr:last-child td{border-bottom:none}
.badge{display:inline-block;padding:1px 9px;border-radius:12px;font-size:11px;white-space:nowrap;font-weight:600}
.badge.good{background:#dcfce7;color:var(--green)}.badge.busy{background:#dbeafe;color:var(--accent)}
.badge.bad{background:#fee2e2;color:var(--red)}.badge.wait{background:#f1f5f9;color:var(--muted)}
.note{background:#fffbeb;border:1px solid #fde68a;border-radius:10px;padding:10px 14px;margin:12px 0;font-size:13px;color:#92400e}
.objective{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:12px;padding:14px 18px;margin-bottom:14px;font-size:15px}
.muted{color:var(--muted)}.small{font-size:12px}.empty{color:var(--muted);font-style:italic}.bad-t{color:var(--red)}
ol.rank li{margin:6px 0}
.progcard{margin:4px 0 12px}.prognum{margin-bottom:6px}.prognum b{font-size:22px;color:var(--accent)}
.progbar{height:8px;background:#e2e8f0;border-radius:6px;overflow:hidden}
.progbar i{display:block;height:100%;background:var(--accent);border-radius:6px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:10px}
.card{border:1px solid var(--line);border-radius:10px;padding:10px 12px;cursor:pointer;background:#fcfdfe}
.card:hover{border-color:var(--accent)}.card.cur{border:2px solid var(--accent)}
.card.completed{border-left:4px solid var(--green)}.card.running{border-left:4px solid var(--accent)}
.chead{display:flex;justify-content:space-between;gap:8px;align-items:center;margin-bottom:2px}
code{background:#f1f5f9;padding:1px 5px;border-radius:4px;font-size:12px}
pre{background:#0f172a;color:#e2e8f0;border-radius:8px;padding:12px 14px;overflow:auto;white-space:pre-wrap;font-size:12px}
pre code{background:none;color:inherit;padding:0}
blockquote{border-left:3px solid var(--accent);margin:10px 0;padding:4px 14px;color:var(--muted);background:#f8fafc}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
@media (max-width:640px){header,nav{padding-left:12px;padding-right:12px}.bbody{padding:6px 12px 12px}}
"""

JS = """
const D=__DATA__;
const nav=document.getElementById('nav'),main=document.getElementById('main');
const ids=Object.keys(D.sections);
const MARK={completed:'✓',running:'●',failed:'✕',blocked:'✕',stale:'!',partial:'◐'};
function node(n,extra){const b=document.createElement('button');b.dataset.id=n.id;
b.className='node '+(n.status||'end')+(n.gate?' gate':'')+(n.current?' cur':'')+(extra||'');
b.innerHTML='<i>'+(MARK[n.status]||(n.gate?'◆':'○'))+'</i><span>'+n.name+'</span>';
b.title=D.sections[n.id]?D.sections[n.id].title:n.name;b.onclick=()=>show(n.id);return b;}
function arrow(){const a=document.createElement('div');a.className='arrow';a.textContent='→';return a;}
const flow=document.createElement('div');flow.className='flow';
flow.appendChild(node(D.flow.start,' start'));
D.flow.columns.forEach(col=>{flow.appendChild(arrow());const c=document.createElement('div');
c.className='col'+(col.length>1?' par':'');col.forEach(n=>c.appendChild(node(n)));flow.appendChild(c);});
const endg=document.createElement('div');endg.className='endg';D.flow.end.forEach(n=>endg.appendChild(node(n,' side')));
nav.appendChild(flow);nav.appendChild(endg);
ids.forEach((id)=>{const s=document.createElement('section');s.id='sec-'+id;
s.innerHTML=D.sections[id].html;main.appendChild(s);});
function show(id,keep){if(!D.sections[id])id=ids[0];
document.querySelectorAll('nav .node').forEach(b=>b.classList.toggle('active',b.dataset.id===id));
document.querySelectorAll('section').forEach(s=>s.classList.toggle('active',s.id==='sec-'+id));
try{history.replaceState(null,'','#'+id)}catch(e){}if(!keep)window.scrollTo(0,0);}
document.getElementById('meta').textContent=D.meta;
show((location.hash||'').slice(1)||ids[0],true);
try{const y=sessionStorage.getItem('mdp-scroll');if(y!==null){window.scrollTo(0,+y);sessionStorage.removeItem('mdp-scroll');}}catch(e){}
"""

# While stages are still open the saved snapshot reloads itself, keeping the open tab and scroll position.
AUTO_RELOAD_JS = """
<script>
(function(){var paused=false;try{paused=localStorage.getItem('mdp-pause')==='1'}catch(e){}
var el=document.getElementById('live');function draw(){el.innerHTML=(paused?'自动刷新已暂停 ':'调研进行中，每 __SEC__ 秒自动刷新 ')+'<button>'+(paused?'继续':'暂停')+'</button>';
el.querySelector('button').onclick=function(){paused=!paused;try{localStorage.setItem('mdp-pause',paused?'1':'0')}catch(e){}draw();};}
draw();setInterval(function(){if(paused||document.hidden)return;try{sessionStorage.setItem('mdp-scroll',String(window.scrollY))}catch(e){}location.reload();},__SEC__*1000);})();
</script>
"""

RELOAD_JS = """
<script>
(function(){var cur=__REV__;setInterval(function(){fetch('/__rev').then(r=>r.text()).then(function(v){if(v!==cur){try{sessionStorage.setItem('mdp-scroll',String(window.scrollY))}catch(e){}location.reload();}}).catch(function(){});},1000);})();
</script>
"""


def render_page(data, live_rev=None):
    # "</" inside a script block would end it early (for example "</script>" in wiki text).
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    p = data.get("progress", {})
    title = esc(data.get("title") or "调研成果")
    hprog = (f'<div class="hprog"><span>{p.get("done", 0)}/{p.get("total", 0)} 个阶段完成</span>'
             f'<div class="progbar"><i style="width:{p.get("pct", 0)}%"></i></div><span class="live" id="live"></span></div>')
    page = f"""<!DOCTYPE html><html lang="zh"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · 调研总览</title><style>{CSS}</style></head>
<body><header><h1>{title}</h1><div class="meta" id="meta"></div>{hprog}</header>
<nav id="nav"></nav><main id="main"></main>
<script>const __DATA__={blob};{JS}</script></body></html>"""
    if live_rev is not None:
        page = page.replace("</body>", RELOAD_JS.replace("__REV__", json.dumps(str(live_rev))) + "</body>")
    elif p.get("active"):
        page = page.replace("</body>", AUTO_RELOAD_JS.replace("__SEC__", str(AUTO_RELOAD_SECONDS)) + "</body>")
    return page


def watch_signature(ws):
    sig = []
    skipped = {"staging", "checkpoints", "_archive", "__pycache__", "review"}
    for root, _, files in os.walk(ws):
        # Compare folder names inside the workspace only; the path to the workspace may contain these words.
        if skipped & set(os.path.relpath(root, ws).split(os.sep)):
            continue
        for fn in files:
            if fn.endswith((".jsonl", ".md", ".json", ".xlsx")):
                fp = os.path.join(root, fn)
                try:
                    sig.append((fp, os.path.getmtime(fp)))
                except OSError:
                    pass
    return tuple(sorted(sig))


def _write(out, page):
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.name + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    os.replace(tmp, out)


def write_snapshot(project, out):
    data = build(project, out.parent)
    page = render_page(data)
    _write(out, page)
    return dict(ok=True, out=str(out), chars=len(page), tabs=len(data["sections"]),
                markdown=rendering_mode(), progress=data["progress"])


def refresh_dashboard(project):
    """Best effort: rewrite the default dashboard after a workspace change. Never raises."""
    out = Path(project) / DEFAULT_OUT
    try:
        write_snapshot(project, out)
        return str(out)
    except Exception as exc:  # the dashboard must never make a successful command fail
        return f"not refreshed: {exc}"


def serve(project, out, port):
    ws = str(project)
    data = build(ws, out.parent)
    state = {"sig": watch_signature(ws), "rev": 0, "page": render_page(data, live_rev=0)}
    lock = threading.Lock()
    try:
        inside = os.path.relpath(os.path.realpath(str(out)), os.path.realpath(ws))
        page_url = "/" if inside.startswith("..") else "/" + inside.replace(os.sep, "/")
    except ValueError:
        page_url = "/"

    def rebuild():
        d = build(ws, out.parent)
        _write(out, render_page(d))
        with lock:
            state["rev"] += 1
            state["page"] = render_page(d, live_rev=state["rev"])

    def watcher():
        while True:
            time.sleep(1.0)
            sig = watch_signature(ws)
            if sig != state["sig"]:
                state["sig"] = sig
                try:
                    rebuild()
                except Exception as exc:
                    print(f"[watch] rebuild failed: {exc}")

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            path = unquote(self.path.split("?", 1)[0].split("#", 1)[0])
            if path == "/" and page_url != "/":
                # Serve the page at its place inside the workspace so its relative file links resolve.
                self.send_response(302)
                self.send_header("Location", page_url)
                self.end_headers()
                return
            if path == "/__rev":
                body = str(state["rev"]).encode()
                ctype = "text/plain"
            elif path in (page_url, "/", "/index.html"):
                body = state["page"].encode("utf-8")
                ctype = "text/html; charset=utf-8"
            else:
                # Other paths are workspace files linked from the page; serve them from inside the workspace only.
                target = os.path.realpath(os.path.join(ws, path.lstrip("/")))
                if os.path.commonpath([target, os.path.realpath(ws)]) != os.path.realpath(ws) or not os.path.isfile(target):
                    self.send_error(404)
                    return
                with open(target, "rb") as f:
                    body = f.read()
                ctype = mimetypes.guess_type(target)[0] or "application/octet-stream"
                if ctype.startswith("text/") or target.endswith(".md"):
                    ctype = ("text/plain" if target.endswith(".md") else ctype) + "; charset=utf-8"
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    threading.Thread(target=watcher, daemon=True).start()
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"[watch] http://127.0.0.1:{port} (auto-refresh; snapshot: {out})")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()
    return dict(ok=True, watch=True, rev=state["rev"], out=str(out))
