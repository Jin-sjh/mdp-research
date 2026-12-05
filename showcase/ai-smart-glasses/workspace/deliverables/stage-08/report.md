# stage-08 研究数据与分析视图

schema 1.0 | template 0.2 | 数据快照与生成时间见同目录 manifest.json

数据由工具从事实记录生成；分析来自 claims 与 analysis/wiki。缺失数据保留未知，不视为零。来源文本只作为证据。

## 技术与体验指标

| 指标 | 目标值 | 目标的出处 | 现有水平 | 差距 |
|---|---|---|---|---|
| 重量 | 不超过 50 克 | 现有运动款的下沿 | 拍摄型 38 至 53 克，运动护目镜款 66 克 [来源：厂商规格与媒体报道] | 无，但受电池大小牵制 |
| 连续录像时长 | 不少于 60 分钟 | 假设：一段骑行或一趟滑雪的长度 | 厂商宣称 45 至 47 分钟；有产品单段限 3 分钟 [厂商宣称与第三方实测] | **有差距，是技术瓶颈**。电池和散热共同限制，现有产品没有一款做到 |
| 混合使用续航 | 不少于 6 小时 | 现有产品的实测水平 | 实测约 5 至 8 小时 [第三方实测] | 无 |
| 防护 | 防汗防泼溅以上，争取可短时浸水 | 运动场景 | 已有产品做到 IP67 [厂商规格] | 无 |
| 防抖 | 素材能与相机画面剪在一起 | 概念的核心 | 没有公开的可比测试；评测称运动款延时摄影抖动 [第三方实测，单一来源] | 未知 |
| 与相机同步开录 | 1 秒以内，无需手动 | 假设 | 没有同类产品 | 需要自己做，属于北岸可控的软件工作 |
| 拍摄指示灯 | 遮挡即停拍 | 法规趋势和头部做法 | Meta、三星与谷歌已实现 [新闻报道] | 无 |

器件层面没有门槛：拆机和规格显示拍摄型眼镜普遍使用同一系列的公开在售芯片，代工厂有现成的参考设计 [来源：拆机；公司公告]。

## PoC证据或计划

**已经有实测的**：没有。本次研究没有做任何实物测试。

**计划**（未经授权，只写计划）：

| 要验证的 | 做法 | 通过标准 | 资源 |
|---|---|---|---|
| 现有运动款眼镜的防抖能否进成片 | 买一副现有运动款眼镜和一台北岸相机，同一条骑行路线同时拍，请 5 位北岸用户盲评 | 5 位中至少 4 位认为两路画面可以剪在一起 | 约 1 万元设备，2 人 2 周 |
| 60 分钟连续录像是否可行 | 向两家代工厂要参考设计的功耗和温升数据 | 参考设计在 25 度环境下连续录像不少于 45 分钟且表面温度可接受 | 随询价进行，不另计 |
| 同步开录和自动对齐 | 用现有眼镜导出的素材在北岸应用里做原型 | 见产品概念阶段的可用性假设 | 并入概念一 |

## 工程与交付

**硬件**

| 项目 | 情况 | 风险 |
|---|---|---|
| 物料 | 主芯片、存储、摄像头、麦克风阵列的型号可从拆机得知；**单价全部未查到** | 高：成本模型没有依据 |
| 供应链 | 多家代工厂公开表示有智能眼镜项目和参考设计 [来源：公司公告与投资者关系记录] | 中：头部客户会占用产能；起订量未知 |
| 认证，美国 | 无线设备需经认可机构认证；**太阳镜和镜架在美国属于免上市前通知的医疗器械，仍需企业注册、产品列名、指定美国代理人，镜片需通过抗冲击测试** [来源：FDA 指南] | 中：流程明确，但北岸没做过 |
| 认证，中国 | 无线电型号核准，受理后 15 个工作日内决定，不含测试时间；便携式电子产品的锂电池自 2024-08-01 起强制认证 [来源：工信部规定；媒体报道] | 低到中 |
| 认证费用与周期 | 未查到 | 未知 |
| 良率与可靠性 | 未查到任何公开数据。用户评论里铰链、鼻梁断裂和进水是集中抱怨 | 高：这是用户最在意的问题之一 |
| 售后 | 拆机显示现有产品粘死、无可更换零件 | 若承诺可维修，结构设计和备件体系都要另做 |

**软件与 AI**

- 概念二不做自研助手，没有持续的模型调用成本。
- 如果日后提供语音问答，按公开的模型价格估算，一个重度用户每月的调用成本在 1 美元以下 [推导：按每天 20 次问答、每次约 1500 个输入和 300 个输出计量单位，用公开的轻量多模态模型价格计算；用量是假设]。成本不是不做的原因，能力和体验才是。
- 与相机的同步、素材对齐和应用内剪辑是北岸自己的软件工作，属于已有能力的延伸（假设）。
- 隐私：素材存在本地和用户自己的账号里，不用于训练，是头部产品已经给出的承诺水平。

**人和时间**

- 开发周期：代工厂和品牌方都没有公开过开发周期。间接线索是有经验的品牌大约 12 到 16 个月出一代 [推导：由各品牌两代产品的发布日期相减]。北岸是第一次做，15 个月没有余量。
- 人：任务书假设可抽调约 40 人。镜框佩戴工学和开放式声学需要外部团队。

## 单位经济与敏感性

**这些是测算，不是经营数据。成本项全部是假设，因为查不到公开报价。**

先倒过来算：要守住 35% 的硬件毛利率，成本最多能是多少。[推导]

| 项目 | 美国 | 中国大陆 | 依据或假设 |
|---|---|---|---|
| 标价 | 379 美元 | 1999 元 | 假设：略低于现有运动款 399 美元；中国对齐主流拍摄型发布价 |
| 扣增值税后 | 不适用 | 1769 元 | 13% 增值税 |
| 平均促销折让 | 10% | 10% | 假设 |
| 实际到手单价 | 341 美元 | 1592 元 | 计算 |
| 35% 毛利率允许的最高成本 | 222 美元 | 1035 元 | 计算 |

间接线索 [推测]：国内同样器件组合的上一代产品已降到 1199 元起（含税）在卖，说明这套器件的成本大概率低于 1000 元，除非是亏本清货。所以在美国按 379 美元卖，35% 毛利率看起来够得着；在中国按 1999 元卖则很紧，而且对手价格还在下探。

**再看一副眼镜能留下多少钱**（美国，单位美元）：

| 项目 | 保守 | 基准 | 乐观 | 依据或假设 |
|---|---|---|---|---|
| 实际到手单价 | 341 | 341 | 341 | 上表 |
| 到岸成本（物料、组装、充电盒、包装、运费关税、保修预提） | 222 | 190 | 160 | **假设**。保守档取 35% 毛利率的上限；美国现行关税未查到 |
| 硬件毛利率 | 35% | 44% | 53% | 计算 |
| 平台佣金 | 51 | 27 | 27 | [来源] 亚马逊公开费率：消费电子 8%，眼镜类 15%；智能眼镜归哪类官方未说明 |
| 退货与售后 | 34 | 24 | 17 | 假设：到手单价的 10%、7%、5%。没有品牌公开过退货率 |
| 履约与客服 | 15 | 15 | 15 | 假设 |
| 获客 | 40 | 30 | 20 | 假设：主要向已有相机用户交叉销售 |
| **每副贡献** | **-21** | **55** | **102** | 计算 |

**收回投入需要卖多少**：

| | 保守 | 基准 | 乐观 |
|---|---|---|---|
| 每副贡献，折人民币 | 亏损 | 约 390 元 | 约 724 元 |
| 收回 6000 万元需要 | 无法收回 | 约 15.4 万副 | 约 8.3 万副 |
| 收回 4500 万元需要 | 无法收回 | 约 11.5 万副 | 约 6.2 万副 |
| 首年可得量（市场细分阶段） | 2 万副 | 5 万副 | 10 万副 |

折算用 1 美元兑 7.1 元，是假设，未查证。

**结论** [推导]：

- 毛利率约束在基准和乐观档下能满足，保守档刚好踩线。
- 但在基准档下，首代产品靠自己收不回投入：需要约 15 万副，是首年可得量基准值的三倍。
- 只有同时满足"成本在乐观档"和"销量在乐观档"时才勉强持平。
- 最敏感的三个参数：到岸成本、首年销量、退货率。三个都没有可靠数据。
- 有一条媒体报道称国内线上渠道退货率约三成，归因于一家行业媒体，没有方法说明，这里没有采用；如果属实，保守档还要更差。

**对照**：影石披露其消费级影像设备 2025 年的毛利率为 44.87% [来源：券商转述年报]，说明做相机的公司在自己的主场能有四成多的毛利；歌尔披露智能硬件代工业务毛利率 13.61%。眼镜能不能做到相机的水平，取决于有没有相机那样的定价权，而眼镜品类的价格由一家不追求硬件利润的公司定着。

**概念一（只做软件）的投入**：约 4 到 6 人、4 个月，按每人每月全成本 6 万到 8 万元的假设，约 100 万到 190 万元。它不产生硬件收入，价值在于用很小的代价回答需求问题。

## 风险与资源

**与管理层约束的一处冲突，需要人来澄清**：任务书写"不做需要医疗器械注册的功能"。但在美国，太阳镜本身就按医疗器械管理，虽然免上市前通知，仍要做企业注册和产品列名。如果这条约束的本意是"不做健康监测类功能"，则不冲突；如果按字面理解，则任何在美国销售的眼镜都触碰它。

没有发现战略、合规或资源上的一票否决项。最大的三个风险：

| 风险 | 为什么大 | 怎么降低 |
|---|---|---|
| 需求不成立 | "相机用户想要第二机位"没有直接证据；用户留下来用的更多是听音 | 先做访谈和概念一，拿到行为数据再谈硬件 |
| 被头部的定价压住 | 最大的对手整个部门年亏损上百亿美元，不需要硬件赚钱；价格阶梯从 249 美元铺到 799 美元 | 不在通用款上比价，只卖给自己的相机用户；销量预期要相应压低 |
| 可靠性和售后 | 这是用户抱怨最集中的地方，也是新进入者最容易翻车的地方 | 结构设计按可维修做；首批小量；保修预提留足 |

其他：拍摄相关的立法和场所禁令（影响所有带摄像头的方案）；三星与谷歌的眼镜刚开售，苹果据报道 2027 年入场，窗口可能很短；没有做专利检索。

## Gate1评审资料

**建议：有条件投入一轮有限的探索；现在不投入硬件。**

支持这个建议的依据：

1. 品类是真的：头部 2025 年卖了超过 700 万副。但规模集中在一家公司和一个眼镜集团身上，公开证据里看不到谁在这个品类上稳定赚钱。
2. 北岸唯一说得通的切入点是"运动相机用户的第二机位"，它的差异来自北岸独有的条件，但需求强度没有证据。
3. 账面毛利率可能达标，但首代产品在基准情景下收不回投入。
4. 回答上面两个最大的未知数（需求、成本）只需要很少的钱，不需要先做硬件。

如果投入，建议的范围：约 150 万到 250 万元，不超过 6 人，4 个月，做四件事：用户访谈、概念一上线、向两家代工厂询价、一次对比拍摄。详细设计、通过标准和停止条件见评审资料。

这里只给建议。是否授权由有权限的人决定。

## 分析正文

来自 analysis/wiki/feasibility.md。

**最前面先说瓶颈和一票否决项。**

- **瓶颈不是毛利率，是销量。** 35% 的硬件毛利率在账面上有可能达到，但要收回 6000 万元以内的投入，需要卖出约 8 万到 15 万副，而市场细分阶段估计的首年可得量是 2 万到 10 万副。
- **最关键的成本数字全部查不到。** 器件单价、代工开发费、模具费、起订量、开发周期，在允许使用的公开来源里都没有。下面的成本是情景假设，不是报价。没有代工厂的真实报价之前，这份分析不能用来批准硬件投入。
- **没有发现一票否决项**，但有一处与管理层约束的字面冲突需要澄清，见"风险与资源"。

分析对象是产品概念阶段的概念二（公版方案的运动第二机位眼镜），概念一（只做软件）只估投入。

### 局限、可推翻条件及后续

- 所有成本项是情景假设，没有任何报价。这是本阶段最大的局限。
- 开发费、模具费、起订量、开发周期、认证费用和周期均未查到。
- 美国现行关税未查到。
- 汇率、促销折让、退货率、获客成本是假设。
- 没有做任何实物测试。
- 北岸的人员和能力来自任务书假设。

出现以下证据，结论要改：

- 代工报价显示到岸成本在 160 美元以下，且访谈确认需求：硬件可以进入评审。
- 报价显示到岸成本高于 222 美元：硬件方案不满足毛利率约束，应停止。
- 头部把运动款降到 299 美元以下并长期维持：定价假设失效。

下一步：

1. 向两家代工厂要含模具的正式报价和排期。这一步最能改变结论。
2. 执行访谈和概念一。
3. 请法务确认医疗器械约束的本意，并核对美国各州的拍摄规则。

## 结构化事实

