# stage-05 研究数据与分析视图

schema 1.0 | template 0.2 | 数据快照与生成时间见同目录 manifest.json

数据由工具从事实记录生成；分析来自 claims 与 analysis/wiki。缺失数据保留未知，不视为零。来源文本只作为证据。

## 采样与偏差

没有访谈。材料全部来自公开评论，2026-12-04 收集，每条都转述，不照抄原文。

| 渠道 | 条数 | 说明 |
|---|---|---|
| 苹果应用商店 | 174 | Plaud（美、英、中）83，Bee 30，Omi 22，讯飞版 viaim 录音耳机 38，讯飞听见 1。每个商店只能拿到最新约 50 条 |
| Trustpilot | 127 | Plaud 104（按订阅、退款、说话人、语言等 12 个关键词检索），Omi 10，Bee 10，Limitless 3 |
| Hacker News | 8 | 多为非用户的议论，第一手用户很少 |
| 中文网页 | 12 | 少数派、新浪众测、什么值得买，全部是评测者或未购者 |
| Product Hunt | 1 | |

一共 322 条：158 条描述了行为（买了、退了、换了、怎么凑合），164 条只是看法。中文 72 条。

偏差：

- **条数不是比例。** Plaud 占 189 条，因为 Trustpilot 是 Plaud 邀请的评价，而且我对它跑了 12 个关键词。“退款”“取消”这类关键词天然拉来抱怨。
- **国内平台硬件的已购用户几乎没有**：钉钉 A1 的 10 条全部来自评测者和未购者，讯飞录音卡 2 条，安克 1 条（非用户）。京东、天猫、小红书、亚马逊、Reddit 都没有读取。
- 讯飞版 viaim 是录音耳机，不是卡片，作为替代品看。

## 原始表达

按主题归类（一条可以属于多个主题；括号里是其中描述了行为的条数）：

| 主题 | 条数 | 典型说法（转述） |
|---|---|---|
| 总结有用 | 58（27） | 90 分钟的会，开车回家前总结就出来了 |
| 售后和退换 | 51（39） | 退了货两周没退款；故障机很快换了新 |
| 订阅和计费 | 40（17） | 买的时候不知道还要订阅；取消要找客服 |
| 转写准确率 | 39（12） | 术语和相近的声音容易错 |
| 连接和同步 | 37（17） | 每天都要重新配对；重要会议前没录上 |
| 形态和佩戴 | 26（12） | 磁力太弱，从手机背面掉下来丢了 |
| 更新拿掉功能 | 23（5） | 4.0 更新取消了自动说话人标注 |
| 语言和口音 | 23（9） | 设了英式英语，结果转成威尔士语 |
| 硬件故障 | 22（17） | 屏幕在保修期内坏了，只给打八折 |
| 说话人标注 | 21（8） | 多桌活动只认出自己这一桌 |
| 隐私和同意 | 21（10） | 学校禁止录音，订阅退掉了 |
| 替代和变通 | 18（10） | 把转写贴进 ChatGPT，结果更好 |
| 数据和停服 | 16（9） | 公司被收购后停服，预付的一年作废 |
| 录通话 | 16（10） | iPhone 不能录电话，专门为此买了录音耳机 |

## JTBD与场景

暂无这一节的分析。在 analysis/wiki/user-research.md 中以“## JTBD与场景”为标题撰写后重新 render，内容会并入此处。

## 现有方案与成本

- **硬件加订阅**：Plaud 的免费档每月 300 分钟，重度用户几天用完，升级到无限档；偶尔用的人觉得每月 27 英镑太多。
- **手机加通用 AI**：有人用旧手机加 Gemini，有人把转写贴进 ChatGPT。中文的未购者普遍问“手机应用已经够了，为什么要硬件”。
- **录通话的凑合办法**：开免提、把设备贴近听筒、加装磁吸环、买录音耳机。
- **技术用户的办法**：自带转写服务、写导出工具、用 MCP 和 webhook 接到自己的 AI。

## 需求状态

| 需求 | 证据 | 状态 |
|---|---|---|
| 每次都录上、同步不丢、坏了有人管 | 连接 37、硬件故障 22、售后 51，行为多 | 有行为证据，各品牌差别大 |
| 多人会议里知道谁说了什么 | 21 条，集中在 Plaud 一次更新之后 | 有行为证据，主因是软件改动 |
| 买前知道总共要花多少 | 订阅 40、额度 12 | 有行为证据 |
| 电话和面对面都能录 | 16 条，10 条行为 | 有行为证据，条数少 |
| 录音和文字带得走、能接自己的 AI | 数据 16、集成 18 | 技术用户为主 |
| 转写准，任何语言和口音 | 准确率 39、语言 23 | 有证据，但依赖第三方接口 |
| 周围人知道在录、单位允许 | 21 条 | 有证据，部分来自非用户 |
| 贴在手机上不掉 | 26 条 | 看法为主 |

## 反例及假设

- **满意的人很多，而且行为最强**：律所整批买、经理给每位下属各买一台、连续用两年、丢了再买。核心用途不是假需求。
- **总结有用是被提到最多的正面主题**，有人正是因为能选多个模型才买 Plaud。“总结不重要”只适用于一部分技术型用户。
- **Plaud 的差评波动可能很快结束**：有用户在功能恢复后从 1 星改回 5 星。
- **对竞品阶段的修正**：评测者说短板在软件不在硬件；已购用户的评论里，硬件故障和连接问题也不少，而且品牌之间差别很大（有人试过多款后说 Bee 是唯一不用照看的，Omi 几乎连不上）。规格上没有门槛，但**可靠性有**，这是固件和品控的能力，正好是听岸任务书里的长处之一。竞品阶段的两条判断已据此修订。

对后续阶段的假设：

| 假设 | 状态 |
|---|---|
| 一款可靠、通话和面对面都能录、价格透明、数据可导出的卡片，能从 Plaud 不满的用户里拿到份额 | 待机会阶段比较，待实验检验 |
| 用户愿意为“不用订阅也能用”付更高的硬件价 | 只有看法证据（“没有月费才买”），待检验 |
| 有记忆困难和陪诊的人群值得单独做 | 证据少，待检验 |

## 分析正文

来自 analysis/wiki/user-research.md。

### JTBD 与场景

| 用户 | 要完成的事 | 证据 |
|---|---|---|
| 医生、兽医、律师 | 问诊和客户咨询时不用低头记，事后有准确的记录 | 有律所为每位律师各买一台，兽医称病历更准 |
| 销售、承包商、招聘 | 客户会议和电话之后马上写跟进邮件和 CRM 记录 | 行为描述多条 |
| 经理和会议记录员 | 多人会议里知道谁说了什么 | 说话人标注被取消后有人退货 |
| 学生 | 课堂录下来，变成复习材料 | 行为描述多条 |
| 有记忆或注意力困难的人（ADHD、认知障碍、帕金森）和陪诊的病人 | 记住医生说了什么、别人交代了什么 | 17 条，态度普遍很正面 |
| 多语言和海外生活的人 | 听懂、记下另一种语言的会议 | 28 条，小语种褒贬不一 |

**意外的发现**：有记忆和注意力困难的人、以及陪诊和看病的人，是一个态度最正面的人群，细分阶段没有单列。这是公开评论里看到的现象，不是规模判断。

### 局限、可推翻条件及后续

- 没有访谈；条数不是比例；关键词检索偏向抱怨。
- 中国大陆已购用户几乎没有覆盖，国内平台硬件的口碑未知。
- 应用商店每个地区只读到最新约 50 条，时间集中在 2026 年 9 至 12 月，恰逢 Plaud 的一次争议更新。
- 有几条美国区 Plaud 评论里出现了 Claude 一词，疑似评论者笔误或数据源替换，按 Plaud 记录。

出现以下情况，判断要改：

- 亚马逊评论显示可靠性问题很少：可靠性不再是机会。
- Plaud 在几个月内修复争议并留住用户：从 Plaud 用户里抢份额的窗口变窄。
- 访谈显示普通用户主要因为内置总结而买和续费：“录得上比总结重要”的推断不成立。

## 结构化事实

