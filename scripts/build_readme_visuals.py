"""Build exact, editable README diagrams from repo contracts and synthetic fixtures.

Uses only the standard library. Optional PNG previews: cairosvg (not a runtime dependency).
The image-generated cover is maintained separately; this script never edits it.
"""
import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/assets"
sys.path.insert(0, str(ROOT / "src/shared/scripts"))
from mdp_core.scoring import WEIGHTS, opportunity_score  # noqa: E402

INK = "#172b36"
MUTED = "#566d77"
GREEN = "#087f69"
TEAL = "#d9f4ec"
LINE = "#d6e2e4"
WHITE = "#ffffff"
PAPER = "#f6f9f8"


class Drawing:
    def __init__(self, width, height, title, desc):
        self.width, self.height = width, height
        self.parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
                      f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',
                      '<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8" fill="#708b91"/></marker></defs>',
                      f'<rect width="{width}" height="{height}" rx="22" fill="{PAPER}"/>']

    def rect(self, x, y, w, h, fill=WHITE, stroke=LINE, radius=14):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}"/>')

    def text(self, x, y, text, size=18, color=INK, weight=400, anchor="start"):
        self.parts.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,Arial,sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{escape(str(text))}</text>')

    def arrow(self, x1, y1, x2, y2, dashed=False):
        dash = ' stroke-dasharray="6 5"' if dashed else ""
        self.parts.append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#708b91" stroke-width="2" fill="none" marker-end="url(#arrow)"{dash}/>')

    def card(self, x, y, w, h, title, lines, accent=False):
        self.rect(x, y, w, h, TEAL if accent else WHITE, "#a9d9cb" if accent else LINE)
        self.text(x + 22, y + 34, title, 22, GREEN if accent else INK, 700)
        for i, line in enumerate(lines):
            self.text(x + 22, y + 65 + i * 25, line, 16, MUTED)

    def save(self, name):
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text("\n".join([*self.parts, "</svg>"]) + "\n", encoding="utf-8", newline="\n")


def architecture():
    d = Drawing(1240, 820, "Agent, Skills, tools and research data", "The host agent owns research; skills supply methods; Python performs deterministic operations; humans approve Gates. Four distinct data layers preserve provenance.")
    d.text(48, 58, "The Agent researches. The toolkit keeps it accountable.", 30, weight=700)
    d.text(48, 90, "Research judgment and deterministic processing have different owners.", 18, MUTED)
    d.card(48, 124, 1144, 118, "Host Agent", ["Understands the question · searches and reads sources · synthesizes · proposes decisions", "Uses the tools and permissions provided by the host. MDP does not supply an LLM runtime."], True)
    for x, title in [(220, "reads methods"), (620, "calls tools"), (1020, "requests review")]:
        d.arrow(x, 242, x, 292)
        d.text(x, 271, title, 14, MUTED, anchor="middle")
    d.card(48, 302, 352, 170, "12 composable Skills", ["Scope and research SOPs", "Evidence and output contracts", "Scoped tasks or nine stages"], True)
    d.card(444, 302, 352, 170, "Python utilities", ["Initialize · validate · score", "Track state · export views", "No LLM or search API calls"])
    d.card(840, 302, 352, 170, "Human decisions", ["Review high-impact conclusions", "Authorize exploration at Gate 1", "Authorize development at Gate 2"])
    d.arrow(620, 472, 620, 518)
    d.text(48, 546, "One project workspace, four distinct layers", 23, weight=700)
    for x, title, lines in [
        (48, "Evidence", ["Sources and originals", "Dates, locators, origins"]),
        (344, "Facts", ["Scoped, versioned records", "Single metric source"]),
        (640, "Analysis", ["Claims and hypotheses", "Support, limits, falsifiers"]),
        (936, "Deliverables", ["Markdown and Excel", "Derived views, not new facts"]),
    ]:
        d.card(x, 576, 256, 136, title, lines)
    for x in [304, 600, 896]:
        d.arrow(x + 4, 644, x + 34, 644)
    d.text(48, 763, "Checks can verify a reference exists. Source review must verify that it supports the claim.", 17, MUTED)
    d.save("architecture.svg")