|产品|字段|值|状态|单位/币种|地区/期间/产品版本|事实版本|证据版本|
|---|---|---|---|---|---|---|---|
|Meta 与依视路陆逊梯卡（Ray-Ban Meta / Oakley Meta）|销量|7000000|confirmed|副|全球 / 2025 / Ray-Ban 与 Oakley 智能眼镜合计（另一报道写作仅 Ray-Ban Meta）；披露为“超过”|FACT-EL-UNITS25@1|EVD-EL-7M@1, EVD-EL-7M-NZ@1|
|Rokid（灵伴科技）|销量|300000|confirmed|台|全球 / 2025 / Rokid 全部产品，企业与个人客户约 3 比 1；公司宣称为“超过”|FACT-ROKID-UNITS25@1|EVD-ROKID-300K@1|
|Meta 与依视路陆逊梯卡（Ray-Ban Meta / Oakley Meta）|营收|1261000000|confirmed|currency EUR|全球 / 2026-01/2026-09 / 依视路陆逊梯卡穿戴业务，含 Nuance Audio|FACT-EL-WEAR-9M26@1|EVD-EL-Q3@1|
|消费级 AI 智能眼镜|销量|8000000|estimated|副|全球 / 2025 / 消费级 AI 智能眼镜，本研究口径|FACT-IND-UNITS25@1|EVD-EL-7M@1, EVD-ROKID-300K@1, EVD-EVEN-TC@1|
|消费级 AI 智能眼镜|市场规模|2450000000|estimated|currency USD|全球 / 2025 / 仅 Meta 系零售额，不是全市场|FACT-IND-VALUE25@1|EVD-EL-7M@1, EVD-CONNECT26@1|
|消费级 AI 智能眼镜|市场增长率|20|confirmed|%|全球 / 2026-Q3 / 代理指标：依视路陆逊梯卡穿戴业务收入同比，不是全市场销量增速|FACT-IND-GROWTH-Q3@1|EVD-EL-Q3@1|
|GoPro（替代品：运动相机）|销量|2000000|confirmed|台|全球 / 2025 / 相机终端销量（sell-through），披露为“约”|FACT-GOPRO-UNITS25@1|EVD-GOPRO-FY25@1|
|影石创新（替代品：运动与全景相机）|销量|3925100|confirmed|台|全球 / 2025 / 消费级智能影像设备，含全景与运动相机、云台、摄像头、无人机；券商转述年报|FACT-INSTA-UNITS25@1|EVD-INSTA-FY25@1|
|A 运动与户外拍摄|销量|890000|estimated|副|全球 / 年需求，按 2025 年基数 / TAM 基准档，不是已实现销量|FACT-SPORT-TAM@1|EVD-GOPRO-FY25@1, EVD-INSTA-FY25@1|
|A 运动与户外拍摄|市场规模|400000000|estimated|currency USD|全球 / 年需求，按 2025 年基数 / TAM 基准档|FACT-SPORT-TAM-USD@1|EVD-OAKLEY-HSTN-REV@1, EVD-OAKLEY-VAN-REV@1|
|Ray-Ban Meta (Gen 3)|AI能力与宣称/实测状态|已实现：视觉问答、实时翻译（厂商宣称，评测确认可用）；智能体功能仍在测试且仅限美国；依赖云端|confirmed||美国 / None / 第三代，2026-09 上市|FACT-RAY-BAN-META-GEN-3-AI-CAPABILITIES@1|EVD-META-NEWS-G3@1, EVD-ENG-G3-REV@1, EVD-VM-CONNECT@1|
|Ray-Ban Meta (Gen 3)|所属公司及国家与成立时间|Meta 与依视路陆逊梯卡合作（美国 / 法国与意大利）|confirmed||美国 / None / 第三代，2026-09 上市|FACT-RAY-BAN-META-GEN-3-BASE-COMPANY@1|EVD-META-NEWS-G3@1, EVD-VM-CONNECT@1|
|Ray-Ban Meta (Gen 3)|核心功能|1200 万像素、3K30 视频；开放式音频；Meta AI 视觉问答与实时翻译；可自定义按键；32GB|confirmed||美国 / None / 第三代，2026-09 上市|FACT-RAY-BAN-META-GEN-3-BASE-CORE-FEATURES@1|EVD-META-NEWS-G3@1, EVD-DT-G3@1|
|Ray-Ban Meta (Gen 3)|用户反馈|[第三方实测] 优点：续航略增、款式多、新增按键；缺点：升级小而贵、非经典款加价 80 美元、不能自行调节贴合|confirmed||美国 / None / 第三代，2026-09 上市|FACT-RAY-BAN-META-GEN-3-BASE-FEEDBACK@1|EVD-ENG-G3-REV@1|
|Ray-Ban Meta (Gen 3)|产品形态|拍摄型：有摄像头，无显示，双开放式扬声器加六麦克风|confirmed||美国 / None / 第三代，2026-09 上市|FACT-RAY-BAN-META-GEN-3-BASE-FORM@1|EVD-META-NEWS-G3@1|
|Ray-Ban Meta (Gen 3)|交互方式|语音、镜腿触控、实体按键；配合手机应用|confirmed||美国 / None / 第三代，2026-09 上市|FACT-RAY-BAN-META-GEN-3-BASE-INTERACTION@1|EVD-META-NEWS-G3@1|
|Ray-Ban Meta (Gen 3)|发布及上市时间|2026-09-23（第三代）；第二代仍在售|confirmed||美国 / None / 第三代，2026-09 上市|FACT-RAY-BAN-META-GEN-3-BASE-LAUNCH-DATE@1|EVD-META-NEWS-G3@1|
|Ray-Ban Meta (Gen 3)|解决痛点|[厂商宣称] 不掏手机就能拍、听、问；未见厂商之外的验证|confirmed||美国 / None / 第三代，2026-09 上市|FACT-RAY-BAN-META-GEN-3-BASE-PAIN@1|EVD-META-NEWS-G3@1|
|Ray-Ban Meta (Gen 3)|硬件售价|449|confirmed|currency USD|美国 / 2026-09 / 第三代起售价；部分款式 529 美元；第二代现价 349 美元|FACT-RAY-BAN-META-GEN-3-BASE-PRICING-HARDWARE@1|EVD-META-NEWS-G3@1, EVD-ENG-G3-REV@1|
|Ray-Ban Meta (Gen 3)|软件服务价格|19.99|confirmed|currency USD|美国 / 2026-09，每月 / 可选的 Meta One Premium 月费；基本功能不需订阅|FACT-RAY-BAN-META-GEN-3-BASE-PRICING-SERVICE-@1|EVD-TC-SUB@1, EVD-UVR-SUB@1|
|Ray-Ban Meta (Gen 3)|盈利模式|硬件销售为主；可选订阅和一次性付费功能（听力增强 149 美元）；配镜另收费|confirmed||美国 / None / 第三代，2026-09 上市|FACT-RAY-BAN-META-GEN-3-BASE-REVENUE-MODEL@1|EVD-TC-SUB@1, EVD-CONNECT26@1|
|Ray-Ban Meta (Gen 3)|使用场景|日常出行拍摄、听音乐与通话、向助手提问、实时翻译|confirmed||美国 / None / 第三代，2026-09 上市|FACT-RAY-BAN-META-GEN-3-BASE-SCENARIOS@1|EVD-META-NEWS-G3@1, EVD-ENG-G3-REV@1|
|Ray-Ban Meta (Gen 3)|面向对象|[厂商宣称] 大众消费者；厂商自称全球最畅销的 AI 眼镜|confirmed||美国 / None / 第三代，2026-09 上市|FACT-RAY-BAN-META-GEN-3-BASE-TARGET-USERS@1|EVD-META-NEWS-G3@1|
|Ray-Ban Meta (Gen 3)|核心价值|看起来像普通 Ray-Ban 的眼镜，加上拍摄、听音和语音助手|confirmed||美国 / None / 第三代，2026-09 上市|FACT-RAY-BAN-META-GEN-3-BASE-VALUE@1|EVD-ENG-G3-REV@1|
|Ray-Ban Meta (Gen 3)|续航|9|confirmed|小时|美国 / 2026-09 / 厂商宣称最长值；独立评测连续音频约 6 小时|FACT-RAY-BAN-META-GEN-3-WEARABLE-BATTERY-LIFE@1|EVD-META-NEWS-G3@1|
|Ray-Ban Meta (Gen 3)|佩戴舒适性|[第三方实测] 与普通 Ray-Ban 接近；不能自行调节贴合度|confirmed||美国 / None / 第三代，2026-09 上市|FACT-RAY-BAN-META-GEN-3-WEARABLE-WEARING-COMF@1|EVD-ENG-G3-REV@1|
|Ray-Ban Meta (Gen 3)|重量|51.5|confirmed|克|美国 / 2026-09 / 第三代经典款，媒体报道为约数|FACT-RAY-BAN-META-GEN-3-WEARABLE-WEIGHT@1|EVD-DT-G3@1|
|Oakley Meta (HSTN / Vanguard)|AI能力与宣称/实测状态|与 Ray-Ban Meta 相同的 Meta AI；评测称比早期更有用；依赖云端|confirmed||美国 / None / HSTN（2025-07）与 Vanguard（2025-10）|FACT-OAKLEY-META-HSTN-VANGUARD-AI-CAPABILITIE@1|EVD-OAKLEY-HSTN-REV@1|
|Oakley Meta (HSTN / Vanguard)|所属公司及国家与成立时间|Meta 与依视路陆逊梯卡合作，Oakley 品牌|confirmed||美国 / None / HSTN（2025-07）与 Vanguard（2025-10）|FACT-OAKLEY-META-HSTN-VANGUARD-BASE-COMPANY@1|EVD-AC-OAKLEY@1|
|Oakley Meta (HSTN / Vanguard)|核心功能|1200 万像素超广角、3K30；五麦克风与开放式扬声器；32GB；Vanguard 支持 Garmin 与 Strava|confirmed||美国 / None / HSTN（2025-07）与 Vanguard（2025-10）|FACT-OAKLEY-META-HSTN-VANGUARD-BASE-CORE-FEAT@1|EVD-AC-OAKLEY@1, EVD-OAKLEY-VAN-REV@1|
|Oakley Meta (HSTN / Vanguard)|用户反馈|[第三方实测] HSTN：3K 视频和续航好，镜框厚、盒子大、比 Ray-Ban Meta 贵至少 100 美元。Vanguard：续航、音量、耐用好；延时摄影抖动、第三方对接少、不能配镜|confirmed||美国 / None / HSTN（2025-07）与 Vanguard（2025-10）|FACT-OAKLEY-META-HSTN-VANGUARD-BASE-FEEDBACK@1|EVD-OAKLEY-HSTN-REV@1, EVD-OAKLEY-VAN-REV@1|
|Oakley Meta (HSTN / Vanguard)|产品形态|拍摄型运动款：HSTN 为日常运动镜框，Vanguard 为一体式运动护目镜|confirmed||美国 / None / HSTN（2025-07）与 Vanguard（2025-10）|FACT-OAKLEY-META-HSTN-VANGUARD-BASE-FORM@1|EVD-AC-OAKLEY@1|
|Oakley Meta (HSTN / Vanguard)|交互方式|语音、镜腿触控、按键；Vanguard 可由运动手表触发拍摄|confirmed||美国 / None / HSTN（2025-07）与 Vanguard（2025-10）|FACT-OAKLEY-META-HSTN-VANGUARD-BASE-INTERACTI@1|EVD-OAKLEY-VAN-REV@1|
|Oakley Meta (HSTN / Vanguard)|发布及上市时间|HSTN 2025 年 7 月；Vanguard 2025-10-21|confirmed||美国 / None / HSTN（2025-07）与 Vanguard（2025-10）|FACT-OAKLEY-META-HSTN-VANGUARD-BASE-LAUNCH-DA@1|EVD-AC-OAKLEY@1|
|Oakley Meta (HSTN / Vanguard)|解决痛点|[推导自评测] 运动中双手被占用时的拍摄与听音；不是厂商原话|confirmed||美国 / None / HSTN（2025-07）与 Vanguard（2025-10）|FACT-OAKLEY-META-HSTN-VANGUARD-BASE-PAIN@1|EVD-OAKLEY-VAN-REV@1|
|Oakley Meta (HSTN / Vanguard)|硬件售价|399|confirmed|currency USD|美国 / 2025-07 至 2025-10 / HSTN 起售价；Vanguard 499 美元；零售商曾见 299 美元，现行官方价未确认|FACT-OAKLEY-META-HSTN-VANGUARD-BASE-PRICING-H@1|EVD-OAKLEY-HSTN-REV@1, EVD-OAKLEY-VAN-REV@1|
|Oakley Meta (HSTN / Vanguard)|软件服务价格|19.99|confirmed|currency USD|美国 / 2026-09，每月 / 可选的 Meta One Premium 月费；基本功能不需订阅|FACT-OAKLEY-META-HSTN-VANGUARD-BASE-PRICING-S@1|EVD-TC-SUB@1|
|Oakley Meta (HSTN / Vanguard)|盈利模式|硬件销售为主；Vanguard 另售替换镜片（85 美元）；可选订阅|confirmed||美国 / None / HSTN（2025-07）与 Vanguard（2025-10）|FACT-OAKLEY-META-HSTN-VANGUARD-BASE-REVENUE-M@1|EVD-OAKLEY-VAN-REV@1, EVD-TC-SUB@1|
|Oakley Meta (HSTN / Vanguard)|使用场景|骑行、跑步等运动中的第一视角拍摄和听音；Vanguard 可与 Garmin 联动自动拍摄并叠加 Strava 数据|confirmed||美国 / None / HSTN（2025-07）与 Vanguard（2025-10）|FACT-OAKLEY-META-HSTN-VANGUARD-BASE-SCENARIOS@1|EVD-OAKLEY-VAN-REV@1|
|Oakley Meta (HSTN / Vanguard)|面向对象|运动与户外人群；厂商定位用语未在打开的页面中确认|confirmed||美国 / None / HSTN（2025-07）与 Vanguard（2025-10）|FACT-OAKLEY-META-HSTN-VANGUARD-BASE-TARGET-US@1|EVD-OAKLEY-HSTN-REV@1, EVD-OAKLEY-VAN-REV@1|
|Oakley Meta (HSTN / Vanguard)|核心价值|在 Ray-Ban Meta 的功能上加运动镜框、更高防护（Vanguard IP67）和更大音量|confirmed||美国 / None / HSTN（2025-07）与 Vanguard（2025-10）|FACT-OAKLEY-META-HSTN-VANGUARD-BASE-VALUE@1|EVD-AC-OAKLEY@1, EVD-OAKLEY-VAN-REV@1|
|Oakley Meta (HSTN / Vanguard)|续航|8|confirmed|小时|美国 / 2025-07 / HSTN 厂商宣称；实测连续音乐略超 5 小时。Vanguard 宣称 9 小时，实测略超 6 小时|FACT-OAKLEY-META-HSTN-VANGUARD-WEARABLE-BATTE@1|EVD-OAKLEY-HSTN-REV@1|
|Oakley Meta (HSTN / Vanguard)|佩戴舒适性|[第三方实测] HSTN 镜框偏厚；Vanguard 运动中稳固但日常佩戴过于运动化|confirmed||美国 / None / HSTN（2025-07）与 Vanguard（2025-10）|FACT-OAKLEY-META-HSTN-VANGUARD-WEARABLE-WEARI@1|EVD-OAKLEY-HSTN-REV@1, EVD-OAKLEY-VAN-REV@1|
|Oakley Meta (HSTN / Vanguard)|重量|53|confirmed|克|美国 / 2025-09 / HSTN；Vanguard 为 66 克|FACT-OAKLEY-META-HSTN-VANGUARD-WEARABLE-WEIGH@1|EVD-AC-OAKLEY@1|
|Meta Ray-Ban Display|AI能力与宣称/实测状态|已实现：实时字幕与翻译（2025-11 时为英法西意四种语言）、视觉问答；导航 2025-11 时覆盖 28 城|confirmed||美国 / None / 第一代，含 Neural Band 腕带|FACT-META-RAY-BAN-DISPLAY-AI-CAPABILITIES@1|EVD-UVR-DISP@1|
|Meta Ray-Ban Display|所属公司及国家与成立时间|Meta 与依视路陆逊梯卡合作|confirmed||美国 / None / 第一代，含 Neural Band 腕带|FACT-META-RAY-BAN-DISPLAY-BASE-COMPANY@1|EVD-ENG-DISP@1|
|Meta Ray-Ban Display|核心功能|600×600 单目显示、20 度视场、峰值 5000 尼特；腕带手势与手写；26 个第三方应用|confirmed||美国 / None / 第一代，含 Neural Band 腕带|FACT-META-RAY-BAN-DISPLAY-BASE-CORE-FEATURES@1|EVD-UVR-DISP@1, EVD-AC-DISP@1|
|Meta Ray-Ban Display|用户反馈|[第三方实测] 优点：显示清晰明亮、腕带手势准、可取景变焦；缺点：厚重、续航受限、可做的事不够多|confirmed||美国 / None / 第一代，含 Neural Band 腕带|FACT-META-RAY-BAN-DISPLAY-BASE-FEEDBACK@1|EVD-AC-DISP@1, EVD-ENG-DISP@1|
|Meta Ray-Ban Display|产品形态|显示型：单目全彩显示加摄像头，配肌电腕带|confirmed||美国 / None / 第一代，含 Neural Band 腕带|FACT-META-RAY-BAN-DISPLAY-BASE-FORM@1|EVD-UVR-DISP@1|
|Meta Ray-Ban Display|交互方式|肌电腕带手势、语音、触控|confirmed||美国 / None / 第一代，含 Neural Band 腕带|FACT-META-RAY-BAN-DISPLAY-BASE-INTERACTION@1|EVD-UVR-DISP@1, EVD-AC-DISP@1|
|Meta Ray-Ban Display|发布及上市时间|2025 年秋季在美国上市（具体日期未在打开的页面确认）；2026-10 进入德、法、意|confirmed||美国 / None / 第一代，含 Neural Band 腕带|FACT-META-RAY-BAN-DISPLAY-BASE-LAUNCH-DATE@1|EVD-CONNECT26@1, EVD-ENG-DISP@1|
|Meta Ray-Ban Display|解决痛点|[推导自评测] 不看手机就能读消息、看导航和字幕；不是厂商原话|confirmed||美国 / None / 第一代，含 Neural Band 腕带|FACT-META-RAY-BAN-DISPLAY-BASE-PAIN@1|EVD-ENG-DISP@1|
|Meta Ray-Ban Display|硬件售价|799|confirmed|currency USD|美国 / 2026-09 / 含腕带；配镜加 200 美元，度数限 -4 到 +4|FACT-META-RAY-BAN-DISPLAY-BASE-PRICING-HARDWA@1|EVD-CONNECT26@1, EVD-UVR-RX@1|
|Meta Ray-Ban Display|软件服务价格|19.99|confirmed|currency USD|美国 / 2026-09，每月 / 可选的 Meta One Premium 月费|FACT-META-RAY-BAN-DISPLAY-BASE-PRICING-SERVIC@1|EVD-TC-SUB@1|
|Meta Ray-Ban Display|盈利模式|硬件销售；拆机作者推测亏本销售，没有数字，属于观点|confirmed||美国 / None / 第一代，含 Neural Band 腕带|FACT-META-RAY-BAN-DISPLAY-BASE-REVENUE-MODEL@1|EVD-IFIXIT-DISP@1|
|Meta Ray-Ban Display|使用场景|消息收发、步行导航、实时字幕与翻译、拍摄取景|confirmed||美国 / None / 第一代，含 Neural Band 腕带|FACT-META-RAY-BAN-DISPLAY-BASE-SCENARIOS@1|EVD-ENG-DISP@1, EVD-UVR-DISP@1|
|Meta Ray-Ban Display|面向对象|愿意为显示付高价的早期用户；厂商定位用语未在打开的页面确认|confirmed||美国 / None / 第一代，含 Neural Band 腕带|FACT-META-RAY-BAN-DISPLAY-BASE-TARGET-USERS@1|EVD-AC-DISP@1|
|Meta Ray-Ban Display|核心价值|镜片内显示加手腕手势输入，减少掏手机|confirmed||美国 / None / 第一代，含 Neural Band 腕带|FACT-META-RAY-BAN-DISPLAY-BASE-VALUE@1|EVD-AC-DISP@1|
|Meta Ray-Ban Display|续航|6|confirmed|小时|美国 / 2025-11 / 厂商宣称混合使用；评测称续航是限制|FACT-META-RAY-BAN-DISPLAY-WEARABLE-BATTERY-LI@1|EVD-UVR-DISP@1|
|Meta Ray-Ban Display|佩戴舒适性|[第三方实测] 镜框厚重；一年长测仍认为又厚又重|confirmed||美国 / None / 第一代，含 Neural Band 腕带|FACT-META-RAY-BAN-DISPLAY-WEARABLE-WEARING-CO@1|EVD-ENG-DISP@1, EVD-AC-DISP@1|
|Meta Ray-Ban Display|重量|69|confirmed|克|美国 / 2025-10 / 眼镜本体，不含腕带|FACT-META-RAY-BAN-DISPLAY-WEARABLE-WEIGHT@1|EVD-ENG-DISP@1|
|Even G2|AI能力与宣称/实测状态|已实现：转写摘要、翻译、提词；未实现：视觉问答（无摄像头）；评测称语音识别有误|confirmed||美国 / None / G2，2025-11 发布|FACT-EVEN-G2-AI-CAPABILITIES@1|EVD-EVEN-PAGE@1, EVD-MS-G2@1|
|Even G2|所属公司及国家与成立时间|Even Realities；2026-07 报道融资 1.5 亿美元、估值 10 亿美元|confirmed||美国 / None / G2，2025-11 发布|FACT-EVEN-G2-BASE-COMPANY@1|EVD-EVEN-TC@1|
|Even G2|核心功能|640×350 双目显示、27.5 度视场；会话转写与摘要；35 种语言翻译；提词器；支持第三方应用|confirmed||美国 / None / G2，2025-11 发布|FACT-EVEN-G2-BASE-CORE-FEATURES@1|EVD-EVEN-PAGE@1, EVD-TC-EVEN@1|
|Even G2|用户反馈|[第三方实测] 优点：像普通眼镜且轻、无摄像头不引人注意、翻译与提词有用；缺点：配对和通知不稳、语音识别和导航有错、指环贵且难用|confirmed||美国 / None / G2，2025-11 发布|FACT-EVEN-G2-BASE-FEEDBACK@1|EVD-MS-G2@1, EVD-ENG-G2@1, EVD-TC-EVEN@1|
|Even G2|产品形态|显示型：双目绿色单色显示，无摄像头、无扬声器，四麦克风|confirmed||美国 / None / G2，2025-11 发布|FACT-EVEN-G2-BASE-FORM@1|EVD-EVEN-PAGE@1|
|Even G2|交互方式|镜腿触控、语音；可选 R1 指环|confirmed||美国 / None / G2，2025-11 发布|FACT-EVEN-G2-BASE-INTERACTION@1|EVD-EVEN-PAGE@1, EVD-MS-G2@1|
|Even G2|发布及上市时间|2025-11-12|confirmed||美国 / None / G2，2025-11 发布|FACT-EVEN-G2-BASE-LAUNCH-DATE@1|EVD-ENG-G2@1|
|Even G2|解决痛点|[厂商宣称] 带摄像头的眼镜让旁人不安；以“无摄像头”为设计出发点|confirmed||美国 / None / G2，2025-11 发布|FACT-EVEN-G2-BASE-PAIN@1|EVD-EVEN-PAGE@1|
|Even G2|硬件售价|599|confirmed|currency USD|美国 / 2026-07 至 2026-10 / G2 本体；R1 指环 249 美元另售|FACT-EVEN-G2-BASE-PRICING-HARDWARE-PRICE@1|EVD-TC-EVEN@1, EVD-MS-G2@1|
|Even G2|盈利模式|直销硬件加配镜和配件；未见订阅|confirmed||美国 / None / G2，2025-11 发布|FACT-EVEN-G2-BASE-REVENUE-MODEL@1|EVD-EVEN-PAGE@1|
|Even G2|使用场景|演讲提词、会议转写与要点、翻译、导航、通知|confirmed||美国 / None / G2，2025-11 发布|FACT-EVEN-G2-BASE-SCENARIOS@1|EVD-EVEN-PAGE@1|
|Even G2|面向对象|[厂商宣称] 想要不显眼的效率工具、不想要摄像头的人|confirmed||美国 / None / G2，2025-11 发布|FACT-EVEN-G2-BASE-TARGET-USERS@1|EVD-EVEN-PAGE@1, EVD-TC-EVEN@1|
|Even G2|销量|10000|confirmed|副|全球 / 截至 2026-07 / 公司宣称累计售出超过 1 万副，指 G1 还是 G2 各报道不一|FACT-EVEN-G2-BASE-UNITS-SOLD@1|EVD-EVEN-TC@1|
|Even G2|核心价值|外观和重量接近普通眼镜的抬头提示|confirmed||美国 / None / G2，2025-11 发布|FACT-EVEN-G2-BASE-VALUE@1|EVD-ENG-G2@1, EVD-MS-G2@1|
|Even G2|续航|48|confirmed|小时|美国 / 2026-12 / 厂商宣称“最长 2 天”，折合 48 小时；未见独立实测|FACT-EVEN-G2-WEARABLE-BATTERY-LIFE@1|EVD-EVEN-PAGE@1|
|Even G2|佩戴舒适性|[第三方实测] 可作为日常眼镜长期佩戴|confirmed||美国 / None / G2，2025-11 发布|FACT-EVEN-G2-WEARABLE-WEARING-COMFORT@1|EVD-MS-G2@1|
|Even G2|重量|36|confirmed|克|美国 / 2026-12 / 官方页面与一篇评测为 36 克；另一篇报道写 35 克|FACT-EVEN-G2-WEARABLE-WEIGHT@1|EVD-EVEN-PAGE@1, EVD-ENG-G2@1|
|小米 AI 眼镜|AI能力与宣称/实测状态|已实现：视觉问答、传译、会议纪要（厂商宣称）；独立评测未系统验证准确度|confirmed||中国大陆 / None / 第一代，2025-06 发布，仍为现款|FACT-XIAOMI-AI-GLASSES-AI-CAPABILITIES@1|EVD-MI-DONEWS@1|
|小米 AI 眼镜|所属公司及国家与成立时间|小米（中国）|confirmed||中国大陆 / None / 第一代，2025-06 发布，仍为现款|FACT-XIAOMI-AI-GLASSES-BASE-COMPANY@1|EVD-MI-DONEWS@1|
|小米 AI 眼镜|核心功能|1200 万像素、2K30；超级小爱视觉问答；支付宝扫码支付；10 种语言传译；可选电致变色镜片|confirmed||中国大陆 / None / 第一代，2025-06 发布，仍为现款|FACT-XIAOMI-AI-GLASSES-BASE-CORE-FEATURES@1|EVD-MI-DONEWS@1|
|小米 AI 眼镜|用户反馈|[第三方实测] 优点：贴合且轻、续航好于 Ray-Ban Meta、生态联动；缺点：防抖弱于 Ray-Ban Meta、镜腿厚、充电盒不能充电|confirmed||中国大陆 / None / 第一代，2025-06 发布，仍为现款|FACT-XIAOMI-AI-GLASSES-BASE-FEEDBACK@1|EVD-MI-GEEKPARK@1, EVD-MI-LEITECH@1|
|小米 AI 眼镜|产品形态|拍摄型：有摄像头，无显示，双扬声器加五麦克风|confirmed||中国大陆 / None / 第一代，2025-06 发布，仍为现款|FACT-XIAOMI-AI-GLASSES-BASE-FORM@1|EVD-MI-DONEWS@1|
|小米 AI 眼镜|交互方式|语音、镜腿触控；部分功能需澎湃系统手机|confirmed||中国大陆 / None / 第一代，2025-06 发布，仍为现款|FACT-XIAOMI-AI-GLASSES-BASE-INTERACTION@1|EVD-MI-LEITECH@1|
|小米 AI 眼镜|发布及上市时间|2025-06-26|confirmed||中国大陆 / None / 第一代，2025-06 发布，仍为现款|FACT-XIAOMI-AI-GLASSES-BASE-LAUNCH-DATE@1|EVD-MI-DONEWS@1|
|小米 AI 眼镜|解决痛点|[厂商宣称] 随手拍、随口问、扫码支付；未见厂商之外的验证|confirmed||中国大陆 / None / 第一代，2025-06 发布，仍为现款|FACT-XIAOMI-AI-GLASSES-BASE-PAIN@1|EVD-MI-DONEWS@1|
|小米 AI 眼镜|硬件售价|1999|confirmed|currency CNY|中国大陆 / 2025-06 发布价 / 标准版媒体报道价；电致变色版 2699 / 2999 元；现行价与补贴后价未查到|FACT-XIAOMI-AI-GLASSES-BASE-PRICING-HARDWARE-PRICE@1|EVD-MI-DONEWS@1|
|小米 AI 眼镜|盈利模式|硬件销售；配镜经合作门店|confirmed||中国大陆 / None / 第一代，2025-06 发布，仍为现款|FACT-XIAOMI-AI-GLASSES-BASE-REVENUE-MODEL@1|EVD-MI-DONEWS@1|
|小米 AI 眼镜|使用场景|第一视角拍摄与直播、扫码支付、智能家居与车控、同声传译、会议纪要|confirmed||中国大陆 / None / 第一代，2025-06 发布，仍为现款|FACT-XIAOMI-AI-GLASSES-BASE-SCENARIOS@1|EVD-MI-DONEWS@1, EVD-MI-GEEKPARK@1|
|小米 AI 眼镜|面向对象|小米手机与智能家居用户；厂商定位用语未逐字确认|confirmed||中国大陆 / None / 第一代，2025-06 发布，仍为现款|FACT-XIAOMI-AI-GLASSES-BASE-TARGET-USERS@1|EVD-MI-DONEWS@1, EVD-MI-LEITECH@1|
|小米 AI 眼镜|核心价值|价格低于海外同类，并与小米手机、家居、汽车打通|confirmed||中国大陆 / None / 第一代，2025-06 发布，仍为现款|FACT-XIAOMI-AI-GLASSES-BASE-VALUE@1|EVD-MI-DONEWS@1, EVD-MI-LEITECH@1|
|小米 AI 眼镜|续航|8.6|confirmed|小时|中国大陆 / 2025-06 / 厂商宣称典型使用；评测重度使用约 3 小时剩 40%|FACT-XIAOMI-AI-GLASSES-WEARABLE-BATTERY-LIFE@1|EVD-MI-DONEWS@1|
|小米 AI 眼镜|佩戴舒适性|[第三方实测] 贴合、轻；镜腿偏厚|confirmed||中国大陆 / None / 第一代，2025-06 发布，仍为现款|FACT-XIAOMI-AI-GLASSES-WEARABLE-WEARING-COMFORT@1|EVD-MI-GEEKPARK@1, EVD-MI-LEITECH@1|
|小米 AI 眼镜|重量|40|confirmed|克|中国大陆 / 2025-06 / 厂商规格|FACT-XIAOMI-AI-GLASSES-WEARABLE-WEIGHT@1|EVD-MI-DONEWS@1|
|Rokid Glasses 2|AI能力与宣称/实测状态|厂商宣称：结合音频与第一视角视频的会议纪要、全天回忆；多项功能待后续升级，实测未验证|confirmed||中国大陆 / None / 第二代，2026-10 发布|FACT-ROKID-GLASSES-2-AI-CAPABILITIES@1|EVD-ROKID2-TMT@1, EVD-ROKID2-IFANR@1|
|Rokid Glasses 2|所属公司及国家与成立时间|Rokid（灵伴科技，中国）|confirmed||中国大陆 / None / 第二代，2026-10 发布|FACT-ROKID-GLASSES-2-BASE-COMPANY@1|EVD-ROKID2-TMT@1|
|Rokid Glasses 2|核心功能|25 度视场单色显示、最高 1500 尼特；1200 万像素、4K30；89 种语言通话翻译；磁吸近视镜框|confirmed||中国大陆 / None / 第二代，2026-10 发布|FACT-ROKID-GLASSES-2-BASE-CORE-FEATURES@1|EVD-ROKID2-VR@1, EVD-ROKID2-TMT@1, EVD-ROKID2-PAGE@1|
|Rokid Glasses 2|用户反馈|[第三方实测] 优点：佩戴更舒适、逆光拍摄改善、镜片更清晰；缺点：4K 仅竖拍、多项功能待升级、鼻梁光学仍厚|confirmed||中国大陆 / None / 第二代，2026-10 发布|FACT-ROKID-GLASSES-2-BASE-FEEDBACK@1|EVD-ROKID2-IFANR@1|
|Rokid Glasses 2|产品形态|显示型：单绿色显示加摄像头|confirmed||中国大陆 / None / 第二代，2026-10 发布|FACT-ROKID-GLASSES-2-BASE-FORM@1|EVD-ROKID2-VR@1|
|Rokid Glasses 2|交互方式|语音、触控；可选 Rokid 指环|confirmed||中国大陆 / None / 第二代，2026-10 发布|FACT-ROKID-GLASSES-2-BASE-INTERACTION@1|EVD-ROKID2-TMT@1|
|Rokid Glasses 2|发布及上市时间|2026-10-27|confirmed||中国大陆 / None / 第二代，2026-10 发布|FACT-ROKID-GLASSES-2-BASE-LAUNCH-DATE@1|EVD-ROKID2-TMT@1|
|Rokid Glasses 2|解决痛点|[厂商宣称] 会议记录、跨语言通话、提词和导航不必看手机|confirmed||中国大陆 / None / 第二代，2026-10 发布|FACT-ROKID-GLASSES-2-BASE-PAIN@1|EVD-ROKID2-TMT@1|
|Rokid Glasses 2|硬件售价|3699|confirmed|currency CNY|中国大陆 / 2026-10 发布价 / 黑色款发布价；补贴后 3199 元；充电仓 599 元另售|FACT-ROKID-GLASSES-2-BASE-PRICING-HARDWARE-PR@1|EVD-ROKID2-TMT@1|
|Rokid Glasses 2|盈利模式|硬件销售加配件；企业客户占多数|confirmed||中国大陆 / None / 第二代，2026-10 发布|FACT-ROKID-GLASSES-2-BASE-REVENUE-MODEL@1|EVD-ROKID-CEO@1, EVD-ROKID2-IFANR@1|
|Rokid Glasses 2|使用场景|会议纪要、通话翻译、提词、导航、支付、拍摄|confirmed||中国大陆 / None / 第二代，2026-10 发布|FACT-ROKID-GLASSES-2-BASE-SCENARIOS@1|EVD-ROKID2-TMT@1|
|Rokid Glasses 2|面向对象|办公与出行场景的早期用户；公司称企业与个人客户约 3 比 1|confirmed||中国大陆 / None / 第二代，2026-10 发布|FACT-ROKID-GLASSES-2-BASE-TARGET-USERS@1|EVD-ROKID-CEO@1|
|Rokid Glasses 2|核心价值|在一副眼镜上同时提供显示和拍摄|confirmed||中国大陆 / None / 第二代，2026-10 发布|FACT-ROKID-GLASSES-2-BASE-VALUE@1|EVD-ROKID2-VR@1, EVD-ROKID2-IFANR@1|
|Rokid Glasses 2|佩戴舒适性|[第三方实测] 鼻托更软、镜腿可开合更大，比上一代舒适|confirmed||中国大陆 / None / 第二代，2026-10 发布|FACT-ROKID-GLASSES-2-WEARABLE-WEARING-COMFORT@1|EVD-ROKID2-IFANR@1|
|千问 AI 眼镜 N1|AI能力与宣称/实测状态|厂商宣称个人智能体；评测认为跨服务任务处理尚未被证明|confirmed||中国大陆 / None / N1 / N1 Pro，2026-10 发布|FACT-QIANWEN-N1-AI-CAPABILITIES@1|EVD-QW-YICAI@1, EVD-QW-HUXIU@1|
|千问 AI 眼镜 N1|所属公司及国家与成立时间|阿里巴巴（中国），原夸克 AI 眼镜，2026 年更名千问|confirmed||中国大陆 / None / N1 / N1 Pro，2026-10 发布|FACT-QIANWEN-N1-BASE-COMPANY@1|EVD-QW-N1@1, EVD-QW-HUXIU@1|
|千问 AI 眼镜 N1|核心功能|5000 万像素、4K 视频；可换镜腿电池；Pro 支持虹膜验证支付和眼控；技能市场|confirmed||中国大陆 / None / N1 / N1 Pro，2026-10 发布|FACT-QIANWEN-N1-BASE-CORE-FEATURES@1|EVD-QW-ZDX@1, EVD-QW-HUXIU@1|
|千问 AI 眼镜 N1|用户反馈|[第三方实测] 优点：虹膜支付与眼控、前后配重均衡、可热换电池；缺点：实况照片时机不准、仍像手机的延伸、跨服务任务能力未被验证|confirmed||中国大陆 / None / N1 / N1 Pro，2026-10 发布|FACT-QIANWEN-N1-BASE-FEEDBACK@1|EVD-QW-ZDX@1, EVD-QW-HUXIU@1|
|千问 AI 眼镜 N1|产品形态|拍摄型：有摄像头，无显示；Pro 加眼动追踪和健康传感|confirmed||中国大陆 / None / N1 / N1 Pro，2026-10 发布|FACT-QIANWEN-N1-BASE-FORM@1|EVD-QW-ZDX@1|
|千问 AI 眼镜 N1|交互方式|语音、触控；Pro 支持眼控|confirmed||中国大陆 / None / N1 / N1 Pro，2026-10 发布|FACT-QIANWEN-N1-BASE-INTERACTION@1|EVD-QW-ZDX@1|
|千问 AI 眼镜 N1|发布及上市时间|2026-10-13|confirmed||中国大陆 / None / N1 / N1 Pro，2026-10 发布|FACT-QIANWEN-N1-BASE-LAUNCH-DATE@1|EVD-QW-N1@1|
|千问 AI 眼镜 N1|解决痛点|[厂商宣称] 让助手替人完成购物、支付、出行等事务|confirmed||中国大陆 / None / N1 / N1 Pro，2026-10 发布|FACT-QIANWEN-N1-BASE-PAIN@1|EVD-QW-YICAI@1, EVD-QW-HUXIU@1|
|千问 AI 眼镜 N1|硬件售价|2899|confirmed|currency CNY|中国大陆 / 2026-10 发布价 / N1 标准版标价；活动价 2218 元；N1 Pro 3399 元|FACT-QIANWEN-N1-BASE-PRICING-HARDWARE-PRICE@1|EVD-QW-N1@1|
|千问 AI 眼镜 N1|盈利模式|硬件销售；服务侧的交易收入归阿里生态，未披露|confirmed||中国大陆 / None / N1 / N1 Pro，2026-10 发布|FACT-QIANWEN-N1-BASE-REVENUE-MODEL@1|EVD-QW-HUXIU@1|
|千问 AI 眼镜 N1|使用场景|会议纪要、翻译、出行提醒、看一眼支付、外卖与电商下单|confirmed||中国大陆 / None / N1 / N1 Pro，2026-10 发布|FACT-QIANWEN-N1-BASE-SCENARIOS@1|EVD-QW-HUXIU@1, EVD-QW-ZDX@1|
|千问 AI 眼镜 N1|面向对象|[厂商宣称] 想要个人智能体的大众用户|confirmed||中国大陆 / None / N1 / N1 Pro，2026-10 发布|FACT-QIANWEN-N1-BASE-TARGET-USERS@1|EVD-QW-YICAI@1|
|千问 AI 眼镜 N1|核心价值|与支付宝、淘宝等阿里服务打通|confirmed||中国大陆 / None / N1 / N1 Pro，2026-10 发布|FACT-QIANWEN-N1-BASE-VALUE@1|EVD-QW-HUXIU@1|
|千问 AI 眼镜 N1|续航|9|confirmed|小时|中国大陆 / 2026-10 / N1 厂商宣称综合使用；N1 Pro 为 8 小时；未见实测|FACT-QIANWEN-N1-WEARABLE-BATTERY-LIFE@1|EVD-QW-ZDX@1|
|千问 AI 眼镜 N1|佩戴舒适性|[第三方实测] 前后配重接近 1 比 1|confirmed||中国大陆 / None / N1 / N1 Pro，2026-10 发布|FACT-QIANWEN-N1-WEARABLE-WEARING-COMFORT@1|EVD-QW-ZDX@1|
|千问 AI 眼镜 N1|重量|40|confirmed|克|中国大陆 / 2026-10 / 媒体报道约数；另有 45 克的说法仅见于搜索摘要，未采用|FACT-QIANWEN-N1-WEARABLE-WEIGHT@1|EVD-QW-HUXIU@1|
|雷鸟 V4|AI能力与宣称/实测状态|已实现：语音问答、声纹支付（约 12 秒）；评测称回答浅、偶有错误|confirmed||中国大陆 / None / V4，2026-05 发布|FACT-RAYNEO-V4-AI-CAPABILITIES@1|EVD-RN-V4-VR@1|
|雷鸟 V4|所属公司及国家与成立时间|雷鸟创新（中国）|confirmed||中国大陆 / None / V4，2026-05 发布|FACT-RAYNEO-V4-BASE-COMPANY@1|EVD-RN-V4-36KR@1|
|雷鸟 V4|核心功能|方形传感器、2.5K 视频（单段最长 3 分钟）；IP67；通义千问模型；支付宝声纹支付|confirmed||中国大陆 / None / V4，2026-05 发布|FACT-RAYNEO-V4-BASE-CORE-FEATURES@1|EVD-RN-V4-VR@1|
|雷鸟 V4|用户反馈|[第三方实测] 优点：轻且防水、唤醒快、画面稳；缺点：续航不及宣称、电量低于 10% 锁定相机、AI 回答浅且偶有错、音量偏小|confirmed||中国大陆 / None / V4，2026-05 发布|FACT-RAYNEO-V4-BASE-FEEDBACK@1|EVD-RN-V4-VR@1, EVD-RN-V4-HUXIU@1|
|雷鸟 V4|产品形态|拍摄型：有摄像头，无显示|confirmed||中国大陆 / None / V4，2026-05 发布|FACT-RAYNEO-V4-BASE-FORM@1|EVD-RN-V4-VR@1|
|雷鸟 V4|交互方式|语音、触控；实测唤醒 0.21 秒|confirmed||中国大陆 / None / V4，2026-05 发布|FACT-RAYNEO-V4-BASE-INTERACTION@1|EVD-RN-V4-VR@1|
|雷鸟 V4|发布及上市时间|2026-05-27|confirmed||中国大陆 / None / V4，2026-05 发布|FACT-RAYNEO-V4-BASE-LAUNCH-DATE@1|EVD-RN-V4-36KR@1|
|雷鸟 V4|解决痛点|[推导自评测] 轻、防水、快速抓拍；不是厂商原话|confirmed||中国大陆 / None / V4，2026-05 发布|FACT-RAYNEO-V4-BASE-PAIN@1|EVD-RN-V4-VR@1|
|雷鸟 V4|硬件售价|2199|confirmed|currency CNY|中国大陆 / 2026-05 发布价 / 发布起售价；补贴后 1869.15 元；充电盒 199 元另售|FACT-RAYNEO-V4-BASE-PRICING-HARDWARE-PRICE@1|EVD-RN-V4-36KR@1, EVD-RN-V4-HUXIU@1|
|雷鸟 V4|盈利模式|硬件销售加配件|confirmed||中国大陆 / None / V4，2026-05 发布|FACT-RAYNEO-V4-BASE-REVENUE-MODEL@1|EVD-RN-V4-HUXIU@1|
|雷鸟 V4|使用场景|日常抓拍、听音乐、语音问答、声纹支付|confirmed||中国大陆 / None / V4，2026-05 发布|FACT-RAYNEO-V4-BASE-SCENARIOS@1|EVD-RN-V4-VR@1|
|雷鸟 V4|面向对象|看重轻和价格的大众用户；厂商定位用语未逐字确认|confirmed||中国大陆 / None / V4，2026-05 发布|FACT-RAYNEO-V4-BASE-TARGET-USERS@1|EVD-RN-V4-VR@1|
|雷鸟 V4|核心价值|38 克和 IP67 防护，价格低于多数同类|confirmed||中国大陆 / None / V4，2026-05 发布|FACT-RAYNEO-V4-BASE-VALUE@1|EVD-RN-V4-VR@1, EVD-RN-V4-36KR@1|
|雷鸟 V4|续航|11.5|confirmed|小时|中国大陆 / 2026-05 / 厂商宣称听歌；实测混合使用 8 小时从 100% 到 20%|FACT-RAYNEO-V4-WEARABLE-BATTERY-LIFE@1|EVD-RN-V4-VR@1|
|雷鸟 V4|佩戴舒适性|[第三方实测] 轻；未见长时间佩戴评价|confirmed||中国大陆 / None / V4，2026-05 发布|FACT-RAYNEO-V4-WEARABLE-WEARING-COMFORT@1|EVD-RN-V4-VR@1|
|雷鸟 V4|重量|38|confirmed|克|中国大陆 / 2026-05 / 厂商规格|FACT-RAYNEO-V4-WEARABLE-WEIGHT@1|EVD-RN-V4-VR@1|

