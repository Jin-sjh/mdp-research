"""Shared HTML rendering for research reports: Markdown in, report-styled HTML out.

Used by the results dashboard (review.py) and usable for any report Markdown. Enhancements are
presentation only: they add classes and aria-hidden glyphs where a report follows its usual
conventions (missing values, claim kinds, score ranges, evidence grades) and never change words.
Text that does not match a convention renders as plain Markdown.
"""
import html
import re

try:
    import markdown as _markdown
except ImportError:
    _markdown = None

MISSING = {"未知", "未记录", "留空", "未执行", "待人工审批", "未披露", "—", "-", "未评分", "不适用"}
# Order matters: the first word found in a cell decides its glyph.
KIND = [("推测", "spec", "○"), ("推导", "inf", "▲"), ("实测", "meas", "●"),
        ("来源", "src", "◆"), ("披露", "src", "◆"), ("宣称", "src", "◆"), ("报道", "src", "◆")]
GRADE_WORDS = [("无证据", 0), ("很弱", 1), ("较弱", 2), ("很强", 5), ("强", 4), ("中", 3)]
RANGE = re.compile(r"^\s*(\d{1,3})\s*(?:至|–|-|~|到)\s*(\d{1,3})\s*$")
NUMERIC = re.compile(r"[\d.,%+\-–至 ]+")
TH = re.compile(r"<th(\s[^>]*)?>(.*?)</th>", re.S)
TD = re.compile(r"<td([^>]*)>(.*?)</td>", re.S)


def esc(s):
    return html.escape("" if s is None else str(s), quote=True)


def plain_text(fragment):
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def kind_glyph(text):
    for word, cls, glyph in KIND:
        if word in text:
            return f'<i class="kg {cls}" aria-hidden="true">{glyph}</i>'
    return ""


def grade_level(text):
    for word, level in GRADE_WORDS:
        if text.startswith(word):
            return level
    return None


def meter(level):
    """Five-segment evidence meter; level 0-5."""
    segs = "".join("<i class=on></i>" if k < level else "<i></i>" for k in range(5))
    return f'<span class="meter" aria-hidden="true">{segs}</span>'


def range_bar(lo, hi):
    lo, hi = sorted((max(0, min(100, lo)), max(0, min(100, hi))))
    return f'<span class="rbar" aria-hidden="true"><i style="left:{lo}%;width:{max(hi - lo, 1.5)}%"></i></span>'


def _role(header):
    if "性质" in header:
        return "kind"
    if "区间" in header or header == "分数":
        return "range"
    if header == "级别" or ("证据" in header and ("强" in header or "级" in header)):
        return "grade"
    return ""


def enhance_table(table):
    heads = [plain_text(m.group(2)) for m in TH.finditer(table)]
    roles = [_role(h) for h in heads]
    numeric = {}

    def row(match):
        s = match.group(0)
        cells = list(TD.finditer(s))
        out, pos = [], 0
        for i, c in enumerate(cells):
            attrs, inner = c.group(1), c.group(2)
            text, cls, pre = plain_text(inner), [], ""
            role = roles[i] if i < len(roles) else ""
            ranged = RANGE.match(text)
            if text in MISSING:
                cls.append("miss")
            elif role == "kind":
                pre = kind_glyph(text)
            elif role == "grade" and grade_level(text) is not None:
                pre = meter(grade_level(text))
            elif role == "range" and ranged:
                inner = f'<span class="num">{inner}</span>{range_bar(int(ranged[1]), int(ranged[2]))}'
                cls.append("rng")
            elif NUMERIC.fullmatch(text) and re.search(r"\d", text):
                cls.append("num")
                numeric[i] = numeric.get(i, 0) + 1
            if i == 0:
                cls.append("lead")
            cattr = f' class="{" ".join(cls)}"' if cls else ""
            out.append(f"{s[pos:c.start()]}<td{attrs}{cattr}>{pre}{inner}</td>")
            pos = c.end()
        return "".join(out) + s[pos:]

    body = re.sub(r"<tr>.*?</tr>", row, table, flags=re.S)
    rows = max(1, body.count("<tr>") - 1)
    col = iter(range(len(heads)))

    def head(m):
        i = next(col)
        if numeric.get(i, 0) * 2 >= rows:
            return f'<th{m.group(1) or ""} class="num">{m.group(2)}</th>'
        return m.group(0)

    body = TH.sub(head, body)
    wide = " wide" if len(heads) >= 5 else ""
    return f'<div class="tbl{wide}">{body}</div>'


def enhance(fragment):
    """Add report presentation to rendered HTML. Words are never changed."""
    fragment = re.sub(r"<table>.*?</table>", lambda m: enhance_table(m.group(0)), fragment, flags=re.S)
    return re.sub(r"^\s*<blockquote>", '<blockquote class="scope">', fragment, count=1)


def rendering_mode():
    return "extended" if _markdown else "plain"