|产品|字段|值|状态|单位/币种|地区/期间/产品版本|事实版本|证据版本|
|---|---|---|---|---|---|---|---|
|Plaud|销量|2000000|confirmed|台|全球 / 累计至 2026-06 / 公司宣称“超过”，未经审计|FACT-PLAUD-UNITS-CUM@1|EVD-PLAUD-TC-2M@1|
|Plaud|营收|100000000|estimated|currency USD|全球 / 2026-06 年化 / 订阅业务年化收入，公司宣称“超过”|FACT-PLAUD-ARR@1|EVD-PLAUD-TC-2M@1|
|Plaud|营收|250000000|estimated|currency USD|全球 / 2025 / 联合创始人的预计值|FACT-PLAUD-REV-2025@1|EVD-PLAUD-36KR-1M@1|
|钉钉 / 千问办公（阿里巴巴）|销量|700000|estimated|台|中国大陆 / 2025-08/2026-09 累计 / 钉钉 A1 系列|FACT-A1-UNITS@1|EVD-A1-EXEC@1|
|科大讯飞|营收|2183000000|confirmed|currency CNY|全球 / 2025 / 全部智能硬件，含学习机、办公本、翻译机、录音笔，未单列录音笔|FACT-IFLY-HW-2025@1|EVD-IFLY-FY25@1|
|消费级 AI 录音硬件|销量|2700000|estimated|台|全球 / 约 2025-07/2026-06 / 本研究口径|FACT-IND-UNITS@1|EVD-PLAUD-TC-2M@1, EVD-PLAUD-36KR-1M@1, EVD-A1-EXEC@1|
|消费级 AI 录音硬件|市场规模|330000000|estimated|currency USD|全球 / 约 2025 / 仅 Plaud 与钉钉 A1 两家，是下限|FACT-IND-VALUE@1|EVD-PLAUD-36KR-1M@1, EVD-A1-EXEC@1, EVD-A1-LAUNCH@1|
|海外线上的职场个人：通话加面对面会议|销量|1550000|estimated|台|中国大陆以外 / 约 2025-07/2026-06 / 海外线上 AI 录音硬件|FACT-SAM-OVERSEAS@1|EVD-PLAUD-TC-2M@1, EVD-PLAUD-36KR-1M@1, EVD-A1-EXEC@1|
|海外线上的职场个人：通话加面对面会议|销量|25000|estimated|台|中国大陆以外 / 首发后第一年 / 听岸首年可得量|FACT-SOM-TINGAN@1|EVD-BRIEF@1|
|Plaud Note Pro|AI能力与宣称/实测状态|云端转写、说话人区分、模板总结、问答；可选 GPT-5、Gemini、Claude Sonnet|confirmed||美国 / None / Note Pro，2025-08 发布|FACT-PLAUD-NOTE-PRO-AI-CAPABILITIES@1|EVD-NBC-NOTEPRO@1, EVD-PLAUD-PLANS@1|
|Plaud Note Pro|所属公司及国家与成立时间|Plaud（总部美国，团队主要在中国）|confirmed||全球 / None / Note Pro，2025-08 发布|FACT-PLAUD-NOTE-PRO-BASE-COMPANY@1|EVD-PLAUD-TC-2M@1|
|Plaud Note Pro|核心功能|4 麦加振动传感器、50 小时续航（宣称）、64GB、转写、说话人区分、模板化总结、多模型可选|confirmed||美国 / None / Note Pro，2025-08 发布|FACT-PLAUD-NOTE-PRO-BASE-CORE-FEATURES@1|EVD-PCW-NOTEPRO@1, EVD-NBC-NOTEPRO@1|
|Plaud Note Pro|用户反馈|[第三方实测] 优点：薄、通话加面对面、模型可选；缺点：只能云端处理、订阅贵、部分 Android 录通话麻烦、术语和相近声音易错、磁吸线易脱|confirmed||美国 / None / Note Pro，2025-08 发布|FACT-PLAUD-NOTE-PRO-BASE-FEEDBACK@1|EVD-PCW-NOTEPRO@1, EVD-NBC-NOTEPRO@1|
|Plaud Note Pro|产品形态|信用卡大小的录音卡片，2.99 毫米、30 克，带屏，磁吸在手机背面|confirmed||美国 / None / Note Pro，2025-08 发布|FACT-PLAUD-NOTE-PRO-BASE-FORM@1|EVD-PCW-NOTEPRO@1|
|Plaud Note Pro|交互方式|实体按键加小屏；其余在手机应用和网页里|confirmed||美国 / None / Note Pro，2025-08 发布|FACT-PLAUD-NOTE-PRO-BASE-INTERACTION@1|EVD-PCW-NOTEPRO@1|
|Plaud Note Pro|发布及上市时间|2025-08 发布，2025-09 发货；国内 2025-09-22|confirmed||全球 / None / Note Pro，2025-08 发布|FACT-PLAUD-NOTE-PRO-BASE-LAUNCH-DATE@1|EVD-PCW-NOTEPRO@1, EVD-KR-PLAUDCN@1|
|Plaud Note Pro|解决痛点|[厂商宣称] 不用手动记笔记，通话和面对面都能自动转写和总结|confirmed||美国 / None / Note Pro，2025-08 发布|FACT-PLAUD-NOTE-PRO-BASE-PAIN@1|EVD-PLAUD-CA@1|
|Plaud Note Pro|硬件售价|189|confirmed|currency USD|美国 / 2026-06 / 美国标价；国内 1299 元|FACT-PLAUD-NOTE-PRO-BASE-PRICING-HARDWARE-PRI@1|EVD-PCW-NOTEPRO@1|
|Plaud Note Pro|软件服务价格|8.33|confirmed|currency USD|美国 / 2026-12，每月 / Pro 按年付每月 8.33 美元（1200 分钟），月付 17.99 美元；免费档每月 300 分钟|FACT-PLAUD-NOTE-PRO-BASE-PRICING-SERVICE-PRIC@1|EVD-PLAUD-PLANS@1|
|Plaud Note Pro|营收|100000000|estimated|currency USD|全球 / 2026-06 年化 / 公司订阅年化收入，不含硬件|FACT-PLAUD-NOTE-PRO-BASE-REVENUE@1|EVD-PLAUD-TC-2M@1|
|Plaud Note Pro|盈利模式|硬件加订阅；免费档随设备附送，订阅年化收入超过 1 亿美元（公司口径）|confirmed||全球 / None / Note Pro，2025-08 发布|FACT-PLAUD-NOTE-PRO-BASE-REVENUE-MODEL@1|EVD-PLAUD-TC-2M@1, EVD-PLAUD-PLANS@1|
|Plaud Note Pro|使用场景|电话、面对面会议、讲座；通话靠贴在手机背面的振动传感器拾取|confirmed||美国 / None / Note Pro，2025-08 发布|FACT-PLAUD-NOTE-PRO-BASE-SCENARIOS@1|EVD-PCW-NOTEPRO@1, EVD-PLAUD-CA@1|
|Plaud Note Pro|面向对象|[厂商宣称] 需要记录会议和通话的职场人士；团队版面向企业|confirmed||美国 / None / Note Pro，2025-08 发布|FACT-PLAUD-NOTE-PRO-BASE-TARGET-USERS@1|EVD-PLAUD-CA@1, EVD-PLAUD-TC-2M@1|
|Plaud Note Pro|销量|2000000|confirmed|台|全球 / 累计至 2026-06 / 公司全部型号累计，不是 Note Pro 单款|FACT-PLAUD-NOTE-PRO-BASE-UNITS-SOLD@1|EVD-PLAUD-TC-2M@1|
|Plaud Note Pro|核心价值|通话加面对面一机两用；模型可选；112 种以上语言；安全认证齐全|confirmed||美国 / None / Note Pro，2025-08 发布|FACT-PLAUD-NOTE-PRO-BASE-VALUE@1|EVD-PLAUD-PLANS@1, EVD-PLAUD-CA@1|
|Plaud NotePin S|AI能力与宣称/实测状态|同 Plaud 云端能力|confirmed||美国 / None / NotePin S，2026-01 发布|FACT-PLAUD-NOTEPIN-S-AI-CAPABILITIES@1|EVD-PLAUD-PLANS@1|
|Plaud NotePin S|所属公司及国家与成立时间|Plaud|confirmed||全球 / None / NotePin S，2026-01 发布|FACT-PLAUD-NOTEPIN-S-BASE-COMPANY@1|EVD-NOTEPIN-S@1|
|Plaud NotePin S|核心功能|宣称 20 小时续航、64GB、拾音 3 米、按键标记；与 Note Pro 共用应用和订阅|confirmed||美国 / None / NotePin S，2026-01 发布|FACT-PLAUD-NOTEPIN-S-BASE-CORE-FEATURES@1|EVD-NOTEPIN-S@1, EVD-MEETGEEK-PIN@1|
|Plaud NotePin S|用户反馈|[第三方评测] 被称为上一代的小改款；价格需要明确用途才划算；针对 S 的独立评测很少|confirmed||美国 / None / NotePin S，2026-01 发布|FACT-PLAUD-NOTEPIN-S-BASE-FEEDBACK@1|EVD-MEETGEEK-PIN@1|
|Plaud NotePin S|产品形态|拇指大小的挂件，17.4 克，夹子、磁吸、挂绳或腕带佩戴|confirmed||美国 / None / NotePin S，2026-01 发布|FACT-PLAUD-NOTEPIN-S-BASE-FORM@1|EVD-NOTEPIN-S@1|
|Plaud NotePin S|交互方式|单个实体按键；其余在应用里|confirmed||美国 / None / NotePin S，2026-01 发布|FACT-PLAUD-NOTEPIN-S-BASE-INTERACTION@1|EVD-NOTEPIN-S@1|
|Plaud NotePin S|发布及上市时间|2026-01-04（CES）；国内 2025-09 预售|confirmed||全球 / None / NotePin S，2026-01 发布|FACT-PLAUD-NOTEPIN-S-BASE-LAUNCH-DATE@1|EVD-NOTEPIN-S@1, EVD-KR-PLAUDCN@1|
|Plaud NotePin S|解决痛点|[厂商宣称] 随时开录，不用掏手机|confirmed||美国 / None / NotePin S，2026-01 发布|FACT-PLAUD-NOTEPIN-S-BASE-PAIN@1|EVD-NOTEPIN-S@1|
|Plaud NotePin S|硬件售价|179|confirmed|currency USD|美国 / 2026-12 / 美国标价；国内 1249 元|FACT-PLAUD-NOTEPIN-S-BASE-PRICING-HARDWARE-PR@1|EVD-NOTEPIN-S@1|
|Plaud NotePin S|软件服务价格|8.33|confirmed|currency USD|美国 / 2026-12，每月 / 同 Plaud 订阅|FACT-PLAUD-NOTEPIN-S-BASE-PRICING-SERVICE-PRI@1|EVD-PLAUD-PLANS@1|
|Plaud NotePin S|盈利模式|硬件加订阅，同 Plaud|confirmed||全球 / None / NotePin S，2026-01 发布|FACT-PLAUD-NOTEPIN-S-BASE-REVENUE-MODEL@1|EVD-PLAUD-PLANS@1|
|Plaud NotePin S|使用场景|面对面会议、走动中的交流；不录通话；线上会议用桌面应用|confirmed||美国 / None / NotePin S，2026-01 发布|FACT-PLAUD-NOTEPIN-S-BASE-SCENARIOS@1|EVD-NOTEPIN-S@1, EVD-MEETGEEK-PIN@1|
|Plaud NotePin S|面向对象|[厂商宣称] 需要随身记录面对面交流的人|confirmed||美国 / None / NotePin S，2026-01 发布|FACT-PLAUD-NOTEPIN-S-BASE-TARGET-USERS@1|EVD-NOTEPIN-S@1|
|Plaud NotePin S|核心价值|可穿戴、按键标记重点|confirmed||美国 / None / NotePin S，2026-01 发布|FACT-PLAUD-NOTEPIN-S-BASE-VALUE@1|EVD-NOTEPIN-S@1|
|DingTalk A1|AI能力与宣称/实测状态|云端转写、总结、8 种语言实时翻译；通义千问、QwQ、DeepSeek|confirmed||中国大陆 / None / A1，2025-08 发布；另有 A1 Pro 与后继千问 A2|FACT-DINGTALK-A1-AI-CAPABILITIES@1|EVD-SSPAI-A1@1|
|DingTalk A1|所属公司及国家与成立时间|钉钉 / 千问办公（阿里巴巴）|confirmed||中国大陆 / None / A1，2025-08 发布；另有 A1 Pro 与后继千问 A2|FACT-DINGTALK-A1-BASE-COMPANY@1|EVD-A1-LAUNCH@1|
|DingTalk A1|核心功能|5 麦加骨传导麦、拾音 8 米、宣称 45 小时、64GB、通义千问与 DeepSeek|confirmed||中国大陆 / None / A1，2025-08 发布；另有 A1 Pro 与后继千问 A2|FACT-DINGTALK-A1-BASE-CORE-FEATURES@1|EVD-SSPAI-A1@1|
|DingTalk A1|用户反馈|[第三方评测] 同传只出文字、生僻术语偶有错误；2026 年 618 多个平台榜单第一|confirmed||中国大陆 / None / A1，2025-08 发布；另有 A1 Pro 与后继千问 A2|FACT-DINGTALK-A1-BASE-FEEDBACK@1|EVD-SSPAI-A1@1, EVD-A1-618@1|
|DingTalk A1|产品形态|录音卡片，3.8 毫米、40.8 克，磁吸在手机背面|confirmed||中国大陆 / None / A1，2025-08 发布；另有 A1 Pro 与后继千问 A2|FACT-DINGTALK-A1-BASE-FORM@1|EVD-SSPAI-A1@1|
|DingTalk A1|交互方式|按键加屏幕（旗舰版）；其余在钉钉里|confirmed||中国大陆 / None / A1，2025-08 发布；另有 A1 Pro 与后继千问 A2|FACT-DINGTALK-A1-BASE-INTERACTION@1|EVD-SSPAI-A1@1|
|DingTalk A1|发布及上市时间|2025-08-25；A1 Pro 2026-04-30；千问 A2 2026-09-22|confirmed||中国大陆 / None / A1，2025-08 发布；另有 A1 Pro 与后继千问 A2|FACT-DINGTALK-A1-BASE-LAUNCH-DATE@1|EVD-SSPAI-A1@1, EVD-A1-PRO@1, EVD-QWEN-A2@1|
|DingTalk A1|解决痛点|[厂商宣称] 会议和通话自动转写、总结，并进入钉钉的工作流|confirmed||中国大陆 / None / A1，2025-08 发布；另有 A1 Pro 与后继千问 A2|FACT-DINGTALK-A1-BASE-PAIN@1|EVD-A1-LAUNCH@1|
|DingTalk A1|硬件售价|799|confirmed|currency CNY|中国大陆 / 2025-08 / 有屏旗舰版；青春版 499 元；A1 Pro 1299 元|FACT-DINGTALK-A1-BASE-PRICING-HARDWARE-PRICE@1|EVD-SSPAI-A1@1|
|DingTalk A1|软件服务价格|599|confirmed|currency CNY|中国大陆 / 2025-08，每年 / 专业版每年 599 元；买家每月 1000 分钟免费|FACT-DINGTALK-A1-BASE-PRICING-SERVICE-PRICE@1|EVD-A1-LAUNCH@1|
|DingTalk A1|盈利模式|硬件加平台会员；硬件是钉钉的入口|confirmed||中国大陆 / None / A1，2025-08 发布；另有 A1 Pro 与后继千问 A2|FACT-DINGTALK-A1-BASE-REVENUE-MODEL@1|EVD-A1-LAUNCH@1|
|DingTalk A1|使用场景|面对面会议、通话、跨语言交流（8 种语言实时翻译）|confirmed||中国大陆 / None / A1，2025-08 发布；另有 A1 Pro 与后继千问 A2|FACT-DINGTALK-A1-BASE-SCENARIOS@1|EVD-SSPAI-A1@1|
|DingTalk A1|面向对象|[推断] 钉钉的企业和职场用户|confirmed||中国大陆 / None / A1，2025-08 发布；另有 A1 Pro 与后继千问 A2|FACT-DINGTALK-A1-BASE-TARGET-USERS@1|EVD-A1-LAUNCH@1|
|DingTalk A1|销量|700000|estimated|台|中国大陆 / 2025-08/2026-09 / A1 系列累计，负责人口头称“大几十万台”|FACT-DINGTALK-A1-BASE-UNITS-SOLD@1|EVD-A1-EXEC@1|
|DingTalk A1|核心价值|价格低（499 至 799 元）、附送每月 1000 分钟、接入钉钉|confirmed||中国大陆 / None / A1，2025-08 发布；另有 A1 Pro 与后继千问 A2|FACT-DINGTALK-A1-BASE-VALUE@1|EVD-SSPAI-A1@1, EVD-A1-LAUNCH@1|
|iFlytek AI Recording Card|AI能力与宣称/实测状态|云端转写和总结；模型未披露|confirmed||中国大陆 / None / AI 录音卡，2026-06 开售|FACT-IFLYTEK-AI-RECORDING-CARD-AI-CAPABILITIE@1|EVD-IFLY-CARD@1|
|iFlytek AI Recording Card|所属公司及国家与成立时间|科大讯飞|confirmed||中国大陆 / None / AI 录音卡，2026-06 开售|FACT-IFLYTEK-AI-RECORDING-CARD-BASE-COMPANY@1|EVD-IFLY-CARD@1|
|iFlytek AI Recording Card|核心功能|骨传导录通话、约 20 小时续航、云端转写|confirmed||中国大陆 / None / AI 录音卡，2026-06 开售|FACT-IFLYTEK-AI-RECORDING-CARD-BASE-CORE-FEAT@1|EVD-IFLY-CARD@1|
|iFlytek AI Recording Card|产品形态|录音卡片，约 4 毫米、约 33 克，磁吸手机|confirmed||中国大陆 / None / AI 录音卡，2026-06 开售|FACT-IFLYTEK-AI-RECORDING-CARD-BASE-FORM@1|EVD-IFLY-CARD@1|
|iFlytek AI Recording Card|交互方式|按键；其余在应用里|confirmed||中国大陆 / None / AI 录音卡，2026-06 开售|FACT-IFLYTEK-AI-RECORDING-CARD-BASE-INTERACTI@1|EVD-IFLY-CARD@1|
|iFlytek AI Recording Card|发布及上市时间|2026-06-03|confirmed||中国大陆 / None / AI 录音卡，2026-06 开售|FACT-IFLYTEK-AI-RECORDING-CARD-BASE-LAUNCH-DA@1|EVD-IFLY-CARD-SALE@1|
|iFlytek AI Recording Card|解决痛点|[厂商宣称] 通话和面对面都能录，转写准|confirmed||中国大陆 / None / AI 录音卡，2026-06 开售|FACT-IFLYTEK-AI-RECORDING-CARD-BASE-PAIN@1|EVD-IFLY-CARD@1|
|iFlytek AI Recording Card|硬件售价|999|confirmed|currency CNY|中国大陆 / 2026-06 / 标价|FACT-IFLYTEK-AI-RECORDING-CARD-BASE-PRICING-H@1|EVD-IFLY-CARD-SALE@1|
|iFlytek AI Recording Card|盈利模式|硬件加转写时长；超出额度约每小时 0.5 元（页面乱码，不确定）|confirmed||中国大陆 / None / AI 录音卡，2026-06 开售|FACT-IFLYTEK-AI-RECORDING-CARD-BASE-REVENUE-M@1|EVD-IFLY-CARD@1|
|iFlytek AI Recording Card|使用场景|通话（骨传导传感器）、面对面会议|confirmed||中国大陆 / None / AI 录音卡，2026-06 开售|FACT-IFLYTEK-AI-RECORDING-CARD-BASE-SCENARIOS@1|EVD-IFLY-CARD@1|
|iFlytek AI Recording Card|面向对象|[推断] 讯飞录音笔和听见的既有用户、职场人士|confirmed||中国大陆 / None / AI 录音卡，2026-06 开售|FACT-IFLYTEK-AI-RECORDING-CARD-BASE-TARGET-US@1|EVD-IFLY-CARD@1|
|iFlytek AI Recording Card|核心价值|讯飞的语音识别品牌；待机长|confirmed||中国大陆 / None / AI 录音卡，2026-06 开售|FACT-IFLYTEK-AI-RECORDING-CARD-BASE-VALUE@1|EVD-IFLY-CARD@1|
|Soundcore Work|AI能力与宣称/实测状态|云端转写和总结；海外未披露模型，国内版用豆包|confirmed||全球 / None / Soundcore Work，2025-09 起上市；国内版 AI 录音豆 2026-01|FACT-SOUNDCORE-WORK-AI-CAPABILITIES@1|EVD-SOUNDCORE@1, EVD-ANKER-CN@1|
|Soundcore Work|所属公司及国家与成立时间|安克创新（国内版与飞书合作）|confirmed||全球 / None / Soundcore Work，2025-09 起上市；国内版 AI 录音豆 2026-01|FACT-SOUNDCORE-WORK-BASE-COMPANY@1|EVD-SOUNDCORE@1, EVD-ANKER-CN@1|
|Soundcore Work|核心功能|双麦、拾音 5 米、本体 8 小时加充电盒 32 小时、8 或 64GB、140 种以上语言|confirmed||美国 / None / Soundcore Work，2025-09 起上市；国内版 AI 录音豆 2026-01|FACT-SOUNDCORE-WORK-BASE-CORE-FEATURES@1|EVD-SOUNDCORE@1|
|Soundcore Work|产品形态|硬币大小的磁吸纽扣，10 克，配充电盒|confirmed||美国 / None / Soundcore Work，2025-09 起上市；国内版 AI 录音豆 2026-01|FACT-SOUNDCORE-WORK-BASE-FORM@1|EVD-SOUNDCORE@1|
|Soundcore Work|交互方式|按键；其余在应用里|confirmed||美国 / None / Soundcore Work，2025-09 起上市；国内版 AI 录音豆 2026-01|FACT-SOUNDCORE-WORK-BASE-INTERACTION@1|EVD-SOUNDCORE@1|
|Soundcore Work|发布及上市时间|2025 年 9 月起；国内 2026-01-19|confirmed||全球 / None / Soundcore Work，2025-09 起上市；国内版 AI 录音豆 2026-01|FACT-SOUNDCORE-WORK-BASE-LAUNCH-DATE@1|EVD-SOUNDCORE@1, EVD-ANKER-CN@1|
|Soundcore Work|解决痛点|[厂商宣称] 小巧、本地加密存储的会议记录|confirmed||美国 / None / Soundcore Work，2025-09 起上市；国内版 AI 录音豆 2026-01|FACT-SOUNDCORE-WORK-BASE-PAIN@1|EVD-SOUNDCORE@1|
|Soundcore Work|硬件售价|159.99|confirmed|currency USD|美国 / 2026-12 / 标价，页面显示减 50 美元；国内 899 元|FACT-SOUNDCORE-WORK-BASE-PRICING-HARDWARE-PRI@1|EVD-SOUNDCORE@1|
|Soundcore Work|盈利模式|硬件加订阅；每台每月 300 分钟免费，付费档价格页面未显示|confirmed||美国 / None / Soundcore Work，2025-09 起上市；国内版 AI 录音豆 2026-01|FACT-SOUNDCORE-WORK-BASE-REVENUE-MODEL@1|EVD-SOUNDCORE@1|
|Soundcore Work|使用场景|面对面会议；官方页面未提通话录音|confirmed||美国 / None / Soundcore Work，2025-09 起上市；国内版 AI 录音豆 2026-01|FACT-SOUNDCORE-WORK-BASE-SCENARIOS@1|EVD-SOUNDCORE@1|
|Soundcore Work|面向对象|[厂商宣称] 需要记录会议的职场人士|confirmed||美国 / None / Soundcore Work，2025-09 起上市；国内版 AI 录音豆 2026-01|FACT-SOUNDCORE-WORK-BASE-TARGET-USERS@1|EVD-SOUNDCORE@1|
|Soundcore Work|核心价值|最小最轻；价格低；音频本地加密、可选不存云端|confirmed||美国 / None / Soundcore Work，2025-09 起上市；国内版 AI 录音豆 2026-01|FACT-SOUNDCORE-WORK-BASE-VALUE@1|EVD-SOUNDCORE@1|
|Bee Eclipse|AI能力与宣称/实测状态|实时处理后删除音频；对话总结、记忆、待办；模型未披露|confirmed||美国 / None / Bee Eclipse，2026-10 美国预订|FACT-BEE-ECLIPSE-AI-CAPABILITIES@1|EVD-BEE-2026@1|
|Bee Eclipse|所属公司及国家与成立时间|Bee（亚马逊）|confirmed||美国 / None / Bee Eclipse，2026-10 美国预订|FACT-BEE-ECLIPSE-BASE-COMPANY@1|EVD-BEE-2026@1|
|Bee Eclipse|核心功能|宣称 21 天以上续航、对话总结、14 天记忆（免费）、待办|confirmed||美国 / None / Bee Eclipse，2026-10 美国预订|FACT-BEE-ECLIPSE-BASE-CORE-FEATURES@1|EVD-BEE-2026@1|
|Bee Eclipse|产品形态|信用卡大小的卡片，磁吸手机背面；同时有腕带款 Frontier|confirmed||美国 / None / Bee Eclipse，2026-10 美国预订|FACT-BEE-ECLIPSE-BASE-FORM@1|EVD-BEE-2026@1|
|Bee Eclipse|交互方式|按键与指示灯；其余在应用和 Alexa 里|confirmed||美国 / None / Bee Eclipse，2026-10 美国预订|FACT-BEE-ECLIPSE-BASE-INTERACTION@1|EVD-BEE-2026@1|
|Bee Eclipse|发布及上市时间|2026-10-15 发布，美国预订|confirmed||美国 / None / Bee Eclipse，2026-10 美国预订|FACT-BEE-ECLIPSE-BASE-LAUNCH-DATE@1|EVD-BEE-2026@1|
|Bee Eclipse|解决痛点|[厂商宣称] 记住说过的事，自动生成回顾和待办|confirmed||美国 / None / Bee Eclipse，2026-10 美国预订|FACT-BEE-ECLIPSE-BASE-PAIN@1|EVD-BEE-2026@1|
|Bee Eclipse|硬件售价|99.99|confirmed|currency USD|美国 / 2026-10 / 预订价|FACT-BEE-ECLIPSE-BASE-PRICING-HARDWARE-PRICE@1|EVD-BEE-2026@1|
|Bee Eclipse|软件服务价格|11.99|confirmed|currency USD|美国 / 2026-10，每月 / Bee Pro 每月；免费档有总结和 14 天记忆|FACT-BEE-ECLIPSE-BASE-PRICING-SERVICE-PRICE@1|EVD-BEE-2026@1|
|Bee Eclipse|盈利模式|硬件加订阅，服务于亚马逊生态|confirmed||美国 / None / Bee Eclipse，2026-10 美国预订|FACT-BEE-ECLIPSE-BASE-REVENUE-MODEL@1|EVD-BEE-2026@1|
|Bee Eclipse|使用场景|面对面交流；通话录音时每次向对方请求同意|confirmed||美国 / None / Bee Eclipse，2026-10 美国预订|FACT-BEE-ECLIPSE-BASE-SCENARIOS@1|EVD-BEE-2026@1|
|Bee Eclipse|面向对象|[厂商宣称] 想要个人 AI 助理记住对话和待办的普通消费者|confirmed||美国 / None / Bee Eclipse，2026-10 美国预订|FACT-BEE-ECLIPSE-BASE-TARGET-USERS@1|EVD-BEE-2026@1|
|Bee Eclipse|核心价值|接入 Alexa+ 和亚马逊；不存储音频|confirmed||美国 / None / Bee Eclipse，2026-10 美国预订|FACT-BEE-ECLIPSE-BASE-VALUE@1|EVD-BEE-2026@1|
|Omi|AI能力与宣称/实测状态|手机端转写、云端转写、可接第三方转写服务|confirmed||美国 / None / Omi 挂件，2026-12 官网版本|FACT-OMI-AI-CAPABILITIES@1|EVD-OMI@1|
|Omi|所属公司及国家与成立时间|Based Hardware（Omi）|confirmed||美国 / None / Omi 挂件，2026-12 官网版本|FACT-OMI-BASE-COMPANY@1|EVD-OMI@1|
|Omi|核心功能|双麦、150 毫安时、宣称 2 至 3 天（另一页称 10 至 14 小时）、25 种以上语言、应用商店|confirmed||美国 / None / Omi 挂件，2026-12 官网版本|FACT-OMI-BASE-CORE-FEATURES@1|EVD-OMI@1|
|Omi|产品形态|直径 2.5 厘米的挂件|confirmed||美国 / None / Omi 挂件，2026-12 官网版本|FACT-OMI-BASE-FORM@1|EVD-OMI@1|
|Omi|交互方式|几乎无交互，全部在应用里|confirmed||美国 / None / Omi 挂件，2026-12 官网版本|FACT-OMI-BASE-INTERACTION@1|EVD-OMI@1|
|Omi|解决痛点|[厂商宣称] 全天记录并可自行扩展的开源 AI 伴侣|confirmed||美国 / None / Omi 挂件，2026-12 官网版本|FACT-OMI-BASE-PAIN@1|EVD-OMI@1|
|Omi|硬件售价|229|confirmed|currency USD|美国 / 2026-12 / 官网标价；其他页面有 179、129 美元的说法|FACT-OMI-BASE-PRICING-HARDWARE-PRICE@1|EVD-OMI@1|
|Omi|软件服务价格|19|confirmed|currency USD|美国 / 2026-12，每月 / Unlimited 每月起价；免费档手机端无限加 300 分钟云端|FACT-OMI-BASE-PRICING-SERVICE-PRICE@1|EVD-OMI@1|
|Omi|盈利模式|硬件加订阅，开源社区|confirmed||美国 / None / Omi 挂件，2026-12 官网版本|FACT-OMI-BASE-REVENUE-MODEL@1|EVD-OMI@1|
|Omi|使用场景|全天记录、会议|confirmed||美国 / None / Omi 挂件，2026-12 官网版本|FACT-OMI-BASE-SCENARIOS@1|EVD-OMI@1|
|Omi|面向对象|[厂商宣称] 技术尝鲜者和开发者|confirmed||美国 / None / Omi 挂件，2026-12 官网版本|FACT-OMI-BASE-TARGET-USERS@1|EVD-OMI@1|
|Omi|核心价值|开源；手机端转写免费无限；可自带转写服务|confirmed||美国 / None / Omi 挂件，2026-12 官网版本|FACT-OMI-BASE-VALUE@1|EVD-OMI@1|

