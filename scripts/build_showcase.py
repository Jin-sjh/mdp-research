"""Assemble a showcase case's deliverables from its workspace. Layout only.

Copies and concatenates what the skills produced; it never writes a conclusion.
Usage: python scripts/build_showcase.py showcase/<case>
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

NOTICE = "> 方法演示，非投资或采购建议。入场公司是虚构的，画像和约束是假设；其余来自真实的免费公开资料。"
SECTIONS = [
    ("scope.md", "研究范围"),
    ("industry-report.md", "行业研究"),
    ("segmentation.md", "市场细分"),
    ("competitor-profiles.md", "竞品"),
    ("user-research.md", "用户研究"),
    ("opportunity-conclusions.md", "机会"),
    ("product-concepts.md", "产品概念"),
    ("feasibility.md", "可行性"),
]
GATE = [("gate1-brief.md", "评审资料"), ("hypothesis-backlog.md", "假设清单与实验设计")]


def demote(text: str, title: str) -> str:
    """Replace the file's own H1 with `title` and push every heading one level down."""
    body = re.sub(r"\A\s*# .*\n", "", text)
    body = re.sub(r"^(#{1,5}) ", r"#\1 ", body, flags=re.M)
    return f"## {title}\n\n{body.strip()}\n"


def latest(path: Path) -> list[dict]:
    rows: dict[str, dict] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            if row["id"] not in rows or row["version"] >= rows[row["id"]]["version"]:
                rows[row["id"]] = row
    return list(rows.values())


def cell(value: object) -> str:
    return str(value if value is not None else "未注明").replace("|", "/").replace("\n", " ")


def sources(ws: Path) -> str:
    out = ["## 来源", "", "编号是工作区里的记录编号。摘录是转述，不是原文。", "",
           "| 编号 | 标题 | 发布方 | 发布日期 | 取用日期 | 链接 |", "|---|---|---|---|---|---|"]
    for s in sorted(latest(ws / "evidence" / "sources.jsonl"), key=lambda r: r["id"]):
        link = f"[链接]({s['url']})" if s.get("url") else "本地材料"
        out.append(f"| {s['id']} | {cell(s['title'])} | {cell(s['publisher'])} | {cell(s['published_at'])} "
                   f"| {cell(s['collected_at'])[:10]} | {link} |")
    return "\n".join(out) + "\n"


def join(ws: Path, parts: list[tuple[str, str]]) -> list[str]:
    wiki = ws / "analysis" / "wiki"
    return [demote((wiki / name).read_text(encoding="utf-8"), title) for name, title in parts if (wiki / name).is_file()]


def main(case: Path) -> None:
    ws, out = case / "workspace", case / "deliverables"
    out.mkdir(exist_ok=True)
    state = json.loads((ws / "state.json").read_text(encoding="utf-8"))
    stamp = f"> 工作区版本 {state['revision']}，流程 {state['workflow']}。本文件由 scripts/build_showcase.py 从工作区拼接，只调整版式。"
    summary = out / "decision-summary.md"
    bench = case / "benchmark.md"
    parts = ["# 完整报告", "", NOTICE, ">", stamp, ""]
    if summary.is_file():
        parts.append(demote(summary.read_text(encoding="utf-8"), "结论（一页决策摘要）"))
    parts += join(ws, SECTIONS + GATE)
    if bench.is_file():
        parts.append(demote(bench.read_text(encoding="utf-8"), "与研究机构公开数字的对照"))
    parts.append(sources(ws))
    (out / "full-report.md").write_text("\n".join(parts), encoding="utf-8", newline="\n")
    gate = join(ws, GATE)
    if gate:
        (out / "gate1-materials.md").write_text("\n".join(["# 第一次评审材料", "", NOTICE, ">", stamp, "", *gate]),
                                                encoding="utf-8", newline="\n")
    for name in ("competitors.xlsx", "opportunities.xlsx"):
        if (ws / "deliverables" / name).is_file():
            shutil.copyfile(ws / "deliverables" / name, out / name)
    print(sorted(p.name for p in out.iterdir()))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
