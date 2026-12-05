# Showcase 案例

这里的案例用真实市场、真实竞品演示这套 skills 的产出。它们是方法演示，不是投资或采购建议。

`examples/` 下的内容是全合成的测试 fixture，与本目录无关。

## 案例

| 案例 | 提问人与问题 | 深度 | 状态 |
|---|---|---|---|
| [AI 智能眼镜](ai-smart-glasses/deliverables/decision-summary.md)（旗舰，[任务书](ai-smart-glasses/brief.md)，[English](ai-smart-glasses/deliverables/summary.en.md)） | 中型消费电子品牌的产品总监：明年要不要进入、以什么形态进入 | 全流程，到 MVP 实验设计和 Gate 1 评审材料 | 已跑完并写完对标，待权利人审阅 |
| [智能戒指](smart-ring/deliverables/decision-summary.md)（[任务书](smart-ring/brief.md)，[English](smart-ring/deliverables/summary.en.md)） | 健康穿戴创业团队的 PM：龙头之外还有哪个人群值得切 | 行业到机会，再到产品概念和 MVP 边界 | 已跑完并写完对标，待权利人审阅 |
| [AI 录音 / 笔记硬件](ai-recorder/deliverables/decision-summary.md)（[任务书](ai-recorder/brief.md)，[English](ai-recorder/deliverables/summary.en.md)） | 硬件公司的商业分析师：硬件加订阅算不算得过来 | 竞品拆解和可行性分析，到 Gate 1 评审材料，用户研究从简 | 已跑完并写完对标，待权利人审阅 |
| [AI 会议纪要软件](ai-meeting-notes/deliverables/decision-summary.md)（[任务书](ai-meeting-notes/brief.md)，[English](ai-meeting-notes/deliverables/summary.en.md)） | 协作产品的 PM：下一步该打哪个细分客群 | 细分测算、竞品、用户、机会排序 | 已跑完并写完对标，待权利人审阅 |

单技能案例（快速模式）：

| 案例 | 用到的 skill | 状态 |
|---|---|---|
| [追查一条被广泛转引的 AI 眼镜数字](glasses-market-size-check/deliverables/report.md)（[任务书](glasses-market-size-check/brief.md)，[English](glasses-market-size-check/deliverables/summary.en.md)） | evidence-verification | 已跑完，待权利人审阅 |
| [对智能戒指的公开评论做聚类](ring-review-clustering/deliverables/report.md)（[任务书](ring-review-clustering/brief.md)，[English](ring-review-clustering/deliverables/summary.en.md)） | user-research | 已跑完，待权利人审阅 |
| [自下而上测算 AI 会议纪要软件的 TAM/SAM/SOM](meeting-notes-tam/deliverables/report.md)（[任务书](meeting-notes-tam/brief.md)，[English](meeting-notes-tam/deliverables/summary.en.md)） | market-segmentation | 已跑完，待权利人审阅 |

## 每个案例都遵守的规则

**哪些是真的，哪些是假设**

- 市场、竞品、公开评论是真实的，每条判断带来源和检索日期。
- "我方"公司是虚构的，画像写在任务书里并标注为假设。
- 资料截止日期是实际运行当天，之后不承诺更新。

**来源**

- 只用可免费公开获取的材料。
- 仓库里只存 URL、检索日期和简短引用，不存原文，不批量存评论原文。
- 不用付费报告，不用真实访谈。用户研究只基于公开评论，需求强度的结论因此受限，案例里会写明。

**产出方式**

- 案例由 skills 实际跑出。多阶段案例用结构化模式，保留操作日志和检查点；单技能案例用技能默认的快速模式，不建工作区，只有一份带来源的报告，没有结构校验。
- 人工只改排版，不改结论。跑得不理想的地方如实保留。
- `deliverables/` 里的完整报告和评审材料由 `scripts/build_showcase.py <case>` 从工作区拼接。
- 案例展示站（卡片墙加每个案例的回放页）由 `scripts/build_showcase_site.py` 生成到 `site/`，案例清单在 `cases.json`，专业报告清单在 `references.json`，卡片插图在 `assets/`（为本站自绘的示意图，不用第三方图片）。回放页上的每一句话都取自工作区记录或交付物；装了 `markdown` 包时，报告也会被渲染成网页。在线地址：https://jin-sjh.github.io/mdp-research/site/（`main` 上 `showcase/` 有更新时由 `.github/workflows/pages.yml` 自动发布；站点需先在本地重新生成并提交）。也可以直接双击 `site/index.html` 离线查看。

**与专业报告对照**

- 展示站首页分上下两块：上面是"我们的报告"（本目录的案例），下面是"专业报告"（同一行业的公开完整报告）。两块不逐章配对，由读者对着看差距，不打分。
- 专业报告清单在 `references.json`，只收免费、免登录可读的完整报告（券商研报、研究机构报告、公开的行业网页报告），不收新闻稿、付费报告、转售摘录和媒体转述。
- 每份报告只记标题、机构、日期、页数、链接、检索日期、一句口径说明和章节目录（照录原标题，没有印刷目录的按正文标题整理并注明）；不存原文和 PDF，不转述内容。报告方与市场有利益关系的，在口径里注明。
- 多阶段案例另有 `benchmark.md`：与研究机构公开数字的对照表。对标清单在调研开始前定下，调研过程中不引用、不据此推算；决策摘要在读取对标页面之前定稿，对比发现的差异不回写调研记录。

**不伪造**

- 没有执行的实验，结果留空并标注"未执行"。
- Gate 审批只能由人签署，案例里留空并标注"待人工审批"。
- 通过 schema 校验只说明格式合规，不说明内容属实。

## 每个案例的目录

```
<case>/
  brief.md          任务书和虚构公司画像
  workspace/        skills 跑出的工作区（数据、证据索引、检查点、日志）
  deliverables/     一页决策摘要、完整报告、Excel 竞品对比表、英文摘要；旗舰另有评审材料和看板截图
  benchmark.md      与研究机构公开数字的对照表（调研完成后才写）
```

单技能案例（快速模式）只有 `brief.md` 和 `deliverables/`（`report.md`、`summary.en.md`），不做盲跑对标；需要的外部数字直接在报告里作为来源引用并写明口径。

## 完成标准

一个案例同时满足以下四条才算完成：

1. build、validate、ruff、pytest 通过。
2. 每条结论有来源和日期。
3. 多阶段案例的数字对照表写完，并解释了差异；单技能案例不要求对标。
4. 权利人本人看过并认可。
