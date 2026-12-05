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

from . import report_html as RH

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
        return RH.enhance(_markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"]))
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
    return RH.enhance(f"<table><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table>")


def badge(s, text=None):
    tone = "good" if s in GOOD else "busy" if s in BUSY else "bad" if s in BAD else "wait"
    return f'<span class="st {tone}">{esc(text or STATUS_TEXT.get(s, s))}</span>'


def block(title, inner, note=None, open_=True):
    """A foldable chapter part. note: one string or a list of separate fields."""
    parts = [p for p in ([note] if isinstance(note, str) else list(note or [])) if p]
    sub = ('<span class="bnote">' + "".join(f"<span>{esc(p)}</span>" for p in parts) + "</span>") if parts else ""
    return (f'<details class="blk"{" open" if open_ else ""}><summary><h2>{esc(title)}</h2>{sub}</summary>'
            f'<div class="bbody report">{inner}</div></details>')


def meta_strip(fields):
    """fields: (label, html, numeric) triples, shown as a hairline-ruled strip."""
    return '<dl class="meta">' + "".join(
        f'<div><dt>{esc(a)}</dt><dd{" class=num" if n else ""}>{b}</dd></div>' for a, b, n in fields) + "</dl>"


def ranking_figure(ranked):
    """Opportunities as score intervals on a 0-100 axis; evidence and hard risks stay separate."""
    ticks = "".join(f'<span style="left:{t}%">{t}</span>' for t in (0, 25, 50, 75, 100))
    rows = []
    for rejected, _, o, sc in ranked:
        lo = hi = None
        if sc and sc.get("score") is not None:
            lo = hi = sc["score"]
        elif sc and sc.get("coverage_pct") and sc.get("min") is not None:
            lo, hi = sc["min"], sc["max"]
        g = o.get("evidence_grade") or ""
        level = int(g[1]) if g[1:].isdigit() else 0
        bar = (f'<i class="iv g{level}" style="left:{lo:.1f}%;width:{max(hi - lo, 1.2):.1f}%"></i>'
               if lo is not None else "")
        gates = o.get("hard_gates") or {}
        fails = [GATE_NAME.get(k, k) for k, v in gates.items() if v == "Fail"]
        pending = [GATE_NAME.get(k, k) for k, v in gates.items() if v in ("Unknown", "Conditional")]
        sub = (f'<span class="veto">硬风险不通过：{esc("、".join(fails))}</span>' if fails else
               f'<span>下一步：{esc(o.get("next_validation") or "未写")}</span>')
        if pending and not fails:
            sub += f'<span>待查：{esc("、".join(pending))}</span>'
        grade = f'{RH.meter(level)}证据{esc(GRADE_TEXT.get(g, g or "未分级"))}'
        rows.append(f'<li class="{"rej" if rejected else ""}"><div class="rn"><b>{esc(o.get("name"))}</b>'
                    f'{badge(o.get("status"))}</div><div class="rt">{bar}</div>'
                    f'<div class="rv"><span class="num big">{esc(score_text(sc))}</span><span class="gr">{grade}</span></div>'
                    f'<div class="rs">{sub}</div></li>')
    return ('<figure class="rank"><figcaption><h2>机会排序</h2><p>横条是 100 分制下的分数区间：有维度还没评分时画成一段，'
            '评分越全越短。颜色深浅是证据强弱。分数、证据和硬风险分开看，不合成一个数；否决的排在最后。</p></figcaption>'
            f'<div class="axis"><div class="ticks">{ticks}</div></div><ol>{"".join(rows)}</ol></figure>')


def chapter_head(num, title, eyebrow=None, lead=None, fields=None, lim=None):
    return (f'<header class="hero{"" if lead else " chapter"}"><p class="eyebrow">{esc(eyebrow or f"CHAPTER {num:02d}")}</p>'
            f'<h1>{esc(title)}</h1>' + (f'<p class="lead">{esc(lead)}</p>' if lead else "")
            + (meta_strip(fields) if fields else "") + (lim or "") + "</header>")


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
            out.append(block(title, md(fp),
                             note=["由工具生成", when(datetime.fromtimestamp(os.path.getmtime(fp)).astimezone().isoformat()),
                                   rel(fp)]))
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
        conclusion = ranking_figure(ranked)
    elif claims:
        top = [c for c in claims if c.get("status") in ("supported", "inconclusive", "conflicting")][-5:]
        conclusion = block("最新结论", "<ul>" + "".join(
            f"<li>{esc(c.get('statement'))} {badge(c.get('status'))}</li>" for c in top) + "</ul>")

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
    # Presentational split: the name's parenthetical moves to the eyebrow, no words change.
    name = cfg.get("name") or state.get("project_id", "")
    short, _, aside = name.partition("（")
    eyebrow = "RESEARCH BRIEF · 决策评审报告" + (f" · {aside.rstrip('）')}" if aside else "")
    overview = (chapter_head(1, short.strip() or name, eyebrow=eyebrow, lead=cfg.get("objective") or "未写要回答的问题",
                             fields=[("地区", esc(cfg.get("geography") or "未写"), 0),
                                     ("观察时点", esc(cfg.get("as_of") or "未写"), 1),
                                     ("进度", f'<span class="num">{done_ct}/{total_ct}</span> 阶段完成', 0),
                                     ("当前", esc(progress["current_name"] or "全部完成"), 0)])
                + conclusion + f"<p class='caveat'>{esc(' '.join(notes))}</p>")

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
        put("stage-04", block("产品事实对比", comparison_table(entities, facts), note="（估）为估算值；斜纹为未知或未披露"))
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
        put("stage-06", block("机会评分明细", table(
            ["机会", "状态", "分数", "已评分权重", "各维度", "证据强度", "未通过或待查的风险", "下一步"], opp_rows),
            note="各维度分数、风险和下一步", open_=False))
        put("stage-06", ranking_figure(ranked))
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

    def stage_head(n, num):
        node = nodes.get(n, {})
        res = result_of.get(n)
        deps = [STAGE_NAME.get(d, d) for d in (spec.get(n) or {}).get("depends_on", []) if d in nodes]
        fields = [("状态", badge(node.get("status", "pending")), 0), ("更新", esc(when(node.get("updated_at"))), 1)]
        if res:
            fields.append(("评审", esc((res.get("reviewer") or "未评审") + ("（暂定结论）" if res.get("provisional") else "")), 0))
        fields.append(("接在", esc("、".join(deps)) if deps else "流程起点", 0))
        lim = ""
        if res and res.get("limitations"):
            lim = f"<p class='lim'><span>局限</span>{esc(res.get('limitations'))}</p>"
        elif n.startswith("gate-") and not res:
            lim = "<p class='lim'><span>说明</span>这一步由人决定，工具不代为批准。</p>"
        return chapter_head(num, STAGE_NAME.get(n, n), fields=fields, lim=lim)

    sections = {"overview": {"title": "问题与结论", "html": overview}}
    for n in order:
        body = "".join(panel[n]) or "<p class='empty'>这一步还没有产出。开始后，报告会自动出现在这里。</p>"
        sections[n] = {"title": STAGE_NAME.get(n, n), "html": stage_head(n, len(sections) + 1) + body}
    for key, title in (("evidence", "结论与来源"), ("files", "全部文件")):
        sections[key] = {"title": title, "html": chapter_head(len(sections) + 1, title) + "".join(side[key])}

    gen_at = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S")
    meta = f"第 {rev} 版记录 · 页面生成于 {gen_at}"
    if not _markdown:
        meta += " · markdown 库缺失：纯文本渲染未校验"
    foot = [["记录版本", str(rev)], ["页面生成", gen_at]]
    if not _markdown:
        foot.append(["排版", "markdown 库缺失：纯文本渲染未校验"])
    return {"meta": meta, "foot": foot, "title": name, "progress": progress, "flow": flow, "sections": sections}


CSS = r"""
.app{display:grid;grid-template-columns:240px minmax(0,1fr)}
@media (min-width:1400px){.app{grid-template-columns:240px minmax(0,1fr) 220px}}
.rail{position:sticky;top:0;height:100vh;overflow-y:auto;padding:40px 16px 24px 28px;display:flex;flex-direction:column;
border-right:1px solid var(--rule);scrollbar-width:none}.rail::-webkit-scrollbar{display:none}
.rail .proj{font:600 14px/1.5 var(--serif);margin:0 0 28px}
.rail ol{list-style:none;margin:0;padding:0}
.rail button{all:unset;box-sizing:border-box;cursor:pointer;display:grid;grid-template-columns:28px 1fr;align-items:baseline;width:100%;
padding:6px 0;font-size:13.5px;line-height:1.5;color:var(--ink);opacity:.55}
.rail button.done,.rail button:hover,.rail button.active{opacity:1}
.rail .n{font:12px/1 var(--mono);color:var(--muted)}
.rail .t{padding-bottom:2px;border-bottom:1.5px solid transparent;justify-self:start}
.rail button.active .t{font-weight:600;border-bottom-color:var(--accent)}.rail button.active .n{color:var(--accent)}
.rail .flag{font-size:11px;color:var(--muted);margin-left:6px;font-weight:400}
.rail button:focus-visible{outline:1.5px solid var(--accent);outline-offset:2px}
.rail .foot{margin-top:auto;padding-top:28px;font-size:11.5px;color:var(--muted);line-height:1.6}
.rail .foot dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:2px 12px}.rail .foot dd{margin:0;font-family:var(--mono)}
.live{margin-top:10px}.live:empty{display:none}
.live button{font:inherit;color:var(--ink);background:none;border:1px solid var(--rule);border-radius:3px;padding:0 6px;margin-left:4px;cursor:pointer}
main{min-width:0}
section{display:none;max-width:812px;margin:0 auto;padding:72px 32px 120px}section.active{display:block}
.toc{position:sticky;top:0;height:100vh;overflow:auto;padding:72px 24px 24px 8px;font-size:12.5px;line-height:1.5;display:none}
@media (min-width:1400px){.toc{display:block}}
.toc p{font-size:11px;letter-spacing:.08em;color:var(--muted);margin:0 0 10px}
.toc a{display:block;color:var(--muted);text-decoration:none;padding:4px 0 4px 12px;border-left:1px solid var(--rule)}
.toc a.sub{padding-left:24px;font-size:12px}
.toc a.on{color:var(--ink);border-left:1.5px solid var(--accent);padding-left:11.5px}.toc a.sub.on{padding-left:23.5px}
.toc a:hover{color:var(--ink)}
.hero{margin-bottom:56px}
.eyebrow{margin:0 0 14px;font-size:11.5px;letter-spacing:.12em;color:var(--muted)}
.hero h1{font:600 clamp(28px,3.4vw,34px)/1.3 var(--serif);margin:0;letter-spacing:.01em;text-wrap:balance}
.lead{margin:20px 0 0;font-size:16px;line-height:1.7;color:var(--muted);max-width:40em;text-wrap:pretty}
.meta{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin:36px 0 0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule)}
.meta div{padding:12px 16px 12px 0}.meta div+div{padding-left:16px;border-left:1px solid var(--rule)}
.meta dt{font-size:11.5px;letter-spacing:.06em;color:var(--muted);margin-bottom:2px}
.meta dd{margin:0;font-size:13.5px;line-height:1.55}.meta .st{font-size:13.5px}
.caveat{margin:56px 0 0;padding-top:14px;border-top:1px solid var(--rule);font-size:13px;color:var(--muted)}
.lim{margin:20px 0 0;font-size:14px;line-height:1.75}
.lim span{display:block;font-size:11.5px;letter-spacing:.06em;color:var(--muted);margin-bottom:2px}
.rank{margin:0 0 64px}
.rank figcaption h2{font:600 22px/1.35 var(--serif);margin:0 0 6px}
.rank figcaption p{margin:0 0 24px;color:var(--muted);font-size:13.5px;max-width:40em}
.rank ol{list-style:none;margin:0;padding:0;border-top:1px solid var(--rule)}
.rank li,.axis{display:grid;grid-template-columns:minmax(0,1fr) 112px;column-gap:24px}
.rank li{padding:18px 0 16px;border-bottom:1px solid var(--rule);row-gap:10px}
.rank .rn{grid-column:1;display:flex;flex-direction:column;gap:2px}.rank .rn b{font-weight:600;font-size:15px;line-height:1.5}
.rank .rv{grid-column:2;grid-row:1/3;text-align:right;display:flex;flex-direction:column;align-items:flex-end}
.rank .big{font-size:20px;font-weight:500;line-height:1.3;letter-spacing:-.02em}
.rank .gr{white-space:nowrap;font-size:11.5px;color:var(--muted);display:flex;align-items:center;gap:6px;margin-top:4px}
.rank .rt{grid-column:1;position:relative;height:8px;background:var(--track);border-radius:4px}
.iv{position:absolute;top:0;bottom:0;border-radius:4px;background:rgba(var(--accent-a),1)}
.iv.g0,.iv.g1{background:rgba(var(--accent-a),.28)}.iv.g2{background:rgba(var(--accent-a),.5)}.iv.g3{background:rgba(var(--accent-a),.75)}
.rej .iv{background:repeating-linear-gradient(135deg,var(--muted) 0 2px,transparent 2px 5px);opacity:.7}
.rej .rn b,.rej .big{color:var(--muted)}
.rank .rs{grid-column:1/3;font-size:13px;color:var(--muted);display:flex;flex-wrap:wrap;gap:2px 18px}
.rank .veto{color:var(--ink);font-weight:600}
.axis{font:11px/1 var(--mono);color:var(--muted);margin-bottom:8px}.axis .ticks{position:relative;height:12px}
.axis span{position:absolute;transform:translateX(-50%)}.axis span:first-child{transform:none}.axis span:last-child{transform:translateX(-100%)}
.st{display:inline-flex;align-items:center;gap:6px;font-size:12px;line-height:1.5;white-space:nowrap;color:var(--muted)}
.st::before{content:"";width:6px;height:6px;border-radius:50%;border:1px solid currentColor}
.st.good{color:var(--accent)}.st.good::before{background:currentColor}
.st.bad{color:var(--ink)}.st.bad::before{border-radius:0;background:currentColor}
.blk{margin:0 0 56px}
.blk>summary{list-style:none;cursor:pointer;display:block;position:relative;padding:0 48px 12px 0;border-bottom:1px solid var(--ink);margin-bottom:24px}
.blk>summary::-webkit-details-marker{display:none}
.blk>summary h2{display:inline;margin:0;font:600 22px/1.35 var(--serif)}
.blk>summary::after{content:"收起";position:absolute;right:0;top:8px;font-size:12px;color:var(--muted)}
.blk:not([open])>summary::after{content:"展开"}.blk:not([open])>summary{border-bottom-color:var(--rule)}
.bnote{display:flex;flex-wrap:wrap;gap:0 16px;font-size:12px;color:var(--muted);margin-top:6px}
details.sub{border-top:1px solid var(--rule);padding:12px 0}details.sub>summary{cursor:pointer;font-weight:600}
@media (max-width:900px){.app{display:block}
.rail{position:sticky;top:0;z-index:5;height:auto;flex-direction:row;padding:0 16px;border:0;border-bottom:1px solid var(--rule);
background:var(--paper);overflow-x:auto;scroll-behavior:smooth;-webkit-overflow-scrolling:touch}
.rail .proj,.rail .foot{display:none}.rail ol{display:flex;gap:22px}
.rail button{display:flex;gap:6px;white-space:nowrap;padding:14px 0 12px;border-bottom:1.5px solid transparent}
.rail .t{border:0;padding:0}.rail button.active{border-bottom-color:var(--accent)}.rail .flag{display:none}
section{padding:40px 20px 88px}.hero{margin-bottom:48px}
.meta{grid-template-columns:repeat(2,minmax(0,1fr))}
.meta div:nth-child(odd){padding-left:0;border-left:0}.meta div:nth-child(n+3){border-top:1px solid var(--rule)}
.meta div:last-child:nth-child(odd){grid-column:1/-1}
.rank li,.axis{grid-template-columns:minmax(0,1fr) 84px;column-gap:16px}.rank .big{font-size:17px}}
@media print{.app{display:block}.rail,.toc{display:none}section{display:block!important;max-width:none;padding:0 0 24px;break-before:page}
section:first-child{break-before:auto}.blk>summary::after{display:none}}
"""

JS = r"""
const D=__DATA__;
const rail=document.getElementById('rail'),list=document.getElementById('chapters'),main=document.getElementById('main'),toc=document.getElementById('toc');
const ids=Object.keys(D.sections);const ST={};D.flow.columns.forEach(c=>c.forEach(n=>ST[n.id]=n.status));
const FLAG={running:'进行中',stale:'需更新',failed:'失败',blocked:'受阻',partial:'部分完成'};
const NAME={completed:'已完成',pending:'未开始'};
document.getElementById('proj').textContent=(D.title||'').split('（')[0];
ids.forEach((id,i)=>{const s=ST[id];const b=document.createElement('button');b.dataset.id=id;
if(s===undefined||s==='completed')b.className='done';
b.title=D.sections[id].title+(s?'：'+(FLAG[s]||NAME[s]||s):'');
b.innerHTML='<span class="n">'+String(i+1).padStart(2,'0')+'</span><span class="t">'+D.sections[id].title+(FLAG[s]?'<span class="flag">'+FLAG[s]+'</span>':'')+'</span>';
b.onclick=()=>show(id);const li=document.createElement('li');li.appendChild(b);list.appendChild(li);});
ids.forEach(id=>{const s=document.createElement('section');s.id='sec-'+id;s.innerHTML=D.sections[id].html;main.appendChild(s);});
let obs;
function buildToc(sec){toc.innerHTML='';if(obs)obs.disconnect();
const hs=[...sec.querySelectorAll('.rank h2, .blk>summary h2, .report h2')].filter(h=>!h.closest('details.sub'));if(hs.length<2)return;
const t=document.createElement('p');t.textContent='本章目录';toc.appendChild(t);
const links=hs.map((h,i)=>{if(!h.id)h.id=sec.id+'-h'+i;const a=document.createElement('a');a.href='#'+h.id;a.textContent=h.textContent;
if(h.closest('.report'))a.className='sub';
a.onclick=e=>{e.preventDefault();const d=h.closest('details');if(d)d.open=true;h.scrollIntoView({block:'start'});};toc.appendChild(a);return a;});
if('IntersectionObserver' in window){obs=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting)
links.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id));});},{rootMargin:'0px 0px -75% 0px'});
hs.forEach(h=>obs.observe(h));}}
function show(id,keep){if(!D.sections[id])id=ids[0];let act,cur;
list.querySelectorAll('button').forEach(b=>{const on=b.dataset.id===id;b.classList.toggle('active',on);
if(on){b.setAttribute('aria-current','page');act=b;}else b.removeAttribute('aria-current');});
if(act&&rail.scrollWidth>rail.clientWidth)rail.scrollLeft=act.offsetLeft-rail.clientWidth/2+act.offsetWidth/2;
document.querySelectorAll('section').forEach(s=>{const on=s.id==='sec-'+id;s.classList.toggle('active',on);if(on)cur=s;});
buildToc(cur);if(location.hash!=='#'+id){try{history.replaceState(null,'','#'+id)}catch(e){}}if(!keep)window.scrollTo(0,0);}
window.addEventListener('hashchange',()=>{const h=location.hash.slice(1);if(D.sections[h])show(h);});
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
    foot = "".join(f"<dt>{esc(a)}</dt><dd>{esc(b)}</dd>" for a, b in data.get("foot", []))
    page = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}：调研总览</title><style>{RH.CSS}{CSS}</style></head>
<body><div class="app"><nav class="rail" id="rail" aria-label="章节"><p class="proj" id="proj"></p><ol id="chapters"></ol>
<div class="foot"><dl>{foot}</dl><div class="live" id="live"></div></div></nav>
<main id="main"></main><aside class="toc" id="toc" aria-label="本章目录"></aside></div>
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
