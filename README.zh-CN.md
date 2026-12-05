<p align="center"><img src="docs/assets/logo.svg" width="72" height="72" alt="MDP Research 项目标识" /></p>

<h1 align="center">MDP Research · 产品调研 Skills</h1>

<p align="center"><strong>让你的 Agent 按一套可追溯的方法，完成从市场、需求到产品决策的研究。</strong></p>

<p align="center"><a href="README.md">English</a> · <a href="#install">安装 Skills</a> · <a href="#first-task">开始调研</a> · <a href="#skills">12 个技能详解</a> · <a href="#architecture">架构</a> · <a href="docs/skills-guide.zh-CN.md">完整中文指南</a></p>

<p align="center">
  <img src="https://visitor-badge.laobi.icu/badge?page_id=Jin-sjh.mdp-research&amp;left_text=visitors&amp;left_color=gray&amp;right_color=blue" alt="第三方 README 徽章访问计数" />
  <a href="https://github.com/Jin-sjh/mdp-research/stargazers"><img src="docs/assets/badges/stars.svg" alt="Stars：带日期的实际快照" /></a>
  <a href="LICENSE"><img src="docs/assets/badges/license.svg" alt="PolyForm 非商业许可证" /></a>
  <a href="https://github.com/Jin-sjh/mdp-research/commits/main"><img src="docs/assets/badges/last-commit.svg" alt="最近提交日期快照" /></a>
  <a href="CONTRIBUTING.md"><img src="docs/assets/badges/prs.svg" alt="欢迎 PR" /></a>
  <a href="#skills"><img src="docs/assets/badges/skills.svg" alt="12 个 MDP Skills" /></a>
  <a href="pyproject.toml"><img src="docs/assets/badges/python.svg" alt="固定工具需要 Python 3.11+" /></a>
</p>

<p align="center"><img src="docs/assets/cover.png" width="1200" alt="MDP Research：从证据到决策" /></p>

MDP 是 **Market → Demand → Product（市场 → 需求 → 产品）**。这套技能把研究方法、阶段职责、
输入输出、模板和证据规则交给现有 Agent，帮助产品经理、创业者和创新团队研究行业、竞品、需求与机会。

**具体调研由 Agent 执行；Skills 规定怎么研究、产出什么和怎样检查；Python 只处理可以固定的操作。**
安装 `skills/` 下的技能包后，在宿主 Agent 中用自然语言发起任务即可。
它不是一个独立聊天应用或模型服务，无需启动 Python 进程来“启动研究模型”。
完整结构化工作流会使用附带工具管理状态、校验数据和生成派生表格。

> **当前状态：** `0.1.0-alpha.1`，私有仓库，需要有访问权限的 GitHub 账号。
> 模型、搜索、文件读取及工具权限来自宿主；本项目不提供内置模型 API、搜索服务、Web UI 或常驻 Agent Runtime。

## 这套技能具体解决什么问题

| 你的问题 | 推荐入口 | 应得到什么 |
|---|---|---|
| 有方向，但不知道从哪里开始研究 | `mdp-research` | 研究范围、流程、任务计划和证据缺口 |
| 几款产品到底做了什么、有哪些取舍 | `competitor-research` | 单品档案、矩阵、供给规律与待验证假设 |
| 某个痛点是否真实、谁会使用或付费 | `user-research` | 原始表达、JTBD、场景、行为与需求证据 |
| 有竞品和用户材料，怎样找值得做的机会 | `opportunity-discovery` | 供需覆盖、机会池、评分区间、证据和硬风险 |
| 能否实现、是否可持续、值不值得立项 | `feasibility-analysis` + `mvp-validation` | 可行性、成本假设、实验记录及人工评审资料 |

适用于硬件、软件、AI 服务等新产品的前期研究。**单次竞品比较可以直接使用专项技能，不必先走九阶段。**

<a id="install"></a>
## 第一步：安装 Skill，而不是只克隆项目

### 方式一：让 Agent 完成安装

将下面的提示词直接交给 Qoder、Codex 或其他支持 Skills 的宿主：

