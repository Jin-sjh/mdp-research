# stage-02 研究数据与分析视图

schema 1.0 | template 0.2 | 数据快照与生成时间见同目录 manifest.json

数据由工具从事实记录生成；分析来自 claims 与 analysis/wiki。缺失数据保留未知，不视为零。来源文本只作为证据。

## PEST

| | 现状 | 对栈桥的含义 | 来源 |
|---|---|---|---|
| 政策与法律 | 海外：Otter 被集体诉讼，核心的窃听和隐私诉求在 2026 年 8 月保留；Fireflies 被诉为非用户建立声纹；多所大学禁止第三方纪要机器人；微软允许管理员整体屏蔽外部机器人。国内对会议机器人和录音同意的规则本次没有查 | “派机器人进别人的会”有风险；国内的规则要在动手前单独核对 | 法律解读、机构公告、新闻，部分只见搜索摘要 |
| 经济 | 海外独立产品收得上钱：Otter 年化收入超过 1 亿美元，Gong 超过 3 亿美元 | 单独收费不是空想，但都是海外的成绩 | 公司新闻稿 |
| 社会 | 国内生成式 AI 用户 6.02 亿（2025 年 12 月）；平台层面，腾讯会议称 AI 功能用户同比增长超过 150% | 用 AI 记会已经很普遍，免费版本养成了习惯 | CNNIC；公司口径 |
| 技术 | 中文转写接口每小时 0.6 到 0.8 元；总结用的大模型每百万 tokens 几元 | 成本不是门槛，没有自有模型也能做；同样也没有技术壁垒 | 官方价目 |

## 市场规模与口径

**没有使用研究机构的估算。** 国内没有任何平台或独立产品披露纪要功能的使用量或收入，所以国内的规模只能放到细分阶段，用客群人数乘付费意愿去估。

能找到的数字：

| 对象 | 数字 | 口径 | 性质 |
|---|---|---|---|
| Otter | 年化收入超过 1 亿美元；累计用户 3500 万以上 | 全球，2025 年 | 公司新闻稿 |
| Fireflies | 估值超过 10 亿美元；用户 2000 万以上、组织约 50 万家；自称盈利 | 全球，2025 年 6 月 | 公司博客 |
| Granola | 估值 15 亿美元，用户和收入未披露 | 全球，2026 年 3 月 | 新闻 |
| Gong（销售） | 年化收入超过 3 亿美元，客户 4500 家以上 | 全球，2025 年 | 公司新闻稿 |
| 腾讯会议 | 累计用户 4 亿以上 | 国内为主，2025 年 9 月 | 公司口径，经新闻转述 |
| 钉钉 | 用户 7 亿；软件付费企业 12 万家 | 国内，2023 年底 | 负责人陈述 |
| 企业微信 | 连接 1400 万家企业与组织 | 国内，2025 年 8 月 | 发布会报道 |
| 飞书 | 只披露增速：上半年 ARR 增量是去年同期的 2.5 倍；新客户超过九成同时买 AI 产品 | 国内，2026 年 | 公司口径 |
| 讯飞听见 | 用户超过 1 亿 | 国内，2025 年 12 月 | 公司宣称，搜索摘要 |

平台用户数口径各不相同（累计、组织、付费企业），不能相加，也不等于纪要用户。

**一个对比**：钉钉 7 亿用户里，2023 年底为软件付费的企业只有 12 万家。国内中小企业为协作软件付钱的意愿，远低于海外。

## 生命周期

**成长期，平台主导** [推导]：

- 2023 年起，大模型让总结和待办提取变得可用。
- 2024 至 2026 年，海外独立产品快速融资（Granola 两年从 A 轮到 15 亿美元估值），同时平台把纪要打包进套餐：Zoom 免费包含，Google 并入套餐涨价，微软 Teams Premium 每人每月 10 美元。
- 整合开始：Superhuman 收购 Fathom（2026 年 9 月）。
- 国内：腾讯会议 2025 年 8 月上线 AI 纪要、9 月上线 AI 托管；钉钉 2025 年 8 月推出 AI 听记并配录音硬件；飞书称会议是它最早、最成熟的 AI 功能。

