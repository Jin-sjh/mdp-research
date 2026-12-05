"""Build the static showcase site (case gallery plus one replay page per case). Layout only.

Reads showcase/cases.json, showcase/references.json (public professional reports: metadata,
link and verbatim table of contents only, no report text) and each case's workspace records and deliverables (quick-mode cases
have no workspace, only deliverables/report.md); it never writes a conclusion. Every sentence on a replay page comes from a record or a deliverable file.
Usage: python scripts/build_showcase_site.py  ->  showcase/site/
"""

from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path

try:  # optional: render Markdown deliverables as pages; otherwise link to the .md files
    import markdown as _md
except ImportError:  # pragma: no cover
    _md = None

ROOT = Path(__file__).resolve().parents[1]
SHOW = ROOT / "showcase"
SITE = SHOW / "site"
NOTICE = "方法演示，非投资或采购建议。入场公司是虚构的，画像和约束是假设；市场、竞品和用户评论来自真实的免费公开资料。"
KINDS = {"hardware": "硬件", "software": "软件", "single": "单技能"}
NODES = {
    "stage-01": "行业界定", "stage-02": "行业研究", "stage-03": "市场细分", "stage-04": "竞品研究",
    "stage-05": "用户研究", "stage-06": "机会排序", "stage-07": "产品概念", "stage-08": "可行性分析",
    "gate-01": "第一次评审：是否小规模探索", "stage-09": "验证实验", "gate-02": "第二次评审：是否立项",
}
STATUS = {"supported": ("有依据", "ok"), "refuted": ("已推翻", "bad"), "inconclusive": ("待定", "warn"),
          "conflicting": ("证据冲突", "warn")}
DOCS = [("decision-summary.md", "一页决策摘要"), ("full-report.md", "完整报告"), ("summary.en.md", "English summary"),
        ("gate1-materials.md", "第一次评审材料")]