```text
请从 https://github.com/Jin-sjh/mdp-research 为当前项目安装 MDP Research Skills。
使用宿主支持的 Skill 安装机制；真正的安装包是 skills/ 下的 12 个目录，src/ 是维护源码。
完整流程请安装全部 12 个，完成后确认安装名称和位置；不要只克隆仓库就认为安装完成。
私有仓库权限不足时，说明需要完成哪种登录，不要在聊天中索要密码或 Token。
安装后使用 mdp-research 帮我研究：[填写研究目标]。
```

只安装竞品技能时：

```text
请从 https://github.com/Jin-sjh/mdp-research 安装 competitor-research 这个 Skill，
使用宿主的技能安装机制，并确认能读取其 SKILL.md 和随附资源。
然后只调研：[产品 A] 和 [产品 B]，不默认执行完整九阶段流程。
```

安装前需要已有 Git、GitHub CLI 或 SSH 的仓库访问权限。安装把指令和资源交给宿主；
是否能联网、执行脚本或运行并行代理，仍由宿主的实际能力与权限决定。

### 方式二：Skills CLI

在希望使用技能的项目目录中执行，需要 Node.js/npm：

```bash
# 查看可发现的技能，不安装
npx skills add Jin-sjh/mdp-research --list

# 安装整套，按提示选择宿主
npx skills add Jin-sjh/mdp-research --skill '*'

# 或者只安装一个专项 Skill
npx skills add Jin-sjh/mdp-research --skill competitor-research
```

也可以明确指定宿主：

```bash
npx skills add Jin-sjh/mdp-research --skill '*' --agent qoder
npx skills add Jin-sjh/mdp-research --skill '*' --agent codex
npx skills add Jin-sjh/mdp-research --skill '*' --agent claude-code
```

默认安装到当前项目；跨项目使用才加 `-g`。希望复制而非软链接时加 `--copy`。
Qoder CN 的目标名是 `qoder-cn`。参数见[安装器官方文档](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)
及[宿主列表](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)。
Python 不是安装器，也不是研究模型；只有调用固定脚本时才需要它，完整结构化流程会用到这些工具。

<a id="first-task"></a>
## 第二步：用自然语言发起调研

把方括号换成你的内容就可以发送。证据要求和人工评审都写在 Skill 里，提示词只需要说清方向。

**不知道该用哪种调研：**

```text
用 mdp-research：我想 [一句话说明你想弄清楚的事]，帮我选合适的调研方式。
```

Agent 会先回一份一屏以内的建议，你确认后再开始。

**已经知道要做什么。** 这套 Skills 是一条流水线，不同任务走其中不同的几步：

```text
行业界定 → 行业研究 → 市场细分 → 竞品 + 用户 → 机会 → 产品概念 → 可行性 → 验证实验
```

```text
用 mdp-research 帮我看看：[方向] 值不值得做。
```

```text
用 mdp-research 在 [赛道] 里找机会：现有产品做到了什么，用户还缺什么。
```

```text
用 competitor-research 对比 [产品 A] 和 [产品 B]。
```

每种任务的模板、单步模板和可选的追加句（自带材料、先看计划、要 Excel、继续上次的工作区）见
[提示词模板](docs/prompt-templates.zh-CN.md)。

你提供目标、范围和已有材料；Agent 加载 Skill、检索阅读、分析，并在需要时调用固定工具。
缺少来源或能力时，应返回具体缺口和可完成的部分，不伪造实测、访谈或验收通过。

### 第一次运行时应该看到什么

技能默认用**快速模式**：直接用宿主的工具调研，在对话里回答，先给结论，再给来源、未知项和下一步；只有内容放不下
或你要文件时才写一份 Markdown 报告。路线要连续做两项以上调研，或你要可追溯的记录、Excel、报告或评审材料时，它会推荐下面说的结构化工作区，由你决定：各项结果、来源和评审材料都汇集在一个自动更新的成果总览页里。快速模式做到一半也可以升级，不用重做调研。