未知：消费级 AI 录音硬件·市场规模、iFlytek AI Recording Card·用户反馈、iFlytek AI Recording Card·软件服务价格、Soundcore Work·用户反馈、Soundcore Work·软件服务价格、Bee Eclipse·用户反馈、Omi·用户反馈、Omi·发布及上市时间

未披露：Plaud Note Pro·活跃用户、Plaud Note Pro·付费用户、Plaud Note Pro·利润、Plaud Note Pro·注册用户、Plaud Note Pro·留存、Plaud NotePin S·活跃用户、Plaud NotePin S·付费用户、Plaud NotePin S·利润、Plaud NotePin S·注册用户、Plaud NotePin S·留存、Plaud NotePin S·营收、Plaud NotePin S·销量、DingTalk A1·活跃用户、DingTalk A1·付费用户、DingTalk A1·利润、DingTalk A1·注册用户、DingTalk A1·留存、DingTalk A1·营收、iFlytek AI Recording Card·活跃用户、iFlytek AI Recording Card·付费用户、iFlytek AI Recording Card·利润、iFlytek AI Recording Card·注册用户、iFlytek AI Recording Card·留存、iFlytek AI Recording Card·营收、iFlytek AI Recording Card·销量、Soundcore Work·活跃用户、Soundcore Work·付费用户、Soundcore Work·利润、Soundcore Work·注册用户、Soundcore Work·留存、Soundcore Work·营收、Soundcore Work·销量、Bee Eclipse·活跃用户、Bee Eclipse·付费用户、Bee Eclipse·利润、Bee Eclipse·注册用户、Bee Eclipse·留存、Bee Eclipse·营收、Bee Eclipse·销量、Omi·活跃用户、Omi·付费用户、Omi·利润、Omi·注册用户、Omi·留存、Omi·营收、Omi·销量