CSS = """
:root{--bg:#f7f7f5;--card:#fff;--text:#1f1f1e;--muted:#6b6a66;--line:#e4e3de;--accent:#2f5fb3;--accent-bg:#e8eef9;
--ok:#2f6b1f;--ok-bg:#e8f2e0;--warn:#855109;--warn-bg:#fbf0dc;--bad:#9b2c2c;--bad-bg:#fbe9e9}
@media (prefers-color-scheme:dark){:root{--bg:#191918;--card:#232322;--text:#ededeb;--muted:#a3a29d;--line:#3a3936;
--accent:#8fb3f0;--accent-bg:#26344d;--ok:#a9d68c;--ok-bg:#283a21;--warn:#f0c275;--warn-bg:#40321b;--bad:#f2a3a3;--bad-bg:#432424}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);
font:15px/1.7 -apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:1080px;margin:0 auto;padding:32px 20px 64px}
h1{font-size:28px;font-weight:600;margin:0 0 6px}h2{font-size:19px;font-weight:600;margin:36px 0 14px}
.sub{color:var(--muted)}.notice{font-size:13px;color:var(--muted);border-left:3px solid var(--line);padding:2px 0 2px 12px;margin:16px 0}
.filters{display:flex;gap:8px;margin:24px 0 16px;flex-wrap:wrap}
.filters button{border:1px solid var(--line);background:var(--card);color:var(--text);border-radius:999px;padding:4px 14px;cursor:pointer;font:inherit;font-size:14px}
.filters button.on{background:var(--accent-bg);color:var(--accent);border-color:transparent}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;display:flex;flex-direction:column;color:inherit}
a.card:hover{border-color:var(--accent);text-decoration:none}
.thumb{height:170px;background:var(--line) center top/cover no-repeat}
.thumb.art{width:100%;object-fit:cover;display:block}
.thumb.empty{display:flex;align-items:center;justify-content:center;color:var(--muted);font-size:13px}
.body{padding:14px 16px 16px;display:flex;flex-direction:column;gap:6px;flex:1}
.title{font-size:17px;font-weight:600}.q{font-size:14px}.meta{font-size:12px;color:var(--muted);margin-top:auto}
.pill{display:inline-block;font-size:12px;padding:1px 9px;border-radius:999px;background:var(--accent-bg);color:var(--accent)}
.pill.ok{background:var(--ok-bg);color:var(--ok)}.pill.warn{background:var(--warn-bg);color:var(--warn)}
.pill.bad{background:var(--bad-bg);color:var(--bad)}.pill.mute{background:var(--line);color:var(--muted)}
.planned{opacity:.6}
.layout{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);gap:20px;align-items:start}
@media (max-width:860px){.layout{grid-template-columns:1fr}}
.box{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px}
.side{position:sticky;top:16px;display:flex;flex-direction:column;gap:16px}
.prompt{font-size:17px;margin:4px 0 0}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:12px}
.stat{background:var(--bg);border-radius:10px;padding:8px 10px}.stat b{display:block;font-size:20px}.stat span{font-size:12px;color:var(--muted)}
.tl{list-style:none;margin:0;padding:0}
.tl>li{position:relative;padding:0 0 22px 34px}
.tl>li:before{content:"";position:absolute;left:10px;top:24px;bottom:0;width:2px;background:var(--line)}
.tl>li:last-child:before{display:none}
.dot{position:absolute;left:0;top:2px;width:22px;height:22px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700}
.dot.ok{background:var(--ok-bg);color:var(--ok)}.dot.warn{background:var(--warn-bg);color:var(--warn)}.dot.mute{background:var(--line);color:var(--muted)}
.stage{font-weight:600}.when{font-size:12px;color:var(--muted);margin-left:8px}
.claim{margin:8px 0 0;padding:8px 12px;background:var(--bg);border-radius:10px;font-size:14px}
.claim .k{font-size:12px;color:var(--muted);margin-right:6px}
.rev{margin:8px 0 0;padding:8px 12px;border-left:3px solid var(--warn);background:var(--warn-bg);color:var(--text);font-size:14px;border-radius:0}
.rev b{color:var(--warn)}
.old{text-decoration:line-through;color:var(--muted)}
.docs a{display:block;padding:6px 0;border-top:1px solid var(--line)}.docs a:first-child{border-top:0}
.shot{width:100%;border-radius:10px;border:1px solid var(--line);display:block}
article.doc{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:8px 28px 28px}
article.doc table{border-collapse:collapse;width:100%;font-size:14px;display:block;overflow-x:auto}
article.doc th,article.doc td{border:1px solid var(--line);padding:6px 8px;vertical-align:top;text-align:left}
.module{margin-top:44px}.module>h2{margin-top:0}
.refs{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:16px}
.ref{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 16px;display:flex;flex-direction:column;gap:6px}
.ref .scope{font-size:14px}.ref .caveat{font-size:13px;color:var(--warn);background:var(--warn-bg);border-radius:8px;padding:4px 8px}
.ref details{font-size:14px}.ref summary{cursor:pointer;color:var(--accent)}
.ref ol{margin:6px 0 0;padding-left:0;list-style:none}.ref ol ol{padding-left:18px;list-style:disc;color:var(--muted)}
.group{margin:22px 0 10px;font-size:16px;font-weight:600}
article.doc blockquote{margin:0;padding:2px 14px;border-left:3px solid var(--line);color:var(--muted)}
"""


def esc(s: object) -> str:
    return html.escape(str(s), quote=True)


def page(title: str, body: str, depth: int = 0) -> str:
    return (f'<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" '
            f'content="width=device-width,initial-scale=1"><title>{esc(title)}</title>'
            f'<link rel="stylesheet" href="{"../" * depth}site.css"></head><body><div class="wrap">{body}</div></body></html>')


def latest(path: Path) -> dict[str, dict]:
    rows: dict[str, dict] = {}
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                if r["id"] not in rows or r["version"] >= rows[r["id"]]["version"]:
                    rows[r["id"]] = r
    return rows


def versions(path: Path, rid: str) -> list[dict]:
    if not path.is_file():
        return []
    rows = [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]
    return sorted((r for r in rows if r["id"] == rid), key=lambda r: r["version"])