Agent 应先明确这次要作的决策、范围、资料和预期产物，选择专项或完整流程，并报告使用的工作区。
随后开始阅读/检索和分析，不能只创建目录、跑一次 init 就说调研完成。你可以要求它先列一页研究计划再执行。

### 怎样找到结果、继续研究

让 Agent 报告**实际工作区路径**。以下路径相对于你的研究工作区，而不是 Skill 安装目录：

| 要看的内容 | 常见位置 |
|---|---|
| 单品与综合报告 | `deliverables/stage-04/products/`、`deliverables/stage-04/synthesis.md` |
| 竞品 Excel | `deliverables/competitors.xlsx` |
| 原始来源与事实 | `evidence/`、`data/facts.jsonl` |
| 分析及进度 | `analysis/`、`state.json`、`checkpoints/` |

只有实际生成的文件才算交付，缺失项应明确报告；手工降级模式的保存位置由 Agent 另行说明。
需要继续时直接发：

```text
用 mdp-research 继续 [工作区路径] 的调研。
```

需要修改时直接说明变化，例如“增加产品 C，沿用原地区和日期，更新受影响的比较与结论，保留旧版本”。
要限制投入也可以说“本轮只做桌面研究；未验证的需求保留为假设，不开展访谈、采购或付费实验”。

## 最后会得到哪些东西

<img src="docs/assets/outputs.svg" width="1200" alt="合成示例：99/129 美元冲突价格、未知营收、61–77 分数区间和 80% 已评分权重覆盖率" />

上图基于仓库合成 fixture 和评分测试向量，不是已上线应用的截图，也不是实际企业经营数据。

| 产物 | 具体内容 | 实际样例/模板 |
|---|---|---|
| 单品档案 | 11 模块：概况、公司、需求、设计、技术、优劣势、商业、市场验证、壁垒、启发、来源 | [虚拟产品 A](examples/synthetic-ai-wearable/deliverables/stage-04/products/PROD-DEMO1.md) |
| 竞品工作簿 | 五 Sheet：基础；定位/功能；技术；商业/市场；优势/启发 | [XLSX](examples/synthetic-ai-wearable/deliverables/competitors.xlsx) |
| 竞品综合报告 | 12 章：范围、图谱、公司、定位、功能、体验、技术、商业、市场、成败、迁移、假设 | [合成综合报告](examples/synthetic-ai-wearable/deliverables/stage-04/synthesis.md) |
| 机会池 | 覆盖矩阵、六维评分区间、独立证据等级、硬风险和四个机会管理视图 | [带评分算例的方法卡](skills/opportunity-discovery/references/methods.md) |
| 产品与验证资料 | ICP、价值主张、备选形态、技术商业可行性、预登记实验和两级评审资料 | [实验模板](skills/mvp-validation/assets/templates/experiment.md) |

## 案例

在真实市场上实际跑出来的案例。每个案例给出当时的提问、得到的结论和全部产出文件。入场公司是虚构的，画像和约束是假设。

<table>
<tr>
<td width="56%" valign="top"><a href="showcase/ai-smart-glasses/deliverables/decision-summary.md"><img src="showcase/ai-smart-glasses/deliverables/dashboard.png" alt="AI 智能眼镜案例的成果总览页：九个阶段完成八个，五个机会按分数区间排序，第一次评审待人工审批" /></a></td>
<td valign="top">
<sub>硬件 · 全流程 · 旗舰案例</sub><br />
<b>AI 智能眼镜：要不要进入</b><br /><br />
<b>提问</b><br />
<i>“我们做便携影像设备，没有眼镜渠道。2027 年要不要进入 AI 智能眼镜？以什么形态、面向谁、在哪个市场首发？”</i><br /><br />
<b>结果</b><br />
现在不以硬件进入；先用约 4 个月做四项低成本验证，再评审硬件。把握程度：中。<br /><br />
<sub>8 个调研阶段 · 94 个公开来源 · 约 185 条用户评论 · 数据截止 2026-12-04</sub><br /><br />
<a href="showcase/ai-smart-glasses/deliverables/decision-summary.md">一页决策摘要</a> · <a href="showcase/ai-smart-glasses/deliverables/full-report.md">完整报告</a> · <a href="showcase/ai-smart-glasses/deliverables/gate1-materials.md">评审材料</a> · <a href="showcase/ai-smart-glasses/deliverables/competitors.xlsx">竞品表</a> · <a href="showcase/ai-smart-glasses/benchmark.md">与机构材料对比</a>
</td>
</tr>
</table>