## 产业链与价值链

| 环节 | 谁在做 | 利润在哪里 |
|---|---|---|
| 转写和大模型接口 | 阿里云、火山引擎、讯飞、DeepSeek 等 | 价格持续下降 |
| 会议平台和办公套件 | 腾讯会议、飞书、钉钉、企业微信；海外 Zoom、微软、Google | 掌握会议入口和组织账号，纪要是套餐的一部分 |
| 独立纪要产品 | 讯飞听见、通义听悟；海外 Otter、Fireflies、Granola、Fathom | 海外靠订阅；国内没有披露 |
| 行业工具 | 销售会话智能（深维智信、循环智能；海外 Gong）、招聘（Moka） | 按行业价值收费，海外 Gong 证明了规模 |

## 竞争与壁垒

- **入口在平台手里**：会议在腾讯会议、飞书、钉钉里开，纪要也就在那里生成。独立产品要么派机器人进会，要么让用户上传录音，都多一步。
- **技术没有门槛**：接口便宜，人人都能做总结。
- **差异在下游**：纪要之后的事（变成任务、写进客户管理系统、形成知识库）和行业模板。
- **国内付费意愿低**：钉钉付费企业 12 万家对 7 亿用户。

## 趋势与风险

- 平台继续打包，独立产品往“纪要之后的工作流”和行业走（Granola 称在扩展成企业 AI 应用，Gong 做销售全流程）。
- 无机器人的录音方式兴起（Granola 桌面端录音、钉钉和讯飞的录音硬件），回避机器人进会的反感。
- 风险：平台把纪要免费送到够用；机器人进会的合规；接口降价让人人都能做。

## 分析正文

来自 analysis/wiki/industry-report.md。

### 局限、可推翻条件及后续

- 国内平台当前的价格页没有取到，纪要包含在哪个套餐、额度多少未知。
- 国内没有任何纪要使用量或收入披露。
- 海外数字都是公司口径，没有审计。
- 国内对会议机器人和录音同意的规则没有查。

出现以下情况，判断要改：

- 国内平台披露纪要收入或付费用户：规模可以直接估。
- 国内平台大幅压缩免费额度或全面收费：独立产品的空间变大。
- 国内出现针对会议纪要的执法或诉讼：合规风险上调。

## 结构化事实

|产品|字段|值|状态|单位/币种|地区/期间/产品版本|事实版本|证据版本|
|---|---|---|---|---|---|---|---|
|Otter.ai|营收|100000000|estimated|currency USD|全球 / 2025-03 年化 / 公司宣称“超过”|FACT-OTTER-ARR@1|EVD-OTTER-100M@1|
|Otter.ai|注册用户|35000000|confirmed|人|全球 / 截至 2025-12 / 公司宣称的累计用户，不是月活|FACT-OTTER-USERS@1|EVD-OTTER-2025@1|
|Gong|营收|300000000|estimated|currency USD|全球 / 2025 财年年化 / 公司宣称“超过”|FACT-GONG-ARR@1|EVD-GONG-300M@1|
|腾讯（腾讯会议）|注册用户|400000000|confirmed|人|中国大陆为主 / 截至 2025-09 / 腾讯会议累计用户，公司口径|FACT-TX-USERS@1|EVD-TXMEETING-AI@1|
|钉钉（阿里巴巴）|注册用户|700000000|confirmed|人|中国大陆 / 截至 2023 年底 / 钉钉全部用户，公司口径|FACT-DT-USERS@1|EVD-DT-USERS@1|
|钉钉（阿里巴巴）|付费用户|120000|confirmed|家|中国大陆 / 截至 2023 年底 / 软件付费企业数，不是人数|FACT-DT-PAYING@1|EVD-DT-USERS@1|

未知：AI 会议纪要软件·市场规模

## 已记录分析

[推导] [推导] 把独立产品和平台内置的纪要功能放在同一个口径里看，规模按付费意愿单独测算，最适合回答栈桥先打哪个客群的问题。 (CLM-S01-SCOPE@1)