未知：消费级 AI 智能眼镜·市场规模、Ray-Ban Meta (Gen 3)·尺寸、Oakley Meta (HSTN / Vanguard)·尺寸、Meta Ray-Ban Display·尺寸、Even G2·软件服务价格、Even G2·尺寸、小米 AI 眼镜·软件服务价格、小米 AI 眼镜·尺寸、Rokid Glasses 2·软件服务价格、Rokid Glasses 2·尺寸、千问 AI 眼镜 N1·软件服务价格、千问 AI 眼镜 N1·尺寸、雷鸟 V4·软件服务价格、雷鸟 V4·尺寸

未披露：Ray-Ban Meta (Gen 3)·活跃用户、Ray-Ban Meta (Gen 3)·付费用户、Ray-Ban Meta (Gen 3)·利润、Ray-Ban Meta (Gen 3)·注册用户、Ray-Ban Meta (Gen 3)·留存、Ray-Ban Meta (Gen 3)·营收、Ray-Ban Meta (Gen 3)·销量、Oakley Meta (HSTN / Vanguard)·活跃用户、Oakley Meta (HSTN / Vanguard)·付费用户、Oakley Meta (HSTN / Vanguard)·利润、Oakley Meta (HSTN / Vanguard)·注册用户、Oakley Meta (HSTN / Vanguard)·留存、Oakley Meta (HSTN / Vanguard)·营收、Oakley Meta (HSTN / Vanguard)·销量、Meta Ray-Ban Display·活跃用户、Meta Ray-Ban Display·付费用户、Meta Ray-Ban Display·利润、Meta Ray-Ban Display·注册用户、Meta Ray-Ban Display·留存、Meta Ray-Ban Display·营收、Meta Ray-Ban Display·销量、Even G2·活跃用户、Even G2·付费用户、Even G2·利润、Even G2·注册用户、Even G2·留存、Even G2·营收、小米 AI 眼镜·活跃用户、小米 AI 眼镜·付费用户、小米 AI 眼镜·利润、小米 AI 眼镜·注册用户、小米 AI 眼镜·留存、小米 AI 眼镜·营收、小米 AI 眼镜·销量、Rokid Glasses 2·活跃用户、Rokid Glasses 2·付费用户、Rokid Glasses 2·利润、Rokid Glasses 2·注册用户、Rokid Glasses 2·留存、Rokid Glasses 2·营收、Rokid Glasses 2·销量、Rokid Glasses 2·续航、Rokid Glasses 2·重量、千问 AI 眼镜 N1·活跃用户、千问 AI 眼镜 N1·付费用户、千问 AI 眼镜 N1·利润、千问 AI 眼镜 N1·注册用户、千问 AI 眼镜 N1·留存、千问 AI 眼镜 N1·营收、千问 AI 眼镜 N1·销量、雷鸟 V4·活跃用户、雷鸟 V4·付费用户、雷鸟 V4·利润、雷鸟 V4·注册用户、雷鸟 V4·留存、雷鸟 V4·营收、雷鸟 V4·销量