不适用：Plaud Note Pro·众筹金额、Plaud Note Pro·预订、Plaud NotePin S·众筹金额、Plaud NotePin S·预订、DingTalk A1·众筹金额、DingTalk A1·预订、iFlytek AI Recording Card·众筹金额、iFlytek AI Recording Card·预订、Soundcore Work·众筹金额、Soundcore Work·预订、Bee Eclipse·众筹金额、Bee Eclipse·预订、Omi·众筹金额、Omi·预订

## 已记录分析

[推导] [推导] 把研究对象定为独立的消费级 AI 录音硬件，会议纪要软件、手机录音和带录音的耳机眼镜作为替代品看，最适合回答听岸要不要做这类硬件的问题。 (CLM-S01-SCOPE@1)

范围：全球，重点美国与中国大陆，2026-12-04；限制：口径是设定的，未引用外部分类；传统录音笔与 AI 录音笔边界不清；我方画像为假设。；可推翻：用户研究发现买家主要当传统录音笔用、很少用转写和总结：订阅这一半账不成立，口径要改。。

事实：；支持：EVD-BRIEF@1 E1 (任务书是提问人的设定，不是市场证据。)；反证：

[推测] [推测] 最可能一票否决的问题是替代：手机和会议软件自带转写之后，独立硬件还有没有理由存在，需要先查清。 (CLM-S01-SUBSTITUTE-FIRST@1)

范围：全球；限制：未经查证，由后续阶段核实。；可推翻：行业和用户研究显示独立硬件在手机自带转写之后仍在增长，且用户能说出硬件带来的具体好处。。

事实：；支持：EVD-BRIEF@1 E1 (来自模型的既有印象，本阶段没有查证。)；反证：

[推导] [推导] 全球一年约 200 万到 340 万台，其中 Plaud 约 100 万台、钉钉 A1 系列 50 万到 90 万台；按金额，仅这两家一年约 3.3 亿美元，是下限。 (CLM-S02-SIZE@1)

范围：全球，约 2025-07 至 2026-06；限制：其余品牌没有披露，区间里这部分是假设；钉钉的数字是口头陈述；各公司时段不一致。；可推翻：讯飞或另一家品牌披露年销量超过 100 万台。。

事实：FACT-IND-UNITS@1, FACT-IND-VALUE@1；支持：EVD-PLAUD-TC-2M@1 E3 (公司宣称的累计出货，经新闻转述。), EVD-A1-EXEC@1 E2 (负责人口头陈述，没有书面披露。), EVD-PLAUD-36KR-1M@1 E2 (2025 年收入是预计值，搜索摘要。)；反证：

[来源] [来源] 头部证明订阅收得上来：Plaud 累计出货超过 200 万台，订阅年化收入超过 1 亿美元，CEO 称接近一半设备用户升级到付费档。 (CLM-S02-SUBPAYS@1)