def render_markdown(text):
    if _markdown:
        return enhance(_markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"]))
    return ('<div class="note">markdown 库缺失：纯文本渲染，未校验排版</div>'
            f"<pre>{esc(text)}</pre>")


# Design tokens and report prose. Pages add their own layout on top.
CSS = r"""
:root{--paper:#FAF9F6;--ink:#1A1918;--muted:#6B6963;--rule:#E5E3DC;--wash:#F1EFE9;--track:#EDEBE5;
--accent:#1E5245;--accent-a:30,82,69;
--serif:"Noto Serif SC","Source Han Serif SC","Source Han Serif CN","Songti SC","STSong",Georgia,serif;
--sans:Inter,"PingFang SC","Hiragino Sans GB","Microsoft YaHei UI","Microsoft YaHei",system-ui,sans-serif;
--mono:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace;color-scheme:light}
@media (prefers-color-scheme:dark){:root{--paper:#191816;--ink:#ECEAE4;--muted:#A3A097;--rule:#33312C;--wash:#22211E;
--track:#2A2925;--accent:#86C2AE;--accent-a:134,194,174;color-scheme:dark}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-padding-top:24px}
body{margin:0;background:var(--paper);color:var(--ink);font:15px/1.75 var(--sans);font-variant-numeric:tabular-nums}
a{color:var(--accent);text-decoration:underline;text-decoration-color:rgba(var(--accent-a),.35);text-underline-offset:3px}
a:hover{text-decoration-color:currentColor}
:focus-visible{outline:1.5px solid var(--accent);outline-offset:3px}
.num{font-family:var(--mono);font-variant-numeric:tabular-nums;letter-spacing:-.01em}
.note{font-size:13px;color:var(--muted);padding:10px 0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);margin:0 0 16px}
.empty{color:var(--muted)}
.report>*{max-width:44em}.report>.tbl{max-width:100%}
.report>h1:first-child{font:12px/1.5 var(--sans);letter-spacing:.06em;color:var(--muted);margin:0 0 16px}
.report h1{font:600 24px/1.35 var(--serif);margin:44px 0 14px}
.report h2{font:600 19px/1.45 var(--serif);margin:44px 0 12px}
.report h3{font:600 16.5px/1.5 var(--serif);margin:32px 0 8px}
.report h4{font-size:15px;font-weight:600;margin:24px 0 6px}
.report p{margin:0 0 16px;text-wrap:pretty}
.report ul,.report ol{padding-left:1.3em;margin:0 0 18px}.report li{margin:4px 0}.report li::marker{color:var(--muted)}
.report strong{font-weight:600}
.report code{font:.86em var(--mono);background:var(--wash);padding:1px 5px;border-radius:3px}
.report pre{background:var(--wash);padding:14px 16px;border-radius:4px;overflow:auto;font:12.5px/1.6 var(--mono);white-space:pre-wrap}
.report hr{border:0;border-top:1px solid var(--rule);margin:40px 0}
.report blockquote{margin:0 0 20px;padding:0 0 0 18px;border-left:1px solid var(--rule);color:var(--muted)}
.report blockquote.scope{padding:14px 0;border:0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);font-size:13.5px}
.report blockquote p:last-child{margin:0}
.tbl{margin:8px 0 28px;overflow-x:auto;scrollbar-width:thin}
table{border-collapse:collapse;font-size:13.5px;line-height:1.6;min-width:100%}
th{text-align:left;font-weight:500;font-size:11.5px;letter-spacing:.04em;color:var(--muted);padding:8px 14px 8px 0;border-bottom:1px solid var(--ink);vertical-align:bottom;white-space:nowrap}
th.num{text-align:right;font-family:var(--sans)}
td{padding:10px 14px 10px 0;border-bottom:1px solid var(--rule);vertical-align:top;min-width:6em}
td.lead{font-weight:500;min-width:8em;color:var(--ink)}
.wide td.lead,.wide th:first-child{position:sticky;left:0;background:var(--paper);z-index:1;box-shadow:1px 0 0 var(--rule)}
td.num,td.rng{font-family:var(--mono);white-space:nowrap;font-size:13px}
td.num{text-align:right}
td.miss{color:var(--muted);font-size:12.5px;background:repeating-linear-gradient(135deg,transparent 0 5px,var(--rule) 5px 6px)}
.kg{font-style:normal;display:inline-block;width:1.2em;color:var(--accent);font-size:.8em}
.kg.inf,.kg.spec{color:var(--muted)}
.meter{display:inline-flex;gap:2px;vertical-align:1px;margin-right:6px}
.meter i{width:4px;height:9px;background:var(--track);border-radius:1px}.meter i.on{background:var(--accent)}
.rbar{display:inline-block;position:relative;width:64px;height:6px;margin-left:10px;vertical-align:1px;background:var(--track);border-radius:3px}
.rbar i{position:absolute;top:0;bottom:0;background:rgba(var(--accent-a),.8);border-radius:3px}
@media (prefers-reduced-motion:reduce){*{scroll-behavior:auto!important;transition:none!important}}
@media print{.report a[href^="http"]::after{content:" (" attr(href) ")";font-size:10px;color:var(--muted);word-break:break-all}
.tbl{overflow:visible}}
"""


def document(title, body, extra_css=""):
    """A standalone offline page for one rendered report."""
    return (f'<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title>'
            f"<style>{CSS}main{{max-width:812px;margin:0 auto;padding:64px 32px 120px}}{extra_css}</style></head>"
            f'<body><main><article class="report">{body}</article></main></body></html>')