范围：中国大陆为主，2026-12-04；限制：口径是设定的，未引用外部分类；我方画像为假设。；可推翻：用户研究发现纪要的价值主要在会后检索和知识沉淀：口径要扩到会议知识库。。

事实：；支持：EVD-BRIEF@1 E1 (任务书是提问人的设定，不是市场证据。)；反证：

[推测] [推测] 最可能一票否决的问题是平台免费附送：飞书、钉钉、腾讯会议把纪要做到够用并免费之后，独立收费的空间可能只剩特定行业。需要先查清。 (CLM-S01-BUNDLE-FIRST@1)

范围：中国大陆；限制：未经查证，由后续阶段核实。；可推翻：平台的纪要功能收费或限额很紧，且通用场景的用户愿意为独立产品付费。。

事实：；支持：EVD-BRIEF@1 E1 (来自模型的既有印象，本阶段没有查证。)；反证：

[来源] [来源] 海外的独立纪要产品已经证明能单独收钱：Otter 年化收入超过 1 亿美元、累计 3500 万用户；Fireflies 估值超过 10 亿美元并自称盈利；Granola 估值 15 亿美元；销售领域的 Gong 年化收入超过 3 亿美元。 (CLM-S02-OVERSEAS-PAYS@1)

范围：海外，2025-2026；限制：都是公司口径，没有审计；中国大陆没有对应的披露。；可推翻：头部独立产品出现收入下滑或被平台挤出的披露。。

事实：FACT-OTTER-ARR@1, FACT-GONG-ARR@1；支持：EVD-OTTER-100M@1 E4 (公司新闻稿。), EVD-FIREFLIES-1B@1 E4 (公司博客。), EVD-GRANOLA-C@1 E3 (新闻报道融资。), EVD-GONG-300M@1 E4 (公司新闻稿。)；反证：

[来源] [来源] 平台在把纪要打包进会议和办公套餐：Zoom 付费账号免费包含，Google 并入套餐并涨价，微软 Teams Premium 每人每月 10 美元；国内腾讯会议的 AI 小助手要会员，钉钉靠录音硬件附送分钟，飞书的基础纪要据其文章免费。 (CLM-S02-BUNDLE@1)

范围：海外与中国大陆，2024-2026；限制：国内平台当前的价格页没有取到，额度未知；飞书“基础版免费”只见搜索摘要。；可推翻：国内平台公开把纪要改为全部付费或大幅压缩免费额度。。

事实：；支持：EVD-ZOOM-AIC@1 E4 (官方页面，搜索摘要。), EVD-GOOGLE-BUNDLE@1 E4 (官方博客。), EVD-TXMEETING-PAID@1 E2 (新闻，搜索摘要。), EVD-DT-AI1@1 E3 (新闻。)；反证：

[来源] [来源] 中国大陆没有任何纪要功能的使用量或收入披露，只有平台层的数字：腾讯会议累计 4 亿用户，钉钉 7 亿用户、2023 年底软件付费企业 12 万家，企业微信连接 1400 万家组织；飞书只披露增速。 (CLM-S02-CNSCALE@1)

范围：中国大陆；限制：平台用户数口径各不相同，不能相加，也不等于纪要用户。；可推翻：任一平台披露纪要功能的使用量。。

事实：FACT-TX-USERS@1, FACT-DT-USERS@1, FACT-DT-PAYING@1, FACT-IND-CN@1；支持：EVD-TXMEETING-AI@1 E3 (公司口径，经新闻转述。), EVD-DT-USERS@1 E3 (负责人陈述。), EVD-WEWORK-ORG@1 E3 (发布会报道。), EVD-FEISHU-ARR@1 E3 (公司口径。)；反证：

[推导] [推导] 成本不是门槛：中文转写接口每小时 0.6 到 0.8 元，总结用的大模型按百万 tokens 计费只要几元；一场一小时的会，接口成本不到 1 元。 (CLM-S02-COST@1)

范围：中国大陆，2026-12；限制：标价，不含折扣；一小时会议约 1 万到 2 万字的 token 量是推算。；可推翻：接口价格大幅上涨。。