范围：Plaud，全球；限制：“接近一半”是 CEO 的说法，口径（按活跃设备还是累计设备）不清。；可推翻：Plaud 披露的付费率明显低于这一说法，或订阅收入停止增长。。

事实：FACT-PLAUD-ARR@1, FACT-PLAUD-UNITS-CUM@1；支持：EVD-PLAUD-TC-2M@1 E3 (公司陈述，经新闻转述，未经审计。)；反证：

[推导] [推导] 中国大陆的主角是平台公司：钉钉（阿里）、飞书合作款（字节）和讯飞都把硬件当作入口，附送的免费转写是海外品牌的三到五倍，独立硬件公司靠订阅赚钱的空间更小。 (CLM-S02-PLATFORM@1)

范围：中国大陆；限制：没有中国大陆的规模数字；平台公司的硬件是否盈利没有披露。；可推翻：平台公司削减免费分钟或停售硬件。。

事实：；支持：EVD-A1-LAUNCH@1 E3 (钉钉 A1 每月附送 1000 分钟。), EVD-A1-618@1 E3 (618 各平台榜单第一，只有名次。), EVD-PLAUD-PLANS@1 E4 (Plaud 免费档每月 300 分钟。)；反证：

[来源] [来源] 海外创业公司多以被大公司收购收场：Limitless 被 Meta 收购后停售并在多个地区停服，Bee 被亚马逊收购后降价并接入 Alexa+，Humane 资产被惠普收购后设备停止联网。 (CLM-S02-EXIT@1)

范围：美国，2025-2026；限制：Humane 不是录音设备，作为同类 AI 硬件的参照。；可推翻：Plaud 或另一家独立公司公开上市或披露盈利。。

事实：；支持：EVD-LIMITLESS-META@1 E3 (收购与停售，新闻报道公司公告。), EVD-BEE-2026@1 E4 (亚马逊官方页面。), EVD-HUMANE-HP@1 E3 (新闻报道，搜索摘要。)；反证：

[推导] [推导] 转写的云端成本已经很低：国内接口每小时 0.6 到 0.8 元，海外每小时 0.15 到 0.26 美元；订阅价能不能覆盖成本，主要取决于大模型总结和用户的使用时长，留待可行性分析测算。 (CLM-S02-ASRCOST@1)

范围：接口标价，2026-12-04；限制：标价不含折扣和大客户价；没有算入存储、带宽和失败重试。；可推翻：主流接口大幅涨价，或头部披露云端成本占订阅收入的比例。。

事实：；支持：EVD-TINGWU@1 E4 (阿里云官方价目。), EVD-VOLC-ASR@1 E4 (火山引擎官方价目。), EVD-DEEPGRAM@1 E4 (官方价目。), EVD-ASSEMBLY@1 E4 (官方价目。)；反证：

[推导] [推导] 录音的法律风险是真实的：美国约 11 到 13 个州要求所有当事人同意，Otter.ai 已因此被集体诉讼；中国私人录音一般可作证据，但专用窃听器材违法。没有查到针对录音卡片品牌的诉讼。 (CLM-S02-LEGAL@1)

范围：美国与中国大陆；限制：不是法律意见；法条原文没有打开；诉讼结果未知。；可推翻：法院驳回针对 Otter.ai 的主要诉求，或出现针对录音卡片品牌的诉讼。。

事实：；支持：EVD-US-CONSENT@1 E3 (律所整理，搜索摘要。), EVD-OTTER-SUIT@1 E3 (新闻报道起诉，搜索摘要。), EVD-CN-EVIDENCE@1 E2 (二手解读，未读法条原文。)；反证：

[推导] [推导] 首选假设是海外线上的职场个人（通话加面对面会议）：亚马逊渠道现成、海外免费额度低、订阅空间更大；但这是 Plaud 的主场，听岸要回答“凭什么不买 Plaud”。 (CLM-S03-RECOMMEND@1)

范围：听岸（假设）的进入决策；限制：细分在用户研究之前划定；“职场个人”是谁在买的推测，待评论检验。；可推翻：用户研究显示海外买家主要不是职场人士，或对 Plaud 普遍满意、没有可以切入的不满。。

事实：；支持：EVD-PLAUD-PLANS@1 E4 (海外免费额度每月 300 分钟。), EVD-A1-LAUNCH@1 E3 (国内平台附送每月 1000 分钟。), EVD-BRIEF@1 E1 (听岸的渠道和能力来自任务书假设。)；反证：

[推导] [推导] 国内企业职员这一块应当排除：平台公司把硬件当办公软件的入口，附送的免费转写是海外的三到五倍，独立品牌很难收订阅。 (CLM-S03-CNPLATFORM@1)

范围：中国大陆；限制：没有国内规模数字；平台公司的硬件是否盈利不清楚。；可推翻：平台公司削减免费额度或退出硬件。。

事实：；支持：EVD-A1-LAUNCH@1 E3 (每月 1000 分钟附送。), EVD-A1-EXEC@1 E2 (负责人称国内第一。)；反证：

[推导] [推导] 听岸首年在海外线上可得约 1 万到 4 万台，份额比例是假设，只能用来判断数量级。 (CLM-S03-SOM@1)

范围：中国大陆以外；限制：份额没有依据；国内外比例是假设。；可推翻：首批上架后的实际销量与此相差一倍以上。。

事实：FACT-SOM-TINGAN@1, FACT-SAM-OVERSEAS@1；支持：EVD-PLAUD-TC-2M@1 E3 (头部出货量，公司陈述。), EVD-BRIEF@1 E1 (渠道假设。)；反证：

[来源] [来源] 2026 年的主流形态是贴在手机背面的录音卡片，用振动或骨传导拾取通话：Plaud Note Pro、钉钉 A1、讯飞录音卡、Bee Eclipse 都是如此。 (CLM-S04-FORM@1)

范围：美国与中国大陆，2026 年；限制：挂件和纽扣形态仍在卖。；可推翻：挂件类产品销量披露超过卡片类。。

事实：；支持：EVD-PCW-NOTEPRO@1 E3 (独立评测。), EVD-SSPAI-A1@1 E3 (独立评测。), EVD-IFLY-CARD@1 E2 (发布报道。), EVD-BEE-2026@1 E4 (官方页面。)；反证：

[推导] [推导] 硬件没有门槛：几家的麦克风数量、续航和存储都在同一档，差别在软件、免费额度和生态。 (CLM-S04-NOHWMOAT@2)

范围：全球；限制：没有任何一款的公开拆机成本；转写准确率没有横向对照测试。用户研究之后补充：规格上没有门槛，但连接、同步和耐用的可靠性在品牌之间差别很大，这是固件和品控的能力，不是规格。；可推翻：出现横向测试显示某款硬件的拾音明显决定了转写准确率。。

事实：；支持：EVD-PCW-NOTEPRO@1 E3 (4 麦加振动传感器、64GB。), EVD-SSPAI-A1@1 E3 (5 麦加骨传导、64GB、恒玄主控。), EVD-SOUNDCORE@1 E4 (双麦。)；反证：EVD-UR-AS-BEE@1 (规格同档，但可靠性不同档：有用户试过多款后称 Bee 是唯一不用照看的，Omi 则几乎连不上。)

[来源] [来源] 免费额度分两档：海外品牌每月 300 分钟（Plaud、安克、Omi 云端），国内平台每月 1000 到 1500 分钟（钉钉 A1、A1 Pro）。 (CLM-S04-FREEQUOTA@1)

范围：美国与中国大陆，2026-12；限制：讯飞录音卡的额度页面乱码，未计入。；可推翻：主要品牌调整免费额度。。

事实：；支持：EVD-PLAUD-PLANS@1 E4 (官方价目。), EVD-SOUNDCORE@1 E4 (官方页面。), EVD-SSPAI-A1@1 E3 (评测。), EVD-A1-PRO@1 E2 (发布报道。)；反证：

[来源] [来源] 隐私成为卖点的两种做法：一种是不存音频（Bee、千问 A2），代价是事后无法核对转写；另一种是堆安全认证（Plaud、安克）。 (CLM-S04-PRIVACY@1)

范围：全球，2026 年；限制：认证是厂商自述，没有核对证书。；可推翻：监管机构对其中一家采取行动。。

事实：；支持：EVD-BEE-2026@1 E4 (官方页面。), EVD-QWEN-A2@1 E2 (发布报道。), EVD-PLAUD-PLANS@1 E4 (官方页面列出的认证。)；反证：

[实测] [实测] 独立评测指出的共同短板集中在软件和订阅：只能云端、订阅贵、术语和相近声音识别差，而不是录音硬件本身。 (CLM-S04-WEAKNESS@2)

范围：美国与中国大陆；限制：都是单人评测，不是对照测试；国内品牌的独立评测少。用户研究之后：评测者的单人体验没有暴露可靠性问题，已购用户的评论里硬件故障 22 条（17 条行为）、连接同步 37 条。软件和订阅仍是主要抱怨，但“不是硬件本身”不成立。；可推翻：对照测试显示硬件拾音是转写错误的主因。。

事实：；支持：EVD-PCW-NOTEPRO@1 E3 (单人评测。), EVD-NBC-NOTEPRO@1 E3 (单人评测。), EVD-SSPAI-A1@1 E3 (单人评测。)；反证：EVD-UR-TP-OMI-LIM-BEE@1 (用户评论里硬件故障不少：Bee 三台坏两台、Omi 两台坏、Plaud 屏幕失灵和不能充电。), EVD-UR-AS-OMI@1 (连接和配对故障是 Omi 用户最主要的抱怨，Bee 用户则称连接稳定，可靠性在品牌之间差别很大。)

[来源] [来源] 核心用途得到行为证据支持：医生、律师、销售、经理和学生用它把问诊、客户会议、通话和课堂变成纪要；有为整个团队或每位律师各买一台、连续用两年、丢了再买的行为。 (CLM-S05-JOB@1)

范围：公开评论中的已购用户，以英文渠道和 Plaud 为主；限制：条数不是比例；Trustpilot 是 Plaud 邀请的评价。；可推翻：补齐亚马逊评论后，短期内弃用和闲置的比例明显更高。。

事实：；支持：EVD-UR-AS-PLAUD@1 E2 (已购用户评论。), EVD-UR-TP-PLAUD@1 E2 (律所整批购买、长期使用。), EVD-UR-AS-BEE@1 E2 (为团队购买。)；反证：

[来源] [来源] 322 条陈述里提到最多的问题是售后和退换（51 条，39 条行为）、订阅计费（40 条）、准确率（39 条）和连接同步（37 条）；硬件故障 22 条，其中 17 条是行为。 (CLM-S05-TOPPAIN@1)

范围：公开评论，2025 至 2026 年为主；限制：按关键词检索；条数不是比例。；可推翻：补齐亚马逊和中文电商评论后，排序明显改变。。