def workflow():
    d = Drawing(1240, 1090, "MDP nine-stage research workflow", "Stages 1–3 establish market context. Independent supply and demand tracks join in stage 6. Concept and feasibility work precede Gate 1, MVP observations precede Gate 2. Gates require actual human decisions.")
    d.text(48, 58, "From a question to a defensible product decision", 30, weight=700)
    d.text(48, 90, "Start at the scope you need. A single-product task does not require all nine stages.", 18, MUTED)
    for x, title, sub in [(48, "01 · Define scope", "Industry, boundary, decision"), (444, "02 · Study the market", "Size, trends, value chain"), (840, "03 · Select segments", "Demand, fit, constraints")]:
        d.card(x, 124, 352, 110, title, [sub])
    d.arrow(404, 180, 436, 180)
    d.arrow(800, 180, 832, 180)
    d.parts.append('<path d="M1016 234V258H322M1016 258H918" fill="none" stroke="#708b91" stroke-width="2"/>')
    d.arrow(322, 258, 322, 286)
    d.arrow(918, 258, 918, 286)
    d.card(124, 294, 448, 136, "04 · Supply-side research", ["Products, substitutes and capabilities", "Produce demand hypotheses, not proof"], True)
    d.card(668, 294, 448, 136, "05 · Demand-side research", ["Behavior, JTBD, scenarios and costs", "Test needs with independent evidence"], True)
    d.arrow(582, 356, 656, 356, True)
    d.arrow(656, 382, 582, 382, True)
    d.text(620, 461, "Feedback without circular prerequisites", 16, MUTED, anchor="middle")
    d.parts.append('<path d="M348 430V490H892V430" fill="none" stroke="#708b91" stroke-width="2"/>')
    d.arrow(620, 490, 620, 512)
    d.card(314, 520, 612, 112, "06 · Discover and evaluate opportunities", ["Join supply + demand · score value · review evidence and hard risks"], True)
    d.card(124, 680, 448, 110, "07 · Design product concepts", ["ICP, value, alternatives and boundaries"])
    d.card(668, 680, 448, 110, "08 · Assess feasibility", ["Technical, engineering and business risk"])
    d.parts.append('<path d="M620 632V652H348V672" fill="none" stroke="#708b91" stroke-width="2" marker-end="url(#arrow)"/>')
    d.arrow(580, 735, 660, 735)
    d.arrow(892, 790, 892, 828)
    d.card(668, 838, 448, 86, "Gate 1 · Human authorization", ["Bounded exploration budget"], True)
    d.parts.append('<path d="M668 881H574" fill="none" stroke="#708b91" stroke-width="2" marker-end="url(#arrow)"/>')
    d.card(124, 838, 448, 86, "09 · Validate an MVP", ["Pre-register criteria; record real observations"])
    d.arrow(348, 924, 348, 958)
    d.card(124, 970, 992, 80, "Gate 2 · Human decision", ["Go · Conditional Go · Pivot · No-Go, or gather more evidence"], True)
    d.save("workflow.svg")