def section(text: str, heading: str) -> str:
    """Body of the first Markdown section whose heading contains `heading`, up to the next same-or-higher heading."""
    m = re.search(rf"^(#+) [^\n]*{re.escape(heading)}[^\n]*\n", text, flags=re.M)
    if not m:
        return ""
    level = len(m.group(1))
    body = text[m.end():]
    stop = re.search(rf"^#{{1,{level}}} ", body, flags=re.M)
    return (body[:stop.start()] if stop else body).strip()


def md(text: str) -> str:
    if _md:
        return _md.markdown(text, extensions=["tables"])
    return "".join(f"<p>{esc(p)}</p>" for p in text.split("\n\n") if p.strip())


def first_para(text: str) -> str:
    return next((p.strip() for p in text.split("\n\n") if p.strip()), "")


def tag_split(statement: str) -> tuple[str, str]:
    m = re.match(r"\[(.+?)\]\s*(.*)", statement, flags=re.S)
    return (m.group(1), m.group(2)) if m else ("", statement)


def first_sentence(text: str) -> str:
    m = re.match(r"(.+?[。；])", text)
    return (m.group(1) if m else text).rstrip("；")


def case_data(case: dict) -> dict | None:
    d = SHOW / case["slug"]
    ws = d / "workspace"
    if not (d / "deliverables" / "decision-summary.md").is_file() or not (ws / "state.json").is_file():
        return None
    state = json.loads((ws / "state.json").read_text(encoding="utf-8"))
    claims = latest(ws / "analysis" / "claims.jsonl")
    results_path = ws / "data" / "stage-results.jsonl"
    summary = (d / "deliverables" / "decision-summary.md").read_text(encoding="utf-8")
    bench = (d / "benchmark.md").read_text(encoding="utf-8") if (d / "benchmark.md").is_file() else ""
    impact = section(bench, "对建议的影响") or section(bench, "先看结论")
    return dict(dir=d, ws=ws, state=state, claims=claims, results_path=results_path, summary=summary,
                advice=first_para(section(summary, "建议")), impact=impact,
                sources=len(latest(ws / "evidence" / "sources.jsonl")))


def timeline(data: dict) -> str:
    ws, claims, out = data["ws"], data["claims"], []
    for node, label in NODES.items():
        st = data["state"]["nodes"].get(node)
        if not st:
            continue
        status = st["status"]
        if status != "completed":
            why = "需要真人审批，不由模型生成" if node.startswith("gate") else "本案例未执行"
            out.append(f'<li><div class="dot mute">·</div><span class="stage">{esc(label)}</span>'
                       f'<span class="when">{esc(why)}</span></li>')
            continue
        res = versions(data["results_path"], "RESULT-" + node.upper())
        revised = len(res) > 1
        items = []
        if revised:
            items.append(f'<div class="rev"><b>复评</b> {esc(first_sentence(res[-1]["limitations"]))}</div>')
        prefix = "CLM-S" + node[-2:] + "-"
        for cid in sorted(c for c in claims if c.startswith(prefix)):
            c = claims[cid]
            kind, text = tag_split(c["statement"])
            label_s, cls = STATUS.get(c["status"], (c["status"], "mute"))
            hist = versions(ws / "analysis" / "claims.jsonl", cid)
            if len(hist) > 1 and hist[0]["status"] != c["status"]:
                why = "；".join(x["reason"].rstrip("。") for x in c.get("counterevidence", []) if x.get("reason")) + "。"
                old = STATUS.get(hist[0]["status"], (hist[0]["status"], ""))[0]
                items.append(f'<div class="rev"><b>判断被修订：{esc(old)} → {esc(label_s)}</b><br>'
                             f'<span class="old">{esc(text)}</span><br>{esc(why)}</div>')
            else:
                items.append(f'<div class="claim"><span class="k">{esc(kind)}</span>{esc(text)} '
                             f'<span class="pill {cls}">{esc(label_s)}</span></div>')
        when = st.get("updated_at", "")[:16].replace("T", " ")
        out.append(f'<li><div class="dot {"warn" if revised else "ok"}">{"↺" if revised else "✓"}</div>'
                   f'<span class="stage">{esc(label)}</span><span class="when">{esc(when)} UTC</span>{"".join(items)}</li>')
    return f'<ol class="tl">{"".join(out)}</ol>'


