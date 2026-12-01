# README visual design and provenance

The README takes inspiration from the concise introduction, cover, visual examples,
installation and usage organization in https://github.com/Nutlope/hallmark . No Hallmark
artwork, screenshots, theme files or source code were copied.

## Assets

| Asset | Purpose and source |
|---|---|
| assets/cover.png | Original AI-generated brand cover, 2172×724; built-in image generation |
| assets/logo.svg / logo.png | Original editable monogram; generated SVG and PNG render for avatar-like reuse |
| assets/architecture.svg | Actual Agent/Skill/tool/human roles and four-layer data model |
| assets/workflow.svg | Nine stages and Gates from src/shared/assets/workflows/full-research.yaml |
| assets/outputs.svg | Committed synthetic fixture values and scoring-test vector; not an app screenshot |
| assets/badges/*.svg | Dated Star/commit snapshots and static license, PR, skill-count and dependency badges |

The cover used the built-in tool, not a local image API/CLI. Its prompt was:

> Use case: ads-marketing / logo-brand. Create a polished wide GitHub README cover banner for a software project called MDP Research. Design a sophisticated research and product decision identity, editorial Swiss typography, very dark navy background, restrained emerald and teal illumination, off-white text. Exact headline text: "MDP Research". Exact supporting text: "Evidence to decisions." Large perfectly legible title with generous clear space. Abstract sculptural stacked translucent research cards and fine branching connections on the right, a luminous three-layer M-shaped geometric monogram, suggesting market, demand, product. No actual architecture diagram, no UI screenshots, no charts, no factual claims, no badges, no fake statistics, no human figures, no existing third-party logos, no watermark. Premium crisp technical brand aesthetic, wide landscape composition approximately 3:1, strong contrast, appropriate to an evidence-led Agent Skills framework. Keep all text safely inside large margins.

## Maintain the visuals

```bash
python scripts/build_readme_visuals.py
```

This uses the standard library and the project scoring function, and leaves the cover
unchanged. Optional SVG-to-PNG visual QA uses CairoSVG; it is not a research runtime dependency.
When the workflow or contracts change, update the diagram builder and inspect the render.
The diagrams communicate the method; they are not executable workflow definitions.

## Private-repository badges

Public endpoints cannot generally read private repository metrics without credentials.
Never embed tokens in image URLs. assets/badges/snapshot.json records an authenticated Star
count, commit date/SHA and observation date. SVG titles identify the snapshot date. Refresh
with an already authenticated GitHub CLI:

```bash
python scripts/update_readme_badges.py
```

The updater uses gh api; it never runs gh auth token or copies a credential. Snapshots are
not live metrics and only change when refreshed. Public dynamic badges can be considered
if the owner later explicitly makes the repository public.

The visitors badge uses page_id=Jin-sjh.mdp-research at visitor-badge.laobi.icu, a public
service listed at https://github.com/jwenjian/visitor-badge . It starts with this integration
and has no base offset. It counts image requests, subject to GitHub caching and provider
availability, not official unique readers, users, customers or product adoption.