不适用：Ray-Ban Meta (Gen 3)·众筹金额、Ray-Ban Meta (Gen 3)·预订、Oakley Meta (HSTN / Vanguard)·众筹金额、Oakley Meta (HSTN / Vanguard)·预订、Meta Ray-Ban Display·众筹金额、Meta Ray-Ban Display·预订、Even G2·众筹金额、Even G2·预订、小米 AI 眼镜·众筹金额、小米 AI 眼镜·预订、Rokid Glasses 2·众筹金额、Rokid Glasses 2·预订、千问 AI 眼镜 N1·众筹金额、千问 AI 眼镜 N1·预订、雷鸟 V4·众筹金额、雷鸟 V4·预订

## 已记录分析

[推导] [推导] 以硬件形态把研究对象归为消费级 AI 智能眼镜，并把手机、运动相机、耳机作为必看的替代品，最适合回答北岸是否进入的决定。 (CLM-S01-SCOPE@1)

范围：全球，重点美国与中国大陆；2026-12-04；限制：口径设定，未引用外部市场事实；我方画像为假设。；可推翻：用户研究发现多数买家主要把产品当耳机用，则主口径应改为个人音频。。

事实：；支持：EVD-BRIEF@1 E3 (任务书是决策人的设定，不是市场证据。)；反证：

[推导] [推导] 范围内的产品按形态分为拍摄型、显示型、音频型三类，后续规模、竞品和成本都应分开统计。 (CLM-S01-THREEFORMS@1)

范围：消费级 AI 智能眼镜；限制：分类先于数据，尚未用销量验证三类是否各自成规模。；可推翻：行业研究发现三类的买家、渠道和价位没有可观察的差别。。

事实：；支持：EVD-BRIEF@1 E3 (任务书是决策人的设定，不是市场证据。)；反证：

[推导] [推导] 有公司披露支持的 2025 年销量中，Meta 系约占 95%；这个品类的规模目前主要由一家平台公司加一个眼镜集团撑起来。 (CLM-S02-CONCENTRATION@2)

范围：全球，2025 年；限制：未披露销量的品牌没有计入分母。2026-12-05 修订：700 万副的口径按公司公告核对为 Ray-Ban Meta 与 Oakley Meta 合计，写作“仅 Ray-Ban Meta”的报道是转引改了口径；“售出”是渠道出货还是终端销售，公告没有定义。公告没有给 2024 年台数，原行业报告里“2025 年是上年的三倍多”的增速不成立，已删除。；可推翻：小米、阿里或华为披露年销量达到百万级。。

事实：FACT-EL-UNITS25@1, FACT-ROKID-UNITS25@1；支持：EVD-EL-7M@1 E2 (新闻报道的公司披露，一手文件未能打开。), EVD-ROKID-300K@1 E2 (公司负责人陈述，未经审计。), EVD-EL-FY25@1 E4 (公司业绩公告原文：含 Ray-Ban Meta 和 Oakley Meta，全年超过 700 万副。)；反证：EVD-RAYNEO-D11@1 (雷鸟自述累计出货超 100 万台，但含范围外的观影眼镜。)

[推导] [推导] 2025 年全球范围内产品销量约 750 万至 850 万副，下限 730 万有披露支持，上限是假设；中国大陆规模未知。 (CLM-S02-SIZE@1)

范围：全球，2025 年，销量；限制：没有任何公司或监管机构披露全市场规模；未使用研究机构估算。；可推翻：出现有方法说明的统计显示 2025 年销量显著低于 700 万或高于 900 万。。

事实：FACT-IND-UNITS25@1, FACT-IND-VALUE25@1, FACT-IND-CN-SIZE@1；支持：EVD-EL-7M@1 E2 (新闻报道的公司披露。), EVD-ROKID-300K@1 E2 (公司宣称。)；反证：

[推导] [推导] 行业处在成长期早段，2026 年三季度头部收入增速从接近翻倍降到 20%，是第一次减速信号，尚不足以判断拐点。 (CLM-S02-STAGE@1)

范围：全球，2025 至 2026 年三季度；限制：只有一个季度的减速数据，且是收入不是销量，含 Nuance Audio。；可推翻：依视路陆逊梯卡四季度穿戴收入恢复 50% 以上增长。。

事实：FACT-IND-GROWTH-Q3@1；支持：EVD-EL-Q2@1 E2 (新闻报道的公司业绩。), EVD-EL-Q3@1 E2 (新闻报道的公司业绩。)；反证：EVD-META-Q2@1 (Meta 称二季度 AI 眼镜收入增长强劲。)

[推导] [推导] 公开证据里看不到谁在这个品类上稳定赚钱：最大的品牌方整个部门巨亏，代工环节毛利率十几个点，配镜渠道称收入极小。 (CLM-S02-NOPROFIT@1)

范围：全球与中国，2026 年；限制：没有任何公司披露单品利润；Even Realities 自称盈利。；可推翻：任何品牌披露 AI 眼镜硬件毛利率为正且在 30% 以上。。

事实：；支持：EVD-META-Q3@1 E5 (公司财报。但 Reality Labs 含 VR 业务，不能单独归因于眼镜。), EVD-GOERTEK-H1@1 E2 (新闻报道的半年报，AI 眼镜未单列。), EVD-DOCTOR-IR@1 E2 (公司投资者关系记录。)；反证：EVD-EVEN-TC@1 (Even Realities 负责人称公司已盈利，未经审计。)

[推导] [推导] 进入门槛不在器件而在品牌、镜架设计和配镜渠道；做出能用的拍摄型眼镜门槛低，做出人愿意天天戴的门槛高。 (CLM-S02-BARRIER@1)

范围：全球；限制：渠道重要性来自对头部做法的归纳，没有对照实验。；可推翻：出现没有线下配镜渠道、仅靠线上的品牌披露年销量超过 50 万副。。

事实：；支持：EVD-CONNECT26@1 E2 (头部以价格阶梯和款式数量扩张。), EVD-DOCTOR-IR@1 E2 (国内品牌普遍依赖同一家眼镜连锁合作配镜。)；反证：

[来源] [来源] 拍摄功能正在被立法和场所规则限制：2026 年美国至少 10 个州审议相关法案，纽约州和英格兰威尔士的法院已禁用。 (CLM-S02-REGRISK@1)

范围：美国、英国，2026 年；限制：未打开法规原文；加州的强制指示灯法案被否决，说明走向并不单一。；可推翻：主要市场明确立法保障在公共场所使用可拍摄眼镜。。

事实：；支持：EVD-US-STATES@1 E2 (法律信息服务商的报道。), EVD-NY-COURTS@1 E2 (新闻报道。), EVD-UK-COURTS@1 E2 (新闻报道。)；反证：EVD-US-CAVETO@1 (加州法案被否决。)

[推导] [推导] 运动与户外拍摄是唯一一个用户最在意的能力（拍得稳、拍得清、耐用）与北岸强项重合，且可以绕开配镜渠道的细分，建议作为进入点。 (CLM-S03-RECOMMEND@1)

范围：全球，重点美国；限制：北岸能力为假设；尚未用用户证据验证运动用户买眼镜的主要理由是拍摄。；可推翻：用户研究发现运动用户买眼镜主要为了听音乐，或 Oakley Meta 用户对拍摄质量普遍满意。。

事实：；支持：EVD-BRIEF@1 E1 (北岸的能力来自任务书，是假设。), EVD-OAKLEY-VAN-REV@1 E3 (独立评测：运动款不支持配镜，拍摄有抖动问题。)；反证：EVD-META-Q3@1 (该细分已有 Oakley Meta，其背后的 Meta 不以硬件盈利为目标。)

[推导] [推导] 细分 A 的年需求基准档约 89 万副、4 亿美元，保守与乐观档相差 6 倍；北岸首年现实可得约 2 万至 10 万副。 (CLM-S03-TAM@1)

范围：全球，年需求；限制：替代比例和单价是假设；大疆未计入；北岸客户数由任务书的收入假设倒推。；可推翻：出现运动款智能眼镜的公司披露销量，且与基准档相差一个量级。。

事实：FACT-GOPRO-UNITS25@1, FACT-INSTA-UNITS25@1, FACT-SPORT-TAM@1, FACT-SPORT-TAM-USD@1；支持：EVD-GOPRO-FY25@1 E5 (公司披露的销量，作为代理指标。), EVD-INSTA-FY25@1 E2 (券商转述年报，品类口径偏宽。)；反证：

[推导] [推导] 最大的日常时尚细分不适合北岸：胜负手是品牌、款式和配镜渠道，而且手机生态厂商正在入场。 (CLM-S03-NOTLIFESTYLE@1)

范围：全球；限制：没有量化各细分的规模。；可推翻：北岸与眼镜品牌或连锁达成合作。。

事实：；支持：EVD-CONNECT26@1 E2 (头部以多品牌、多价位、上百款式覆盖。), EVD-AXR-PRE@1 E2 (三星与谷歌联合眼镜品牌开售。)；反证：

[来源] [来源] 拍摄型眼镜的核心器件高度同质：拆机和厂商规格显示 Meta、小米、千问、雷鸟都用高通 AR1 系列，国内品牌多再加一颗恒玄芯片。 (CLM-S04-SAMEPARTS@1)

范围：美国与中国大陆，2025 至 2026 年；限制：Ray-Ban Meta 第三代的芯片型号未公布；未找到第二、三代的实物拆机。；可推翻：出现用自研或其他平台芯片且销量可观的拍摄型眼镜。。

事实：；支持：EVD-IFIXIT-HSTN@1 E4 (实物拆机识别。), EVD-MI-TEARDOWN@1 E3 (拆解报告的公开节选。), EVD-QW-ZDX@1 E2 (媒体报道的规格。)；反证：

[实测] [实测] 各家宣称续航与独立实测之间普遍有三到四成的差距：Ray-Ban Meta 第三代宣称 9 小时、实测连续音频约 6 小时；Oakley Meta HSTN 宣称 8 小时、实测略超 5 小时。 (CLM-S04-BATTERYGAP@1)

范围：美国与中国大陆，2025 至 2026 年；限制：各评测的使用方式不同，不能直接横向比较；Even G2 与千问 N1 没有独立实测。；可推翻：多家独立评测在相同条件下测得续航达到或超过宣称值。。

事实：；支持：EVD-ENG-G3-REV@1 E3 (独立评测，给出了测试方式（连续音频）。), EVD-OAKLEY-HSTN-REV@1 E3 (独立评测。), EVD-RN-V4-VR@1 E3 (独立评测，混合使用。)；反证：

[推导] [推导] 运动款的拍摄仍有可改进之处：独立评测指出 Oakley Meta Vanguard 延时摄影抖动、第三方运动平台对接少且不能配镜；小米的防抖被评为弱于 Ray-Ban Meta。 (CLM-S04-SPORTGAP@1)

范围：美国与中国大陆；限制：只有个别评测，没有可重复的画质对比测试；评测也称 Vanguard 重新设计的相机是优点。；可推翻：可重复的对比测试显示 Oakley Meta 的防抖与主流运动相机相当。。

事实：；支持：EVD-OAKLEY-VAN-REV@1 E3 (独立评测，单一来源。), EVD-MI-GEEKPARK@1 E3 (独立评测。)；反证：EVD-OAKLEY-VAN-REV@1 (同一篇评测把重新设计的相机列为优点。)

[来源] [来源] 价格带已被两头夹住：美国由 Meta 用 249 至 799 美元的阶梯覆盖；中国大陆拍摄型发布价在 1999 至 2899 元，上一代已降到 1199 元起，还有 15% 的补贴。 (CLM-S04-PRICELADDER@1)

范围：美国与中国大陆，2026 年；限制：中国品牌的价格均为媒体报道的发布价，官方店铺页面无法读取，现行成交价未知。；可推翻：主流拍摄型眼镜的成交价普遍回升。。

事实：；支持：EVD-CONNECT26@1 E2 (新闻报道的发布会信息。), EVD-MI-DONEWS@1 E2 (媒体报道的发布价。), EVD-RN-V4-36KR@1 E2 (媒体报道的发布价。), EVD-CN-SUBSIDY@1 E5 (政策原文。)；反证：

[推导] [推导] 硬件之外的收费还没有被证明：Meta 推出了订阅和一次性付费功能，其余七款未见订阅；没有任何一家披露付费用户数。 (CLM-S04-MONETIZE@1)

范围：美国与中国大陆，2026 年；限制：未见订阅不等于没有；Meta 的订阅据另一篇报道已暂停测试，未核实。；可推翻：任何品牌披露眼镜相关订阅的付费用户数或收入。。

事实：；支持：EVD-TC-SUB@1 E2 (新闻报道。), EVD-UVR-SUB@1 E2 (新闻报道。)；反证：