def doc_page(case: dict, src: Path, title: str) -> str:
    body = (f'<p><a href="index.html">← 返回{esc(case["title"])}回放</a></p>'
            f'<article class="doc">{md(src.read_text(encoding="utf-8"))}</article>')
    return page(f'{title} · {case["title"]}', body, depth=1)


def case_page(case: dict, data: dict) -> str:
    slug, d = case["slug"], data["dir"]
    up = f"../../{slug}"
    revised = sum(1 for c in data["claims"] if len(versions(data["ws"] / "analysis" / "claims.jsonl", c)) > 1)
    done = sum(1 for v in data["state"]["nodes"].values() if v["status"] == "completed")
    docs = []
    out = SITE / slug
    for name, title in DOCS:
        src = d / "deliverables" / name
        if not src.is_file():
            continue
        if _md:
            (out / name.replace(".md", ".html")).write_text(doc_page(case, src, title), encoding="utf-8", newline="\n")
            docs.append(f'<a href="{name.replace(".md", ".html")}">{esc(title)}</a>')
        else:
            docs.append(f'<a href="{up}/deliverables/{name}">{esc(title)}</a>')
    if (d / "benchmark.md").is_file():
        if _md:
            (out / "benchmark.html").write_text(doc_page(case, d / "benchmark.md", "与机构数字的对照"),
                                                encoding="utf-8", newline="\n")
            docs.append('<a href="benchmark.html">与机构数字的对照</a>')
        else:
            docs.append(f'<a href="{up}/benchmark.md">与机构数字的对照</a>')
    for name, title in (("competitors.xlsx", "竞品对比表（Excel）"), ("opportunities.xlsx", "机会评分表（Excel）")):
        if (d / "deliverables" / name).is_file():
            docs.append(f'<a href="{up}/deliverables/{name}">{esc(title)}</a>')
    if (data["ws"] / "deliverables" / "review" / "index.html").is_file():
        docs.append(f'<a href="{up}/workspace/deliverables/review/index.html">成果总览页（工作区）</a>')
    if (d / "brief.md").is_file():
        docs.append(f'<a href="{up}/brief.md">任务书（含虚构公司画像）</a>')
    shot = (f'<img class="shot" src="{up}/deliverables/dashboard.png" alt="成果总览页截图">'
            if (d / "deliverables" / "dashboard.png").is_file() else "")
    impact = f'<div class="box"><div class="sub">与机构材料对比之后</div>{md(data["impact"])}</div>' if data["impact"] else ""
    body = f"""
<p><a href="../index.html">← 全部案例</a></p>
<span class="pill">{esc(KINDS[case["kind"]])} · {esc(case["depth"])}</span>
<h1>{esc(case["title"])}</h1>
<div class="notice">{esc(NOTICE)} 数据截止 {esc(data["state"]["nodes"]["stage-01"]["updated_at"][:10])}。没有做访谈，没有做实验，没有人审批过。</div>
<div class="layout"><div>
<div class="box"><div class="sub">{esc(case["asker"])}的提问</div><p class="prompt">{esc(case["question"])}</p>
<div class="stats"><div class="stat"><b>{done}</b><span>个阶段完成</span></div>
<div class="stat"><b>{data["sources"]}</b><span>条公开来源</span></div>
<div class="stat"><b>{revised}</b><span>条判断被修订</span></div></div></div>
<h2>调研过程回放</h2>
<p class="sub">每一步的判断都取自工作区记录。标黄的是研究中途被新证据修订的地方。</p>
{timeline(data)}
</div><div class="side">
<div class="box"><div class="sub">结论</div>{md(data["advice"])}<p class="sub" style="font-size:12px">审批：待人工审批</p></div>
{impact}
<div class="box docs"><div class="sub">交付物</div>{"".join(docs)}</div>
{shot}
</div></div>"""
    return page(f'{case["title"]} · 案例回放', body, depth=1)


def quick_case_data(case: dict) -> dict | None:
    """A quick-mode case: no workspace, one report.md written by the skill."""
    d = SHOW / case["slug"]
    report = d / "deliverables" / "report.md"
    if not report.is_file() or (d / "workspace" / "state.json").is_file():
        return None
    text = report.read_text(encoding="utf-8")
    sources = section(text, "来源")
    return dict(dir=d, quick=True, report=text, advice=first_para(section(text, "结论")),
                sources=sum(1 for line in sources.splitlines() if line.lstrip().startswith(("- ", "* ", "1"))))