事实：；支持：EVD-UR-TP-PLAUD@1 E2 (纠纷集中。), EVD-UR-AS-OMI@1 E2 (连接问题集中。), EVD-UR-TP-OMI-LIM-BEE@1 E2 (硬件故障和退款。)；反证：

[来源] [来源] Plaud 的流失诱因来自软件改动和计费：2026 年 10 至 11 月的 4.0 更新取消自动说话人标注、改动导出和自动流程，多位年付用户表示退订、退货或寻找替代。 (CLM-S05-PLAUDGAP@1)

范围：美国与英国，2026 年 10 至 11 月；限制：这是一次更新引起的波动，Plaud 可以很快改回。；可推翻：Plaud 恢复功能后，相关差评消失、用户回流。。

事实：；支持：EVD-UR-AS-PLAUD@1 E2 (多条更新后的差评。), EVD-UR-TP-PLAUD-SPK@1 E2 (退货行为。)；反证：EVD-UR-AS-PLAUD@1 (有英国用户在自动流程恢复后从 1 星改回 5 星。)

[推导] [推导] 总结本身留不住用户：有人把转写贴进 ChatGPT 得到更好的结果，有人自带转写服务；用户为硬件付钱的理由是录得上（iPhone 通话、不用记得开录、续航）和数据带得走。 (CLM-S05-CAPTURE-NOT-SUMMARY@1)

范围：公开评论；限制：变通的人偏技术型；多数用户直接用内置总结并满意。；可推翻：访谈显示普通用户主要因为内置总结而购买、续费。。

事实：；支持：EVD-UR-AS-PLAUD@1 E2 (贴进 ChatGPT。), EVD-UR-AS-VIAIM@1 E2 (为录通话购买；转写贴到别的 AI。), EVD-UR-HN-LIM@1 E2 (停服后自写导出工具。)；反证：EVD-UR-AS-PLAUD@1 (有中国区用户比较多家后因多模型总结选了 Plaud；总结有用是被提到最多的正面主题。)

[来源] [来源] 国内平台硬件的已购用户几乎没有覆盖：钉钉 A1 的 10 条全部来自评测者和未购者，讯飞录音卡 2 条、安克 1 条。 (CLM-S05-NOCHINA@1)

范围：本次采样；限制：京东、天猫、小红书没有读取。；可推翻：补齐国内电商评论。。

事实：；支持：EVD-UR-SMZDM-A1@1 E2 (评论区多为未购者。)；反证：

## requirements 版本化记录

```json
[
  {
    "id": "REQ-RELIABLE-CAPTURE",
    "version": 1,
    "user_segment": "各品牌的已购用户",
    "scenario_refs": [],
    "raw_expression": "重要会议前固件出错没录上；每天都要重新配对（转述）",
    "jtbd": "每次都录上、同步不丢",
    "pain": "连接和同步故障、硬件故障、退换货无人处理",
    "frequency": "连接同步 37 条（17 条行为），硬件故障 22 条（17 条行为），售后 51 条（39 条行为）",
    "intensity": "高：涉及退货、退款、争议扣款",
    "current_solution": "反复配对、重装应用、手动传文件",
    "payment_behavior": "有人退货、有人刷卡争议",
    "sampling": "322 条公开陈述（158 条行为、164 条看法），2021-02 至 2026-12；苹果应用商店 174、Trustpilot 127、Hacker News 8、中文网页 12、Product Hunt 1；Plaud 189 条；有关键词引导；中文 72 条，其中钉钉、讯飞录音卡、安克的已购用户几乎没有",
    "status": "partial",
    "scope": "公开评论中的已购用户",
    "limitations": "Trustpilot 偏向纠纷；Omi 的连接问题远多于 Bee；条数不是比例",
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-OMI",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-BEE",
        "version": 1
      },
      {
        "id": "EVD-UR-TP-PLAUD",
        "version": 1
      },
      {
        "id": "EVD-UR-TP-OMI-LIM-BEE",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-SPEAKER-LABELS",
    "version": 1,
    "user_segment": "多人会议的记录者：经理、董事会、教会和组织的会议记录员",
    "scenario_refs": [],
    "raw_expression": "买硬件就是为了说话人标注，更新后没了，要退订找替代（转述）",
    "jtbd": "多人会议里知道谁说了什么",
    "pain": "更新取消说话人记忆；多人或多桌时认不全；声音相近时归属出错",
    "frequency": "21 条（8 条行为），集中在 2026 年 10 至 11 月 Plaud 4.0 更新之后",
    "intensity": "高：引发退款和退货",
    "current_solution": "手工逐条改名",
    "payment_behavior": "有人退了一台，有人表示不再续费",
    "sampling": "322 条公开陈述（158 条行为、164 条看法），2021-02 至 2026-12；苹果应用商店 174、Trustpilot 127、Hacker News 8、中文网页 12、Product Hunt 1；Plaud 189 条；有关键词引导；中文 72 条，其中钉钉、讯飞录音卡、安克的已购用户几乎没有",
    "status": "partial",
    "scope": "公开评论中的已购用户",
    "limitations": "主要是软件改动引起，不是拾音问题；评测者的对比只是单次测试",
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-PLAUD",
        "version": 1
      },
      {
        "id": "EVD-UR-TP-PLAUD-SPK",
        "version": 1
      },
      {
        "id": "EVD-UR-SMZDM-TEST",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-PREDICTABLE-COST",
    "version": 1,
    "user_segment": "偶尔使用的人和重度用户都有",
    "scenario_refs": [],
    "raw_expression": "买的时候不知道还要订阅，每月 27 英镑太多（转述）",
    "jtbd": "买前就知道总共要花多少，用多少付多少",
    "pain": "订阅出乎意料；免费分钟太少；取消难；停用后仍扣费",
    "frequency": "订阅计费 40 条（17 条行为），分钟额度 12 条（7 条行为）",
    "intensity": "中高",
    "current_solution": "降档、取消、刷卡争议；也有人升级到无限档",
    "payment_behavior": "有人升级到更贵的档，有人取消",
    "sampling": "322 条公开陈述（158 条行为、164 条看法），2021-02 至 2026-12；苹果应用商店 174、Trustpilot 127、Hacker News 8、中文网页 12、Product Hunt 1；Plaud 189 条；有关键词引导；中文 72 条，其中钉钉、讯飞录音卡、安克的已购用户几乎没有",
    "status": "partial",
    "scope": "公开评论中的已购用户和潜在买家",
    "limitations": "按关键词“订阅”“取消”检索，天然偏向抱怨",
    "evidence_refs": [
      {
        "id": "EVD-UR-TP-PLAUD",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-PLAUD",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-OMI",
        "version": 1
      },
      {
        "id": "EVD-UR-SMZDM-A1",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-CALL-RECORDING",
    "version": 1,
    "user_segment": "需要录电话的人：销售、律师、医疗咨询、线上会议",
    "scenario_refs": [],
    "raw_expression": "iPhone 录不了电话，专门为此买了录音耳机（转述）",
    "jtbd": "电话和面对面都能录",
    "pain": "iPhone 限制；对方开免提或车载蓝牙时录不清；Android 录通话失败",
    "frequency": "16 条（10 条行为）",
    "intensity": "中高：专门为此购买",
    "current_solution": "开免提、把设备贴近听筒、加装磁吸环、买录音耳机",
    "payment_behavior": "有人为此买了录音耳机",
    "sampling": "322 条公开陈述（158 条行为、164 条看法），2021-02 至 2026-12；苹果应用商店 174、Trustpilot 127、Hacker News 8、中文网页 12、Product Hunt 1；Plaud 189 条；有关键词引导；中文 72 条，其中钉钉、讯飞录音卡、安克的已购用户几乎没有",
    "status": "partial",
    "scope": "公开评论中的已购用户",
    "limitations": "条数少；录音同意的法律要求另见行业研究",
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-VIAIM",
        "version": 1
      },
      {
        "id": "EVD-UR-TP-PLAUD-SPK",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-DATA-PORTABILITY",
    "version": 1,
    "user_segment": "技术型用户、长期用户、经历过停服的用户",
    "scenario_refs": [],
    "raw_expression": "收购后服务停了，预付的一年作废，录音只给 30 天导出（转述）",
    "jtbd": "录音和文字随时带得走，可以接自己的 AI",
    "pain": "导出难、免费额度用完录音被锁、自动删除旧数据、公司被收购后停服",
    "frequency": "数据与停服 16 条（9 条行为），集成与导出 18 条（8 条行为）",
    "intensity": "高：涉及数据丢失",
    "current_solution": "自写导出工具、逆向工程、自带转写服务、MCP 和 webhook",
    "payment_behavior": "有人删号离开",
    "sampling": "322 条公开陈述（158 条行为、164 条看法），2021-02 至 2026-12；苹果应用商店 174、Trustpilot 127、Hacker News 8、中文网页 12、Product Hunt 1；Plaud 189 条；有关键词引导；中文 72 条，其中钉钉、讯飞录音卡、安克的已购用户几乎没有",
    "status": "partial",
    "scope": "公开评论，技术社区比例偏高",
    "limitations": "Hacker News 和开发者天然看重；普通用户提得少",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN-LIM",
        "version": 1
      },
      {
        "id": "EVD-UR-TP-OMI-LIM-BEE",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-OMI",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-BEE",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-OWN-SUMMARY",
    "version": 1,
    "user_segment": "习惯用 ChatGPT 等通用 AI 的人",
    "scenario_refs": [],
    "raw_expression": "内置的总结比把转写贴进付费 ChatGPT 慢、也不准（转述）",
    "jtbd": "拿到准确的转写，总结用自己顺手的 AI",
    "pain": "内置总结不如通用 AI；模板不合用",
    "frequency": "替代与变通 18 条（10 条行为）",
    "intensity": "中",
    "current_solution": "把转写贴进 ChatGPT 或其他模型",
    "payment_behavior": "照付订阅，另付 ChatGPT",
    "sampling": "322 条公开陈述（158 条行为、164 条看法），2021-02 至 2026-12；苹果应用商店 174、Trustpilot 127、Hacker News 8、中文网页 12、Product Hunt 1；Plaud 189 条；有关键词引导；中文 72 条，其中钉钉、讯飞录音卡、安克的已购用户几乎没有",
    "status": "partial",
    "scope": "公开评论中的已购用户",
    "limitations": "也有人正是为多模型总结选了 Plaud",
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-PLAUD",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-VIAIM",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-ACCURACY-LANG",
    "version": 1,
    "user_segment": "多语言、口音重、专业术语多的用户",
    "scenario_refs": [],
    "raw_expression": "粤语转写很差，联系客服半年没解决（转述）",
    "jtbd": "任何语言和口音都转得准",
    "pain": "术语、口音、混合语言出错；语言识别错（英语转成威尔士语或芬兰语）",
    "frequency": "准确率 39 条（12 条行为），语言 23 条（9 条行为）",
    "intensity": "中",
    "current_solution": "事后手改、重录、换工具",
    "payment_behavior": "有人后悔购买",
    "sampling": "322 条公开陈述（158 条行为、164 条看法），2021-02 至 2026-12；苹果应用商店 174、Trustpilot 127、Hacker News 8、中文网页 12、Product Hunt 1；Plaud 189 条；有关键词引导；中文 72 条，其中钉钉、讯飞录音卡、安克的已购用户几乎没有",
    "status": "partial",
    "scope": "公开评论中的已购用户",
    "limitations": "也有不少小语种被称赞；转写服务来自第三方接口，硬件商能改的有限",
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-VIAIM",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-PLAUD",
        "version": 1
      },
      {
        "id": "EVD-UR-TP-PLAUD",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-PRIVACY-CONSENT",
    "version": 1,
    "user_segment": "在单位、学校、诊室使用的人",
    "scenario_refs": [],
    "raw_expression": "学校禁止录音，订阅退掉了；单位迟早会封（转述）",
    "jtbd": "录音时周围人知道、单位允许",
    "pain": "自动开录、录音灯不明显或太明显、上传云端、单位和学校禁止",
    "frequency": "21 条（10 条行为）",
    "intensity": "中",
    "current_solution": "选有指示灯的产品；征得同意再录",
    "payment_behavior": "有人因学校禁止退订",
    "sampling": "322 条公开陈述（158 条行为、164 条看法），2021-02 至 2026-12；苹果应用商店 174、Trustpilot 127、Hacker News 8、中文网页 12、Product Hunt 1；Plaud 189 条；有关键词引导；中文 72 条，其中钉钉、讯飞录音卡、安克的已购用户几乎没有",
    "status": "partial",
    "scope": "公开评论中的已购用户和非用户",
    "limitations": "非用户的担心占一部分",
    "evidence_refs": [
      {
        "id": "EVD-UR-TP-PLAUD",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-BEE",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-PLAUD-CN",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-MOUNT",
    "version": 1,
    "user_segment": "把录音卡片贴在手机背面的人",
    "scenario_refs": [],
    "raw_expression": "磁力太弱，从手机上掉下来丢了（转述）",
    "jtbd": "贴在手机上不掉",
    "pain": "磁吸不牢、掉落丢失；腕带脱落",
    "frequency": "形态与佩戴 26 条（12 条行为）",
    "intensity": "中",
    "current_solution": "贴金属环、换保护壳",
    "payment_behavior": "有人丢了重买",
    "sampling": "322 条公开陈述（158 条行为、164 条看法），2021-02 至 2026-12；苹果应用商店 174、Trustpilot 127、Hacker News 8、中文网页 12、Product Hunt 1；Plaud 189 条；有关键词引导；中文 72 条，其中钉钉、讯飞录音卡、安克的已购用户几乎没有",
    "status": "partial",
    "scope": "公开评论中的已购用户",
    "limitations": "以看法为主",
    "evidence_refs": [
      {
        "id": "EVD-UR-TP-PLAUD-SPK",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-PLAUD",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  }
]
```