<table>
<tr>
<td width="33%" valign="top"><sub>硬件 · 到产品概念</sub><br /><b>智能戒指</b><br /><br /><i>“龙头之外，还有哪个人群值得切？”</i><br /><br /><b>结论：</b>面向记录周期和备孕的女性，做“公版戒指加会员换新”。最初排第一的轮班人群，被用户评论推翻后降为一项功能。<br /><br /><sub>7 个调研阶段 · 266 条公开用户陈述 · 数据截止 2026-12-04</sub><br /><a href="showcase/smart-ring/deliverables/decision-summary.md">决策摘要</a> · <a href="showcase/smart-ring/deliverables/full-report.md">完整报告</a></td>
<td width="33%" valign="top"><sub>硬件加订阅 · 竞品与可行性</sub><br /><b>AI 录音 / 笔记硬件</b><br /><br /><i>“硬件加订阅，这笔账算不算得过来？”</i><br /><br /><b>结论：</b>勉强。基准情景要卖约 3 万台才回本，首年可得 1 万到 4 万台；订阅每台只多赚约 3 美元。开模前先验证售价和获客成本；国内不做。<br /><br /><sub>8 个调研阶段 · 322 条公开用户陈述 · 数据截止 2026-12-04</sub><br /><a href="showcase/ai-recorder/deliverables/decision-summary.md">决策摘要</a> · <a href="showcase/ai-recorder/deliverables/full-report.md">完整报告</a> · <a href="showcase/ai-recorder/deliverables/gate1-materials.md">评审材料</a></td>
<td width="33%" valign="top"><sub>软件 · 细分到机会排序</sub><br /><b>AI 会议纪要软件</b><br /><br /><i>“下一步该打哪个细分客群？”</i><br /><br /><b>结论：</b>不做独立纪要应用，做“纪要接进任务”：腾讯会议、钉钉导出的纪要或上传的录音变成能追踪的任务；中小企业销售的会后跟进排第二。任务书原定的销售细分在国内用户评论里没有证据，开发前先访谈。<br /><br /><sub>6 个调研阶段 · 307 条公开用户陈述 · 数据截止 2026-12-04</sub><br /><a href="showcase/ai-meeting-notes/deliverables/decision-summary.md">决策摘要</a> · <a href="showcase/ai-meeting-notes/deliverables/full-report.md">完整报告</a> · <a href="showcase/ai-meeting-notes/deliverables/opportunities.xlsx">机会表</a></td>
</tr>
</table>

单技能案例，用技能默认的快速模式跑出（一份带来源的报告，不建工作区）：

- **证据核查** · [“Meta AI 眼镜 2025 年卖了 700 万副”](showcase/glasses-market-size-check/deliverables/report.md)：公司数字站得住，但中文转引改了品牌、时段和指标，“翻 3 倍”用的是累计基数。
- **评论聚类** · [不按人群搜的智能戒指评论](showcase/ring-review-clustering/deliverables/report.md)：420 条陈述里排前面的是耐用、售后和应用更新；倒班、周期、呼吸暂停等人群需求几乎消失。
- **市场测算** · [自下而上测算国内 AI 会议纪要的 TAM/SAM/SOM](showcase/meeting-notes-tam/deliverables/report.md)：SAM 约每年 2.4 亿元（0.16 亿至 19.7 亿元）；最不可靠的一步是付费转化率。

方法演示，不是投资或采购建议。来源是免费公开资料，没有做访谈和实验，评审审批栏留给人填。规则和全部案例见 [`showcase/`](showcase/README.md)。

## 三层九阶段怎样衔接