def quick_case_page(case: dict, data: dict) -> str:
    slug, d = case["slug"], data["dir"]
    up = f"../../{slug}"
    out = SITE / slug
    docs = []
    for name, title in (("report.md", "报告"), ("summary.en.md", "English summary")):
        src = d / "deliverables" / name
        if not src.is_file():
            continue
        if _md:
            (out / name.replace(".md", ".html")).write_text(doc_page(case, src, title), encoding="utf-8", newline="\n")
            docs.append(f'<a href="{name.replace(".md", ".html")}">{esc(title)}</a>')
        else:
            docs.append(f'<a href="{up}/deliverables/{name}">{esc(title)}</a>')
    if (d / "brief.md").is_file():
        docs.append(f'<a href="{up}/brief.md">任务书（含虚构提问人画像）</a>')
    body = f"""
<p><a href="../index.html">← 全部案例</a></p>
<span class="pill">{esc(KINDS[case["kind"]])} · {esc(case["depth"])} · 快速模式</span>
<h1>{esc(case["title"])}</h1>
<div class="notice">{esc(NOTICE)} 快速模式：不建工作区，没有结构校验，也没有阶段记录可回放；结论和来源都在报告里。</div>
<div class="layout"><div>
<div class="box"><div class="sub">{esc(case["asker"])}的提问</div><p class="prompt">{esc(case["question"])}</p></div>
<h2>报告</h2>
<article class="doc">{md(data["report"])}</article>
</div><div class="side">
<div class="box"><div class="sub">结论</div>{md(data["advice"])}</div>
<div class="box docs"><div class="sub">交付物</div>{"".join(docs)}</div>
</div></div>"""
    return page(f'{case["title"]} · 案例', body, depth=1)


def toc_html(items: list[dict]) -> str:
    out, open_sub = [], False
    for it in items:
        if it["level"] == 1:
            if open_sub:
                out.append("</ol></li>")
                open_sub = False
            elif out:
                out.append("</li>")
            out.append(f"<li>{esc(it['title'])}")
        else:
            if not open_sub:
                out.append("<ol>")
                open_sub = True
            out.append(f"<li>{esc(it['title'])}</li>")
    if open_sub:
        out.append("</ol>")
    if out:
        out.append("</li>")
    return f"<ol>{''.join(out)}</ol>"


def references(refs: dict) -> str:
    """The professional-reports module: metadata, link and verbatim contents only."""
    groups = []
    for g in refs["groups"]:
        cards = []
        for r in g["reports"]:
            meta = " · ".join(x for x in (r["publisher"], r["date"], f'{r["pages"]} 页' if r.get("pages") else "") if x)
            caveat = f'<div class="caveat">{esc(r["caveat"])}</div>' if r.get("caveat") else ""
            toc = (f'<details><summary>章节目录</summary>{toc_html(r["toc"])}</details>' if r.get("toc") else "")
            cards.append(f'<div class="ref"><span class="pill mute">{esc(meta)}</span><div class="title">'
                         f'<a href="{esc(r["url"])}" rel="noopener">{esc(r["title"])}</a></div>'
                         f'<div class="scope">{esc(r["scope"])}</div>{caveat}{toc}'
                         f'<div class="meta">检索 {esc(r["retrieved"])} · {esc(r["access"])}</div></div>')
        groups.append(f'<div class="group">{esc(g["industry"])}</div><div class="refs">{"".join(cards)}</div>')
    return (f'<section class="module"><h2>专业报告</h2><div class="sub">{esc(refs["intro"])}</div>'
            f'{"".join(groups)}</section>')


def art(slug: str) -> str:
    """Card illustration from showcase/assets/<slug>.svg (drawn for this site, no third-party images)."""
    if (SHOW / "assets" / f"{slug}.svg").is_file():
        return f'<img class="thumb art" src="assets/{slug}.svg" alt="">'
    return ""