def example():
    rows = [json.loads(line) for line in (ROOT / "examples/synthetic-ai-wearable/data/facts.jsonl").read_text(encoding="utf-8").splitlines()]
    prices = {p: [f["value"] for f in rows if f["entity_id"] == p and f["field_id"] == "base.pricing.hardware_price" and f["value"] is not None] for p in ["PROD-DEMO1", "PROD-DEMO2"]}
    score = opportunity_score(WEIGHTS, dict(zip(WEIGHTS, [4, 4, 3, 3, None, None])))
    d = Drawing(1240, 604, "Synthetic research outputs", "Illustrative view of the committed synthetic product fixtures and scoring test vector. This is not a screenshot of an app or real market research.")
    d.text(48, 58, "What the output looks like", 30, weight=700)
    d.text(48, 90, "Illustrative view of synthetic fixtures. No real product, interview or market claim.", 18, MUTED)
    d.card(48, 124, 550, 156, "Product A · preserve the disagreement", [f"Quoted prices: USD {prices['PROD-DEMO1'][0]} / {prices['PROD-DEMO1'][1]} · conflict retained", "Revenue: not disclosed, not zero", "Memory: vendor claim, performance untested"], True)
    d.card(642, 124, 550, 156, "Product B · keep missing data visible", [f"Listed price: USD {prices['PROD-DEMO2'][0]}", "Revenue: unknown", "No invented usage, retention or profitability"])
    d.text(48, 333, "A score with unknowns stays an interval", 24, weight=700)
    d.rect(48, 358, 1144, 112, WHITE)
    for x, value, label in [(80, f"{score['min']:.0f}–{score['max']:.0f}", "value-score bounds"), (432, f"{score['coverage_pct']}%", "scored-weight coverage"), (814, "E0–E5", "evidence assessed separately")]:
        d.text(x, 406, value, 36, GREEN, 700)
        d.text(x, 443, label, 17, MUTED)
    d.text(48, 514, "Test vector: 4 / 4 / 3 / 3 / unknown / unknown. Bounds are not a confidence interval.", 17, MUTED)
    d.text(48, 554, "Outputs: 11-module product reports · five-sheet comparison · 12-section synthesis", 18, INK, 700)
    d.save("outputs.svg")


def logo():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512" role="img" aria-labelledby="title"><title id="title">MDP Research monogram</title><rect width="512" height="512" rx="108" fill="#071e26"/><path d="M110 136L256 228L402 136V212L256 304L110 212Z" fill="#63efb1"/><path d="M110 230L256 322L402 230V306L256 398L110 306Z" fill="#13baa7"/><path d="M110 136V376M402 136V376" stroke="#1bbd9a" stroke-width="24" stroke-linecap="round" opacity=".6"/></svg>'''
    (OUT / "logo.svg").write_text(svg + "\n", encoding="utf-8", newline="\n")


def badges():
    snap = json.loads((OUT / "badges/snapshot.json").read_text(encoding="utf-8"))
    values = [("stars", "Stars", str(snap["stars"]), "#0b83bc"),
              ("license", "license", "PolyForm NC", GREEN),
              ("last-commit", "last commit", snap["commit_date"], "#5b9b17"),
              ("prs", "PRs", "welcome", "#0786b3"),
              ("skills", "MDP Skills", "12", "#6851ae"),
              ("python", "Python", "3.11+", "#3572a5")]
    for name, label, value, color in values:
        left, right = int(len(label) * 6.9 + 16), int(len(value) * 6.9 + 16)
        total = left + right
        title = f"{label}: {value}" + (f" (snapshot {snap['as_of']})" if name in {"stars", "last-commit"} else "")
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{total}" height="22" role="img" aria-label="{escape(title)}"><title>{escape(title)}</title><clipPath id="r"><rect width="{total}" height="22" rx="4"/></clipPath><g clip-path="url(#r)"><rect width="{left}" height="22" fill="#555"/><rect x="{left}" width="{right}" height="22" fill="{color}"/></g><g fill="white" text-anchor="middle" font-family="Verdana,DejaVu Sans,sans-serif" font-size="11"><text x="{left / 2}" y="15">{escape(label)}</text><text x="{left + right / 2}" y="15">{escape(value)}</text></g></svg>'''
        (OUT / f"badges/{name}.svg").write_text(svg + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    architecture()
    workflow()
    example()
    logo()
    badges()
    print("Built editable README diagrams, logo and snapshot badges. Cover unchanged.")