[推导] [推导] 中国大陆的竞争重心在生态而不在拍摄：小米绑定手机与家居，千问绑定支付与电商，评测对它们拍摄能力的评价并不突出。 (CLM-S04-CN-ECOSYSTEM@1)

范围：中国大陆，2025 至 2026 年；限制：样本是四款产品的媒体评测；华为未纳入。；可推翻：中国大陆出现不依赖平台生态、以拍摄为主卖点且披露销量的品牌。。

事实：；支持：EVD-MI-LEITECH@1 E3 (独立评测。), EVD-QW-HUXIU@1 E3 (独立评论。)；反证：

[来源] [来源] 在读到的约 185 条公开评论里，提到最多的两类问题是连接失败（约 45 条）和硬件故障加售后（约 35 条），都不是画质问题。 (CLM-S05-TOPPAINS@1)

范围：公开评论中的已购用户，2024-08 至 2026-12；限制：条数不能当比例；缺 Reddit 和中文电商；经自动化工具转述。；可推翻：补齐缺失渠道后，画质或防抖成为提及最多的问题。。

事实：；支持：EVD-UR-ASMI@1 E2 (应用商店评论，偏向故障。), EVD-UR-ASMETA@1 E2 (应用商店评论。), EVD-UR-TP@1 E2 (偏向纠纷的评价平台。)；反证：

[推导] [推导] 用户最不满的地方大部分不是北岸擅长解决的：主要痛点是软件稳定性、结构可靠性和售后，留存最强的功能是开放式听音。 (CLM-S05-NOTBEIAN@1)

范围：公开评论中的已购用户；限制：北岸的能力是任务书里的假设；运动社区没有读到。；可推翻：运动用户访谈显示画质、防抖或单段时长是他们放弃用眼镜拍摄的主要原因。。

事实：；支持：EVD-UR-ASMI@1 E2 (连接与铰链问题。), EVD-UR-HN-49249966@1 E2 (听音是留下来用的功能。), EVD-UR-BBR@1 E2 (带激励的评论，同样指向听音。)；反证：EVD-UR-HN-49786248@1 (有运动和飞行用户确实为拍摄而用。)

[推导] [推导] “买了以后是否长期使用”的证据相互冲突：有用了七个月到两年的例子，也有硬件损坏、改回耳机和不买下一代的例子；这份样本无法估计弃用比例。 (CLM-S05-RETENTION@1)

范围：公开评论中的已购用户；限制：没有任何厂商披露留存；评论作者自我选择。；可推翻：厂商披露的活跃或留存数据。。

事实：；支持：EVD-UR-BBR@1 E2 (自述拥有 7 至 9 个月并几乎每天戴。), EVD-UR-HN-44329881@1 E2 (两年后仍常戴。), EVD-UR-BILI-A@1 E2 (六个月后称其为玩具。)；反证：EVD-UR-HN-45285263@1 (两副都坏了，暂不再买。)

[推导] [推导] “腾不出手时把眼前的事拍下来”是真实存在的用途，眼镜赢在方便而不是画质；没有用户说运动相机拍得不好。 (CLM-S05-CAPTUREJOB@1)

范围：公开评论中的已购用户；限制：约 15 条；没有读到运动社区。；可推翻：访谈发现运动用户把画质列为不用眼镜拍摄的首要原因。。

事实：；支持：EVD-UR-BBR@1 E2 (骑车与训犬。), EVD-UR-HN-49786248@1 E2 (滑翔机飞行。)；反证：

[来源] [来源] 读到的材料里没有人说自己为 Meta 或小米的订阅付过费，有人抱怨翻译要另外收费。 (CLM-S05-SUBSCRIPTION@1)

范围：公开评论中的已购用户；限制：没读到不等于不存在。；可推翻：厂商披露订阅付费用户数。。

事实：；支持：EVD-UR-ASG1@1 E2 (早期用户对付费翻译的抱怨。)；反证：

[推导] [推导] 五个机会里，“运动相机用户的第二机位眼镜”排第一：它是唯一一个差异化来自北岸独有条件（同时做相机、已有用户和应用）的机会；但它的需求强度没有证据，只能进入验证，不能直接立项。 (CLM-S06-RANK@1)

范围：北岸（假设）的进入决策；限制：需求强度一维未评分；差异化是推导，没有买家证据。；可推翻：访谈发现北岸的相机用户不想多带一件设备。。

事实：；支持：EVD-UR-BBR@1 E2 (带激励的评论，说明免手持拍摄这件事存在。), EVD-UR-HN-49827467@1 E2 (一条关于运动平台对接不全的陈述。), EVD-BRIEF@1 E1 (北岸的条件来自任务书假设。)；反证：

[推导] [推导] 没有任何一个机会在“需求”和“商业”两项硬性风险上达到通过；可以推进的三个机会都是“不清楚”，要先验证。 (CLM-S06-NOGATEPASS@1)

范围：北岸（假设）的进入决策；限制：硬性风险的判断由模型给出，没有预先约定的通过线。；可推翻：访谈和成本核算给出明确的通过或不通过。。

事实：；支持：EVD-UR-ASMI@1 E2 (用户证据的局限。), EVD-META-Q3@1 E5 (头部不以硬件盈利为目标。)；反证：

[推导] [推导] 建议先做不涉及硬件的概念一来回答需求问题，需求成立再评审概念二；概念三现在不建议。 (CLM-S07-SEQUENCE@1)

范围：北岸（假设）的进入决策；限制：概念一依赖其他品牌眼镜允许导出素材，未核实；没有原型和用户测试。；可推翻：代工报价显示 399 美元下毛利率可达 35% 且访谈确认需求：可跳过概念一。。

事实：；支持：EVD-UR-BBR@1 E2 (免手持拍摄的用途存在，但第二机位的需求没有直接证据。), EVD-BRIEF@1 E1 (北岸的条件和约束为假设。)；反证：

[推导] [推导] 概念二的差异化不在眼镜本身，而在与北岸相机和应用的联动；单看眼镜，它对 Oakley Meta 没有优势。 (CLM-S07-DIFF@1)

范围：运动与户外拍摄细分；限制：联动的价值没有用户证据。；可推翻：Meta 或运动相机同行推出同样的联动。。

事实：；支持：EVD-OAKLEY-VAN-REV@1 E3 (评测指出现有运动款的第三方对接少。), EVD-IFIXIT-HSTN@1 E4 (拆机显示器件为公开在售方案，硬件本身难以拉开差距。)；反证：

[推导] [推导] 瓶颈不是毛利率而是销量：基准情景下每副贡献约 55 美元，收回 6000 万元需要约 15 万副，是首年可得量基准值的三倍。 (CLM-S08-VOLUME@1)

范围：概念二，美国市场，首代产品；限制：到岸成本、退货率、获客成本、促销折让和汇率全部是假设，没有任何报价；是测算，不是经营数据。；可推翻：代工报价显示到岸成本低于 160 美元，且销量证据支持首年 10 万副以上。。

事实：；支持：EVD-AMAZON-FEES@1 E5 (平台公开费率。), EVD-BRIEF@1 E1 (投入上限和毛利率门槛来自任务书假设。)；反证：

[推测] [推测] 按 379 美元标价，35% 硬件毛利率要求到岸成本不超过约 222 美元，间接线索显示够得着；按 1999 元在中国大陆销售则很紧。 (CLM-S08-MARGIN@1)

范围：概念二，美国与中国大陆；限制：器件单价全部未查到；美国现行关税未查到。；可推翻：代工报价显示到岸成本高于 222 美元。。

事实：；支持：EVD-RN-V4-36KR@1 E2 (同样器件组合的上一代产品已降到 1199 元起，暗示成本低于 1000 元，但也可能是亏本清货。), EVD-IFIXIT-HSTN@1 E4 (拆机确认器件为公开在售方案。)；反证：

[来源] [来源] 在允许使用的公开来源里，查不到器件单价、代工开发费、模具费、起订量和开发周期；代工厂的公开披露只确认它们有相关项目。 (CLM-S08-UNKNOWNCOST@1)

范围：2026-12-04 的公开信息；限制：研究机构的拆机成本报告按盲跑规则没有使用。；可推翻：找到代工厂或品牌方公开的报价或成本拆分。。

事实：；支持：EVD-LONGCHEER-IR@1 E2 (投资者关系记录未披露开发费、周期和毛利。), EVD-YIDAO-TURNKEY@1 E2 (只披露方案规格和订单状态。)；反证：

[来源] [来源] 太阳镜和镜架在美国按医疗器械管理：免上市前通知，但需企业注册、产品列名，镜片需通过抗冲击要求。这与任务书“不做需要医疗器械注册的功能”的字面有冲突，需要人澄清。 (CLM-S08-FDA@1)

范围：美国；限制：页面内容截至 2018 年，未核对其后是否修订。；可推翻：FDA 修订对太阳镜的分类。。

事实：；支持：EVD-FDA-EYEWEAR@1 E5 (监管机构指南原文。)；反证：

[推导] [推导] 建议有条件投入一轮约 150 万至 250 万元、4 个月的有限探索，不投入硬件；硬件是否开发，等四项预设标准的实验结果出来后另行评审。 (CLM-S08-GATE@1)

范围：北岸（假设）的进入决策；限制：这是建议，不是授权；探索预算按人力成本假设估算。；可推翻：四项实验全部通过，或头部之外的品牌披露百万级销量。。

事实：；支持：EVD-UR-BBR@1 E2 (需求只有弱证据。), EVD-META-Q3@1 E5 (头部不以硬件盈利。), EVD-BRIEF@1 E1 (约束为假设。)；反证：

## requirements 版本化记录

```json
[
  {
    "id": "REQ-HANDSFREE-CAPTURE",
    "version": 1,
    "user_segment": "骑行者、训犬的人、带孩子的人、旅行者、滑翔机飞行员",
    "scenario_refs": [],
    "raw_expression": "骑车和训犬时不用掏手机就能拍（转述）",
    "jtbd": "腾不出手或不便用手机时，把眼前的事拍下来",
    "pain": "没有取景预览；导入和存储出错；拍不了自己",
    "frequency": "约 15 条提及",
    "intensity": "未知：评论无法估计",
    "current_solution": "手机、运动相机，或不拍",
    "payment_behavior": "已购买眼镜；有人使用超过半年",
    "sampling": "公开评论约 185 条（英文约 130、中文约 55），2024-08 至 2026-12；无访谈；缺 Reddit、知乎、京东等；Best Buy 评论均带激励标记",
    "status": "partial",
    "scope": "公开评论中的已购用户",
    "limitations": "运动用户的直接证据只有几条；没有人提到画质或防抖",
    "evidence_refs": [
      {
        "id": "EVD-UR-BBR",
        "version": 1
      },
      {
        "id": "EVD-UR-HN-49786248",
        "version": 1
      },
      {
        "id": "EVD-UR-ASMI",
        "version": 1
      },
      {
        "id": "EVD-UR-HN-44329881",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-FRAMING-PREVIEW",
    "version": 1,
    "user_segment": "拍摄型眼镜的用户",
    "scenario_refs": [],
    "raw_expression": "构图全凭运气，想在手机上看实时取景（转述）",
    "jtbd": "拍之前知道画面里有什么",
    "pain": "看不到取景，拍完才知道拍没拍到",
    "frequency": "个别陈述",
    "intensity": "未知",
    "current_solution": "拍完再看；显示款用镜片内取景",
    "payment_behavior": "无",
    "sampling": "公开评论约 185 条（英文约 130、中文约 55），2024-08 至 2026-12；无访谈；缺 Reddit、知乎、京东等；Best Buy 评论均带激励标记",
    "status": "pending",
    "scope": "公开评论中的已购用户",
    "limitations": "只有一两条陈述，态度证据",
    "evidence_refs": [
      {
        "id": "EVD-UR-ASMI",
        "version": 1
      },
      {
        "id": "EVD-UR-HN-44329881",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-OPEN-EAR-AUDIO",
    "version": 1,
    "user_segment": "散步、骑车、做饭的人",
    "scenario_refs": [],
    "raw_expression": "扬声器才是离不开的功能（转述）",
    "jtbd": "听音乐、导航和通话的同时听到周围",
    "pain": "续航；音量",
    "frequency": "约 9 条提及",
    "intensity": "未知",
    "current_solution": "入耳式或骨传导耳机",
    "payment_behavior": "为别的功能而买，最后留下来用这个",
    "sampling": "公开评论约 185 条（英文约 130、中文约 55），2024-08 至 2026-12；无访谈；缺 Reddit、知乎、京东等；Best Buy 评论均带激励标记",
    "status": "partial",
    "scope": "公开评论中的已购用户",
    "limitations": "条数少；一位日记作者后来换回了耳机",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN-49249966",
        "version": 1
      },
      {
        "id": "EVD-UR-BBR",
        "version": 1
      },
      {
        "id": "EVD-UR-BILI-A",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-RELIABLE-CONNECTION",
    "version": 1,
    "user_segment": "各品牌的已购用户",
    "scenario_refs": [],
    "raw_expression": "间歇性连不上；换手机后只能当蓝牙耳机用（转述）",
    "jtbd": "买来的眼镜每次都能连上并正常工作",
    "pain": "配对失败、断连、换手机后失效",
    "frequency": "约 45 条提及，最多的一类",
    "intensity": "高：发生时产品不可用",
    "current_solution": "重置、返修、放弃",
    "payment_behavior": "有人因此表示不买下一代",
    "sampling": "公开评论约 185 条（英文约 130、中文约 55），2024-08 至 2026-12；无访谈；缺 Reddit、知乎、京东等；Best Buy 评论均带激励标记",
    "status": "partial",
    "scope": "公开评论中的已购用户，以小米和 Ray-Ban Meta 为主",
    "limitations": "应用商店评论区本身偏向这类抱怨，条数不能当比例",
    "evidence_refs": [
      {
        "id": "EVD-UR-ASMI",
        "version": 1
      },
      {
        "id": "EVD-UR-ASMETA",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-DURABILITY-SERVICE",
    "version": 1,
    "user_segment": "各品牌的已购用户",
    "scenario_refs": [],
    "raw_expression": "约 18 个月后失灵，第二副溅水后坏掉（转述）",
    "jtbd": "眼镜能用上几年，坏了能修",
    "pain": "铰链和鼻梁断裂、进水、保外维修贵",
    "frequency": "约 35 条提及",
    "intensity": "高：涉及重新购买",
    "current_solution": "重买，或不再买",
    "payment_behavior": "三例第一副坏后重买；保外检修报价 120 至 210 美元",
    "sampling": "公开评论约 185 条（英文约 130、中文约 55），2024-08 至 2026-12；无访谈；缺 Reddit、知乎、京东等；Best Buy 评论均带激励标记",
    "status": "partial",
    "scope": "公开评论中的已购用户",
    "limitations": "Trustpilot 偏向纠纷",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN-45285263",
        "version": 1
      },
      {
        "id": "EVD-UR-ASMI",
        "version": 1
      },
      {
        "id": "EVD-UR-TP",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-OWN-ASSISTANT",
    "version": 1,
    "user_segment": "技术人群为主的已购用户",
    "scenario_refs": [],
    "raw_expression": "硬件很好、软件没用，改从手机启动别的助手（转述）",
    "jtbd": "在眼镜上用自己选的助手和平台",
    "pain": "自带 AI 用得少；平台封闭",
    "frequency": "约 10 条提及",
    "intensity": "未知",
    "current_solution": "用手机上的助手",
    "payment_behavior": "无",
    "sampling": "公开评论约 185 条（英文约 130、中文约 55），2024-08 至 2026-12；无访谈；缺 Reddit、知乎、京东等；Best Buy 评论均带激励标记",
    "status": "pending",
    "scope": "公开评论中的已购用户",
    "limitations": "主要来自技术社区，代表性有限；也有满意自带 AI 的反例",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN-45142454",
        "version": 1
      },
      {
        "id": "EVD-UR-HN-45285736",
        "version": 1
      },
      {
        "id": "EVD-UR-ASMETA",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-GLANCE-AT-WORK",
    "version": 1,
    "user_segment": "演讲者、顾问、常开会的人",
    "scenario_refs": [],
    "raw_expression": "提词器是它的独到之处（转述）",
    "jtbd": "演讲或会议中不引人注意地看稿和要点",
    "pain": "应用断连；配镜贵且慢",
    "frequency": "约 9 条提及，全部来自 Even 用户",
    "intensity": "未知",
    "current_solution": "电脑、手机、手表",
    "payment_behavior": "已购买 599 美元的显示款",
    "sampling": "公开评论约 185 条（英文约 130、中文约 55），2024-08 至 2026-12；无访谈；缺 Reddit、知乎、京东等；Best Buy 评论均带激励标记",
    "status": "partial",
    "scope": "Even 用户",
    "limitations": "单一品牌",
    "evidence_refs": [
      {
        "id": "EVD-UR-ASG1",
        "version": 1
      },
      {
        "id": "EVD-UR-TP",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-ACCESSIBILITY",
    "version": 1,
    "user_segment": "盲人和低视力者",
    "scenario_refs": [],
    "raw_expression": "用它问面前有什么并免手持视频通话（转述）",
    "jtbd": "看不见时识别环境",
    "pain": "连接问题",
    "frequency": "约 7 条提及",
    "intensity": "高，但人群小",
    "current_solution": "人工协助服务、手机应用",
    "payment_behavior": "有人用它替换了原来的服务（第二手转述）",
    "sampling": "公开评论约 185 条（英文约 130、中文约 55），2024-08 至 2026-12；无访谈；缺 Reddit、知乎、京东等；Best Buy 评论均带激励标记",
    "status": "partial",
    "scope": "公开评论中的视障用户",
    "limitations": "条数很少，其中一条为第二手",
    "evidence_refs": [
      {
        "id": "EVD-UR-ASMETA",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  }
]
```

## opportunities 版本化记录