def gallery(cases: list[dict], built: dict[str, dict], refs: dict | None = None) -> str:
    cards = []
    for c in cases:
        data = built.get(c["slug"])
        if data and data.get("quick"):
            thumb = art(c["slug"]) or '<div class="thumb empty">快速模式 · 单份报告</div>'
            cards.append(f'<a class="card" data-kind="{c["kind"]}" href="{c["slug"]}/index.html">'
                         f'{thumb}<div class="body">'
                         f'<span class="pill">{esc(KINDS[c["kind"]])} · {esc(c["depth"])}</span><div class="title">{esc(c["title"])}</div>'
                         f'<div class="q">{esc(c["question"])}</div><div class="meta">{data["sources"]} 条来源</div></div></a>')
        elif data:
            thumb = art(c["slug"]) or (f'<div class="thumb" style="background-image:url(../{c["slug"]}/deliverables/dashboard.png)"></div>'
                     if (data["dir"] / "deliverables" / "dashboard.png").is_file() else '<div class="thumb empty">无截图</div>')
            meta = f'{sum(v["status"] == "completed" for v in data["state"]["nodes"].values())} 个阶段 · {data["sources"]} 条来源'
            cards.append(f'<a class="card" data-kind="{c["kind"]}" href="{c["slug"]}/index.html">{thumb}<div class="body">'
                         f'<span class="pill">{esc(KINDS[c["kind"]])} · {esc(c["depth"])}</span><div class="title">{esc(c["title"])}</div>'
                         f'<div class="q">{esc(c["question"])}</div><div class="meta">{esc(meta)}</div></div></a>')
        else:
            cards.append(f'<div class="card planned" data-kind="{c["kind"]}"><div class="thumb empty">计划中，尚未运行</div><div class="body">'
                         f'<span class="pill mute">{esc(KINDS[c["kind"]])} · {esc(c["depth"])}</span><div class="title">{esc(c["title"])}</div>'
                         f'<div class="q">{esc(c["question"])}</div></div></div>')
    filters = "".join(f'<button data-k="{k}">{v}</button>' for k, v in KINDS.items())
    body = f"""
<h1>案例与专业报告</h1>
<div class="notice">{esc(NOTICE)}</div>
<section class="module"><h2>我们的报告</h2>
<div class="sub">真实市场、真实竞品、真实公开评论；入场公司虚构。每个案例都由技能实际跑出来，人只调整版式。</div>
<div class="filters"><button class="on" data-k="all">全部</button>{filters}</div>
<div class="grid">{"".join(cards)}</div></section>
{references(refs) if refs else ""}
<script>
document.querySelectorAll('.filters button').forEach(b=>b.onclick=()=>{{
document.querySelectorAll('.filters button').forEach(x=>x.classList.toggle('on',x===b));
document.querySelectorAll('.grid .card').forEach(c=>c.style.display=(b.dataset.k==='all'||c.dataset.kind===b.dataset.k)?'':'none');}});
</script>"""
    return page("案例与专业报告", body)


def main() -> None:
    cases = json.loads((SHOW / "cases.json").read_text(encoding="utf-8"))
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir()
    if (SHOW / "assets").is_dir():
        shutil.copytree(SHOW / "assets", SITE / "assets")
    (SITE / "site.css").write_text(CSS.strip() + "\n", encoding="utf-8", newline="\n")
    built = {}
    for c in cases:
        data = case_data(c)
        if data:
            (SITE / c["slug"]).mkdir()
            (SITE / c["slug"] / "index.html").write_text(case_page(c, data), encoding="utf-8", newline="\n")
            built[c["slug"]] = data
        elif data := quick_case_data(c):
            (SITE / c["slug"]).mkdir()
            (SITE / c["slug"] / "index.html").write_text(quick_case_page(c, data), encoding="utf-8", newline="\n")
            built[c["slug"]] = data
    ref_path = SHOW / "references.json"
    refs = json.loads(ref_path.read_text(encoding="utf-8")) if ref_path.is_file() else None
    (SITE / "index.html").write_text(gallery(cases, built, refs), encoding="utf-8", newline="\n")
    print(sorted(str(p.relative_to(SITE)) for p in SITE.rglob("*.html")))


if __name__ == "__main__":
    main()