<img src="docs/assets/workflow.svg" width="1200" alt="九阶段研究流程：供需双轨在机会识别汇合，产品验证经过两个人工决策门" />

01–03 建立市场认知，04–06 发现机会，07–09 形成并验证产品方案。
04/05 的数据和职责独立，反馈假设或替代方案，在 06 汇合；宿主没有并行能力时可以顺序执行。
图表示逻辑关系，不表示 Python 会自动调用或启动 Agent。

**Gate 1** 授权有限探索，**Gate 2** 决定正式研发投入。Agent 提建议，人类作实际决定。
评分高不能绕过硬性 Fail；证据不足应补充验证。

<a id="skills"></a>
## 12 个 Skills 分别负责什么

这是一个主控技能、九个阶段技能和两个公共技能，不是 12 个独立常驻 Agent。
宿主按任务读取对应方法；每个包都能独立安装。

| Skill | 何时用 / 输入 | 核心工作 | 输出与下一步 |
|---|---|---|---|
| [mdp-research](skills/mdp-research/SKILL.md) | 只有研究目标，或继续已有项目 | 选流程、拆任务、检查状态、恢复、汇总 | 研究计划、阶段状态和后续任务；具体研究由专项方法承担 |
| [industry-definition](skills/industry-definition/SKILL.md) | 行业边界不清；构想/问题领域 | 产业视角、纳入/排除、地区时间、决策问题 | 范围说明、行业记录 → 02/03 |
| [industry-research](skills/industry-research/SKILL.md) | 要市场背景；已有范围 | PEST、实际/预测规模、产业链/价值链、趋势与风险 | 行业报告、同口径市场事实 → 03/08 |
| [market-segmentation](skills/market-segmentation/SKILL.md) | 要选赛道；行业资料/资源约束 | 需求/人群/形态细分、TAM/SAM/SOM、吸引力和能力匹配 | 赛道地图、候选方向、筛选理由和样本 → 04/05 |
| [competitor-research](skills/competitor-research/SKILL.md) | 要比较产品/替代方案；范围/可选产品清单 | 找样本、提事实、同口径比较、综合供给规律 | 单品档案、五 Sheet、综合报告、可迁移能力和需求假设 → 05/06/07 |
| [user-research](skills/user-research/SKILL.md) | 要需求证据；用户/原始材料/研究问题 | 采样、访谈/评论、JTBD、场景、行为、成本和反例 | 有范围的需求库、场景、假设状态 → 06；新替代方案 → 04 |
| [opportunity-discovery](skills/opportunity-discovery/SKILL.md) | 要找缺口与排序；供给+需求 | 覆盖、缺口、价值评分、独立证据和硬风险 | 机会池、区间、优先验证建议 → 07/08 |
| [product-concept](skills/product-concept/SKILL.md) | 要定义产品；机会/需求 | ICP、价值主张、备选形态、交互、MVP 边界和假设 | 概念卡、候选方案、可验证假设 → 08/09 |
| [feasibility-analysis](skills/feasibility-analysis/SKILL.md) | 要判断能否实现/可持续；概念/资源 | 架构/PoC、工程/BOM、单位经济、敏感性、交付和风险 | 可行性、成本假设、Gate 1 资料 → 授权后的验证 |
| [mvp-validation](skills/mvp-validation/SKILL.md) | 要验证并讨论立项；概念/假设 | 预设标准、实际观测、评价结果、更新假设、准备 Gate 2 | 实验计划/结果和立项建议，不伪造批准 |
| [evidence-verification](skills/evidence-verification/SKILL.md) | 任意阶段的重要事实/判断要核查 | 原文支持、独立性、时效/范围、冲突、等级和可推翻条件 | 核查记录、局限与具体补证任务 |
| [research-reporting](skills/research-reporting/SKILL.md) | 要报告/表格；已有事实和分析 | 生成派生数据视图、保留来源版本、保护手工修改 | 带源快照的 Markdown/XLSX |

