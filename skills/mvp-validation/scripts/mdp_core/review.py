"""Review dashboard: single-file offline HTML snapshot of workspace outputs.

Read-only convergence layer: renders workspace records and reports into one
progressive view (skeleton at kickoff, refreshed per checkpoint, complete at
closeout). Never mutates workspace state, tables, gates, staging or checkpoints;
writes only its own output snapshot. Source verification remains human/model work.
"""
import html
import json
import os
import threading
import time
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

try:
    import markdown as _markdown
except ImportError:
    _markdown = None

STAGE_SKILL = {
    "stage-01": "industry-definition", "stage-02": "industry-research",
    "stage-03": "market-segmentation", "stage-04": "competitor-research",
    "stage-05": "user-research", "stage-06": "opportunity-discovery",
    "stage-07": "product-concept", "stage-08": "feasibility-analysis",
    "stage-09": "mvp-validation",
}
STAGE_TAB = {
    "stage-01": "market", "stage-02": "market", "stage-03": "market",
    "stage-04": "competitors", "stage-05": "users", "stage-06": "opportunities",
    "stage-07": "design", "stage-08": "design", "stage-09": "gate1",
    "gate-01": "gate1", "gate-02": "gate1",
}

WIKI_BLOCKS = [
    ("scope.md", "研究边界", ["stage-01"], "market"),
    ("industry-report.md", "行业报告", ["stage-02"], "market"),
    ("segmentation.md", "市场细分", ["stage-03"], "market"),
    ("competitor-profiles.md", "竞品画像", ["stage-04"], "competitors"),
    ("user-research.md", "用户研究", ["stage-05"], "users"),
    ("opportunity-conclusions.md", "机会结论", ["stage-06"], "opportunities"),
    ("product-concepts.md", "产品概念", ["stage-07"], "design"),
    ("feasibility.md", "可行性", ["stage-08"], "design"),
    ("gate1-brief.md", "Gate1 简报", ["stage-08"], "gate1"),
    ("hypothesis-backlog.md", "假设 backlog", [], "evidence"),
]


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


def md(path):
    if not os.path.exists(path):
        return "<p><em>（文件缺失）</em></p>"
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if _markdown:
        return _markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    return ('<div class="note">markdown 库缺失：纯文本渲染，未校验排版</div>'
            f"<pre>{esc(text)}</pre>")