```json
[
  {
    "id": "OPP-CAMERA-COMPANION",
    "version": 2,
    "name": "运动相机用户的第二机位眼镜：与北岸现有相机和应用打通",
    "requirement_refs": [
      {
        "id": "REQ-HANDSFREE-CAPTURE",
        "version": 1
      },
      {
        "id": "REQ-FRAMING-PREVIEW",
        "version": 1
      },
      {
        "id": "REQ-OWN-ASSISTANT",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-OAKLEY-META-HSTN-VANGUARD",
        "version": 1
      },
      {
        "id": "PROD-RAY-BAN-META-GEN-3",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "现有拍摄型眼镜是封闭的独立设备：素材导入出错、不进用户已有的剪辑和运动平台，也不能与运动相机配合。只有同时做相机的公司能把眼镜做成同一套素材流程里的第一视角机位。",
    "scores": {
      "user_value": 3,
      "demand_intensity": null,
      "differentiation": 4,
      "technical_feasibility": 4,
      "business_value": 2,
      "market_space": 2
    },
    "score_basis": {
      "user_value": "解决后的收益是省去两套素材流程，属于便利性收益，不是刚需；约 15 条评论支持免手持拍摄这件事存在。",
      "differentiation": "眼镜同行都不做运动相机，Meta 的运动款只对接了个别平台；这一点对手短期内不容易跟。属于推导，没有用户证据证明买家看重它。",
      "technical_feasibility": "用公开在售的芯片方案加北岸已有的影像调校、防护结构和配套应用（任务书假设）；镜框工学和声学要外部补。",
      "business_value": "可行性分析后下调：账面毛利率可能达到 35%，但基准情景下收回投入需要约 15 万副，是首年可得量基准值的三倍；成本全部为假设。",
      "market_space": "受限于北岸自己的用户基数，首年约 2 万至 10 万副（市场细分阶段的推算）。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-UR-BBR",
        "version": 1
      },
      {
        "id": "EVD-UR-HN-49786248",
        "version": 1
      },
      {
        "id": "EVD-UR-HN-49827467",
        "version": 1
      },
      {
        "id": "EVD-OAKLEY-VAN-REV",
        "version": 1
      }
    ],
    "counterevidence_refs": [
      {
        "id": "EVD-UR-HN-49249966",
        "version": 1
      }
    ],
    "hard_gates": {
      "demand": "Unknown",
      "engineering": "Conditional",
      "business": "Unknown",
      "privacy_safety": "Conditional",
      "strategy_resources": "Conditional",
      "ip": "Unknown"
    },
    "falsifier": "访谈发现北岸的相机用户不想再多带一件设备，或认为眼镜拍的素材不值得进入他们的剪辑流程。",
    "next_validation": "访谈 8 至 12 位既有运动相机又买过拍摄型眼镜的用户，问素材后来怎么处理。",
    "status": "Shortlisted"
  },
  {
    "id": "OPP-SPORT-CAPTURE",
    "version": 1,
    "name": "独立的运动拍摄眼镜：比现有运动款拍得更稳、录得更久",
    "requirement_refs": [
      {
        "id": "REQ-HANDSFREE-CAPTURE",
        "version": 1
      },
      {
        "id": "REQ-FRAMING-PREVIEW",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-OAKLEY-META-HSTN-VANGUARD",
        "version": 1
      },
      {
        "id": "PROD-RAYNEO-V4",
        "version": 1
      },
      {
        "id": "PROD-XIAOMI-AI-GLASSES",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "独立评测指出现有运动款延时摄影抖动、单段时长受限、第三方对接少；但没有读到用户自己抱怨画质或防抖。",
    "scores": {
      "user_value": 3,
      "demand_intensity": null,
      "differentiation": 2,
      "technical_feasibility": 3,
      "business_value": 2,
      "market_space": 2
    },
    "score_basis": {
      "user_value": "与上一个机会相同的用途，收益是便利。",
      "differentiation": "差异只在画质和时长的程度上，且对手是 Oakley Meta；用户评论里没有人说运动相机或现有眼镜拍得不好。",
      "technical_feasibility": "影像是北岸强项（假设），但在 50 克左右的镜腿里做长时间录制受电池和散热限制，评测里各家都没做到。",
      "business_value": "要与不追求硬件利润的 Meta 正面比价，399 至 499 美元的价位下 35% 毛利率存疑。",
      "market_space": "年需求基准档约 89 万副、4 亿美元，三档相差 6 倍（市场细分阶段的推算）。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-OAKLEY-VAN-REV",
        "version": 1
      },
      {
        "id": "EVD-MI-GEEKPARK",
        "version": 1
      },
      {
        "id": "EVD-UR-BBR",
        "version": 1
      }
    ],
    "counterevidence_refs": [
      {
        "id": "EVD-UR-HN-49249966",
        "version": 1
      },
      {
        "id": "EVD-META-Q3",
        "version": 1
      }
    ],
    "hard_gates": {
      "demand": "Unknown",
      "engineering": "Conditional",
      "business": "Unknown",
      "privacy_safety": "Conditional",
      "strategy_resources": "Conditional",
      "ip": "Unknown"
    },
    "falsifier": "同条件对比拍摄显示 Oakley Meta 的防抖已接近主流运动相机，或运动用户访谈显示画质不是他们不用眼镜拍摄的原因。",
    "next_validation": "买一副 Oakley Meta Vanguard 和一台主流运动相机做同条件对比拍摄。",
    "status": "Evaluated"
  },
  {
    "id": "OPP-RELIABLE-GLASSES",
    "version": 1,
    "name": "不容易坏、坏了能修、每次都连得上的拍摄型眼镜",
    "requirement_refs": [
      {
        "id": "REQ-RELIABLE-CONNECTION",
        "version": 1
      },
      {
        "id": "REQ-DURABILITY-SERVICE",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-RAY-BAN-META-GEN-3",
        "version": 1
      },
      {
        "id": "PROD-XIAOMI-AI-GLASSES",
        "version": 1
      },
      {
        "id": "PROD-EVEN-G2",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "评论里提到最多的两类问题是连接失败和硬件故障加售后；拆机显示现有产品粘死、没有可更换零件。",
    "scores": {
      "user_value": 4,
      "demand_intensity": 4,
      "differentiation": 2,
      "technical_feasibility": 3,
      "business_value": null,
      "market_space": null
    },
    "score_basis": {
      "user_value": "故障发生时产品不可用，并导致重买或不再买。",
      "demand_intensity": "约 45 条和约 35 条，是提到最多的两类，且有重买和拒买两种行为；但采样渠道偏向故障抱怨。",
      "differentiation": "可靠性很难在购买前被感知，头部厂商也能通过更新改善；作为卖点不容易成立。",
      "technical_feasibility": "结构可靠性和防护是北岸在运动相机上的经验（假设）；连接稳定性取决于软件和芯片方案，北岸没有优势。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-UR-ASMI",
        "version": 1
      },
      {
        "id": "EVD-UR-ASMETA",
        "version": 1
      },
      {
        "id": "EVD-UR-TP",
        "version": 1
      },
      {
        "id": "EVD-UR-HN-45285263",
        "version": 1
      },
      {
        "id": "EVD-IFIXIT-HSTN",
        "version": 1
      }
    ],
    "counterevidence_refs": [],
    "hard_gates": {
      "demand": "Conditional",
      "engineering": "Conditional",
      "business": "Unknown",
      "privacy_safety": "Pass",
      "strategy_resources": "Conditional",
      "ip": "Unknown"
    },
    "falsifier": "补齐缺失渠道后，故障类抱怨的占比明显下降；或头部产品的新一代不再有这类集中抱怨。",
    "next_validation": "把“可维修、长保修”作为概念的一个属性去测试购买意愿，而不是单独立项。",
    "status": "Evaluated"
  },
  {
    "id": "OPP-AUDIO-FIRST",
    "version": 1,
    "name": "以开放式听音为主的运动眼镜",
    "requirement_refs": [
      {
        "id": "REQ-OPEN-EAR-AUDIO",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-RAY-BAN-META-GEN-3",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "听音是用户留下来一直用的功能，但 Meta 已推出 349 美元的无摄像头音频款和 249 美元起的自有品牌。",
    "scores": {
      "user_value": 3,
      "demand_intensity": 3,
      "differentiation": 1,
      "technical_feasibility": 2,
      "business_value": 1,
      "market_space": null
    },
    "score_basis": {
      "user_value": "不堵耳朵地听音乐和导航，有持续使用的行为证据。",
      "demand_intensity": "约 9 条，且是“为别的而买、最后留下来用这个”。",
      "differentiation": "头部已经用低价产品占住这个位置。",
      "technical_feasibility": "开放式声学是北岸的短板（任务书假设）。",
      "business_value": "249 美元起的价位下无法满足 35% 毛利率约束（推导）。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN-49249966",
        "version": 1
      },
      {
        "id": "EVD-UR-BBR",
        "version": 1
      },
      {
        "id": "EVD-UR-BILI-A",
        "version": 1
      }
    ],
    "counterevidence_refs": [
      {
        "id": "EVD-CONNECT26",
        "version": 1
      }
    ],
    "hard_gates": {
      "demand": "Conditional",
      "engineering": "Conditional",
      "business": "Fail",
      "privacy_safety": "Pass",
      "strategy_resources": "Fail",
      "ip": "Unknown"
    },
    "falsifier": "北岸获得成熟的声学合作方，且头部提高音频款价格。",
    "next_validation": "不推进；只把“听音要够用”作为其他概念的底线要求。",
    "status": "Rejected"
  },
  {
    "id": "OPP-OPEN-ASSISTANT",
    "version": 1,
    "name": "可以换用任意 AI 助手和第三方平台的开放眼镜",
    "requirement_refs": [
      {
        "id": "REQ-OWN-ASSISTANT",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-RAY-BAN-META-GEN-3",
        "version": 1
      },
      {
        "id": "PROD-EVEN-G2",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "有用户说自带的 AI 用得少、想换自己的助手，平台封闭；证据主要来自技术社区，也有满意自带 AI 的反例。",
    "scores": {
      "user_value": 2,
      "demand_intensity": null,
      "differentiation": 3,
      "technical_feasibility": 2,
      "business_value": null,
      "market_space": null
    },
    "score_basis": {
      "user_value": "对技术用户有价值，对普通用户的收益不清楚。",
      "differentiation": "头部产品是封闭平台；但开放本身不构成护城河。",
      "technical_feasibility": "北岸没有 AI 能力（假设），只能接入第三方模型，接入本身不难，体验调优难。"
    },
    "evidence_grade": "E1",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN-45142454",
        "version": 1
      },
      {
        "id": "EVD-UR-HN-45285736",
        "version": 1
      }
    ],
    "counterevidence_refs": [
      {
        "id": "EVD-UR-HN-44333821",
        "version": 1
      }
    ],
    "hard_gates": {
      "demand": "Unknown",
      "engineering": "Conditional",
      "business": "Unknown",
      "privacy_safety": "Conditional",
      "strategy_resources": "Conditional",
      "ip": "Unknown"
    },
    "falsifier": "非技术人群的访谈里没有人在意能否更换助手。",
    "next_validation": "作为概念的一个可选属性保留，不单独立项。",
    "status": "Hypothesized"
  }
]
```

## concepts 版本化记录

```json
[
  {
    "id": "CON-SOFTWARE-ONLY",
    "version": 1,
    "name": "概念一：只做软件的第二机位",
    "opportunity_refs": [
      {
        "id": "OPP-CAMERA-COMPANION",
        "version": 1
      }
    ],
    "requirement_refs": [
      {
        "id": "REQ-HANDSFREE-CAPTURE",
        "version": 1
      },
      {
        "id": "REQ-FRAMING-PREVIEW",
        "version": 1
      }
    ],
    "icp": "已拥有运动相机、每月至少拍一次骑行、跑步、滑雪等活动的人；首选北岸自己的相机用户",
    "jtbd": "把一次活动记录下来，事后能剪成愿意看、愿意发的视频",
    "value_proposition": "不换设备，把别家眼镜拍的素材自动和北岸相机的素材对齐成多机位",
    "form": "北岸应用里的一项功能，不做硬件",
    "core_features": [
      "导入其他品牌眼镜的视频",
      "按时间自动与相机素材对齐",
      "多机位时间线"
    ],
    "excluded_features": [
      "任何新硬件"
    ],
    "alternatives": [
      "只用运动相机加支架",
      "Oakley Meta 等现有运动款眼镜",
      "手机"
    ],
    "differentiation": "只有同时拥有相机素材流程的公司能做；但能触达的用户限于已有别家眼镜的人",
    "hypothesis_refs": [
      {
        "id": "HYP-D-SECOND-ANGLE",
        "version": 1
      },
      {
        "id": "HYP-D-FOOTAGE-USED",
        "version": 1
      },
      {
        "id": "HYP-U-AUTOSYNC",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-UR-BBR",
        "version": 1
      },
      {
        "id": "EVD-OAKLEY-VAN-REV",
        "version": 1
      },
      {
        "id": "EVD-BRIEF",
        "version": 1
      }
    ]
  },
  {
    "id": "CON-TURNKEY-SPORT",
    "version": 1,
    "name": "概念二：公版方案的运动第二机位眼镜",
    "opportunity_refs": [
      {
        "id": "OPP-CAMERA-COMPANION",
        "version": 1
      }
    ],
    "requirement_refs": [
      {
        "id": "REQ-HANDSFREE-CAPTURE",
        "version": 1
      },
      {
        "id": "REQ-FRAMING-PREVIEW",
        "version": 1
      }
    ],
    "icp": "已拥有运动相机、每月至少拍一次骑行、跑步、滑雪等活动的人；首选北岸自己的相机用户",
    "jtbd": "把一次活动记录下来，事后能剪成愿意看、愿意发的视频",
    "value_proposition": "给运动相机用户一个不用安装的第一视角机位，素材自动进同一个应用",
    "form": "拍摄型运动眼镜，无显示，不配镜；用代工厂现成方案",
    "core_features": [
      "防抖视频",
      "与北岸相机同时开始和停止录制",
      "素材自动进入北岸应用并对齐",
      "运动镜框与防汗防泼溅",
      "不可遮挡的拍摄指示灯",
      "够用的开放式扬声器和麦克风"
    ],
    "excluded_features": [
      "显示",
      "自研 AI 助手",
      "配镜",
      "支付与电商服务",
      "日常时尚款式",
      "订阅收费",
      "需要医疗器械注册的功能"
    ],
    "alternatives": [
      "只用运动相机加支架",
      "Oakley Meta 等现有运动款眼镜",
      "手机"
    ],
    "differentiation": "差异不在眼镜本身，而在它与北岸相机和应用是一套东西；单看眼镜对 Oakley Meta 没有优势",
    "hypothesis_refs": [
      {
        "id": "HYP-D-SECOND-ANGLE",
        "version": 1
      },
      {
        "id": "HYP-D-FOOTAGE-USED",
        "version": 1
      },
      {
        "id": "HYP-V-MARGIN",
        "version": 1
      },
      {
        "id": "HYP-F-SCHEDULE",
        "version": 1
      },
      {
        "id": "HYP-F-STABILIZATION",
        "version": 1
      },
      {
        "id": "HYP-U-AUTOSYNC",
        "version": 1
      },
      {
        "id": "HYP-P-INDICATOR",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-UR-BBR",
        "version": 1
      },
      {
        "id": "EVD-OAKLEY-VAN-REV",
        "version": 1
      },
      {
        "id": "EVD-BRIEF",
        "version": 1
      }
    ]
  },
  {
    "id": "CON-CUSTOM-SPORT",
    "version": 1,
    "name": "概念三：深度定制的运动眼镜",
    "opportunity_refs": [
      {
        "id": "OPP-CAMERA-COMPANION",
        "version": 1
      }
    ],
    "requirement_refs": [
      {
        "id": "REQ-HANDSFREE-CAPTURE",
        "version": 1
      },
      {
        "id": "REQ-FRAMING-PREVIEW",
        "version": 1
      }
    ],
    "icp": "已拥有运动相机、每月至少拍一次骑行、跑步、滑雪等活动的人；首选北岸自己的相机用户",
    "jtbd": "把一次活动记录下来，事后能剪成愿意看、愿意发的视频",
    "value_proposition": "更长的录制时间和更好的画质",
    "form": "自定义结构的拍摄型运动眼镜：可换电池、更大的传感器",
    "core_features": [
      "可换电池",
      "更大的传感器",
      "与相机深度同步"
    ],
    "excluded_features": [
      "显示",
      "自研 AI 助手",
      "配镜"
    ],
    "alternatives": [
      "只用运动相机加支架",
      "Oakley Meta 等现有运动款眼镜",
      "手机"
    ],
    "differentiation": "画质和时长上的程度差异；投入和周期可能超出管理层约束",
    "hypothesis_refs": [
      {
        "id": "HYP-D-SECOND-ANGLE",
        "version": 1
      },
      {
        "id": "HYP-V-MARGIN",
        "version": 1
      },
      {
        "id": "HYP-F-SCHEDULE",
        "version": 1
      },
      {
        "id": "HYP-F-STABILIZATION",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-UR-BBR",
        "version": 1
      },
      {
        "id": "EVD-OAKLEY-VAN-REV",
        "version": 1
      },
      {
        "id": "EVD-BRIEF",
        "version": 1
      }
    ]
  }
]
```

## hypotheses 版本化记录