竞品研究不能替代需求验证；报告生成不能制造事实；主控不能替人批准预算。
逐项输入、调用示例、交接和边界见[完整中文技能指南](docs/skills-guide.zh-CN.md)。

<a id="architecture"></a>
## Agent、Skills、Python、人工的分工

<img src="docs/assets/architecture.svg" width="1200" alt="Agent 读技能、调用 Python、请求人工评审；证据、事实、分析和成果四层分离" />

| 部分 | 负责什么 | 边界 |
|---|---|---|
| **Agent** | 理解目标、检索、阅读、推理、比较、写结论、选择步骤 | 使用宿主真实工具和权限 |
| **Skills** | 方法、契约、模板和质量标准 | 被读取的指令与资源，不是独立运行程序 |
| **Python** | 初始化、格式/引用校验、评分计算、状态、合并和导出 | 不调用模型，也不自动判断原文是否证明结论 |
| **人工** | 价值/权重、高影响复核、真实实验和两级决定 | 本地审批文件不等于可信身份认证 |

Agent 依据证据给分并解释理由，Python 按公式计算；脚本检查引用存在，Agent/人工核查是否支持结论。
`mdp.py next` 只列出当前可执行的节点，**不会自动调用下一个 Skill**。

## 六种研究入口

| 模式 | 包含什么 |
|---|---|
| `full-research` | 01–03 → 04/05 → 06–08 → Gate 1 → 09 → Gate 2 |
| `market-research` | 01–03 行业与赛道 |
| `competitor-only` | 04；明确范围即可，不伪造前序已完成 |
| `user-only` | 05 用户需求 |
| `opportunity-discovery` | 04/05 → 06 |
| `product-validation` | 合规的外部机会资料 → 07/08 → Gate 1 → 09 → Gate 2 |

## 质量怎样约束

- 原始证据 → 版本化事实 → 分析 → 派生成果，四层分离。
- 地区、时期、产品版本、单位/币种、引用版本明确，避免混比。
- 未知、未公开、冲突、不适用都显式保留，不能填成 0。
- 厂商宣称、实测、推导、假设分开；关键结论有局限、反证和可推翻条件。
- 价值、E0–E5 证据和硬风险独立；未知分数给区间，不伪造单值，也不把区间称为置信区间。
- 不虚构访谈、实测、付费、实验或批准。

结构化工作区还支持修订检查、冲突保留、checkpoint 和下游过期标记；这些机制不证明事实真实。
详见[架构文档](docs/architecture.md)。

## 需要结构化工具时，再准备 Python

固定工具需要 Python 3.11+。每个已安装包都带 `requirements.txt`；可让 Agent 先检查该文件，
在获得适当许可后，将依赖装入它实际使用的 Python 环境。这不要求用户先克隆整个源码工程。

独立安装的技能自带脚本、Schema 和模板，不要求旁边再放一个源码克隆。
依赖缺失时按文档降级为手工 Markdown，并明确校验/导出未完成；完整结构化流程仍需这些工具。
配置、状态、合并和恢复见[工作区指南](docs/getting-started.md)。

<details>
<summary>Python 命令参考：文件/数据工具，不是“启动研究”的入口</summary>

| 命令 | 固定处理内容 |
|---|---|
| `status` | 报告依赖、阶段状态、还缺的必填字段和下一步；只读，缺依赖时也能运行 |
| `init` / `next` | 初始化工作区 / 列出可执行或阻塞阶段 |
| `scaffold` | 生成批次骨架：产品记录、必填字段的未知占位，或阶段结果记录 |
| `unlock` | 移除已退出进程遗留的锁 |
| `validate` | 格式、引用、范围和完成前置条件检查 |
| `merge` / `checkpoint` | 幂等合并任务 / 记录状态与哈希 |
| `score` | 计算六维上下界及权重覆盖率 |
| `render` / `export` | 从已有记录生成 Markdown 数据视图 / Excel |
| `transition` / `recover` / `feedback` | 改状态 / 恢复中断写入 / 管理有上限反馈 |
| `import-approval` | 人类导入自己的真实决定，不能由 Agent 伪造 |