def table(headers, rows):
    h = "".join(f"<th>{esc(x)}</th>" for x in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tblwrap"><table><thead><tr>{h}</tr></thead><tbody>{body}</tbody></table></div>'


def compact(d):
    if not isinstance(d, dict):
        return esc(d)
    return esc(", ".join(f"{k}:{v}" for k, v in d.items() if v is not None))


def status_badge(s):
    color = {"completed": "#1a7f37", "Evaluated": "#1a7f37", "supported": "#1a7f37",
             "pending": "#9a6700", "planned": "#9a6700", "inconclusive": "#9a6700",
             "running": "#1f6feb", "Rejected": "#cf222e", "stale": "#cf222e",
             "blocked": "#cf222e"}.get(s, "#57606a")
    return f'<span class="badge" style="background:{color}">{esc(s)}</span>'


def prov_badge(order, stages):
    parts = [f"{s}·{STAGE_SKILL.get(s, '人审批' if s.startswith('gate') else '?')}" for s in stages]
    txt = " / ".join(parts) if parts else "跨阶段汇聚"
    return f'<span class="prov" title="点击回流程地图" onclick="show(\'overview\')">{esc(txt)}</span>'


def block(order, title, stages, inner):
    return (f'<div class="block"><div class="bhead">{prov_badge(order, stages)}'
            f'<h3>{esc(title)}</h3></div>{inner}</div>')


def tab_prov(order, stages):
    if not stages:
        return ""
    txt = " / ".join(f"{s}·{STAGE_SKILL.get(s, '人审批' if s.startswith('gate') else '?')}" for s in stages)
    return (f'<div class="tabprov"><span class="prov" onclick="show(\'overview\')">{esc(txt)}</span>'
            f'<em>本视图产出阶段·skill（点回流程地图）</em></div>')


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


def comparison_table(entities, facts):
    """Products side by side for every field where at least one product has a recorded value."""
    products = [e for e in entities if e.get("type") == "product"]
    if not products:
        return "<p><em>（尚无产品记录）</em></p>"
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
                values = list(dict.fromkeys(f"{f.get('value')} {f.get('currency') or ''}".strip() for f in known))
                cells.append(esc(("冲突：" if len(values) > 1 else "") + " / ".join(values)))
            elif mine:
                cells.append(esc("、".join(dict.fromkeys(status_text.get(f.get("status"), "?") for f in mine))))
            else:
                cells.append("<em>未记录</em>")
        rows.append(cells)
    if not rows:
        return "<p><em>（各产品尚无带数值的事实）</em></p>"
    return table(["字段", *[p.get("name", p["id"]) for p in products]], rows)


def build(project):
    ws = str(project)
    with open(os.path.join(ws, "state.json"), encoding="utf-8") as f:
        state = json.load(f)
    rev = state.get("revision")
    nodes = state.get("nodes", {})
    order = [n for n in nodes.keys() if n in STAGE_TAB or n.startswith(("stage-", "gate-"))] or list(STAGE_TAB)

    opps = latest(load_jsonl(os.path.join(ws, "data/opportunities.jsonl")))
    hyps = latest(load_jsonl(os.path.join(ws, "data/hypotheses.jsonl")))
    exps = latest(load_jsonl(os.path.join(ws, "data/experiments.jsonl")))
    cons = latest(load_jsonl(os.path.join(ws, "data/concepts.jsonl")))
    reqs = latest(load_jsonl(os.path.join(ws, "data/requirements.jsonl")))
    claims = latest(load_jsonl(os.path.join(ws, "analysis/claims.jsonl")))
    sources = latest(load_jsonl(os.path.join(ws, "evidence/sources.jsonl")))
    cmp_tbl = comparison_table(latest(load_jsonl(os.path.join(ws, "data/entities.jsonl"))),
                               latest(load_jsonl(os.path.join(ws, "data/facts.jsonl"))))

    wiki = os.path.join(ws, "analysis/wiki")
    deliv = os.path.join(ws, "deliverables")
    review = os.path.join(deliv, "review")

    stage_ids = [n for n in order if n.startswith("stage-")]
    done_ct = sum(1 for n in stage_ids if nodes.get(n, {}).get("status") == "completed")
    total_ct = len(stage_ids)
    pct = round(done_ct / total_ct * 100) if total_ct else 0
    current = next((n for n in order if nodes.get(n, {}).get("status") != "completed"), None)
    progress = {"done": done_ct, "total": total_ct, "pct": pct, "current": current}

    tl = '<div class="tl">'
    for i, n in enumerate(order):
        st = nodes.get(n, {}).get("status", "?")
        done = st == "completed"
        failed = st in ("failed", "blocked", "stale")
        running = st == "running"
        cur = n == current
        gate = n.startswith("gate")
        num = n.split("-")[1] if n.startswith("stage-") else "◆"
        marker = "✓" if done else ("✕" if failed else ("●" if running else num))
        base = "done" if done else ("failed" if failed else ("running" if running else ("gate" if gate else "todo")))
        cls = base + (" cur" if cur else "")
        tgt = STAGE_TAB.get(n, "overview")
        curtag = '<span class="curtag">当前</span>' if cur else ""
        skill = STAGE_SKILL.get(n, "人审批" if gate else "?")
        tl += (f'<div class="tl-item {cls}" onclick="show(\'{tgt}\')">'
               f'<div class="tl-rail"><div class="tl-dot">{esc(marker)}</div>'
               + ('' if i == len(order) - 1 else '<div class="tl-line"></div>') + '</div>'
               f'<div class="tl-body"><b>{esc(n)}</b><span class="tl-skill">{esc(skill)}</span>'
               f'{status_badge(st)}{curtag}</div></div>')
    tl += "</div>"

    progcard = (f'<div class="progcard"><div class="prognum"><b>{done_ct}</b>/{total_ct} 阶段完成</div>'
                f'<div class="progbar"><i style="width:{pct}%"></i></div>'
                f'<div class="progcur">当前：{esc(current or "全部完成")}</div></div>')

    legend_html = ('<div class="tlegend"><span class="tlegend-t">状态图例</span>'
                   '<span><i class="sw" style="background:#16a34a"></i>✓ 执行成功</span>'
                   '<span><i class="sw" style="background:#3b82f6"></i>● 正在执行</span>'
                   '<span><i class="sw" style="background:#dc2626"></i>✕ 失败/受阻</span>'
                   '<span><i class="sw" style="background:#d97706"></i>◆ 人工审批 Gate</span>'
                   '<span><i class="sw" style="background:#cbd5e1"></i>序号 待办</span></div>')

    legend_rows = [[esc(n), esc(STAGE_SKILL.get(n, "人审批" if n.startswith("gate") else "?")),
                    f'<a href="#" onclick="show(\'{STAGE_TAB.get(n, "overview")}\');return false">{esc(STAGE_TAB.get(n, "overview"))}</a>',
                    status_badge(nodes.get(n, {}).get("status", "?"))] for n in order]
    legend = table(["阶段", "skill", "产物视图", "状态"], legend_rows)

    opp_tbl = table(["ID", "名称", "状态", "六维评分", "Hard Gates", "证据级"],
                    [[esc(o["id"]), esc(o.get("name")), status_badge(o.get("status")),
                      compact(o.get("scores")), compact(o.get("hard_gates")), esc(o.get("evidence_grade"))] for o in opps])
    hyp_tbl = table(["ID", "假设", "类别", "状态", "重要性"],
                    [[esc(h["id"]), esc(h.get("statement")), esc(h.get("category")),
                      status_badge(h.get("status")), esc(h.get("importance"))] for h in hyps])
    exp_tbl = table(["ID", "方法", "预设成功", "状态", "授权", "结论"],
                    [[esc(e["id"]), esc(e.get("method")), esc(e.get("success_criteria")),
                      status_badge(e.get("status")), esc(e.get("authorization_ref") or "null"),
                      esc(e.get("outcome"))] for e in exps])
    con_tbl = table(["ID", "名称", "ICP", "JTBD", "形态"],
                    [[esc(c["id"]), esc(c.get("name")), esc(c.get("icp")), esc(c.get("jtbd")), esc(c.get("form"))] for c in cons])
    req_tbl = table(["ID", "用户段", "痛点", "JTBD", "付费行为", "状态"],
                    [[esc(r["id"]), esc(r.get("user_segment")), esc(r.get("pain")), esc(r.get("jtbd")),
                      esc(r.get("payment_behavior")), status_badge(r.get("status"))] for r in reqs])
    clm_tbl = table(["ID", "性质", "状态", "陈述"],
                    [[esc(c["id"]), esc(c.get("kind")), status_badge(c.get("status")), esc(c.get("statement"))] for c in claims])
    src_tbl = table(["ID", "类型", "标题", "发布方", "来源组", "可达"],
                    [[esc(s["id"]), esc(s.get("source_type")), esc(s.get("title")), esc(s.get("publisher")),
                      esc(s.get("origin_group")), esc(s.get("access"))] for s in sources])

    idx_rows = []
    for root, label in [(deliv, "deliverables"), (wiki, "analysis/wiki"),
                        (os.path.join(ws, "data"), "data"), (os.path.join(ws, "evidence"), "evidence")]:
        if not os.path.isdir(root):
            continue
        for fn in sorted(os.listdir(root)):
            fp = os.path.join(root, fn)
            if os.path.isfile(fp):
                idx_rows.append([esc(f"{label}/{fn}"), f"{os.path.getsize(fp):,} B"])
            elif os.path.isdir(fp) and label == "deliverables":
                for sub in sorted(os.listdir(fp)):
                    sp = os.path.join(fp, sub)
                    if os.path.isfile(sp):
                        idx_rows.append([esc(f"{label}/{fn}/{sub}"), f"{os.path.getsize(sp):,} B"])
    idx_tbl = table(["文件", "大小"], idx_rows)

    design_md = [fn for fn in sorted(os.listdir(deliv)) if fn.endswith(".md")] if os.path.isdir(deliv) else []

    gen_at = datetime.now().astimezone().isoformat(timespec="seconds")
    meta = f"rev{rev} · 生成 {gen_at} · 项目 {esc(state.get('project_id', ''))}"
    if not _markdown:
        meta += " · markdown 库缺失：纯文本渲染未校验"

    wiki_sections = {}
    for fn, title, stages, tab in WIKI_BLOCKS:
        wiki_sections.setdefault(tab, []).append(block(order, title, stages, md(os.path.join(wiki, fn))))

    design_blocks = "".join(block(order, fn, ["stage-07", "stage-08"], md(os.path.join(deliv, fn)))
                            for fn in design_md)
    sections = {
        "overview": {"title": "流程地图", "prov": [], "html":
                     md(os.path.join(review, "flow-map.md"))
                     + block(order, "进度总览（点任一步跳产物）", [], progcard + legend_html + tl)
                     + block(order, "阶段→skill→产物→状态 对照", [], legend)},
        "gate1": {"title": "Gate1 审批", "prov": ["stage-08", "stage-09"], "html":
                  "<div class='note'>审批主线：批什么→结论→证据→风险→待授权实验。实际授权由人决定，不自动推进 Gate。</div>"
                  + block(order, "Gate1 简报", ["stage-08"], md(os.path.join(wiki, "gate1-brief.md")))
                  + block(order, "机会 Hard Gates", ["stage-06"], opp_tbl)
                  + block(order, "关键假设", [], hyp_tbl)
                  + block(order, "待授权基准实验", ["stage-09"], exp_tbl)},
        "opportunities": {"title": "机会裁决", "prov": ["stage-06"], "html":
                          block(order, "机会评分表", ["stage-06"], opp_tbl)},
        "users": {"title": "用户需求", "prov": ["stage-05", "stage-07"], "html":
                  block(order, "需求记录", ["stage-05"], req_tbl)
                  + block(order, "概念 ICP/JTBD", ["stage-07"], con_tbl)},
        "competitors": {"title": "竞品", "prov": ["stage-04"], "html":
                        block(order, "产品事实对比", ["stage-04"], cmp_tbl)},
        "market": {"title": "市场行业", "prov": ["stage-01", "stage-02", "stage-03"], "html": ""},
        "design": {"title": "设计可行性", "prov": ["stage-07", "stage-08"], "html": design_blocks},
        "evidence": {"title": "证据缺口", "prov": [], "html":
                     "<div class='note'>证据库+缺口。inconclusive/null 项靠 desk 补不上，需真实用户/付费/录音。</div>"
                     + block(order, "Claims", [], clm_tbl)
                     + block(order, "假设全表", [], hyp_tbl)
                     + block(order, "来源库", [], src_tbl)},
        "index": {"title": "产出索引", "prov": [], "html":
                  "<div class='note'>过程噪音（staging/checkpoints）为工具依赖原地保留，不在此展示。</div>"
                  + block(order, "文件清单", [], idx_tbl)},
    }
    for tab, blocks in wiki_sections.items():
        if tab in sections:
            sections[tab]["html"] += "".join(blocks)
    for sid, sec in sections.items():
        sec["html"] = tab_prov(order, sec["prov"]) + sec["html"]
    return {"meta": meta, "progress": progress, "sections": sections}


CSS = """
:root{--bg:#eef1f6;--card:#fff;--line:#e2e8f0;--ink:#1f2733;--muted:#64748b;--accent:#3b82f6;--accent2:#2563eb;--green:#16a34a;--amber:#d97706;--red:#dc2626}
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,'Segoe UI','Microsoft YaHei',sans-serif;color:var(--ink);background:linear-gradient(180deg,#f3f6fb,#e9eef5);line-height:1.65;-webkit-font-smoothing:antialiased}
header{background:linear-gradient(120deg,#0f172a,#1e293b);color:#fff;padding:18px 26px 0;position:sticky;top:0;z-index:20;box-shadow:0 2px 12px #0f172a33}
header h1{margin:0;font-size:19px;letter-spacing:.5px;display:flex;align-items:center;gap:10px}
header h1::before{content:'';width:8px;height:22px;background:linear-gradient(180deg,#60a5fa,#3b82f6);border-radius:4px}
header .meta{font-size:12px;color:#94a3b8;margin:6px 0 14px}
.hprog{display:flex;align-items:center;gap:12px;margin:0 0 12px;font-size:12px;color:#cbd5e1}
.hprog .progbar{flex:1;max-width:340px}
nav{display:flex;flex-wrap:wrap;gap:6px;background:#0f172add;padding:10px 26px;position:sticky;top:0;z-index:15;backdrop-filter:blur(8px);border-bottom:1px solid #ffffff14}
nav button{background:#1e293b;color:#cbd5e1;border:1px solid #334155;padding:6px 14px;border-radius:20px;cursor:pointer;font-size:13px;transition:all .15s}
nav button:hover{background:#334155;color:#fff;transform:translateY(-1px)}
nav button.active{background:linear-gradient(120deg,var(--accent),var(--accent2));color:#fff;border-color:transparent;box-shadow:0 2px 8px #3b82f655}
main{max-width:1080px;margin:0 auto;padding:26px 22px 90px}
section{display:none}
section.active{display:block;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:26px 30px;box-shadow:0 4px 24px #1f27330d}
.tabprov{margin:0 0 16px;font-size:12px;color:var(--muted);display:flex;align-items:center;gap:8px;flex-wrap:wrap}
h1,h2,h3{line-height:1.3}h2{border-left:4px solid var(--accent);padding-left:10px;margin:26px 0 14px;font-size:19px}
h3{margin:0;font-size:15px}
.tblwrap{overflow-x:auto;border:1px solid var(--line);border-radius:10px;margin:12px 0}
table{border-collapse:collapse;width:100%;font-size:13px}
th,td{padding:9px 12px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
th{background:#f8fafc;color:var(--muted);font-weight:600;position:sticky;top:0}
tbody tr:hover{background:#f1f5f9}
tbody tr:last-child td{border-bottom:none}
.badge{color:#fff;padding:2px 9px;border-radius:20px;font-size:11px;white-space:nowrap;font-weight:500}
.prov{display:inline-block;background:#eff6ff;color:var(--accent2);border:1px solid #bfdbfe;padding:2px 10px;border-radius:20px;font-size:11px;cursor:pointer;white-space:nowrap;transition:background .15s}
.prov:hover{background:#dbeafe}
.block{border:1px solid var(--line);border-radius:12px;padding:16px 20px;margin:16px 0;background:#fcfdfe}
.bhead{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:8px;padding-bottom:8px;border-bottom:1px dashed var(--line)}
.note{background:#fffbeb;border:1px solid #fde68a;border-radius:10px;padding:12px 16px;margin:14px 0;font-size:13px;color:#92400e}
code{background:#f1f5f9;padding:1px 6px;border-radius:5px;font-size:12px;color:#be185d}
pre{background:#0f172a;color:#e2e8f0;border-radius:10px;padding:14px 16px;overflow:auto;white-space:pre-wrap}
pre code{background:none;color:inherit;padding:0}
blockquote{border-left:3px solid var(--accent);margin:12px 0;padding:6px 16px;color:var(--muted);background:#f8fafc;border-radius:0 8px 8px 0}
a{color:var(--accent2);text-decoration:none}a:hover{text-decoration:underline}
.tl{margin:8px 0 4px}
.tl-item{display:flex;gap:14px;cursor:pointer;padding:2px 0}
.tl-rail{display:flex;flex-direction:column;align-items:center;width:30px;flex-shrink:0}
.tl-dot{width:30px;height:30px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;background:#e2e8f0;color:#64748b;border:2px solid #cbd5e1;transition:all .15s}
.tl-line{width:3px;flex:1;min-height:16px;background:currentColor;color:#cbd5e1;margin:2px 0;position:relative}
.tl-line::after{content:'';position:absolute;bottom:-2px;left:50%;transform:translateX(-50%);width:0;height:0;border-left:5px solid transparent;border-right:5px solid transparent;border-top:6px solid currentColor}
.tl-body{display:flex;align-items:center;gap:10px;flex-wrap:wrap;padding:4px 0 18px;font-size:14px}
.tl-body b{font-weight:600;min-width:74px}
.tl-skill{color:var(--muted);font-size:12px}
.tl-item.done .tl-dot{background:var(--green);border-color:var(--green);color:#fff}
.tl-item.done .tl-line{color:var(--green)}
.tl-item.failed .tl-dot{background:var(--red);border-color:var(--red);color:#fff}
.tl-item.failed .tl-line{color:var(--red)}
.tl-item.running .tl-dot{background:var(--accent);border-color:var(--accent);color:#fff;animation:pulse 1.2s infinite}
.tl-item.cur .tl-dot{box-shadow:0 0 0 4px #3b82f655;animation:pulse 1.6s infinite}
.tl-item.cur .tl-body b{color:var(--accent2)}
.tl-item.gate .tl-dot{background:#fef3c7;border-color:var(--amber);color:var(--amber)}
.tl-item:hover .tl-body b{color:var(--accent2)}
.curtag{background:var(--accent);color:#fff;font-size:11px;padding:1px 8px;border-radius:20px}
@keyframes pulse{0%{box-shadow:0 0 0 4px #3b82f633}50%{box-shadow:0 0 0 7px #3b82f61a}100%{box-shadow:0 0 0 4px #3b82f633}}
.progcard{background:linear-gradient(120deg,#eff6ff,#f8fafc);border:1px solid #dbeafe;border-radius:12px;padding:16px 20px;margin-bottom:18px}
.prognum{font-size:15px;margin-bottom:10px}.prognum b{font-size:26px;color:var(--accent2)}
.progbar{height:8px;background:#e2e8f0;border-radius:6px;overflow:hidden}
.progbar i{display:block;height:100%;background:linear-gradient(90deg,#60a5fa,var(--accent2));border-radius:6px;transition:width .4s}
.progcur{font-size:12px;color:var(--muted);margin-top:8px}
.tlegend{display:flex;flex-wrap:wrap;gap:14px;font-size:12px;color:var(--muted);margin:0 0 14px;padding:8px 12px;background:#f8fafc;border:1px solid var(--line);border-radius:8px}
.tlegend span{display:inline-flex;align-items:center;gap:5px}
.tlegend-t{font-weight:600;color:var(--ink)}
.sw{width:12px;height:12px;border-radius:50%;display:inline-block}
"""

JS = """
const D=__DATA__;
const nav=document.getElementById('nav'),main=document.getElementById('main');
const ids=Object.keys(D.sections);
ids.forEach((id)=>{const b=document.createElement('button');b.textContent=D.sections[id].title;b.dataset.id=id;
b.onclick=()=>show(id);nav.appendChild(b);
const s=document.createElement('section');s.id='sec-'+id;
s.innerHTML=D.sections[id].html;main.appendChild(s);});
function show(id){document.querySelectorAll('nav button').forEach(b=>b.classList.toggle('active',b.dataset.id===id));
document.querySelectorAll('section').forEach(s=>s.classList.toggle('active',s.id==='sec-'+id));window.scrollTo(0,0);}
document.getElementById('meta').textContent=D.meta;show(ids[0]);
"""

RELOAD_JS = """
<script>
(function(){var cur=__REV__;setInterval(function(){fetch('/__rev').then(r=>r.text()).then(function(v){if(v!==cur)location.reload();}).catch(function(){});},1000);})();
</script>
"""


def render_page(data, live_rev=None):
    # "</" inside a script block would end it early (for example "</script>" in wiki text).
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    p = data.get("progress", {})
    hprog = (f'<div class="hprog"><span>进度 {p.get("done", 0)}/{p.get("total", 0)} 阶段</span>'
             f'<div class="progbar"><i style="width:{p.get("pct", 0)}%"></i></div></div>')
    page = f"""<!DOCTYPE html><html lang="zh"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>MDP 调研审批包</title><style>{CSS}</style></head>
<body><header><h1>MDP 调研审批包</h1><div class="meta" id="meta"></div>{hprog}</header>
<nav id="nav"></nav><main id="main"></main>
<script>const __DATA__={blob};{JS}</script></body></html>"""
    if live_rev is not None:
        page = page.replace("</body>", RELOAD_JS.replace("__REV__", json.dumps(str(live_rev))) + "</body>")
    return page


def watch_signature(ws):
    sig = []
    skipped = {"staging", "checkpoints", "_archive", "__pycache__", "review"}
    for root, _, files in os.walk(ws):
        # Compare folder names inside the workspace only; the path to the workspace may contain these words.
        if skipped & set(os.path.relpath(root, ws).split(os.sep)):
            continue
        for fn in files:
            if fn.endswith((".jsonl", ".md", ".json")):
                fp = os.path.join(root, fn)
                try:
                    sig.append((fp, os.path.getmtime(fp)))
                except OSError:
                    pass
    return tuple(sorted(sig))


def write_snapshot(project, out):
    data = build(project)
    page = render_page(data)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    return dict(ok=True, out=str(out), chars=len(page), tabs=len(data["sections"]),
                markdown=rendering_mode(), progress=data["progress"])


def serve(project, out, port):
    ws = str(project)
    data = build(ws)
    state = {"sig": watch_signature(ws), "rev": 0, "page": render_page(data, live_rev=0)}
    lock = threading.Lock()

    def rebuild():
        d = build(ws)
        p = render_page(d)
        out.parent.mkdir(parents=True, exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(p)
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
            if self.path == "/__rev":
                body = str(state["rev"]).encode()
                ctype = "text/plain"
            else:
                body = state["page"].encode("utf-8")
                ctype = "text/html; charset=utf-8"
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