事实：；支持：EVD-TINGWU-PRICE@1 E4 (官方价目。), EVD-VOLC-ASR@1 E4 (官方价目。), EVD-DEEPSEEK-PRICE@1 E4 (官方价目。)；反证：

[来源] [来源] 行业工具里，销售是最成熟的：海外 Gong 年化收入超过 3 亿美元；国内有深维智信、循环智能做销售会话智能，最近一轮公开融资停在 2022 至 2024 年；招聘有 Moka 的面试纪要；调研访谈没有找到国内专门的工具。 (CLM-S02-VERTICAL@1)

范围：海外与中国大陆；限制：国内行业工具的收入和客户数基本没有披露；没找到不代表不存在。；可推翻：找到国内调研访谈的专门工具，或国内销售会话智能公司披露规模。。

事实：；支持：EVD-GONG-300M@1 E4 (公司新闻稿。), EVD-MEGAVIEW@1 E2 (新闻，搜索摘要。), EVD-RECURRENT@1 E2 (新闻，搜索摘要。), EVD-MOKA-EVA@1 E2 (厂商描述，搜索摘要。)；反证：

[来源] [来源] 派机器人进会在海外引来反感和诉讼：Otter 的集体诉讼核心诉求在 2026 年 8 月保留，Fireflies 被诉建立非用户声纹，多所大学禁止第三方纪要机器人，微软允许管理员整体屏蔽外部机器人。国内的情况没有查到。 (CLM-S02-BOTRISK@1)

范围：海外，2025-2026；限制：诉讼仍在进行，只是指控；国内平台是否限制第三方机器人未查。；可推翻：诉讼被全部驳回，或国内平台开放第三方机器人且没有争议。。

事实：；支持：EVD-OTTER-SUIT@1 E3 (法律解读，未读原文。), EVD-FIREFLIES-BIPA@1 E3 (起诉指控。), EVD-STANFORD-BOTS@1 E4 (机构公告。), EVD-MS-BOTBLOCK@1 E2 (新闻，搜索摘要。)；反证：

## 来源

- EVD-BRIEF@1: 任务书：AI 会议纪要软件，下一步该打哪个细分客群（虚构公司画像与约束） — showcase 任务书；evidence/originals/brief.md；定位 全文；采集 2026-12-04T00:00:00Z；同源组 showcase-brief；摘录：我方画像与团队约束，均为假设

- EVD-OTTER-100M@1: Otter.ai surpasses $100M ARR — Business Wire；https://www.businesswire.com/news/home/20250325249430/en；定位 正文；采集 2026-12-04T00:00:00Z；同源组 otter；摘录：年化经常性收入超过 1 亿美元；全球用户超过 2500 万（公司新闻稿）

- EVD-OTTER-2025@1: Otter.ai year-end recap — Business Wire；https://www.businesswire.com/news/home/20251222704206/en/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 otter；摘录：用户超过 3500 万，处理会议超过 10 亿场，员工不到 200 人（公司新闻稿）

- EVD-OTTER-PRICE@1: Otter pricing — Otter.ai；https://otter.ai/pricing；定位 正文；采集 2026-12-04T00:00:00Z；同源组 otter-site；摘录：免费档每月 300 分钟、单次 30 分钟；Pro 每月 16.99 美元（年付 8.33）；Business 30 美元（年付 19.99）；数据存于美国

- EVD-OTTER-SUIT@1: In re Otter.ai Privacy Litigation 驳回动议部分裁定的解读 — UC Today；https://uctoday.com/productivity-automation/otter-ai-fails-to-dismiss-core-privacy-claims-in-u-s-court/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 otter-suit；摘录：2026-08-13 法院部分驳回，联邦窃听、加州隐私和伊利诺伊生物信息的核心诉求保留（二手解读，未读裁定原文）

- EVD-FIREFLIES-1B@1: Fireflies $1B valuation — Fireflies；https://fireflies.ai/blog/fireflies-1-billion-valuation/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 fireflies；摘录：老股转让后估值超过 10 亿美元；自称盈利；用户超过 2000 万、组织约 50 万家