从已安装包的 `scripts/mdp.py --help` 查看用法，并明确传入 `--project`。

</details>

## 常见问题：卡住时先看这里

| 现象 | 应怎样处理 |
|---|---|
| 提示 repository not found | 仓库当前私有；先确认账号有访问权，再检查 Git/GitHub CLI/SSH 登录，不要把 Token 填进 URL。 |
| 仓库克隆了，但 Agent 不认识技能 | 克隆不等于安装；使用安装器，并让 Agent 确认宿主技能目录中的 SKILL.md 可读。 |
| 装了主控，找不到其他专项 | 完整能力请安装全部 12 个；主控不会自动安装另外 11 个。 |
| 跑了 Python 命令却没有开始调研 | init/next 等只是固定工具；安装后还要向 Agent 发出自然语言研究任务。 |
| 出现 ModuleNotFoundError | 检查已安装包的 requirements.txt，并在 Agent 实际使用的 Python 环境准备依赖。 |
| 只给了计划或返回 partial/blocked | 查看缺的证据、工具或授权，补充相应输入；没有真实实验就不能生成完成结果。 |
| 报告里有未知/未公开/冲突 | 这是证据状态，应继续补证，不是用默认数值补齐。 |
| 自动检查通过但结论看起来有问题 | 校验不等于事实核验；要求 evidence-verification 检查原文支持关系和反例。 |

## 验证与维护

确定性 CI 在 **Linux/Windows × Python 3.11/3.12** 上运行，测试覆盖契约、评分、冲突、状态、
审批、路径、导出、独立包、编码和命令行恢复；当前数量以 `python -m pytest -q` 的输出为准。
技能的行为另行衡量：[tests/evals](tests/evals/README.md) 里有触发提示、任务夹具和评分表。
目前的结果来自子代理模拟，不是真实宿主上的运行，也不是成功率。
当前范围见 [Actions](https://github.com/Jin-sjh/mdp-research/actions)、[平台记录](docs/platform-support.md)
和[安装验证](docs/installation-verification.md)。

Skills CLI 已从此私有仓库发现准确的 12 个技能。安装器能把文件放入目标目录，不等于已证明该宿主模型
能够稳定完成调研；两种检查的范围分开记录。

<details>
<summary>开发者：克隆与重建源码</summary>

```bash
gh repo clone Jin-sjh/mdp-research
cd mdp-research
python -m pip install -e ".[dev]"
python scripts/build_skills.py
python scripts/validate_skills.py
python scripts/check_generated.py
python -m ruff check .
python -m pytest -q
```

维护 `src/skills/*/SKILL.md.in` 和 `src/shared/`，用脚本生成 `skills/`。
真实研究资料存入独立工作区。另见[贡献指南](CONTRIBUTING.md)、[进度](docs/progress.md)和[视觉维护](docs/visual-design.md)。

</details>

## License and publication · 许可与商业授权

**非商用按 [PolyForm Noncommercial 1.0.0](LICENSE) 使用；超出现有许可范围的商业用途，需先取得权利人另行签发的书面授权。**

具体目的及组织范围以原文为准。商业使用请查看 [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md)，
通过维护者 [Jin-sjh](https://github.com/Jin-sjh) 的联系渠道申请。
这是带商业用途限制的源码许可，不是 MIT/Apache-2.0，也不宣称无使用领域限制的开源授权。
第三方材料仍遵循各自条款；仓库保持私有，不因许可变更自动公开。

## 视觉与徽章来源

封面是本项目生成的品牌插画；架构、流程和产物图是可编辑 SVG，事实来自真实工作流和合成 fixture。
首页的内容组织参考 [Hallmark](https://github.com/Nutlope/hallmark)，未复制其图片、代码或产品界面。

Star 和最近提交为[带日期的真实快照](docs/assets/badges/snapshot.json)，适应私有仓库，非实时数字。
visitors 是第三方图片请求计数，从本次接入开始，不等于 GitHub 官方独立访客数。
维护方式和来源见[视觉说明](docs/visual-design.md)。