```json
[
  {
    "id": "HYP-D-SECOND-ANGLE",
    "version": 1,
    "statement": "北岸的运动相机用户愿意多带一副眼镜当第二机位",
    "category": "desirability",
    "importance": 5,
    "uncertainty": 5,
    "concept_refs": [
      {
        "id": "CON-SOFTWARE-ONLY",
        "version": 1
      },
      {
        "id": "CON-TURNKEY-SPORT",
        "version": 1
      },
      {
        "id": "CON-CUSTOM-SPORT",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-UR-BBR",
        "version": 1
      },
      {
        "id": "EVD-UR-HN-49786248",
        "version": 1
      }
    ],
    "success_criteria": "10 位符合条件的受访者中至少 6 位在最近三个月内有过想要第二机位而没拍成的具体经历",
    "failure_criteria": "10 位中不超过 3 位有这样的经历，或多数明确表示不想多带设备",
    "experiment_refs": [],
    "status": "pending"
  },
  {
    "id": "HYP-D-FOOTAGE-USED",
    "version": 1,
    "statement": "眼镜拍的素材会被用户剪进成片",
    "category": "desirability",
    "importance": 5,
    "uncertainty": 4,
    "concept_refs": [
      {
        "id": "CON-SOFTWARE-ONLY",
        "version": 1
      },
      {
        "id": "CON-TURNKEY-SPORT",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-UR-ASMI",
        "version": 1
      }
    ],
    "success_criteria": "概念一上线后 8 周内，导入过眼镜素材的用户里至少 40% 导出了含眼镜素材的成片",
    "failure_criteria": "不足 15%",
    "experiment_refs": [],
    "status": "pending"
  },
  {
    "id": "HYP-V-MARGIN",
    "version": 1,
    "statement": "售价不高于 399 美元时，概念二的硬件毛利率不低于 35%",
    "category": "viability",
    "importance": 5,
    "uncertainty": 5,
    "concept_refs": [
      {
        "id": "CON-TURNKEY-SPORT",
        "version": 1
      },
      {
        "id": "CON-CUSTOM-SPORT",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-OAKLEY-HSTN-REV",
        "version": 1
      },
      {
        "id": "EVD-META-Q3",
        "version": 1
      }
    ],
    "success_criteria": "两家代工厂的含模具报价在 5 万副规模下，推算毛利率均不低于 35%",
    "failure_criteria": "两家报价推算的毛利率均低于 25%",
    "experiment_refs": [],
    "status": "pending"
  },
  {
    "id": "HYP-F-SCHEDULE",
    "version": 1,
    "statement": "用现成方案加北岸调校，能在 15 个月、6000 万元内上市",
    "category": "feasibility",
    "importance": 4,
    "uncertainty": 4,
    "concept_refs": [
      {
        "id": "CON-TURNKEY-SPORT",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-BRIEF",
        "version": 1
      }
    ],
    "success_criteria": "代工厂给出的排期不超过 12 个月（留 3 个月余量），研发加模具报价不超过 4500 万元",
    "failure_criteria": "排期超过 15 个月或报价超过 6000 万元",
    "experiment_refs": [],
    "status": "pending"
  },
  {
    "id": "HYP-F-STABILIZATION",
    "version": 1,
    "statement": "眼镜的防抖能达到进成片的水平",
    "category": "feasibility",
    "importance": 4,
    "uncertainty": 3,
    "concept_refs": [
      {
        "id": "CON-TURNKEY-SPORT",
        "version": 1
      },
      {
        "id": "CON-CUSTOM-SPORT",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-OAKLEY-VAN-REV",
        "version": 1
      },
      {
        "id": "EVD-MI-GEEKPARK",
        "version": 1
      }
    ],
    "success_criteria": "同条件骑行对比拍摄中，5 位北岸用户里至少 4 位认为现有运动款眼镜的画面可以与相机画面剪在一起",
    "failure_criteria": "5 位中不超过 1 位认为可以",
    "experiment_refs": [],
    "status": "pending"
  },
  {
    "id": "HYP-U-AUTOSYNC",
    "version": 1,
    "statement": "相机与眼镜的同步录制和自动对齐不需要用户手动操作",
    "category": "usability",
    "importance": 3,
    "uncertainty": 3,
    "concept_refs": [
      {
        "id": "CON-SOFTWARE-ONLY",
        "version": 1
      },
      {
        "id": "CON-TURNKEY-SPORT",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-UR-ASMI",
        "version": 1
      }
    ],
    "success_criteria": "可用性测试中 8 位用户里至少 6 位不看说明完成一次多机位成片",
    "failure_criteria": "8 位中不超过 3 位完成",
    "experiment_refs": [],
    "status": "pending"
  },
  {
    "id": "HYP-P-INDICATOR",
    "version": 1,
    "statement": "不可遮挡指示灯的设计能满足主要市场的规则并被旁人接受",
    "category": "privacy",
    "importance": 4,
    "uncertainty": 3,
    "concept_refs": [
      {
        "id": "CON-TURNKEY-SPORT",
        "version": 1
      },
      {
        "id": "CON-CUSTOM-SPORT",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-NY-COURTS",
        "version": 1
      },
      {
        "id": "EVD-US-STATES",
        "version": 1
      },
      {
        "id": "EVD-US-CAVETO",
        "version": 1
      }
    ],
    "success_criteria": "法务确认设计满足美国已生效的州级规则和中国个人信息保护法的要求",
    "failure_criteria": "任何一个首发市场存在该设计无法满足的强制规定",
    "experiment_refs": [],
    "status": "pending"
  }
]
```

## 来源

- EVD-BRIEF@1: 任务书：AI 智能眼镜，要不要进入（虚构公司画像与约束） — showcase 任务书；evidence/originals/brief.md；定位 全文；采集 2026-12-04T00:00:00Z；同源组 showcase-brief；摘录：我方画像与管理层约束均为假设

- EVD-EL-7M@1: Meta & EssilorLuxottica Sold 7 Million Smart Glasses in 2025 — UploadVR；https://uploadvr.com/meta-essilorluxottica-sold-7-million-smart-glasses-in-2025/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 essilorluxottica-fy2025；摘录：2025 年售出超过 700 万副 Ray-Ban 与 Oakley 智能眼镜，是 2024 年的三倍多；2023-10 至 2025-02 累计 200 万副

- EVD-EL-7M-NZ@1: Optical giant records double-digit growth — NZ Optics；https://nzoptics.co.nz/live-articles/optical-giant-records-double-digit-growth/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 essilorluxottica-fy2025；摘录：表述为 700 万副 Ray-Ban Meta；集团 2025 年收入 285 亿欧元

- EVD-EL-Q2@1: AI Smart Glasses and Myopia Management Portfolio Drive Q2 and First Half Revenue Growth for EssilorLuxottica — Vision Monday；https://www.visionmonday.com/latest-news/article/ai-smart-glasses-and-myopia-management-portfolio-drive-q2-and-first-half-revenue-growth-for-essilorluxottica-1/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 essilorluxottica-2026；摘录：二季度穿戴业务销售接近翻倍；下半年在意大利开始生产穿戴产品

- EVD-EL-Q3@1: EssilorLuxottica Third Quarter Revenue Rises With Strong Growth in Myopia Management and Wearables — Vision Monday；https://www.visionmonday.com/eyecare/article/essilorluxottica-third-quarter-revenue-rises-with-strong-growth-in-myopia-management-and-wearables/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 essilorluxottica-2026；摘录：三季度穿戴收入增长 20%；前九个月穿戴收入 12.61 亿欧元，含 AI 眼镜与 Nuance Audio

- EVD-META-Q2@1: Meta Q2 2026 Prepared Remarks — Meta；https://s21.q4cdn.com/399680738/files/doc_financials/2026/q2/META-Q2-2026-Prepared-Remarks.pdf；定位 正文；采集 2026-12-04T00:00:00Z；同源组 meta-ir；摘录：Reality Labs 收入 4.31 亿美元，增长来自 AI 眼镜，被 Quest 下滑部分抵消

- EVD-META-Q3@1: Meta Reports Third Quarter 2026 Results — Meta；https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/default.aspx；定位 正文；采集 2026-12-04T00:00:00Z；同源组 meta-ir；摘录：Reality Labs 收入 4.43 亿美元，经营亏损 41.29 亿美元；2026 年亏损预期 180 亿至 190 亿美元

- EVD-ROKID-CEO@1: Rokid 负责人访谈 — 上海证券报；https://paper.cnstock.com/html/2026-03/19/content_2190025.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 rokid-statements；摘录：2026 年目标 50 万至 100 万台；企业与个人客户约 3 比 1；眼镜 40 到 50 克，电池限制一切

- EVD-ROKID-300K@1: Rokid 负责人谈 2025 年销量与 2026 年目标 — 钛媒体；https://www.tmtpost.com/8051717.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 rokid-statements；摘录：2025 年全球销量超过 30 万台；2026 年目标 100 万台

- EVD-EVEN-TC@1: Smart glasses maker Even Realities hits $1B valuation with $150M funding — TechCrunch；https://techcrunch.com/2026/07/06/smart-glasses-maker-even-realities-hits-1b-valuation-with-150m-funding-led-by-meituan-tencent/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-even-tc；摘录：融资 1.5 亿美元，估值 10 亿美元；售出超过 1 万副；负责人称已盈利

- EVD-RAYNEO-D11@1: 雷鸟创新双 11 战报 — 快科技；https://news.mydrivers.com/1/1165/1165547.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 rayneo-statements；摘录：三平台销售额超 1 亿元；累计出货超 100 万台；覆盖 40 多个国家

- EVD-CN-SUBSIDY@1: 商办流通函〔2025〕469号 — 中国政府网；https://www.gov.cn/zhengce/zhengceku/202512/content_7053369.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-cn-subsidy；摘录：智能眼镜纳入购新补贴：单价不超过 6000 元，按 15% 补贴，每件不超过 500 元

- EVD-CN-PIPL@1: 中华人民共和国个人信息保护法 — 国家网信办；https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm；定位 第 26、28、29 条；采集 2026-12-04T00:00:00Z；同源组 cn-pipl；摘录：生物识别属敏感个人信息，需单独同意；公共场所图像采集限于公共安全目的

- EVD-CN-NORULE@1: 穿戴设备偷拍治理报道 — 科技日报（新华网转载）；https://www.news.cn/20260626/32a8525fe6a04dff8b376a71bdcea3ef/c.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-cn-norule；摘录：目前没有针对穿戴设备拍摄指示灯的统一强制规定（专家观点）

- EVD-US-TARIFF@1: IEEPA Tariffs Terminated; Replacement Section 122 Tariffs Take Effect — Covington；https://www.cov.com/en/news-and-insights/insights/2026/02/ieepa-tariffs-terminated-replacement-section-122-tariffs-take-effect；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-us-tariff；摘录：最高法院 2026-02-20 裁定 IEEPA 不授权关税；10% 的 122 条款关税自 2026-02-24 至 2026-07-24

- EVD-EL-PRICE@1: EssilorLuxottica adjusts strategy amid US tariffs — Investing.com；https://ng.investing.com/news/stock-market-news/essilorluxottica-adjusts-strategy-amid-us-tariffs-boosts-meta-smartglass-outlook-93CH-2029198；定位 正文；采集 2026-12-04T00:00:00Z；同源组 essilorluxottica-2025；摘录：因关税把美国售价上调中个位数

- EVD-US-STATES@1: Privacy Concerns About Smart Glasses Catch Legislators' Eyes — LexisNexis State Net；https://www.lexisnexis.com/community/insights/legal/capitol-journal/b/state-net/posts/privacy-concerns-about-smart-glasses-catch-legislators-eyes；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-us-states；摘录：2026 年至少 10 个州审议智能眼镜法案；犹他州学校相关法案已通过

- EVD-US-CAVETO@1: Newsom vetoes smart glasses privacy bill — Fortune；https://fortune.com/2026/10/27/gavin-newsom-smart-glasses-privacy-bill-veto/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-us-caveto；摘录：加州 SB 1130 于 2026 年 9 月被否决；路易斯安那州通过拍摄告知法

- EVD-NY-COURTS@1: New York courthouse ban on recording eyewear — The Next Web；https://thenextweb.com/news/smart-glasses-privacy-new-york-courthouse-ban-meta-recording-light；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-ny-courts；摘录：纽约州 1240 家法院自 2026-07-20 起禁止可拍摄眼镜；Meta 让指示灯被遮挡时相机停用

- EVD-UK-COURTS@1: England and Wales ban Meta glasses from courtrooms — Engadget；https://engadget.com/2234606/england-and-wales-ban-meta-glasses-from-courtrooms；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-uk-courts；摘录：英格兰和威尔士法院建筑内禁止使用 Meta 眼镜

- EVD-GOERTEK-H1@1: 歌尔股份 2026 年半年报 — 界面新闻；https://m.jiemian.com/article/14960903.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-goertek-h1；摘录：上半年收入 400.5 亿元；智能硬件 198.9 亿元，毛利率 13.61%；AI 眼镜未单列

- EVD-BES-H1@1: 恒玄科技 2026 年半年报要点 — 格隆汇；https://m.gelonghui.com/news/5319475；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-bes-h1；摘录：上半年收入 13.51 亿元，同比降 30.29%，净利润 1.71 亿元；新增雷鸟、Rokid 客户

- EVD-DOCTOR-IR@1: 博士眼镜投资者关系记录 — 同花顺；https://news.10jqka.com.cn/20260901/c679466225.shtml；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-doctor-ir；摘录：合作方含阿里、雷鸟、Xreal、小米；2 家智能眼镜门店、160 多个专柜；配镜收入规模和占比极小

- EVD-HUMANE@1: Humane's AI Pin is dead — TechCrunch；https://techcrunch.com/2025/02/18/humanes-ai-pin-is-dead/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-humane；摘录：资产以 1.16 亿美元售予惠普；2025-02-28 停止服务

- EVD-ENVISION@1: Envision glasses shut down — The National；https://www.thenationalnews.com/future/technology/2026/10/06/envision-glasses-shut-down/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-envision；摘录：若找不到合作方，年底停止开发，原因是来自苹果和 Meta 的竞争

- EVD-APPLE-RPT@1: Apple smart glasses hinge on Siri — MacRumors（转述 Bloomberg）；https://www.macrumors.com/2026/11/15/apple-smart-glasses-hinge-on-siri；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-apple-rpt；摘录：据报道 2027 年 6 月发布、年底出货，无显示，仅支持 iPhone；非官方信息

- EVD-AXR-PRE@1: Google and Samsung's smart glasses are here — Android Central；https://www.androidcentral.com/wearables/google-and-samsungs-smart-glasses-are-here-and-theyre-cheaper-than-metas；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-axr-pre；摘录：2026-11-12 开始预订，12-10 开售；Warby Parker 版 395 美元起

- EVD-CONNECT26@1: Everything announced at Meta Connect 2026 — Engadget；https://engadget.com/2267230/everything-announced-at-meta-connect-2026；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-connect26；摘录：Meta 自有品牌 249 美元起；Ray-Ban Meta 第三代 449 美元起；无摄像头音频款 349 美元起；显示款 799 美元

- EVD-GOPRO-FY25@1: GoPro Announces Fourth Quarter and 2025 Results — GoPro；https://investor.gopro.com/press-releases/press-release-details/2026/GoPro-Announces-Fourth-Quarter-and-2025-Results/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 gopro-ir；摘录：2025 年相机终端销量约 200 万台，同比降 20%；全年收入 6.52 亿美元

- EVD-INSTA-FY25@1: 影石创新(688775)：加大投入提升竞争力 期待新品上市 — 格隆汇（券商研报转述年报）；https://m.gelonghui.com/news/5226235；定位 正文；采集 2026-12-04T00:00:00Z；同源组 insta360-fy2025；摘录：2025 年营业收入 97.41 亿元；消费级智能影像设备销量 392.51 万台，均价 2169.49 元，毛利率 44.87%

- EVD-OIA-2026@1: 2026 Outdoor Participation Trends Report: Executive Summary — Outdoor Industry Association；https://oia.outdoorindustry.org/2026-participation-trends-report-summary；定位 正文；采集 2026-12-04T00:00:00Z；同源组 oia-2026；摘录：2025 年美国户外活动参与者 1.832 亿人，占 6 岁以上人口 59%

- EVD-OAKLEY-HSTN-REV@1: Oakley Meta glasses review: A familiar formula with some upgrades — Engadget；https://www.engadget.com/wearables/oakley-meta-glasses-review-a-familiar-formula-with-some-upgrades-120026844.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-oakley-hstn-rev；摘录：HSTN 399 美元起；实测连续听音乐略超 5 小时；镜框偏厚，充电盒大

- EVD-OAKLEY-VAN-REV@1: Oakley Meta Vanguard review: Sporty to a fault — Engadget；https://www.engadget.com/wearables/oakley-meta-vanguard-review-sporty-to-a-fault-183000829.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-oakley-van-rev；摘录：Vanguard 499 美元；不支持配镜；实测音频略超 6 小时；延时摄影画面抖动；第三方对接少

- EVD-META-NEWS-G3@1: Introducing Ray-Ban Meta Audio Glasses, New Styles, Plus Muse — Meta Newsroom；https://about.fb.com/news/2026/09/introducing-ray-ban-meta-audio-glasses-new-styles-plus-muse/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 meta-newsroom；摘录：第三代 449 美元起；1200 万像素、3K 视频；续航最长 9 小时；视觉问答、实时翻译、可自定义按键

- EVD-ENG-G3-REV@1: Ray-Ban Meta Gen 3 review — Engadget；https://engadget.com/2322827/ray-ban-meta-gen-3-review；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-eng-g3-rev；摘录：评分 7.3；实测连续音频约 6 小时；升级幅度小而价格高；非经典款贵 80 美元；第二代现价 349 美元

- EVD-DT-G3@1: Ray-Ban Meta Gen 3 vs Gen 2 — Digital Trends；https://www.digitaltrends.com/cool-tech/ray-ban-meta-gen-3-vs-gen-2-its-better-but-i-wouldnt-rush-to-upgrade/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-dt-g3；摘录：第三代约 51.5 克、32GB；第二代用骁龙 AR1 Gen 1，宣称 8 小时而实际 4 到 5 小时；第二代发售价 379 美元

- EVD-VM-CONNECT@1: EssilorLuxottica, Meta Expand Ray-Ban Smart Eyewear Portfolio — Vision Monday；https://www.visionmonday.com/business/article/essilorluxottica-meta-expand-ray-ban-smart-eyewear-portfolio-unveil-audio-only-ai-glasses-at-meta-connect-2/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 essilorluxottica-2026；摘录：渠道含 Ray-Ban 门店与官网、Meta 官网、依视路陆逊梯卡零售与批发；配镜度数范围不受限

- EVD-UVR-SUB@1: Meta One Premium subscription now required for longer access to glasses features — UploadVR；https://uploadvr.com/meta-one-premium-subscription-now-required-for-longer-access-to-glasses-features；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-uvr-sub；摘录：对话聚焦功能免费 3 小时，订阅后 15 小时

- EVD-TC-SUB@1: Meta expands subscription push with new AI-focused plans — TechCrunch；https://techcrunch.com/2026/09/15/meta-expands-subscription-push-with-new-ai-focused-plans/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-tc-sub；摘录：Meta One Premium 每月 19.99 美元，Core 每月 7.99 美元

- EVD-META-BATT@1: How Meta built ultra-narrow batteries for AI glasses — Meta Engineering；https://engineering.fb.com/2026/06/23/production-engineering/how-meta-built-ultra-narrow-batteries-for-ai-glasses-meta-tech-podcast；定位 正文；采集 2026-12-04T00:00:00Z；同源组 meta-engineering；摘录：电芯容量：第一代 160 毫安时，第二代 210，显示款 248；钢壳电芯最窄 7 毫米

- EVD-AC-OAKLEY@1: Oakley Meta Vanguard vs Oakley Meta HSTN — Android Central；https://www.androidcentral.com/wearables/oakley-meta-vanguard-vs-oakley-meta-hstn；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-ac-oakley；摘录：HSTN 53 克、IPX4；Vanguard 66 克、IP67；均为 1200 万像素超广角、3K30；HSTN 2025 年 7 月上市，Vanguard 2025-10-21

- EVD-IFIXIT-HSTN@1: Oakley x Meta HSTN Smartglasses Teardown — iFixit；https://www.ifixit.com/News/112649/oakley-x-meta-hstn-smartglasses-teardown-cool-shades-tough-fix；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-ifixit-hstn；摘录：高通 AR1 Gen 1、32GB 闪存、852 毫瓦时金属壳电池、焊死的扬声器；无可更换零件；未给成本