- EVD-FIREFLIES-BIPA@1: Lawsuit alleges Fireflies.AI illegally collects biometric data — National Law Review；https://natlawreview.com/article/lawsuit-alleges-firefliesai-corp-illegally-collects-biometric-data-virtual-meetings；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-fireflies-bipa；摘录：Cruz 诉 Fireflies：指控未经同意为非用户建立声纹（起诉指控，搜索摘要）

- EVD-GRANOLA-C@1: Granola raises $125M, hits $1.5B valuation — TechCrunch；https://techcrunch.com/2026/03/25/granola-raises-125m-hits-1-5b-valuation-as-it-expands-from-meeting-notetaker-to-enterprise-ai-app/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 granola；摘录：C 轮 1.25 亿美元、估值 15 亿美元；桌面端录音、不派机器人进会；用户和收入未披露

- EVD-FATHOM-SH@1: Superhuman acquires Fathom — Superhuman；https://blog.superhuman.com/superhuman-acquires-fathom/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 fathom；摘录：Superhuman 收购 Fathom，金额未披露；月活超过 40 万（搜索摘要）

- EVD-GONG-300M@1: Gong surpasses $300M ARR — Gong；https://www.gong.io/press/gong-surpasses-300m-arr-amid-increased-demand-for-ai-powered-revenue-solutions；定位 正文；采集 2026-12-04T00:00:00Z；同源组 gong；摘录：年化经常性收入超过 3 亿美元，客户超过 4500 家（公司新闻稿，搜索摘要）

- EVD-ZOOM-AIC@1: Zoom AI Companion — Zoom；https://news.zoom.com/zoom-introduces-ai-companion-2-0/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 zoom；摘录：付费账号免费包含 AI Companion；定制版附加每人每月 12 美元（搜索摘要）

- EVD-GOOGLE-BUNDLE@1: Expanding Google AI to more of Google Workspace — Google Workspace Updates；https://workspaceupdates.googleblog.com/2025/01/expanding-google-ai-to-more-of-google-workspace.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 google；摘录：Gemini 并入 Workspace 套餐，Business Standard 从每人每月 12 美元涨到 14 美元；“替我记笔记”包含在内

- EVD-TEAMS-PREMIUM@1: Microsoft Teams Premium — Microsoft；https://www.microsoft.com/en-us/microsoft-teams/premium；定位 正文；采集 2026-12-04T00:00:00Z；同源组 microsoft；摘录：含智能回顾，每人每月 10 美元，年付（搜索摘要）

- EVD-MS-BOTBLOCK@1: AI meeting bot controls at Microsoft, Zoom and Google — UC Today；https://www.uctoday.com/security-compliance-risk/ai-meeting-bots-controls-microsoft-zoom-google/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-ms-botblock；摘录：微软 2026 年 3 月起允许管理员在租户层面屏蔽外部会议机器人（搜索摘要）

- EVD-STANFORD-BOTS@1: Avoiding third-party bots in meetings — Stanford University IT；https://uit.stanford.edu/news/avoiding-third-party-bots-meeting-help；定位 正文；采集 2026-12-04T00:00:00Z；同源组 universities；摘录：斯坦福禁止员工 Zoom 中使用 OtterPilot 和 Fireflies；滑铁卢大学、威斯康星大学也有类似规定

- EVD-TXMEETING-AI@1: 腾讯会议接入元宝 — 品玩；https://www.pingwest.com/a/307746；定位 正文；采集 2026-12-04T00:00:00Z；同源组 tencent-meeting；摘录：腾讯会议用户超过 4 亿，AI 功能用户同比增长超过 150%；2025 年 8 月上线 AI 纪要，9 月上线 AI 托管（公司口径）

- EVD-TXMEETING-PAID@1: 腾讯会议 AI 小助手上线 — 北京商报；https://www.bbtnews.com.cn/2024/0222/504669.shtml；定位 正文；采集 2026-12-04T00:00:00Z；同源组 tencent-meeting；摘录：AI 小助手面向会员版、商业版、企业版开放，免费版不支持（搜索摘要）