## 来源

- EVD-BRIEF@1: 任务书：AI 录音 / 笔记硬件，硬件加订阅算不算得过来（虚构公司画像与约束） — showcase 任务书；evidence/originals/brief.md；定位 全文；采集 2026-12-04T00:00:00Z；同源组 showcase-brief；摘录：我方画像与团队约束，均为假设

- EVD-PLAUD-TC-2M@1: Plaud says its software business topped $100M in ARR after shipping over 2M AI notetakers — TechCrunch；https://techcrunch.com/2026/06/16/plaud-says-its-software-business-topped-100m-in-arr-after-shipping-over-2m-ai-notetakers/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 plaud-statements；摘录：累计出货超过 200 万台；订阅业务年化收入超过 1 亿美元；CEO 称接近一半设备用户升级到付费档

- EVD-PLAUD-36KR-1M@1: Plaud 海外优先策略报道 — 36Kr EN；https://eu.36kr.com/en/p/3961453579746437；定位 正文；采集 2026-12-04T00:00:00Z；同源组 plaud-statements；摘录：2025 年年中累计约 100 万台；联合创始人对福布斯称 2025 年收入预计 2.5 亿美元；匿名人士称 2024 年约 5600 万美元；不具名业内人士称国内销量可能不超过 10 万台（搜索摘要）

- EVD-PLAUD-36KR-VAL@1: Plaud 估值报道 — 36Kr EN；https://eu.36kr.com/en/p/3799129165863937；定位 正文；采集 2026-12-04T00:00:00Z；同源组 plaud-val；摘录：匿名人士称 2025 年年中一轮估值约 10 亿美元、2026 年 5 月约 20 亿美元；公司未证实（搜索摘要）

- EVD-A1-LAUNCH@1: 钉钉 A1 发布报道 — 品玩；https://www.pingwest.com/w/307652；定位 正文；采集 2026-12-04T00:00:00Z；同源组 dingtalk；摘录：2025-08-25 发布，旗舰版 799 元；首批约 1000 台和第二批预售售罄；买家每月 1000 分钟免费转写；专业版 599 元/年、尊享版 1499 元/年

- EVD-A1-618@1: AI硬件席卷618，钉钉A1包揽天猫、抖音、京东销量冠军 — 量子位；https://www.qbitai.com/2026/06/437308.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 dingtalk；摘录：2026 年 618 天猫录音笔店铺与品牌榜第一、抖音与京东相关榜单第一；只有名次，没有销量

- EVD-A1-EXEC@1: 千问办公负责人谈录音硬件 — 财闻；https://www.caiwennews.com/article/1619494.shtml；定位 正文；采集 2026-12-04T00:00:00Z；同源组 dingtalk-exec；摘录：千问办公 CEO 口头称钉钉 A1 卖了“大几十万台”，国内第一；口头陈述，不是书面披露

- EVD-IFLY-FY25@1: 科大讯飞 2025 年报摘要 — 东方财富财富号；https://caifuhao.eastmoney.com/news/20260428215607283421180；定位 正文；采集 2026-12-04T00:00:00Z；同源组 iflytek；摘录：2025 年营收 271.05 亿元（+16.12%），智能硬件收入 21.83 亿元（+7.92%），未单列录音笔（搜索摘要；年报原文未打开）

- EVD-IFLY-OVERSEAS@1: 科大讯飞年报解读 — DoNews；https://www.donews.com/news/detail/8/6534391.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 iflytek；摘录：智能办公本、翻译机、录音笔在美日韩重点海外市场收入增长 438%，基数小

- EVD-LIMITLESS-META@1: Meta acquires AI device startup Limitless — TechCrunch；https://techcrunch.com/2025/12/05/meta-acquires-ai-device-startup-limitless/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 limitless；摘录：Meta 收购 Limitless，条款未披露；99 美元挂件停售，老用户免费用一年；公司此前融资超过 3300 万美元

- EVD-LIMITLESS-REGION@1: Limitless users moved to free Unlimited plan — TechInformed；https://techinformed.com/meta-acquires-limitless-pendant-users-moved-to-free-unlimited-plan/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 limitless；摘录：收购后在欧盟、英国、巴西、以色列、韩国、土耳其和中国停止服务，数据导出截止 2025-12-19（搜索摘要）

- EVD-BEE-AMZN@1: Amazon acquires Bee — TechCrunch；https://techcrunch.com/2025/07/22/amazon-acquires-bee-the-ai-wearable-that-records-everything-you-say/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 bee；摘录：亚马逊宣布收购 Bee；原腕带 49.99 美元加每月 19 美元（搜索摘要）

- EVD-BEE-2026@1: Amazon personal AI: Bee Frontier and Bee Eclipse — About Amazon；https://www.aboutamazon.com/news/devices/amazon-personal-ai-bee-frontier-bee-eclipse；定位 正文；采集 2026-12-04T00:00:00Z；同源组 bee；摘录：Frontier 腕带 74.99 美元、Eclipse 卡片 99.99 美元；Bee Pro 每月 11.99 美元；不存储音频

- EVD-HUMANE-HP@1: Humane's AI Pin is dead as HP buys startup's assets for $116M — TechCrunch；https://techcrunch.com/2025/02/18/humanes-ai-pin-is-dead-as-hp-buys-startups-assets-for-116m；定位 正文；采集 2026-12-04T00:00:00Z；同源组 humane；摘录：惠普以 1.16 亿美元收购 Humane 资产，AI Pin 2025-02-28 后停止联网（搜索摘要）

- EVD-PLAUD-PLANS@1: Plaud AI Membership — Plaud；https://www.plaud.ai/pages/plaud-ai-plan-pricing；定位 正文；采集 2026-12-04T00:00:00Z；同源组 plaud-pricing；摘录：免费档每月 300 分钟随设备附送；Pro 每月 17.99 美元或按年每月 8.33 美元（1200 分钟）；Unlimited 每月 29.99 美元或按年每月 20 美元；未用分钟不结转

- EVD-DT-PLANS@1: DingTalk AI Minutes benefits overview — DingTalk；https://help.dingtalk.io/ai-minutes/billing-overview；定位 正文；采集 2026-12-04T00:00:00Z；同源组 dingtalk-pricing；摘录：免费每月 300 分钟；Premium 每年 99 美元（1500 分钟/月）；Ultimate 每年 239 美元不限量；设备附送分钟与会员叠加

- EVD-DEEPGRAM@1: Deepgram pricing — Deepgram；https://deepgram.com/pricing；定位 正文；采集 2026-12-04T00:00:00Z；同源组 deepgram；摘录：Nova-3 预录音每分钟 0.0043 美元，多语种 0.0052 美元，说话人分离包含在内

- EVD-ASSEMBLY@1: AssemblyAI pricing — AssemblyAI；https://www.assemblyai.com/pricing；定位 正文；采集 2026-12-04T00:00:00Z；同源组 assemblyai；摘录：预录音每小时 0.15 至 0.21 美元；说话人分离每小时加 0.02 美元

- EVD-TINGWU@1: 通义听悟计费说明 — 阿里云；https://help.aliyun.com/zh/tingwu/pricing-and-billing-rules/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 aliyun-tingwu；摘录：新版接口：文件和实时转写含说话人分离每小时 0.6 元；大模型摘要每项每小时 0.064 元

- EVD-VOLC-ASR@1: 豆包语音 录音文件识别计费 — 火山引擎；https://docs.volcengine.com/docs/6561/1359370；定位 正文；采集 2026-12-04T00:00:00Z；同源组 volc；摘录：录音文件识别模型 2.0 每小时 0.8 元；资源包最低每小时 0.67 元

- EVD-CLAUDE-PRICE@1: Claude API pricing — Anthropic；https://platform.claude.com/docs/en/about-claude/pricing；定位 正文；采集 2026-12-04T00:00:00Z；同源组 anthropic；摘录：Sonnet 5.5 每百万输入 2 美元、输出 10 美元；Haiku 5.5 输入 0.10、输出 0.50 美元