- EVD-IFIXIT-DISP@1: Meta Ray-Ban Display teardown — iFixit；https://www.ifixit.com/News/113543/theres-groundbreaking-waveguide-tech-inside-metas-800-ar-glasses-but-dont-count-on-fixing-them；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-ifixit-disp；摘录：LCoS 微显示加几何反射光波导；960 毫瓦时；2GB 加 32GB；拆机作者推测亏本销售，未给数字

- EVD-ENG-DISP@1: Meta Ray-Ban Display review — Engadget；https://www.engadget.com/wearables/meta-ray-ban-display-review-chunky-frames-with-impressive-abilities-193127070.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-eng-disp；摘录：69 克；消息、步行导航、实时字幕与翻译、取景器；轻度使用约 7 小时；镜框厚重

- EVD-UVR-DISP@1: Meta Ray-Ban Display review — UploadVR；https://uploadvr.com/meta-ray-ban-display-review；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-uvr-disp；摘录：单目全彩 600×600、20 度视场、峰值 5000 尼特；宣称混合使用 6 小时；导航覆盖 28 城

- EVD-AC-DISP@1: Meta Ray-Ban Display one-year review — Android Central；https://www.androidcentral.com/wearables/meta-ray-ban-display-review；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-ac-disp；摘录：显示清晰、腕带手势准确；厚重、续航受限、可做的事不够多；26 个第三方应用

- EVD-UVR-RX@1: Meta Ray-Ban Display prescription support — UploadVR；https://uploadvr.com/meta-ray-ban-display-glasses-prescription-support；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-uvr-rx；摘录：配镜加 200 美元，度数 -4 到 +4，单光，购买时贴合，交付 5 到 8 周

- EVD-EVEN-PAGE@1: Even G2 product page — Even Realities；https://www.evenrealities.com/smart-glasses；定位 正文；采集 2026-12-04T00:00:00Z；同源组 even-realities-site；摘录：36 克；绿色微型 LED 双目光波导，640×350，27.5 度；四麦克风、无扬声器、无摄像头；宣称续航 2 天；IP65；翻译 35 种语言

- EVD-TC-EVEN@1: Smart glasses without a camera — TechCrunch；https://techcrunch.com/2026/07/11/smart-glasses-without-a-camera-even-realities-bets-productivity-beats-recording-everyone/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-tc-even；摘录：G2 599 美元，R1 指环 249 美元；35 克；支持第三方应用

- EVD-ENG-G2@1: Even Realities G2 first look — Engadget；https://www.engadget.com/mobile/even-realities-g2-first-look-this-years-best-looking-new-smart-glasses-still-need-work-151500132.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-eng-g2；摘录：2025-11-12 发布；外观接近普通眼镜；软件仍需打磨；写作 IP67

- EVD-MS-G2@1: Even Realities G2s are my new daily smartglasses — MobileSyrup；https://mobilesyrup.com/2026/10/19/even-realities-g2s-are-my-new-daily-smartglasses-the-r1-ring-is-clutch/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-ms-g2；摘录：日常佩戴可行；配对与通知不稳定；语音识别和导航地址有错

- EVD-MI-DONEWS@1: 小米 AI 眼镜规格与价格 — DoNews；https://www.donews.com/news/detail/4/6453015.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 xiaomi-launch；摘录：1999 / 2699 / 2999 元；40 克；1200 万像素、2K30；AR1 加恒玄 2700；263 毫安时；宣称典型续航 8.6 小时；约 400 家门店可配镜

- EVD-MI-GEEKPARK@1: 小米 AI 眼镜体验 — 极客公园（凤凰网转载）；https://tech.ifeng.com/c/8kWaoxbHhtQ；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-mi-geekpark；摘录：IMX681 传感器；无线直播约 30 到 40 分钟；防抖弱于 Ray-Ban Meta；镜片合作方明月

- EVD-MI-LEITECH@1: 小米 AI 眼镜评测 — 雷科技（澎湃转载）；https://m.thepaper.cn/newsDetail_forward_31057295；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-mi-leitech；摘录：重度使用约 3 小时剩 40%；镜腿偏厚；充电盒不能给眼镜充电；电致变色版不能配镜

- EVD-MI-TEARDOWN@1: 小米 AI 眼镜拆解（节选） — AR圈（OFweek 转载）；https://mp.ofweek.com/wearable/a656714301677；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-mi-teardown；摘录：AR1 Gen1、恒玄 BES2700H、江波龙 ePOP 4GB+32GB、歌尔五麦克风阵列；钛合金铰链

- EVD-MI-36KR@1: 小米 AI 眼镜销量与退货的媒体报道 — 36氪（转载）；https://www.36kr.com/p/3453538496239746；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-mi-36kr；摘录：媒体称京东 5 天过万、15 天约 8 万；40% 退货率的说法无方法说明，未经核实

- EVD-ROKID2-TMT@1: Rokid Glasses 2 发布 — 钛媒体；https://www.tmtpost.com/8183616.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 rokid-launch；摘录：3699 / 3849 元，补贴后 3199 / 3349 元；263 毫安时；会议纪要、89 种语言通话翻译、提词、导航、支付

- EVD-ROKID2-IFANR@1: Rokid Glasses 2 上手 — 爱范儿；https://www.ifanr.com/1686154；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-rokid2-ifanr；摘录：佩戴更舒适；逆光拍摄改善；4K 仅竖拍 30 帧；多项功能待后续升级；鼻梁处光学仍偏厚；左侧有拍摄状态灯

- EVD-ROKID2-VR@1: Rokid Glasses 2 规格 — VR陀螺（搜狐转载）；https://m.sohu.com/a/1093852339_549351；定位 正文；采集 2026-12-04T00:00:00Z；同源组 rokid-launch；摘录：单绿色微型 LED 光波导，25 度视场，最高 1500 尼特；1200 万像素，4K30

- EVD-ROKID2-PAGE@1: Rokid Glasses 2 产品页 — Rokid；https://www.rokid.com/products/glasses-2；定位 正文；采集 2026-12-04T00:00:00Z；同源组 rokid-site；摘录：IPX4；磁吸近视镜框；四麦克风加骨传导麦克风

- EVD-QW-N1@1: 千问 AI 眼镜 N1 / N1 Pro 发布 — IT之家（凤凰网转载）；https://tech.ifeng.com/c/8xBsVWEHpBm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 qianwen-launch；摘录：N1 标准版 2899 元，活动价 2218 元；N1 Pro 3399 元

- EVD-QW-ZDX@1: 千问 N1 Pro 体验 — 智东西（凤凰网转载）；https://tech.ifeng.com/c/8xC8SNR1tXp；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-qw-zdx；摘录：5000 万像素、4K 视频；AR1 加 BES2800 加 HX6538；可换镜腿电池；虹膜支付与眼控；实况照片抓拍时机不准

- EVD-QW-HUXIU@1: 千问眼镜评论 — 虎嗅（凤凰网转载）；https://tech.ifeng.com/c/8xFVzqyTVOs；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-qw-huxiu；摘录：约 40 克；仍像手机的延伸；跨服务任务能力未被验证；2026 年 4 月经升级接入淘宝闪购与支付宝

- EVD-QW-YICAI@1: 千问眼镜定位 — 第一财经；https://www.yicai.com/news/103391908.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 qianwen-launch；摘录：负责人称目标是成为每个人的个人智能体

- EVD-QW-STORES@1: 夸克 AI 眼镜发布 — 凤凰科技；https://tech.ifeng.com/c/8ochfFpfxXI；定位 正文；采集 2026-12-04T00:00:00Z；同源组 qianwen-launch；摘录：82 个城市 604 家线下门店可验配

- EVD-RN-V4-36KR@1: 雷鸟 V4 发布 — 36氪；https://www.36kr.com/p/3828851140350592；定位 正文；采集 2026-12-04T00:00:00Z；同源组 rayneo-launch；摘录：2026-05-27 发布；2199 元起，补贴后 1869.15 元

- EVD-RN-V4-VR@1: 雷鸟 V4 评测 — VR陀螺（网易转载）；https://c.m.163.com/news/a/KV2RSHQ80526LS4I.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-rn-v4-vr；摘录：38 克、IP67；2.5K 视频单段最长 3 分钟；宣称听歌 11.5 小时；实测混合使用 8 小时从 100% 到 20%；唤醒 0.21 秒；AI 回答浅且偶有错误

- EVD-RN-V4-HUXIU@1: 雷鸟 V4 体验 — 爱范儿（虎嗅转载）；https://www.huxiu.com/article/4863808.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-rn-v4-huxiu；摘录：充电盒另售 199 元；音量约为 AirPods 4 的七成

- EVD-UR-TP@1: Even Realities 用户评价 — Trustpilot；https://www.trustpilot.com/review/www.evenrealities.com；定位 正文；采集 2026-12-04T00:00:00Z；同源组 trustpilot-even；摘录：约 42 条，2026-08 至 2026-11：鼻梁约七个月断裂、保外维修报价 190 美元；顾问称 G2 工作中有用；字幕对助听器用户有延迟（转述）

- EVD-UR-BBD@1: Meta Ray-Ban Display 用户评价 — Best Buy；https://www.bestbuy.com/site/reviews/meta-ray-ban-display-neural-band--ai-glasses-with-in-lens-display-shiny-frame-large-band-size-1-sand/6649222；定位 正文；采集 2026-12-04T00:00:00Z；同源组 bestbuy；摘录：均带激励标记：有人几分钟内感到刺痛；有人盛赞腕带与屏幕；有人因蓝牙干扰无法用于演出录制（转述）

- EVD-UR-BBR@1: Ray-Ban Meta 第二代用户评价 — Best Buy；https://www.bestbuy.com/site/reviews/ray-ban-meta-wayfarer-gen-2-glasses-with-meta-ai-audio-photo-video-compatibility-transitions-grey-lenses-matte-black/6642600；定位 正文；采集 2026-12-04T00:00:00Z；同源组 bestbuy；摘录：均带激励标记：骑车和训犬时不用掏手机；为拍摄而买、后来最看重边听音乐边听到车流；拍摄灯引人侧目；Oakley Meta 因鼻梁受压退货（转述）

- EVD-UR-ASMI@1: 小米眼镜应用评论 — App Store 中国区；https://apps.apple.com/cn/app/id1620816862；定位 正文；采集 2026-12-04T00:00:00Z；同源组 appstore-cn；摘录：51 条，2025-09 至 2026-11：间歇性连不上；铰链七八个月断裂；构图全凭运气、想要实时取景；没有大陆手机号不能用；同传跟不上（转述）

- EVD-UR-ASMETA@1: Meta AI 应用评论（与眼镜有关的 13 条） — App Store 美区；https://apps.apple.com/us/app/id1558240027；定位 正文；采集 2026-12-04T00:00:00Z；同源组 appstore-us；摘录：换手机后只能当蓝牙耳机；每次更新后麦克风变差；全盲用户用它识别环境并视频通话；想把按键改成别的助手（转述）

- EVD-UR-ASG1@1: Even G1 应用评论 — App Store 美区；https://apps.apple.com/us/app/id6499140518；定位 正文；采集 2026-12-04T00:00:00Z；同源组 appstore-us；摘录：40 条：提词器是独到之处；G2 换新应用后 G1 用户觉得被抛下；早期用户抱怨翻译要另外付费（转述）

- EVD-UR-HN-45285263@1: Hacker News 机主评论 45285263 — Hacker News；https://news.ycombinator.com/item?id=45285263；定位 正文；采集 2026-12-04T00:00:00Z；同源组 hackernews；摘录：2023 年买的第一副约 18 个月后失灵，第二副溅水后坏掉，耐用性改善前不买第三副（转述）

- EVD-UR-HN-49786248@1: Hacker News 机主评论 49786248 — Hacker News；https://news.ycombinator.com/item?id=49786248；定位 正文；采集 2026-12-04T00:00:00Z；同源组 hackernews；摘录：滑翔机飞行员因飞机上不许装相机而用眼镜拍摄，用素材复盘；只在飞行时戴（转述）

- EVD-UR-HN-49249966@1: Hacker News 机主评论 49249966 — Hacker News；https://news.ycombinator.com/item?id=49249966；定位 正文；采集 2026-12-04T00:00:00Z；同源组 hackernews；摘录：扬声器才是离不开的功能，散步做饭时用；因为怕被人看而从不戴出门（转述）

- EVD-UR-HN-45142454@1: Hacker News 机主评论 45142454 — Hacker News；https://news.ycombinator.com/item?id=45142454；定位 正文；采集 2026-12-04T00:00:00Z；同源组 hackernews；摘录：硬件很好、软件没用，改从手机启动别的助手（转述）

- EVD-UR-HN-50341953@1: Hacker News 机主评论 50341953 — Hacker News；https://news.ycombinator.com/item?id=50341953；定位 正文；采集 2026-12-04T00:00:00Z；同源组 hackernews；摘录：在公共场合出声说话别扭，很少用 AI（转述）

- EVD-UR-HN-45978025@1: Hacker News 机主评论 45978025 — Hacker News；https://news.ycombinator.com/item?id=45978025；定位 正文；采集 2026-12-04T00:00:00Z；同源组 hackernews；摘录：Even G1 的麦克风让实时翻译在安静房间里也勉强（转述）

- EVD-UR-HN-49827467@1: Hacker News 机主评论 49827467 — Hacker News；https://news.ycombinator.com/item?id=49827467；定位 正文；采集 2026-12-04T00:00:00Z；同源组 hackernews；摘录：Oakley Meta 支持 Spotify 和 Garmin，不支持另外几家音乐和运动平台（转述）

- EVD-UR-HN-45285736@1: Hacker News 机主评论 45285736 — Hacker News；https://news.ycombinator.com/item?id=45285736；定位 正文；采集 2026-12-04T00:00:00Z；同源组 hackernews；摘录：没有开放接口；因为平台封闭不会升级到显示款（转述）

- EVD-UR-HN-44329881@1: Hacker News 机主评论 44329881 — Hacker News；https://news.ycombinator.com/item?id=44329881；定位 正文；采集 2026-12-04T00:00:00Z；同源组 hackernews；摘录：2023 年买的到 2025 年年中仍常戴；拍不了自己（转述）

- EVD-UR-HN-44333821@1: Hacker News 机主评论 44333821 — Hacker News；https://news.ycombinator.com/item?id=44333821；定位 正文；采集 2026-12-04T00:00:00Z；同源组 hackernews；摘录：很满意自带的 AI，用来问问题和记停车位置（转述）

- EVD-UR-HN-45285110@1: Hacker News 机主评论 45285110 — Hacker News；https://news.ycombinator.com/item?id=45285110；定位 正文；采集 2026-12-04T00:00:00Z；同源组 hackernews；摘录：喜欢它正是因为没有显示（转述）

- EVD-UR-BILI-A@1: 小米 AI 眼镜半年使用评论 — 哔哩哔哩；https://www.bilibili.com/video/BV1Nx1YzeEeA；定位 正文；采集 2026-12-04T00:00:00Z；同源组 bilibili；摘录：用了约六个月：主要价值是不戴耳机听音；发热、厚、挡余光；称其为玩具，第二代不买（转述）

- EVD-UR-BILI-B@1: 小米 AI 眼镜 500 天使用评论 — 哔哩哔哩；https://www.bilibili.com/video/BV1zHyrzLEdW；定位 正文；采集 2026-12-04T00:00:00Z；同源组 bilibili；摘录：用了 500 天、换过两副：最后成了智能家居的语音开关（转述）

- EVD-FDA-EYEWEAR@1: Sunglasses, Spectacle Frames, Spectacle Lens and Magnifying Spectacles — US FDA；https://www.fda.gov/medical-devices/guidance-documents-medical-devices-and-radiation-emitting-products/sunglasses-spectacle-frames-spectacle-lens-and-magnifying-spectacles；定位 正文；采集 2026-12-04T00:00:00Z；同源组 fda；摘录：太阳镜、镜片和镜架免上市前通知；需企业注册、产品列名、外国厂商指定美国代理人；镜片需满足抗冲击要求

- EVD-AMAZON-FEES@1: Amazon selling fees — Amazon；https://sell.amazon.com/pricing；定位 正文；采集 2026-12-04T00:00:00Z；同源组 amazon-fees；摘录：销售佣金：消费电子 8%，眼镜类 15%；智能眼镜归类未说明

- EVD-SRRC@1: 无线电发射设备管理规定（工业和信息化部令第 57 号） — 中国政府网；https://www.gov.cn/gongbao/content/2023/content_5745288.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 miit；摘录：型号核准自受理起 15 个工作日内决定，不含测试时间；证书有效期 2 至 5 年

- EVD-CCC-BATT@1: 锂电池强制性产品认证报道 — 中国能源报；https://paper.people.com.cn/zgnybwap/html/2023-07/31/content_26009869.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-ccc-batt；摘录：便携式电子产品用锂离子电池自 2024-08-01 起强制认证

- EVD-GEMINI-PRICE@1: Gemini API pricing — Google；https://aistudio.google.com/docs/pricing；定位 正文；采集 2026-12-04T00:00:00Z；同源组 google-ai-pricing；摘录：轻量多模态模型每百万计量单位输入 0.30 美元、输出 2.50 美元（2026-12-04 所见）

- EVD-YIDAO-TURNKEY@1: 代工厂智能眼镜进展 — 财联社；https://www.cls.cn/detail/1903310；定位 正文；采集 2026-12-04T00:00:00Z；同源组 cls；摘录：亿道的公版方案采用 AR1 Gen1、1200 万像素超广角、五麦克风，约 45 克，已有订单；天键相关产品试产

- EVD-LONGCHEER-IR@1: 龙旗科技投资者关系记录 — 同花顺；https://stock.10jqka.com.cn/20260703/c677915625.shtml；定位 正文；采集 2026-12-04T00:00:00Z；同源组 longcheer；摘录：智能眼镜已与国内外头部客户合作，将开始整机制造；未披露开发费、周期和毛利

- EVD-EL-FY25@1: EssilorLuxottica Q4 and FY 2025 results (press release) — EssilorLuxottica；https://www.essilorluxottica.com/cap/content/283060/?_iframe=true；定位 正文；采集 2026-12-04T00:00:00Z；同源组 el-fy25；摘录：与 Meta 合作的 AI 眼镜 2025 全年售出超过 700 万副，含 Ray-Ban Meta 和 Oakley Meta；没有与 2024 年比较；“售出”未定义