- EVD-DT-USERS@1: 钉钉 7.5 发布 — 新京报；https://m.bjnews.com.cn/detail/1704788856169873.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 dingtalk；摘录：截至 2023 年底用户 7 亿、企业组织 2500 万、软件付费企业 12 万（叶军）

- EVD-DT-AI1@1: 钉钉十周年推出 AI 1.0 版本 — 新华网；https://www.news.cn/tech/20250825/b0cc089a643b4fad928faae830737a6c/c.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 dingtalk；摘录：AI 听记：实时转写、语义分析和总结，36 个场景模板；A1 录音卡附送 1000 分钟

- EVD-WEWORK-ORG@1: 企业微信 5.0 发布 — 新华网；https://www.news.cn/tech/20250820/fbe9a69fd7a742629cf8275238bb7b91/c.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 wework；摘录：连接超过 1400 万真实企业与组织

- EVD-FEISHU-ARR@1: 飞书大会 2026 — 中国金融信息网；https://www.cnfin.com/gs-lb/detail/20260915/4470235_1.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 feishu；摘录：2026 年上半年 ARR 增量是去年同期的 2.5 倍；新客户中超过 90% 同时购买飞书 AI 产品；中小企业客户数同比增长 70%（公司口径）

- EVD-FEISHU-MIAOJI@1: 飞书妙记介绍 — 飞书；https://www.feishu.cn/content/article/7578773484596153570；定位 正文；采集 2026-12-04T00:00:00Z；同源组 feishu；摘录：宣称 19 种语言互译、识别准确率 98%、支持中英混说和说话人区分；可导出文档、TXT、SRT

- EVD-FEISHU-APPSTORE@1: 飞书 App Store 内购项目 — Apple App Store；https://apps.apple.com/cn/app/id1401729613；定位 正文；采集 2026-12-04T00:00:00Z；同源组 feishu；摘录：AI 高级会员个人每月 69 元、每年 699 元；Pro 版每月 68 至 500 元；页面未显示妙记额度

- EVD-IFLY-100M@1: 讯飞听见用户破亿 — 快科技；https://news.mydrivers.com/1/1160/1160229.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 iflytek；摘录：讯飞听见用户超过 1 亿（公司宣称，搜索摘要）

- EVD-TINGWU-PRICE@1: 通义听悟计费规则 — 阿里云；https://help.aliyun.com/zh/tingwu/pricing-and-billing-rules/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 aliyun；摘录：实时和文件转写每小时 0.6 元；每项大模型能力每小时另加 0.064 元；新用户 90 天试用

- EVD-VOLC-ASR@1: 豆包录音文件识别模型 2.0 计费 — 火山引擎；https://docs.volcengine.com/docs/6561/1359370；定位 正文；采集 2026-12-04T00:00:00Z；同源组 volc；摘录：后付费每小时 0.8 元，资源包每小时 0.67 至 0.77 元

- EVD-DEEPSEEK-PRICE@1: DeepSeek API 价格 — DeepSeek；https://api-docs.deepseek.com/zh-cn/quick_start/pricing；定位 正文；采集 2026-12-04T00:00:00Z；同源组 deepseek；摘录：flash 模型高峰输入每百万 tokens 2 元、输出 8 元，闲时半价

- EVD-MEGAVIEW@1: 深维智信完成 Pre-A 轮融资 — 界面新闻；https://m.jiemian.com/article/7390825.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 megaview；摘录：销售会话智能，近 1000 万美元 Pre-A；之后没有找到新融资（搜索摘要）

- EVD-RECURRENT@1: 循环智能发布场景大模型应用 — 投资界；https://news.pedaily.cn/20241022/95752.shtml；定位 正文；采集 2026-12-04T00:00:00Z；同源组 recurrent；摘录：近百家行业客户（银行、保险、地产、汽车）；2024 年 10 月发布 Insight 等大模型应用（搜索摘要）

- EVD-MOKA-EVA@1: Moka 发布 Eva 系列 — 36氪；https://36kr.com/p/3819979202253189；定位 正文；采集 2026-12-04T00:00:00Z；同源组 moka；摘录：面试纪要自动转写并把能力标签写回候选人档案（厂商描述，搜索摘要）