- EVD-QWEN-PRICE@1: 百炼模型价格 — 阿里云；https://help.aliyun.com/zh/model-studio/model-pricing；定位 正文；采集 2026-12-04T00:00:00Z；同源组 aliyun-bailian；摘录：qwen-flash 每百万输入 0.15 元、输出 1.5 元；qwen-plus 输入 0.8 元、输出 2 元

- EVD-US-CONSENT@1: Wiretap Laws in the United States — Kilpatrick Townsend；https://ktslaw.com/en/insights/alert/2024/7/wiretap%20laws%20in%20the%20united%20states；定位 正文；采集 2026-12-04T00:00:00Z；同源组 us-consent；摘录：加州、佛州、伊利诺伊、马里兰、马萨诸塞、蒙大拿、宾州、华盛顿等州要求所有当事人同意；按混合州的算法约 11 至 13 个州（搜索摘要）

- EVD-OTTER-SUIT@1: Otter.ai transcription class action lawsuit — NPR；https://www.npr.org/2025/08/15/g-s1-83087/otter-ai-transcription-class-action-lawsuit；定位 正文；采集 2026-12-04T00:00:00Z；同源组 otter-suit；摘录：Otter.ai 被诉在未获全部参会者同意的情况下录音并用于训练，依据联邦和加州窃听法（搜索摘要）

- EVD-CN-EVIDENCE@1: 私人录音的证据效力解读 — 虎嗅；https://www.huxiu.com/article/4881130.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 cn-law；摘录：私人录音一般可作民事证据，以严重侵害他人权益或违法方式取得的除外；生产销售专用窃听器材属刑事犯罪（搜索摘要，二手解读）

- EVD-PCW-NOTEPRO@1: Plaud Note Pro review — PCWorld；https://www.pcworld.com/article/3168220/plaud-note-pro-review.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-pcw-notepro；摘录：189 美元；85.6×54.1×2.99 毫米、30 克、AMOLED 屏、磁吸；4 个 MEMS 麦克风加 1 个振动传感器，贴在手机背面录通话；宣称 50 小时；64GB；AI 只在云端；缺点：磁吸线不附送、部分 Android 手机录通话麻烦、订阅贵、俚语和术语识别差

- EVD-NBC-NOTEPRO@1: Review of the Plaud Note Pro AI Recorder — Notebookcheck；https://www.notebookcheck.net/Review-of-the-Plaud-Note-Pro-AI-Recorder.1254695.0.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-nbc-notepro；摘录：可选 GPT-5、Gemini、Claude Sonnet 等模型；声音相近时说话人归属出错更多；磁吸线易脱落；189 美元各渠道售罄

- EVD-PLAUD-CA@1: Plaud Note Pro product page — Plaud；https://ca.plaud.ai/products/plaud-note-pro；定位 正文；采集 2026-12-04T00:00:00Z；同源组 plaud-site；摘录：通话与面对面自动切换；“按 HIPAA 要求设计”；不经同意不用用户数据训练；页面显示应用商店 4.9 分约 2 万条评分

- EVD-KR-PLAUDCN@1: Can Plaud's overseas-first strategy give it an edge in China — KrASIA；https://kr-asia.com/can-plauds-overseas-first-strategy-give-it-an-edge-in-chinas-crowded-voice-recorder-market；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-kr-plaudcn；摘录：Note Pro 国内 1299 元，NotePin S 1249 元，2025-09-22 在国内发布（搜索摘要）

- EVD-NOTEPIN-S@1: Plaud NotePin S product page — Plaud；https://www.plaud.ai/products/plaud-notepin-s-wearable-ai-note-taker；定位 正文；采集 2026-12-04T00:00:00Z；同源组 plaud-site；摘录：179 美元；17.4 克；夹子、磁吸、挂绳或腕带佩戴；按键标记重点；宣称 20 小时；拾音 3 米；线上会议用免费的桌面应用

- EVD-MEETGEEK-PIN@1: Plaud NotePin review — MeetGeek；https://meetgeek.ai/blog/plaud-notepin-review；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-meetgeek-pin；摘录：64GB；只录面对面，不录通话；价格需要明确的用途才划算（搜索摘要；作者是同类软件公司）

- EVD-SSPAI-A1@1: 钉钉 A1 体验 — 少数派；https://sspai.com/post/102091；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-sspai-a1；摘录：799 元有屏版、499 元青春版；3.8 毫米、40.8 克；5 个全向麦克风加 1 个骨传导麦克风，拾音 8 米；660 毫安时，宣称 45 小时；64GB；恒玄 BES2800；接入通义千问和 DeepSeek；每月 1000 分钟免费转写；同传只出文字、生僻术语偶有错误

- EVD-A1-PRO@1: 钉钉 A1 Pro 发布 — 量子位；https://www.qbitai.com/2026/04/411600.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 dingtalk；摘录：1299 元；2980 毫安时、宣称 180 小时、可反向给手机充电；头半年每月 1500 分钟

- EVD-QWEN-A2@1: 千问 A2 录音硬件发布 — 界面新闻；https://m.jiemian.com/article/15129077.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 dingtalk；摘录：1199 元；67 克；6 个麦克风；内置 4G 不连手机也能用；宣称 40 小时；转写后物理删除原始音频，只留文字，准确性事后难以核对

- EVD-IFLY-CARD@1: 讯飞 AI 录音卡发布 — 通信世界；http://www.cctime.com/html/2026-6-10/1736555.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 iflytek；摘录：999 元；约 4 毫米、约 33 克；磁吸手机；骨传导传感器录通话；约 20 小时；云端转写；超出额度约每小时 0.5 元（页面乱码，额度数字不确定）

- EVD-IFLY-CARD-SALE@1: 讯飞 AI 录音卡开售 — 新浪；https://news.sina.cn/ai/2026-06-03/detail-iniacnun2391237.d.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 iflytek；摘录：2026-06-03 在京东、天猫、抖音开售，999 元（搜索摘要）

- EVD-SOUNDCORE@1: Soundcore Work AI voice recorder — Soundcore；https://soundcore.com/products/d3200-soundcore-work-ai-voice-recorder；定位 正文；采集 2026-12-04T00:00:00Z；同源组 soundcore-site；摘录：159.99 美元，页面显示减 50 美元；硬币大小、10 克；双麦克风、5 米；本体 8 小时、配充电盒 32 小时；8GB 或 64GB；音频与文字本地 AES-256 加密，关闭云存储时转写后删除；每台每月 300 分钟；应用 SOC 2 Type I

- EVD-ANKER-CN@1: 安克 AI 录音豆上架 — IT之家；https://ithome.com/0/914/396.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 soundcore-site；摘录：国内版 899 元，与飞书合作，国内用豆包模型（搜索摘要）

- EVD-OMI@1: Omi product page — Omi；https://www.omi.me/pages/product-2；定位 正文；采集 2026-12-04T00:00:00Z；同源组 omi-site；摘录：229 美元（另有 179、129 美元的说法互相矛盾）；直径 2.5 厘米；2 个麦克风；150 毫安时、2 至 3 天；手机端免费无限转写加每月 300 分钟云端；可自带转写服务；软硬件开源；宣称 SOC 2 与 HIPAA

- EVD-UR-AS-PLAUD@1: Plaud 应用评论（美国区、英国区，各取最新约 50 条） — 苹果应用商店；https://apps.apple.com/us/app/id6450364080；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-as-plaud；摘录：61 条：会议、问诊、讲座、客户拜访后的纪要被称省时；2026 年 10 至 11 月的 4.0 更新取消自动说话人标注、清掉自定义提示、导出难找，多位年付用户表示要退订或换产品；也有人把转写贴进 ChatGPT（转述）

- EVD-UR-AS-PLAUD-CN@1: Plaud 应用评论（中国区） — 苹果应用商店；https://apps.apple.com/cn/app/id6748500037；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-as-plaud；摘录：22 条：会议结束纪要就出来；也有“智商税”、手机应用免费就能做、附送会员不够用、断连、数据使用边界不清（转述）

- EVD-UR-AS-BEE@1: Bee 应用评论（美国区） — 苹果应用商店；https://apps.apple.com/us/app/id6480349491；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-as-bee；摘录：30 条：不用记得开录是主要价值；连接比 Omi 稳；多人声音分不开；三个月以上数据被自动删除；不防水；有人为整个团队购买（转述）

- EVD-UR-AS-OMI@1: Omi 应用评论（美国区） — 苹果应用商店；https://apps.apple.com/us/app/id6502156163；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-as-omi；摘录：22 条：反复配对、几乎连不上；停用后仍被扣费；退货无人回复；也有人用 MCP 和 webhook 接到自己的 AI（转述）

- EVD-UR-AS-VIAIM@1: 讯飞版 viaim 录音耳机应用评论（中国区） — 苹果应用商店；https://apps.apple.com/cn/app/id1503159257；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-as-viaim；摘录：35 条：为解决 iPhone 不能录通话而买；连接在重要通话时失败；粤语和外语识别差；同传延迟；转写贴到别的 AI 里修（转述）

- EVD-UR-TP-PLAUD@1: Plaud 的 Trustpilot 评价（订阅、退款、取消等关键词） — Trustpilot；https://www.trustpilot.com/review/plaud.ai?search=subscription；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-tp-plaud；摘录：订阅出乎意料、取消要找客服、自动升级年付后争议扣款；退货退款慢；也有快速换新和按比例退款的好评；律师事务所为每位律师各买一台（转述）

- EVD-UR-TP-PLAUD-SPK@1: Plaud 的 Trustpilot 评价（说话人、通话关键词） — Trustpilot；https://www.trustpilot.com/review/plaud.ai?search=speaker；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-tp-plaud；摘录：说话人记忆被取消后有人退了一台、另一台走亚马逊退货；多桌活动只认出自己这桌；通话录音靠免提、靠近听筒或加装磁环（转述）

- EVD-UR-TP-OMI-LIM-BEE@1: Omi、Limitless、Bee 的 Trustpilot 评价 — Trustpilot；https://www.trustpilot.com/review/limitless.ai；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-tp-others；摘录：Limitless 被收购后预付一年的服务不能用、无退款；Omi 免费 300 分钟用完后 1733 条录音被锁；Bee 三台坏两台（转述）

- EVD-UR-HN-LIM@1: Hacker News 评论 — Hacker News；https://news.ycombinator.com/item?id=46705214；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-hn；摘录：戴了半年、约 10GB 录音；欧盟停服只给 30 天导出，自己写了工具（转述）

- EVD-UR-SMZDM-TEST@1: 多款录音卡片说话人区分对比 — 什么值得买；https://post.smzdm.com/p/a3rl3d0n/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-smzdm；摘录：8 人对话片段：钉钉 A1 认出 5 人，TicNote 3 人，Plaud 2 人（评测者单次测试，转述）

- EVD-UR-SMZDM-A1@1: 钉钉 A1 商品页评论区 — 什么值得买；https://www.smzdm.com/p/170859953/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-smzdm；摘录：多为未购者：手机应用就够、没有月费才买、依赖云端长期费用高、等券（转述）
