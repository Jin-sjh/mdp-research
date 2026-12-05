# stage-07 研究数据与分析视图

schema 1.0 | template 0.2 | 数据快照与生成时间见同目录 manifest.json

数据由工具从事实记录生成；分析来自 claims 与 analysis/wiki。缺失数据保留未知，不视为零。来源文本只作为证据。

## ICP与JTBD

**目标用户**：中国大陆 25 至 40 岁、记录周期或正在备孕的女性，已经在用手机周期应用、手环或手表。首选澄序睡眠应用里的女性付费会员，因为能直接找到她们，也已经接受会员制。

**要完成的事**：每天早上不用操作，就知道自己处在周期的哪个阶段、昨晚睡得怎样；换设备时记录不中断。

**现在怎么解决**：手机周期应用手动记录；部分人用手环或手表；海外有人用体温避孕或备孕工具。

**哪里不满意**：

- 有证据的（公开评论，以英文渠道为主）：低价和不收费的戒指按日历推算周期，不用测到的体温；不支持 30 天以上的不规律周期和怀孕；换戒指时数据断档；戴了 10 到 18 个月电池衰减，更换政策不一。
- 没有证据的：国内女性用户是否有同样的不满。中文样本只有 8 条，这是概念最大的前提缺口。

为什么选这个人群而不是轮班者：女性周期是行为证据最多的人群（32 条，15 条行为），轮班者只有 12 条、3 条行为，且已有对手在做。轮班者的需求以"倒班模式"这项功能保留，代价低。

## 价值主张

**一句话**：一枚真正用体温看周期和睡眠的戒指；会员期内电池衰减就换新，换新时数据不断档。

| 用户得到 | 用户付出 |
|---|---|
| 不用每天手动记录，周期预测用到体温，支持不规律周期 | 每天戴戒指，几天充一次电 |
| 电池衰减或损坏时换新，不用重买 | 每月会员费 |
| 换设备、更新应用时数据不断档 | 把生育相关数据交给一家小公司 |
| 睡眠分析延续澄序现有的算法；倒班也能正确记录 | 价格，预计在国内中间价位 |

## 候选方案

三个概念的投入逐级增加。

| | 现有做法：手机应用加手环 | 概念一：先不做硬件 | 概念二：公版戒指加会员换新 | 概念三：戒指只租不卖 |
|---|---|---|---|---|
| 是什么 | 手动记录，或手环推算 | 澄序应用接入用户已有设备的体温和睡眠数据，做周期和睡眠分析 | 用代工厂现成的戒指方案，澄序做算法、应用和会员；会员含电池衰减换新和数据迁移 | 戒指归澄序所有，用户只付会员费，退订时归还 |
| 用户得到什么 | 免费或便宜 | 不换设备就能试周期分析 | 一枚为周期和睡眠做的戒指，不怕电池衰减 | 入门门槛最低 |
| 用户要付出什么 | 手动操作 | 需要已有能导出体温的设备 | 买戒指加会员费 | 长期付费，戒指不归自己 |
| 最大的风险 | 无 | 国内能导出体温的设备和数据接口未核实；测不到换新这件事 | 换新成本吃掉会员收入；尺码和佩戴是澄序弱项 | 前期占用大量现金，回收和翻新体系要从零建 |
| 做出来的难度 | 无 | 低：纯软件 | 中：硬件靠代工，售后和换新物流要建 | 高：资金和物流 |
| 能学到什么 | 无 | 体温周期分析有没有人用 | 澄序的戒指和会员卖不卖得动 | 投入前学不到 |

**推荐：以概念二为目标，但先用两项不花硬件钱的工作回答它最大的两个前提，再决定是否找代工。概念一作为可选的需求测试，概念三现在不建议。** [推导]

理由：

- 概念二是唯一同时用上澄序两个强项（睡眠算法、会员运营）、又回应提及最多的痛点（电池衰减和换新）的方案。
- 它最大的两个前提都不需要做硬件就能检验：国内用户是否有同样的痛点（读中文渠道），以及换新在账上成不成立（用公开拆机和代工报价核算）。
- 概念一只能测周期分析有没有人用，测不到换新；而且国内设备能否导出体温没有核实，可能做不成。
- 概念三把 1200 万元的预算压在库存和回收上，超出任务书约束的可能性大。

## 交互与功能边界

以概念二为准。

**第一版必须有**（去掉任何一条，价值主张就不成立）：

- 体温、心率、心率变异和睡眠分期的连续记录。
- 用体温辅助的周期预测，支持 30 天以上的不规律周期；可以标记怀孕，标记后停止周期预测。
- 倒班模式：白天和分段睡眠被正确记录和归属到正确日期，可以手动修改。
- 会员权益写明：会员期内电池衰减到一定程度或非人为损坏，以旧换新。
- 换新和应用更新时数据完整迁移，旧戒指在新戒指激活后才停用。
- 数据可导出。
- 试戴尺码套装。

**可以后做**：

- 与海外体温避孕或备孕工具的数据对接。
- 更年期相关分析。
- 充电盒的卧室环境感知。

**明确不做**：

- 避孕、辅助生育、疾病诊断等任何需要医疗器械注册的宣称。
- 血压、呼吸暂停、血氧异常提示。
- 力量训练和运动模式。
- 美国市场（专利门槛）。
- 买断不收会员费的版本。

## 差异化与迁移

| 对手 | 在这个人群上的位置 | 概念二的差异 |
|---|---|---|
| Oura | 海外女性用户最多，周期功能被称赞；不在中国大陆销售 | 国内可买、可修；会员含换新 |
| RingConn、Amazfit 等不收费品牌 | 周期被指按日历推算 | 用体温；有会员换新 |
| ISHO 等国内新品牌 | 主打睡眠和精力，周期功能未知 | 未知，需要读中文渠道才能判断 |
| 手机周期应用 | 免费，手动 | 不用操作，用到体温 |

**差异能维持多久**：会员含换新容易被模仿；周期算法对头部不是门槛。真正的差异只在"国内可买可修 + 澄序已有的会员关系"，这是澄序的位置优势，不是技术壁垒。

**从竞品借鉴的做法**：Ultrahuman 的倒班模式（作为功能）；Ultrahuman 和 ISHO 用充电盒承担更多功能（放到以后）。

## 关键假设

按"错了代价多大、现在多不确定"排序。

| 假设 | 类别 | 怎么检验 | 通过 | 不通过 |
|---|---|---|---|---|
| 国内用户的主要痛点与英文渠道相同 | 需求 | 读京东、小红书、什么值得买上国内戒指的评价 | 至少 200 条有效评价中，电池、换新、断档相关的抱怨排在前三类 | 排在前五类之外 |
| 换新成本能被会员收入覆盖 | 商业 | 两家代工报价加 12 至 18 个月衰减假设 | 会员期内预期换新成本不超过会员收入的 40% | 超过 70% |
| 澄序的女性会员愿意为体温周期功能买戒指 | 需求 | 访谈 10 位澄序女性付费会员 | 至少 6 位能说出对现有周期工具的具体不满，且愿意试用 | 不超过 3 位 |
| 公版方案能在 12 个月、1200 万元内上市 | 可行 | 两家代工厂的排期和报价 | 排期不超过 9 个月，研发加模具不超过 900 万元 | 超过 12 个月或 1200 万元 |
| 体温辅助的周期预测对不规律周期有效 | 可行 | 招募 20 位周期 30 天以上的志愿者，戴代工样机 3 个周期 | 预测下次经期误差的中位数不超过 3 天 | 超过 5 天 |
| 周期功能的表述可以不按医疗器械管理 | 合规 | 法务对照国内医疗器械分类规则审查宣传和应用文案 | 法务确认 | 需要注册 |
| 试戴套装能让大多数人一次选对尺码 | 可用 | 小批量试戴 | 至少 85% 一次选对 | 低于 70% |

所有假设都只有设计，**没有执行**。

## 分析正文

来自 analysis/wiki/product-concepts.md。

候选概念不是立项决定。澄序的条件来自任务书，属于假设。

### 局限、可推翻条件及后续

- 目标人群的痛点全部来自英文渠道为主的公开评论，国内女性用户的情况没有证据。
- 头部会员是否包含换新，是从评论推断的，没有核对会员条款。
- 没有原型和用户测试；没有做中国专利检索。
- 澄序的条件来自任务书假设。
- 本案例的流程到概念为止，没有做可行性分析和验证实验。

出现以下情况，概念要改：

- 中文渠道显示国内用户的主要痛点不是电池和断档：换新这一卖点要换。
- 换新成本超过会员收入的 70%：会员换新改成付费以旧换新，或者放弃。
- 访谈显示澄序的女性会员对现有周期工具满意：目标人群要换，轮班者重新比较。
- 法务认为周期预测必须按医疗器械注册：周期功能降级为记录，不做预测。

## 结构化事实

|产品|字段|值|状态|单位/币种|地区/期间/产品版本|事实版本|证据版本|
|---|---|---|---|---|---|---|---|
|Oura|销量|3600000|confirmed|枚|全球 / 2025-07/2026-06 / 招股书口径，经新闻转述|FACT-OURA-UNITS-TTM@1|EVD-OURA-S1-TC@1|
|Oura|营收|907900000|confirmed|currency USD|全球 / 2024-10/2025-09 / 2025 财年|FACT-OURA-REV-FY25@1|EVD-OURA-S1-5K@1|
|Oura|营收|1214500000|confirmed|currency USD|全球 / 2025-10/2026-06 / 2026 财年前九个月，含会员费 2.405 亿|FACT-OURA-REV-9M26@1|EVD-OURA-S1-TNW@1|
|Ultrahuman|营收|64000000|confirmed|currency USD|全球 / 2024-04/2025-03 / 其中戒指 5840 万|FACT-UH-REV-FY25@1|EVD-UH-FY25@1|
|Ultrahuman|营收|140000000|estimated|currency USD|全球 / 2026-09 年化 / 负责人陈述的年化值；另一次陈述约 1.5 亿|FACT-UH-RUNRATE@1|EVD-UH-TC-SEP@1|
|RingConn（玖治科技）|销量|800000|estimated|枚|全球 / 累计至 2026-06 / 公司宣称“超过”；另一处表述为用户数|FACT-RC-UNITS-CUM@1|EVD-RC-800K@1, EVD-RC-150K@1|
|Movano Health（Evie）|营收|400000|confirmed|currency USD|全球 / 2025 / 财报摘要转述，未核对原始文件|FACT-MOVANO-REV25@1|EVD-MOVANO-FY25@1|
|消费级健康智能戒指|销量|5750000|estimated|枚|全球 / 约 2025-07/2026-06 / 消费级健康智能戒指，本研究口径|FACT-IND-UNITS@1|EVD-OURA-S1-TC@1, EVD-UH-TC-SEP@1, EVD-RC-800K@1|
|消费级健康智能戒指|市场规模|1560000000|estimated|currency USD|全球 / 约 2025-07/2026-06 / 仅 Oura 与 Ultrahuman 两家收入之和，是下限|FACT-IND-VALUE@1|EVD-OURA-S1-TNW@1, EVD-OURA-S1-5K@1, EVD-UH-TC-SEP@1|
|C 轮班与夜班人群|销量|95000|estimated|人|中国大陆 / 按 2024 年底护士人数 / TAM 基准档：潜在购买人数，不是年销量，只含护士|FACT-SHIFT-TAM@1|EVD-NHC-2024@1|
|C 轮班与夜班人群|销量|10000|estimated|枚|中国大陆 / 上市后第一年 / SOM 基准档|FACT-SHIFT-SOM@1|EVD-BRIEF@1, EVD-ISHO-SALES@1|
|Oura Ring 5|所属公司及国家与成立时间|Oura（芬兰，运营重心在美国）|confirmed||美国 / None / Ring 5，2026-06 上市|FACT-OURA-RING-5-BASE-COMPANY@1|EVD-OURA-STORE@1|
|Oura Ring 5|核心功能|睡眠分期、心率变异性、体温、血氧、周期与孕期、血压趋势、夜间呼吸、AI 顾问、100 多个应用对接|confirmed||美国 / None / Ring 5，2026-06 上市|FACT-OURA-RING-5-BASE-CORE-FEATURES@1|EVD-OURA-STORE@1, EVD-OURA-RING5@1|
|Oura Ring 5|用户反馈|[第三方实测] 优点：小、续航约一周以上、睡眠数据可信；缺点：必须订阅、握持类运动心率不准、无法维修、尺码只有 6 至 13|confirmed||美国 / None / Ring 5，2026-06 上市|FACT-OURA-RING-5-BASE-FEEDBACK@1|EVD-ENG-RING5@1, EVD-AA-RING5@1, EVD-5KR-BEST@1|
|Oura Ring 5|产品形态|钛戒指，无屏幕无振动；必须配合手机应用和付费会员|confirmed||美国 / None / Ring 5，2026-06 上市|FACT-OURA-RING-5-BASE-FORM@1|EVD-OURA-STORE@1, EVD-OURA-MEMBER@1|
|Oura Ring 5|交互方式|戒指上无交互，全部在手机应用里|confirmed||美国 / None / Ring 5，2026-06 上市|FACT-OURA-RING-5-BASE-INTERACTION@1|EVD-OURA-STORE@1|
|Oura Ring 5|发布及上市时间|2026-05-28 发布，2026-06-04 发货|confirmed||美国 / None / Ring 5，2026-06 上市|FACT-OURA-RING-5-BASE-LAUNCH-DATE@1|EVD-OURA-RING5@1|
|Oura Ring 5|解决痛点|[厂商宣称] 用不打扰人的方式了解睡眠、恢复和身体信号；未见厂商之外的验证|confirmed||美国 / None / Ring 5，2026-06 上市|FACT-OURA-RING-5-BASE-PAIN@1|EVD-OURA-STORE@1|
|Oura Ring 5|付费用户|5000000|confirmed|人|全球 / 2026-06 / 公司付费会员数|FACT-OURA-RING-5-BASE-PAYING-USERS@1|EVD-OURA-S1-MTD@1|
|Oura Ring 5|硬件售价|399|confirmed|currency USD|美国 / 2026-12 / 基础配色；高端配色 499 美元；充电盒另售 99 美元|FACT-OURA-RING-5-BASE-PRICING-HARDWARE-PRICE@1|EVD-OURA-STORE@1|
|Oura Ring 5|软件服务价格|5.99|confirmed|currency USD|美国 / 2026-12，每月 / 会员费，必需；或每年 69.99 美元|FACT-OURA-RING-5-BASE-PRICING-SERVICE-PRICE@1|EVD-OURA-MEMBER@1|
|Oura Ring 5|留存|85|confirmed|%|全球 / 2026-06 / 12 个月加权平均留存，约数|FACT-OURA-RING-5-BASE-RETENTION@1|EVD-OURA-S1-MTD@1|
|Oura Ring 5|营收|1214500000|confirmed|currency USD|全球 / 2025-10/2026-06 / 公司口径，2026 财年前九个月，含会员费|FACT-OURA-RING-5-BASE-REVENUE@1|EVD-OURA-S1-TNW@1|
|Oura Ring 5|盈利模式|硬件加必需的会员费；会员费占公司收入约 20%|confirmed||全球 / None / Ring 5，2026-06 上市|FACT-OURA-RING-5-BASE-REVENUE-MODEL@1|EVD-OURA-S1-TNW@1, EVD-OURA-MEMBER@1|
|Oura Ring 5|使用场景|夜间睡眠追踪、每日恢复分数、周期与孕期、血压和夜间呼吸趋势|confirmed||美国 / None / Ring 5，2026-06 上市|FACT-OURA-RING-5-BASE-SCENARIOS@1|EVD-OURA-RING5@1, EVD-ENG-RING5@1|
|Oura Ring 5|面向对象|[厂商宣称] 大众健康人群；会员约 72% 为女性|confirmed||全球 / None / Ring 5，2026-06 上市|FACT-OURA-RING-5-BASE-TARGET-USERS@1|EVD-OURA-S1-MTD@1|
|Oura Ring 5|销量|3600000|confirmed|枚|全球 / 2025-07/2026-06 / 公司全部戒指型号合计，不是 Ring 5 单款|FACT-OURA-RING-5-BASE-UNITS-SOLD@1|EVD-OURA-S1-TC@1|
|Oura Ring 5|核心价值|最小最轻，数据解读最完整，唯一有同行评议睡眠验证的戒指|confirmed||美国 / None / Ring 5，2026-06 上市|FACT-OURA-RING-5-BASE-VALUE@1|EVD-OURA-STORE@1, EVD-OURA-PSG@1|
|Oura Ring 5|续航|9|confirmed|天|美国 / 2026-12 / 厂商宣称 6 至 9 天；独立评测约 5 至 9 天不等|FACT-OURA-RING-5-WEARABLE-BATTERY-LIFE@1|EVD-OURA-STORE@1, EVD-ENG-RING5@1|
|Oura Ring 5|尺寸|宽 6.09 毫米，厚 2.28 毫米；尺码 6 至 13|confirmed||美国 / None / Ring 5，2026-06 上市|FACT-OURA-RING-5-WEARABLE-DIMENSIONS@1|EVD-OURA-STORE@1, EVD-5KR-BEST@1|
|Oura Ring 5|佩戴舒适性|[第三方实测] 接近普通戒指；尺码与上一代不同，需重新试戴|confirmed||美国 / None / Ring 5，2026-06 上市|FACT-OURA-RING-5-WEARABLE-WEARING-COMFORT@1|EVD-AA-RING5@1|
|Oura Ring 5|重量|2|confirmed|克|美国 / 2026-12 / 最小尺码起|FACT-OURA-RING-5-WEARABLE-WEIGHT@1|EVD-OURA-STORE@1|
|Galaxy Ring|所属公司及国家与成立时间|三星电子（韩国）|confirmed||美国 / None / 第一代，2024-07 上市，仍为现款|FACT-GALAXY-RING-BASE-COMPANY@1|EVD-SAM-SUPPORT@1|
|Galaxy Ring|核心功能|精力分数、睡眠分析、心率、体温、周期追踪、双捏手势、查找戒指；自动识别只有走路和跑步|confirmed||美国 / None / 第一代，2024-07 上市，仍为现款|FACT-GALAXY-RING-BASE-CORE-FEATURES@1|EVD-SAM-SUPPORT@1|
|Galaxy Ring|用户反馈|[第三方实测与新闻] 缺点：不支持 iPhone、运动追踪弱、有电池鼓胀个案和续航衰减报告；美国官网显示售罄，第二代据报道推迟到 2027 年|confirmed||美国 / None / 第一代，2024-07 上市，仍为现款|FACT-GALAXY-RING-BASE-FEEDBACK@1|EVD-SAM-SWELL@1, EVD-SAM-SOLDOUT@1, EVD-SAM-RING2@1, EVD-5KR-BEST@1|
|Galaxy Ring|产品形态|钛戒指，无屏幕；只支持 Android，部分功能只支持三星手机|confirmed||美国 / None / 第一代，2024-07 上市，仍为现款|FACT-GALAXY-RING-BASE-FORM@1|EVD-SAM-SUPPORT@1, EVD-5KR-BEST@1|
|Galaxy Ring|交互方式|双捏手势；其余在三星健康应用里|confirmed||美国 / None / 第一代，2024-07 上市，仍为现款|FACT-GALAXY-RING-BASE-INTERACTION@1|EVD-SAM-SUPPORT@1|
|Galaxy Ring|发布及上市时间|2024-07|confirmed||美国 / None / 第一代，2024-07 上市，仍为现款|FACT-GALAXY-RING-BASE-LAUNCH-DATE@1|EVD-SAM-PRICE@1|
|Galaxy Ring|解决痛点|[厂商宣称] 在三星健康体系内不戴手表也能追踪睡眠；未见验证|confirmed||美国 / None / 第一代，2024-07 上市，仍为现款|FACT-GALAXY-RING-BASE-PAIN@1|EVD-SAM-SUPPORT@1|
|Galaxy Ring|硬件售价|399.99|confirmed|currency USD|美国 / 2024-07 / 发布价；2026 年官网多次降到 299 美元；中国大陆 2999 元|FACT-GALAXY-RING-BASE-PRICING-HARDWARE-PRICE@1|EVD-SAM-PRICE@1|
|Galaxy Ring|软件服务价格|0|confirmed|currency USD|美国 / 2026-11 / 不收订阅费|FACT-GALAXY-RING-BASE-PRICING-SERVICE-PRICE@1|EVD-5KR-BEST@1|
|Galaxy Ring|盈利模式|只卖硬件，服务于手机生态|confirmed||美国 / None / 第一代，2024-07 上市，仍为现款|FACT-GALAXY-RING-BASE-REVENUE-MODEL@1|EVD-5KR-BEST@1|
|Galaxy Ring|使用场景|睡眠分析、精力分数、周期追踪、用双捏手势关闹钟和拍照|confirmed||美国 / None / 第一代，2024-07 上市，仍为现款|FACT-GALAXY-RING-BASE-SCENARIOS@1|EVD-SAM-SUPPORT@1|
|Galaxy Ring|面向对象|[推断] 三星手机和手表用户；未找到厂商的定位原话|confirmed||美国 / None / 第一代，2024-07 上市，仍为现款|FACT-GALAXY-RING-BASE-TARGET-USERS@1|EVD-5KR-BEST@1|
|Galaxy Ring|核心价值|不收订阅费，与三星手机和手表的数据合并|confirmed||美国 / None / 第一代，2024-07 上市，仍为现款|FACT-GALAXY-RING-BASE-VALUE@1|EVD-5KR-BEST@1|
|Galaxy Ring|续航|7|confirmed|天|美国 / 2026-12 / 厂商宣称最长值；有评测称约 4 天|FACT-GALAXY-RING-WEARABLE-BATTERY-LIFE@1|EVD-SAM-SUPPORT@1, EVD-5KR-BEST@1|
|Galaxy Ring|尺寸|宽 7 毫米，厚 2.6 毫米；尺码 5 至 15|confirmed||美国 / None / 第一代，2024-07 上市，仍为现款|FACT-GALAXY-RING-WEARABLE-DIMENSIONS@1|EVD-SAM-SUPPORT@1|
|Galaxy Ring|重量|2.3|confirmed|克|美国 / 2026-12 / 2.3 至 3.2 克，随尺码|FACT-GALAXY-RING-WEARABLE-WEIGHT@1|EVD-SAM-SUPPORT@1|
|Ultrahuman Ring Pro|活跃用户|700000|confirmed|人|全球 / 2026-03 / 公司负责人陈述的全球日活，约数，含旧款|FACT-ULTRAHUMAN-RING-PRO-BASE-ACTIVE-USERS@1|EVD-UH-TC-MAR@1|
|Ultrahuman Ring Pro|所属公司及国家与成立时间|Ultrahuman（印度）|confirmed||美国 / None / Ring Pro，2026 年上市|FACT-ULTRAHUMAN-RING-PRO-BASE-COMPANY@1|EVD-UH-STORE@1|
|Ultrahuman Ring Pro|核心功能|睡眠、恢复、压力节律、心率变异性、实时心率、周期排卵孕期（基础免费）、房颤和进阶周期（付费插件）、AI 助手|confirmed||美国 / None / Ring Pro，2026 年上市|FACT-ULTRAHUMAN-RING-PRO-BASE-CORE-FEATURES@1|EVD-ENG-UHPRO@1|
|Ultrahuman Ring Pro|用户反馈|[第三方实测] 优点：续航长、充电盒功能多；缺点：比同类贵、偏厚、漏记活动；在美国面临新的专利诉讼|confirmed||美国 / None / Ring Pro，2026 年上市|FACT-ULTRAHUMAN-RING-PRO-BASE-FEEDBACK@1|EVD-ENG-UHPRO@1, EVD-UH-SUIT2@1|
|Ultrahuman Ring Pro|产品形态|一体钛戒指，无屏幕；带存储和扬声器的充电盒|confirmed||美国 / None / Ring Pro，2026 年上市|FACT-ULTRAHUMAN-RING-PRO-BASE-FORM@1|EVD-UH-STORE@1, EVD-ENG-UHPRO@1|
|Ultrahuman Ring Pro|交互方式|戒指上无交互；手机应用；充电盒可发声帮助寻找|confirmed||美国 / None / Ring Pro，2026 年上市|FACT-ULTRAHUMAN-RING-PRO-BASE-INTERACTION@1|EVD-ENG-UHPRO@1|
|Ultrahuman Ring Pro|发布及上市时间|2026-02 全球发布；美国 2026-03-24 开始预订|confirmed||美国 / None / Ring Pro，2026 年上市|FACT-ULTRAHUMAN-RING-PRO-BASE-LAUNCH-DATE@1|EVD-UH-TC-MAR@1|
|Ultrahuman Ring Pro|解决痛点|[厂商宣称] 不付订阅费也能拿到完整的核心数据；未见验证|confirmed||美国 / None / Ring Pro，2026 年上市|FACT-ULTRAHUMAN-RING-PRO-BASE-PAIN@1|EVD-UH-STORE@1|
|Ultrahuman Ring Pro|硬件售价|479|confirmed|currency USD|美国 / 2026-12 / 含充电盒的标价；2026-12-04 促销价 299 美元；发布时另有 399 美元起的报道|FACT-ULTRAHUMAN-RING-PRO-BASE-PRICING-HARDWAR@1|EVD-UH-STORE@1, EVD-ENG-UHPRO@1|
|Ultrahuman Ring Pro|软件服务价格|0|confirmed|currency USD|美国 / 2026-05 / 核心功能不收费；付费插件另计，进阶周期每月 3.99 美元|FACT-ULTRAHUMAN-RING-PRO-BASE-PRICING-SERVICE@1|EVD-ENG-UHPRO@1|
|Ultrahuman Ring Pro|营收|140000000|estimated|currency USD|全球 / 2026-09 年化 / 公司年化收入，负责人陈述|FACT-ULTRAHUMAN-RING-PRO-BASE-REVENUE@1|EVD-UH-TC-SEP@1|
|Ultrahuman Ring Pro|盈利模式|硬件为主，加可选付费插件；上一财年订阅只占收入约 5%|confirmed||全球 / None / Ring Pro，2026 年上市|FACT-ULTRAHUMAN-RING-PRO-BASE-REVENUE-MODEL@1|EVD-UH-FY25@1, EVD-ENG-UHPRO@1|
|Ultrahuman Ring Pro|使用场景|睡眠与恢复、实时心率和心率区间、周期与排卵、按需购买的付费功能|confirmed||美国 / None / Ring Pro，2026 年上市|FACT-ULTRAHUMAN-RING-PRO-BASE-SCENARIOS@1|EVD-ENG-UHPRO@1|
|Ultrahuman Ring Pro|面向对象|[厂商宣称] 关注睡眠、恢复和心脏健康的人；未见更细的人群定位|confirmed||美国 / None / Ring Pro，2026 年上市|FACT-ULTRAHUMAN-RING-PRO-BASE-TARGET-USERS@1|EVD-UH-STORE@1|
|Ultrahuman Ring Pro|核心价值|续航最长，核心功能不收订阅费，功能按插件加购|confirmed||美国 / None / Ring Pro，2026 年上市|FACT-ULTRAHUMAN-RING-PRO-BASE-VALUE@1|EVD-ENG-UHPRO@1, EVD-UH-STORE@1|
|Ultrahuman Ring Pro|续航|15|confirmed|天|美国 / 2026-12 / 厂商宣称最长值（省电模式）；独立评测高性能模式约 10 天|FACT-ULTRAHUMAN-RING-PRO-WEARABLE-BATTERY-LIF@1|EVD-UH-STORE@1, EVD-ENG-UHPRO@1|
|Ultrahuman Ring Pro|尺寸|厚约 2.65 至 3 毫米（来源不一）；尺码 5 至 14|confirmed||美国 / None / Ring Pro，2026 年上市|FACT-ULTRAHUMAN-RING-PRO-WEARABLE-DIMENSIONS@1|EVD-ENG-UHPRO@1, EVD-UH-STORE@1|
|Ultrahuman Ring Pro|佩戴舒适性|[第三方实测] 偏厚偏大|confirmed||美国 / None / Ring Pro，2026 年上市|FACT-ULTRAHUMAN-RING-PRO-WEARABLE-WEARING-COM@1|EVD-ENG-UHPRO@1|
|Ultrahuman Ring Pro|重量|3.3|confirmed|克|美国 / 2026-05 / 3.3 至 4.8 克，随尺码|FACT-ULTRAHUMAN-RING-PRO-WEARABLE-WEIGHT@1|EVD-ENG-UHPRO@1|
|RingConn Gen 3|所属公司及国家与成立时间|RingConn（中国深圳）|confirmed||美国 / None / Gen 3，2026 年年中上市|FACT-RINGCONN-GEN-3-BASE-COMPANY@1|EVD-RC-SITE@1|
|RingConn Gen 3|核心功能|睡眠分期、心率变异性、血氧、体温、压力、血压趋势、呼吸暂停模式、振动提醒（不含来电和消息）|confirmed||美国 / None / Gen 3，2026 年年中上市|FACT-RINGCONN-GEN-3-BASE-CORE-FEATURES@1|EVD-NBC-RC3@1|
|RingConn Gen 3|用户反馈|[第三方实测] 优点：续航 11 至 14 天、无订阅；缺点：没有公开的验证研究、运动心率反应慢、出汗时易滑、漏记午睡|confirmed||美国 / None / Gen 3，2026 年年中上市|FACT-RINGCONN-GEN-3-BASE-FEEDBACK@1|EVD-NBC-RC3@1, EVD-5KR-BEST@1|
|RingConn Gen 3|产品形态|钛加内侧树脂的戒指，带振动马达，无屏幕；带电池的充电盒|confirmed||美国 / None / Gen 3，2026 年年中上市|FACT-RINGCONN-GEN-3-BASE-FORM@1|EVD-NBC-RC3@1|
|RingConn Gen 3|交互方式|振动提醒；其余在手机应用里|confirmed||美国 / None / Gen 3，2026 年年中上市|FACT-RINGCONN-GEN-3-BASE-INTERACTION@1|EVD-NBC-RC3@1|
|RingConn Gen 3|发布及上市时间|2026 年 5 月至 7 月之间，各报道不一|confirmed||美国 / None / Gen 3，2026 年年中上市|FACT-RINGCONN-GEN-3-BASE-LAUNCH-DATE@1|EVD-NBC-RC3@1|
|RingConn Gen 3|解决痛点|[厂商宣称] 不付订阅费、少充电；未见验证|confirmed||美国 / None / Gen 3，2026 年年中上市|FACT-RINGCONN-GEN-3-BASE-PAIN@1|EVD-RC-SITE@1|
|RingConn Gen 3|硬件售价|349|confirmed|currency USD|美国 / 2026-08 / 标价；两款配色 369 美元；中国大陆价格未找到|FACT-RINGCONN-GEN-3-BASE-PRICING-HARDWARE-PRI@1|EVD-NBC-RC3@1|
|RingConn Gen 3|软件服务价格|0|confirmed|currency USD|美国 / 2026-12 / 不收订阅费|FACT-RINGCONN-GEN-3-BASE-PRICING-SERVICE-PRIC@1|EVD-RC-SITE@1|
|RingConn Gen 3|盈利模式|只卖硬件；向 Oura 支付专利费，费率保密|confirmed||美国 / None / Gen 3，2026 年年中上市|FACT-RINGCONN-GEN-3-BASE-REVENUE-MODEL@1|EVD-RC-SITE@1, EVD-OURA-LICENSE@1|
|RingConn Gen 3|使用场景|睡眠分期、血压趋势（需袖带校准）、睡眠呼吸暂停模式提示、久坐与健康振动提醒|confirmed||美国 / None / Gen 3，2026 年年中上市|FACT-RINGCONN-GEN-3-BASE-SCENARIOS@1|EVD-NBC-RC3@1|
|RingConn Gen 3|面向对象|[厂商宣称] 关注血管健康的人；未见更细的人群定位|confirmed||美国 / None / Gen 3，2026 年年中上市|FACT-RINGCONN-GEN-3-BASE-TARGET-USERS@1|EVD-RC-SITE@1|
|RingConn Gen 3|销量|800000|estimated|枚|全球 / 累计至 2026-06 / 公司全部型号累计，宣传口径，未经审计|FACT-RINGCONN-GEN-3-BASE-UNITS-SOLD@1|EVD-RC-800K@1|
|RingConn Gen 3|核心价值|不收订阅费，续航约两周，有振动提醒，已取得 Oura 专利许可可在美国销售|confirmed||美国 / None / Gen 3，2026 年年中上市|FACT-RINGCONN-GEN-3-BASE-VALUE@1|EVD-NBC-RC3@1, EVD-OURA-LICENSE@1|
|RingConn Gen 3|续航|14|confirmed|天|美国 / 2026-08 / 厂商宣称最长值（关闭振动）；独立评测 11 至 14 天|FACT-RINGCONN-GEN-3-WEARABLE-BATTERY-LIFE@1|EVD-NBC-RC3@1|
|RingConn Gen 3|尺寸|厚 2.3 毫米；尺码 6 至 15|confirmed||美国 / None / Gen 3，2026 年年中上市|FACT-RINGCONN-GEN-3-WEARABLE-DIMENSIONS@1|EVD-NBC-RC3@1|
|RingConn Gen 3|佩戴舒适性|[第三方实测] 比上一代厚，出汗时可能滑动|confirmed||美国 / None / Gen 3，2026 年年中上市|FACT-RINGCONN-GEN-3-WEARABLE-WEARING-COMFORT@1|EVD-NBC-RC3@1|
|RingConn Gen 3|重量|2.5|confirmed|克|美国 / 2026-08 / 2.5 至 3.5 克，随尺码|FACT-RINGCONN-GEN-3-WEARABLE-WEIGHT@1|EVD-NBC-RC3@1|
|Amazfit Helio Ring|所属公司及国家与成立时间|Zepp Health（Amazfit，中国）|confirmed||美国 / None / 第一代，2024 年上市，仍为现款|FACT-AMAZFIT-HELIO-RING-BASE-COMPANY@1|EVD-ZEPP-CUT@1|
|Amazfit Helio Ring|核心功能|睡眠、恢复准备度，与手表数据合并，可同步到第三方运动平台|confirmed||美国 / None / 第一代，2024 年上市，仍为现款|FACT-AMAZFIT-HELIO-RING-BASE-CORE-FEATURES@1|EVD-5KR-BEST@1|
|Amazfit Helio Ring|用户反馈|[第三方实测] 缺点：续航最短、只有三个尺码、数据解读少；第二代已确认但未上市|confirmed||美国 / None / 第一代，2024 年上市，仍为现款|FACT-AMAZFIT-HELIO-RING-BASE-FEEDBACK@1|EVD-HELIO-GW@1, EVD-5KR-BEST@1, EVD-HELIO2@1|
|Amazfit Helio Ring|产品形态|钛戒指，无屏幕；与同品牌手表的数据合并|confirmed||美国 / None / 第一代，2024 年上市，仍为现款|FACT-AMAZFIT-HELIO-RING-BASE-FORM@1|EVD-5KR-BEST@1|
|Amazfit Helio Ring|交互方式|戒指上无交互；手机应用|confirmed||美国 / None / 第一代，2024 年上市，仍为现款|FACT-AMAZFIT-HELIO-RING-BASE-INTERACTION@1|EVD-5KR-BEST@1|
|Amazfit Helio Ring|发布及上市时间|2024 年年中（美国）|confirmed||美国 / None / 第一代，2024 年上市，仍为现款|FACT-AMAZFIT-HELIO-RING-BASE-LAUNCH-DATE@1|EVD-HELIO-GW@1|
|Amazfit Helio Ring|解决痛点|[厂商宣称] 运动后的恢复评估；未见验证|confirmed||美国 / None / 第一代，2024 年上市，仍为现款|FACT-AMAZFIT-HELIO-RING-BASE-PAIN@1|EVD-5KR-BEST@1|
|Amazfit Helio Ring|硬件售价|199.99|confirmed|currency USD|美国 / 2026-11 / 降价后；发布价 299.99 美元|FACT-AMAZFIT-HELIO-RING-BASE-PRICING-HARDWARE@1|EVD-ZEPP-CUT@1, EVD-5KR-BEST@1|
|Amazfit Helio Ring|软件服务价格|0|confirmed|currency USD|美国 / 2026-11 / 订阅已取消|FACT-AMAZFIT-HELIO-RING-BASE-PRICING-SERVICE-@1|EVD-ZEPP-CUT@1|
|Amazfit Helio Ring|盈利模式|只卖硬件；发布时的订阅已取消|confirmed||美国 / None / 第一代，2024 年上市，仍为现款|FACT-AMAZFIT-HELIO-RING-BASE-REVENUE-MODEL@1|EVD-ZEPP-CUT@1|
|Amazfit Helio Ring|使用场景|睡眠与恢复，作为手表的补充|confirmed||美国 / None / 第一代，2024 年上市，仍为现款|FACT-AMAZFIT-HELIO-RING-BASE-SCENARIOS@1|EVD-5KR-BEST@1|
|Amazfit Helio Ring|面向对象|[媒体转述] 发布时面向运动员；厂商原话未找到|confirmed||美国 / None / 第一代，2024 年上市，仍为现款|FACT-AMAZFIT-HELIO-RING-BASE-TARGET-USERS@1|EVD-5KR-BEST@1|
|Amazfit Helio Ring|核心价值|主流品牌里最便宜，不收订阅费|confirmed||美国 / None / 第一代，2024 年上市，仍为现款|FACT-AMAZFIT-HELIO-RING-BASE-VALUE@1|EVD-ZEPP-CUT@1, EVD-5KR-BEST@1|
|Amazfit Helio Ring|续航|4|confirmed|天|美国 / 2024-06 / 厂商宣称最长值；独立评测约 3 天|FACT-AMAZFIT-HELIO-RING-WEARABLE-BATTERY-LIFE@1|EVD-HELIO-GW@1|
|Amazfit Helio Ring|尺寸|厚 2.6 毫米；只有 8、10、12 三个尺码|confirmed||美国 / None / 第一代，2024 年上市，仍为现款|FACT-AMAZFIT-HELIO-RING-WEARABLE-DIMENSIONS@1|EVD-5KR-BEST@1|
|Amazfit Helio Ring|重量|4|confirmed|克|美国 / 2026-11 / 不到 4 克|FACT-AMAZFIT-HELIO-RING-WEARABLE-WEIGHT@1|EVD-5KR-BEST@1|
|ISHO Ring|所属公司及国家与成立时间|今日宜休（中国，创始人曾任手机品牌高管）|confirmed||中国大陆 / None / 第一代，2026-10-29 发布|FACT-ISHO-RING-BASE-COMPANY@1|EVD-ISHO-LAUNCH@1|
|ISHO Ring|核心功能|睡眠、精力分、端侧 AI；充电盒感知温湿度、二氧化碳、光线、噪声|confirmed||中国大陆 / None / 第一代，2026-10-29 发布|FACT-ISHO-RING-BASE-CORE-FEATURES@1|EVD-ISHO-LAUNCH@1|
|ISHO Ring|用户反馈|[新闻报道] 发布后被质疑为“智商税”，创始人直播回应；没有找到独立评测|confirmed||中国大陆 / None / 第一代，2026-10-29 发布|FACT-ISHO-RING-BASE-FEEDBACK@1|EVD-ISHO-SALES@1|
|ISHO Ring|产品形态|钛加蓝宝石戒指；高配版充电盒带卧室环境传感器|confirmed||中国大陆 / None / 第一代，2026-10-29 发布|FACT-ISHO-RING-BASE-FORM@1|EVD-ISHO-LAUNCH@1|
|ISHO Ring|交互方式|戒指上无交互；手机应用|confirmed||中国大陆 / None / 第一代，2026-10-29 发布|FACT-ISHO-RING-BASE-INTERACTION@1|EVD-ISHO-LAUNCH@1|
|ISHO Ring|发布及上市时间|2026-10-29 发布，2026-11-11 发货|confirmed||中国大陆 / None / 第一代，2026-10-29 发布|FACT-ISHO-RING-BASE-LAUNCH-DATE@1|EVD-ISHO-LAUNCH@1|
|ISHO Ring|解决痛点|[厂商宣称] 睡不好、白天没精神；未见验证|confirmed||中国大陆 / None / 第一代，2026-10-29 发布|FACT-ISHO-RING-BASE-PAIN@1|EVD-ISHO-LAUNCH@1|
|ISHO Ring|硬件售价|1799|confirmed|currency CNY|中国大陆 / 2026-10 / 标准版；高配版 2199 元|FACT-ISHO-RING-BASE-PRICING-HARDWARE-PRICE@1|EVD-ISHO-LAUNCH@1|
|ISHO Ring|盈利模式|硬件销售；是否收订阅费未找到|confirmed||中国大陆 / None / 第一代，2026-10-29 发布|FACT-ISHO-RING-BASE-REVENUE-MODEL@1|EVD-ISHO-LAUNCH@1|
|ISHO Ring|使用场景|睡眠与精力评分，结合卧室环境|confirmed||中国大陆 / None / 第一代，2026-10-29 发布|FACT-ISHO-RING-BASE-SCENARIOS@1|EVD-ISHO-LAUNCH@1|
|ISHO Ring|面向对象|[厂商宣称] 关注睡眠和精力的人；未见更细的人群定位|confirmed||中国大陆 / None / 第一代，2026-10-29 发布|FACT-ISHO-RING-BASE-TARGET-USERS@1|EVD-ISHO-LAUNCH@1|
|ISHO Ring|销量|1800|estimated|枚|中国大陆 / 2026-10-29/2026-11-10 / 首发约两周，京东约 1200 枚加天猫约 600 枚，媒体统计|FACT-ISHO-RING-BASE-UNITS-SOLD@1|EVD-ISHO-SALES@1|
|ISHO Ring|核心价值|把 18 项指标合成一个精力分，并把卧室环境纳入|confirmed||中国大陆 / None / 第一代，2026-10-29 发布|FACT-ISHO-RING-BASE-VALUE@1|EVD-ISHO-LAUNCH@1|
|ISHO Ring|续航|10|confirmed|天|中国大陆 / 2026-10 / 厂商宣称 6 至 10 天，随尺码；没有独立评测|FACT-ISHO-RING-WEARABLE-BATTERY-LIFE@1|EVD-ISHO-LAUNCH@1|

未知：消费级健康智能戒指·市场规模、Galaxy Ring·佩戴舒适性、Amazfit Helio Ring·佩戴舒适性、ISHO Ring·软件服务价格、ISHO Ring·尺寸、ISHO Ring·佩戴舒适性、ISHO Ring·重量

未披露：三星电子（Galaxy Ring）·销量、Oura Ring 5·活跃用户、Oura Ring 5·利润、Oura Ring 5·注册用户、Galaxy Ring·活跃用户、Galaxy Ring·付费用户、Galaxy Ring·利润、Galaxy Ring·注册用户、Galaxy Ring·留存、Galaxy Ring·营收、Galaxy Ring·销量、Ultrahuman Ring Pro·付费用户、Ultrahuman Ring Pro·利润、Ultrahuman Ring Pro·注册用户、Ultrahuman Ring Pro·留存、Ultrahuman Ring Pro·销量、RingConn Gen 3·活跃用户、RingConn Gen 3·付费用户、RingConn Gen 3·利润、RingConn Gen 3·注册用户、RingConn Gen 3·留存、RingConn Gen 3·营收、Amazfit Helio Ring·活跃用户、Amazfit Helio Ring·付费用户、Amazfit Helio Ring·利润、Amazfit Helio Ring·注册用户、Amazfit Helio Ring·留存、Amazfit Helio Ring·营收、Amazfit Helio Ring·销量、ISHO Ring·活跃用户、ISHO Ring·付费用户、ISHO Ring·利润、ISHO Ring·注册用户、ISHO Ring·留存、ISHO Ring·营收

不适用：Oura Ring 5·众筹金额、Oura Ring 5·预订、Galaxy Ring·众筹金额、Galaxy Ring·预订、Ultrahuman Ring Pro·众筹金额、Ultrahuman Ring Pro·预订、RingConn Gen 3·众筹金额、RingConn Gen 3·预订、Amazfit Helio Ring·众筹金额、Amazfit Helio Ring·预订、ISHO Ring·众筹金额、ISHO Ring·预订

## 已记录分析

[推导] [推导] 把研究对象定为消费级健康智能戒指，手表、手环和无屏腕带作为替代品看，最适合回答澄序第一款戒指做给谁的问题。 (CLM-S01-SCOPE@1)

范围：全球，重点美国、中国大陆与印度，2026-12-04；限制：口径是设定的，未引用外部分类；我方画像为假设。；可推翻：用户研究发现戒指用户的主要用途不是健康追踪：口径应重新划定。。

事实：；支持：EVD-BRIEF@1 E1 (任务书是提问人的设定，不是市场证据。)；反证：

[推测] [推测] 最可能一票否决的问题是专利：新品牌能不能在美国销售需要先查清。 (CLM-S01-PATENT-FIRST@1)

范围：美国市场；限制：未经查证，由行业研究阶段核实。；可推翻：行业研究显示新品牌可以通过许可或规避设计在美国正常销售。。

事实：；支持：EVD-BRIEF@1 E1 (来自模型的既有印象，本阶段没有查证。)；反证：

[推导] [推导] 全球一年约 500 万到 650 万枚，其中有披露支持的约 445 万枚，Oura 约占这部分的八成。 (CLM-S02-SIZE@1)

范围：全球，约 2025-07 至 2026-06；限制：三星与其余品牌没有披露，区间里这部分是没有依据的假设；各公司时段不一致。；可推翻：三星或其他品牌披露年销量超过 200 万枚。。

事实：FACT-IND-UNITS@1, FACT-OURA-UNITS-TTM@1；支持：EVD-OURA-S1-TC@1 E4 (招股书口径的销量，经新闻转述，未核对原文。), EVD-UH-TC-SEP@1 E2 (负责人口头陈述的年化收入。), EVD-RC-800K@1 E2 (公司宣传口径，未经审计。)；反证：

[推导] [推导] 专利是新品牌在美国销售的持续性门槛：已知的出路只有付专利费、反复改设计、退出美国三种，费率保密。 (CLM-S02-PATENT@1)

范围：美国；限制：不是法律意见；与三星的纠纷尚无结果；上诉未决。；可推翻：联邦巡回上诉法院推翻核心专利，或 Oura 公开一个小品牌负担得起的费率。。

事实：；支持：EVD-ITC-1398@1 E5 (监管机构的终裁公告。), EVD-OURA-LICENSE@1 E2 (Oura 自己列出的被许可方。), EVD-UH-SUIT2@1 E3 (改设计后再次被诉，新闻报道法院文件。)；反证：

[推导] [推导] 价值链里利润最厚的是订阅，但目前只有 Oura 收得上来：会员费占收入 20%、毛利率 89%，其余品牌多数不收订阅费。 (CLM-S02-SUBSCRIPTION@1)

范围：全球；限制：其余品牌的订阅收入多数没有披露。；可推翻：另一家品牌披露订阅收入占比超过 15%。。

事实：；支持：EVD-OURA-S1-TNW@1 E4 (招股书口径，经新闻转述。), EVD-UH-FY25@1 E3 (Ultrahuman 订阅只占收入约 5%。)；反证：

[推导] [推导] 品类处在成长期，但头部已出现利润压力，小品牌有退出先例。 (CLM-S02-STAGE@1)

范围：全球，2023 至 2026；限制：只有少数公司有披露；一个季度的亏损不足以判断趋势。；可推翻：Oura 后续季度恢复盈利且单枚收入回升。。

事实：；支持：EVD-OURA-S1-TNW@1 E4 (增长 74%，同时最近一季经营亏损，单枚收入连降。), EVD-MOVANO-FY25@1 E3 (Movano 收入萎缩后退出。), EVD-OURA-IPO-POSTPONE@1 E4 (上市推迟。)；反证：

[推导] [推导] 首选假设是轮班与夜班人群，从中国大陆的护士切入：没有找到专门面向他们的戒指，与澄序的睡眠算法重合，且避开美国的专利门槛。 (CLM-S03-RECOMMEND@2)

范围：中国大陆；限制：细分在用户研究之前划定；“没有品牌专门做”不等于有需求。用户研究之后：理由之一已被推翻，首选是否保留交由机会阶段重新比较。；可推翻：用户研究找不到轮班者的特殊抱怨，或显示护士上班不能戴戒指。。

事实：；支持：EVD-BRIEF@1 E1 (澄序的能力来自任务书假设。), EVD-NHC-2024@1 E5 (护士人数为官方统计。), EVD-ITC-1398@1 E5 (专利执法发生在美国。)；反证：EVD-UR-AS-UH@1 (“没有专门面向他们的戒指”不成立：Ultrahuman 已有倒班模式。), EVD-UR-TPO-SHIFT@1 (轮班者的抱怨存在，但用户研究没有找到任何护士。)

[推导] [推导] 护士群体的潜在购买人数基准约 9.5 万人，三档相差近 8 倍；澄序第一年现实可得约 0.3 万至 3 万枚。 (CLM-S03-TAM@1)

范围：中国大陆；限制：夜班比例和购买意愿都是没有依据的假设；护士之外的倒班者没有官方总数，未计入。；可推翻：找到护士夜班比例或同类产品在护士中的渗透数据。。

事实：FACT-SHIFT-TAM@1, FACT-SHIFT-SOM@1；支持：EVD-NHC-2024@1 E5 (官方人数。), EVD-ISHO-SALES@1 E2 (媒体统计的起步销量，未核实。)；反证：

[推导] [推导] “临床工作不能戴手表所以戒指有优势”这个说法不牢靠：各地规范对戒指的态度不一，带传感器的戒指是否算素圈没有依据。 (CLM-S03-FORMFACTOR@1)

范围：中国大陆、美国、苏格兰；限制：医院的内部规定可能比国家规范更严，没有查到。；可推翻：找到医院明确允许或禁止智能戒指的规定。。

事实：；支持：EVD-WST313@1 E5 (中国规范只在外科手消毒要求摘除手部饰物。), EVD-CDC-HH@1 E5 (美国把日常戴戒指列为未解决的问题。), EVD-NIPCM@1 E5 (苏格兰允许一枚素圈戒指。)；反证：

[来源] [来源] 六款产品里没有一款把轮班或夜班人群写进定位；各家的人群描述都停留在“关注睡眠、恢复、健康的人”。 (CLM-S04-NOSEGMENT@2)

范围：美国与中国大陆，2026-12；限制：只读了产品页和发布报道，应用内是否有倒班模式没有逐一核实。用户研究阶段按本条的推翻条件将其推翻：产品页的定位文字里确实没有轮班人群，但应用内已有对应功能。；可推翻：任何一款产品的应用内提供按班次调整的睡眠分析。。

事实：；支持：EVD-OURA-STORE@1 E2 (官方产品页。), EVD-UH-STORE@1 E2 (官方产品页。), EVD-RC-SITE@1 E2 (官方首页。), EVD-ISHO-LAUNCH@1 E2 (发布报道。)；反证：EVD-UR-AS-UH@1 (用户研究发现 Ultrahuman 应用内已有倒班模式，夜班用户对比后选择了它。), EVD-UR-TPU-SHIFT@1 (倒班模式被用户称有用。)

[来源] [来源] 最新一代戒指的最小尺码是 5 号或 6 号：Oura Ring 5 和 RingConn Gen 3 从 6 号起，三星和 Ultrahuman 从 5 号起，Amazfit 只有三个尺码。 (CLM-S04-SIZEFLOOR@1)

范围：美国，2026 年；限制：没有找到东亚女性手指尺码分布，不知道有多少人被排除。；可推翻：找到尺码分布数据显示 5 号以下的需求很小。。

事实：；支持：EVD-5KR-BEST@1 E3 (横评汇总。), EVD-SAM-SUPPORT@1 E2 (官方规格。), EVD-NBC-RC3@1 E3 (独立评测。)；反证：

[实测] [实测] 多篇独立评测一致指出戒指在握持类或高强度运动中心率不准。 (CLM-S04-EXERCISE@1)

范围：美国与欧洲，2026 年；限制：都是单人评测，不是对照研究。；可推翻：出现对照研究显示戒指运动心率与胸带一致。。

事实：；支持：EVD-AA-RING5@1 E3 (握划船把手时心率下降。), EVD-NBC-RC3@1 E3 (运动心率反应慢。), EVD-ENG-UHPRO@1 E3 (漏记约一小时活动。)；反证：

[来源] [来源] 只有 Oura 有同行评议的睡眠分期验证，且由 Oura 出资；其余品牌没有找到任何公开的验证研究。 (CLM-S04-VALIDATION@1)

范围：全球，截至 2026-12；限制：没找到不等于不存在；Ring 5 本身没有验证研究。；可推翻：其他品牌发表独立的多导睡眠图对比研究。。

事实：；支持：EVD-OURA-PSG@1 E4 (同行评议论文，厂商出资，只见摘要。), EVD-5KR-BEST@1 E3 (横评指出 RingConn 无验证研究。)；反证：

[推导] [推导] 中国大陆的供给两头有货、中间缺少被验证的选择：三星 2999 元，白牌几十到几百元，新品牌 1799 元起但没有独立评测，头部没有找到官方在售渠道。 (CLM-S04-CHINA@1)

范围：中国大陆，2026 年；限制：中国大陆的在售产品没有系统盘点，RingConn 的国内价格未找到。；可推翻：盘点显示中国大陆已有多款 1000 至 2000 元、有独立评测的戒指。。

事实：；支持：EVD-ISHO-LAUNCH@1 E2 (发布报道。), EVD-ISHO-SALES@1 E2 (起步销量小。), EVD-SAM-PRICE@1 E2 (价格报道。)；反证：

[来源] [来源] 266 条公开陈述里，提到最多的是电池衰减（64 条，40 条行为）和售后更换（56 条），横跨所有品牌，集中在 10 到 18 个月。 (CLM-S05-TOPTHEMES@1)

范围：公开评论中的已购用户，2024-06 至 2026-12；限制：条数不是比例；采样有关键词引导；部分来源经自动摘要转述。；可推翻：补齐亚马逊和中文电商评论后，电池不再是提及最多的问题。。

事实：；支持：EVD-UR-TPO@1 E2 (Trustpilot，偏向故障与纠纷。), EVD-UR-SC@1 E2 (售后求助版。), EVD-UR-HN-DRAWER@1 E2 (技术社区评论。)；反证：

[推导] [推导] 轮班者的痛点真实但证据弱：12 条里只有 3 条是行为，没有找到护士；而且 Ultrahuman 已经有倒班模式，用过的人满意。 (CLM-S05-SHIFT@1)

范围：公开评论，以英文渠道为主；限制：没有访谈；中文渠道缺失；关键词搜索可能漏掉不用“shift”一词的人。；可推翻：访谈找到大量倒班者对现有产品的具体不满，且 Ultrahuman 在中国大陆不可得。。

事实：；支持：EVD-UR-TPO-SHIFT@1 E2 (倒班用户退款换品牌。), EVD-UR-AS-QRING@1 E2 (多条白天睡眠不记录的抱怨，同一个白牌应用。), EVD-UR-AS-ZEPP@1 E2 (夜班睡眠被当作小睡。)；反证：EVD-UR-AS-UH@1 (夜班用户在对比后选择 Ultrahuman 并满意。), EVD-UR-TPU-SHIFT@1 (倒班模式被称有用。)

[推导] [推导] 女性周期是证据最多、行为最多的人群，失败集中在不收订阅费的和低价的戒指：按日历推算、忽略体温，换机时断档。 (CLM-S05-CYCLE@1)

范围：公开评论中的已购用户；限制：条数受关键词引导；更年期证据太少。；可推翻：中文渠道或访谈显示国内女性用户对现有周期功能满意。。

事实：；支持：EVD-UR-AS-QRING@1 E2 (不规律周期不受支持。), EVD-UR-TPO-CYCLE@1 E2 (换机断档。), EVD-UR-TPR@1 E2 (不收费品牌的周期功能被批评。)；反证：EVD-UR-TPO-CYCLE@1 (有 Oura 用户认为预测准确、孕期功能满意。)

[来源] [来源] 中国大陆用户几乎没有覆盖：266 条里只有 8 条中文，知乎、什么值得买、京东、小红书都没有读到。 (CLM-S05-NOCHINA@1)

范围：本次采样；限制：这是本阶段对澄序最大的缺口。；可推翻：补齐中文渠道。。

事实：；支持：EVD-UR-AS-OURA-CN@1 E2 (仅有的中文来源之一。)；反证：

[推导] [推导] 六个机会里，“会员含换新”和“女性周期”并列靠前：前者回应的是提及最多的痛点，后者是行为证据最多的人群。两者可以合成一个概念。轮班人群降为一项功能，不再作为首选细分。 (CLM-S06-RANK@1)

范围：澄序（假设）的进入决策；限制：两个机会都有维度留空，区间重叠，分不出先后；评分由模型给出，权重用默认值。；可推翻：中文渠道或国内访谈显示国内用户的主要痛点不同。。

事实：；支持：EVD-UR-TPO@1 E2 (电池衰减和更换纠纷。), EVD-UR-AS-QRING@1 E2 (周期按日历推算、白天睡眠不记录。), EVD-UR-AS-UH@1 E2 (倒班模式已有对手。)；反证：

[推导] [推导] 没有一个可推进的机会在“需求”和“商业”两项硬性风险上通过：前两名的商业项都是不清楚，要先核算换新成本、读中文渠道。 (CLM-S06-NOGATEPASS@1)

范围：澄序（假设）的进入决策；限制：硬性风险由模型判断，没有预先约定的通过线。；可推翻：换新成本核算和中文渠道给出明确结论。。

事实：；支持：EVD-UR-AS-OURA-CN@1 E2 (中文样本只有 8 条。), EVD-TI-BOM@1 E3 (器件成本只有参考。)；反证：

[推导] [推导] 建议以“公版戒指加会员换新”为目标概念，面向记录周期和备孕的女性；先读中文渠道、核算换新成本，两项都通过再找代工。 (CLM-S07-CONCEPT@1)

范围：澄序（假设）的进入决策；限制：目标人群的痛点来自英文渠道为主的评论；头部会员是否含换新未核对条款；没有原型和用户测试。；可推翻：中文渠道显示国内痛点不同，或换新成本超过会员收入的 70%。。

事实：；支持：EVD-UR-TPO@1 E2 (电池衰减和更换纠纷是提及最多的痛点。), EVD-UR-AS-QRING@1 E2 (低价戒指的周期按日历推算。), EVD-BRIEF@1 E1 (澄序的强项和约束来自任务书假设。)；反证：

[推导] [推导] 概念二的差异化是位置优势（国内可买可修、已有会员关系），不是技术壁垒；头部进入中国或国内品牌推出会员换新，差异就会缩小。 (CLM-S07-NOMOAT@1)

范围：中国大陆的女性周期细分；限制：国内品牌的周期和售后情况未知。；可推翻：国内已有品牌提供会员换新和体温周期预测。。

事实：；支持：EVD-UR-AS-OURA-CN@1 E2 (头部不在中国大陆销售和售后。), EVD-OURA-MEMBER@1 E2 (Oura 的女性用户基础。)；反证：

## requirements 版本化记录

```json
[
  {
    "id": "REQ-BATTERY-LONGEVITY",
    "version": 1,
    "user_segment": "各品牌的已购用户",
    "scenario_refs": [],
    "raw_expression": "用了 10 到 16 个月，电池从一周掉到不到一天（转述）",
    "jtbd": "买一次能用好几年",
    "pain": "电池衰减后无法更换，只能换新；更换政策不一",
    "frequency": "64 条提及，40 条行为，所有品牌都有",
    "intensity": "高：涉及重新购买或放弃",
    "current_solution": "申请更换、付费换新、放弃",
    "payment_behavior": "有人付费更换，有人重买，有人放弃",
    "sampling": "266 条公开第一手陈述（149 条行为、117 条看法），2024-06 至 2026-12；Trustpilot 144、苹果应用商店 59、Hacker News 47、其他 16；有关键词引导，中文仅 8 条",
    "status": "partial",
    "scope": "公开评论中的已购用户",
    "limitations": "Trustpilot 和三星社区偏向故障；条数不是比例",
    "evidence_refs": [
      {
        "id": "EVD-UR-TPO",
        "version": 1
      },
      {
        "id": "EVD-UR-TPU",
        "version": 1
      },
      {
        "id": "EVD-UR-SC",
        "version": 1
      },
      {
        "id": "EVD-UR-HN-DRAWER",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-DATA-CONTINUITY",
    "version": 1,
    "user_segment": "备孕女性和依赖连续数据的人",
    "scenario_refs": [],
    "raw_expression": "换新戒指时旧的先被停用，中间断了数据（转述）",
    "jtbd": "换设备或更新应用时数据不断档",
    "pain": "换机断档、更新后功能消失、未同步数据丢失",
    "frequency": "约 10 条提及，多为行为",
    "intensity": "高：备孕时断档影响判断",
    "current_solution": "忍受断档",
    "payment_behavior": "会员费照扣",
    "sampling": "266 条公开第一手陈述（149 条行为、117 条看法），2024-06 至 2026-12；Trustpilot 144、苹果应用商店 59、Hacker News 47、其他 16；有关键词引导，中文仅 8 条",
    "status": "partial",
    "scope": "公开评论中的已购用户",
    "limitations": "条数少",
    "evidence_refs": [
      {
        "id": "EVD-UR-TPO-CYCLE",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-QRING",
        "version": 1
      },
      {
        "id": "EVD-UR-HN-DRAWER",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-CYCLE-TEMP",
    "version": 1,
    "user_segment": "记录周期、备孕、怀孕的女性",
    "scenario_refs": [],
    "raw_expression": "周期 30 到 55 天，应用按日历推算，不用测到的体温（转述）",
    "jtbd": "用体温判断排卵和周期，支持不规律周期和怀孕",
    "pain": "低价和不收费戒指按日历推算；不支持怀孕；不能接入已在用的生育工具",
    "frequency": "32 条提及，15 条行为",
    "intensity": "中高",
    "current_solution": "Natural Cycles、单独的周期应用、苹果手表",
    "payment_behavior": "有人专为免费周期功能买 RingConn；有人买了第四枚 Evie",
    "sampling": "266 条公开第一手陈述（149 条行为、117 条看法），2024-06 至 2026-12；Trustpilot 144、苹果应用商店 59、Hacker News 47、其他 16；有关键词引导，中文仅 8 条",
    "status": "partial",
    "scope": "公开评论中的已购用户",
    "limitations": "Oura 的同类功能多数被称赞；失败集中在低价和不收费品牌",
    "evidence_refs": [
      {
        "id": "EVD-UR-TPO-CYCLE",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-QRING",
        "version": 1
      },
      {
        "id": "EVD-UR-TPR",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-EVIE",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-NO-SUBSCRIPTION",
    "version": 1,
    "user_segment": "对价格敏感、反感订阅的用户",
    "scenario_refs": [],
    "raw_expression": "为订阅费不升级；为免订阅费选了别家（转述）",
    "jtbd": "买断后不再付费",
    "pain": "订阅费；付费插件被视为变相收费",
    "frequency": "38 条提及，26 条行为",
    "intensity": "中",
    "current_solution": "选择不收费品牌",
    "payment_behavior": "有人换到不收费品牌后抱怨硬件更差又换回来",
    "sampling": "266 条公开第一手陈述（149 条行为、117 条看法），2024-06 至 2026-12；Trustpilot 144、苹果应用商店 59、Hacker News 47、其他 16；有关键词引导，中文仅 8 条",
    "status": "partial",
    "scope": "公开评论中的已购用户",
    "limitations": "Hacker News 天然反感订阅",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN-SUB",
        "version": 1
      },
      {
        "id": "EVD-UR-TPR",
        "version": 1
      },
      {
        "id": "EVD-UR-TPU",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-TRAINING-WEAR",
    "version": 1,
    "user_segment": "力量训练、攀岩、格斗运动者",
    "scenario_refs": [],
    "raw_expression": "握杠会刮花，只能摘下来，最该记录的时候没记录（转述）",
    "jtbd": "训练时也能戴、训练也被记录",
    "pain": "不舒服、刮花、丢失；没有力量训练模式",
    "frequency": "24 条提及，13 条行为",
    "intensity": "中",
    "current_solution": "改戴手表或胸带；便宜戒指当一次性；保护套",
    "payment_behavior": "有人试戴 48 小时后没买；有人丢了没再买",
    "sampling": "266 条公开第一手陈述（149 条行为、117 条看法），2024-06 至 2026-12；Trustpilot 144、苹果应用商店 59、Hacker News 47、其他 16；有关键词引导，中文仅 8 条",
    "status": "partial",
    "scope": "公开评论中的已购用户",
    "limitations": "也有人对训练时摘下无所谓",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN-GYM",
        "version": 1
      },
      {
        "id": "EVD-UR-TPO",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-SHIFT-SLEEP",
    "version": 1,
    "user_segment": "夜班、倒班、晚班劳动者",
    "scenario_refs": [],
    "raw_expression": "应用默认晚上睡觉，白天的睡眠完全不记录（转述）",
    "jtbd": "不管什么时候睡、睡几段都被正确记录",
    "pain": "白天和分段睡眠被丢弃、记成小睡或记到错误的日期；不能手动编辑",
    "frequency": "12 条提及，3 条行为",
    "intensity": "中：数据缺失，但不至于不能用",
    "current_solution": "换 Ultrahuman（有倒班模式）；同时戴苹果手表",
    "payment_behavior": "有人申请退款并换品牌",
    "sampling": "266 条公开第一手陈述（149 条行为、117 条看法），2024-06 至 2026-12；Trustpilot 144、苹果应用商店 59、Hacker News 47、其他 16；有关键词引导，中文仅 8 条",
    "status": "partial",
    "scope": "公开评论中的已购用户，以英文渠道为主",
    "limitations": "以看法为主；5 条来自同一个白牌应用；没有找到护士；已有对手在做",
    "evidence_refs": [
      {
        "id": "EVD-UR-TPO-SHIFT",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-QRING",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-UH",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-ZEPP",
        "version": 1
      },
      {
        "id": "EVD-UR-TPU-SHIFT",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-APNEA-CREDIBLE",
    "version": 1,
    "user_segment": "睡眠呼吸暂停患者及疑似者",
    "scenario_refs": [],
    "raw_expression": "医生不认戒指的数据，退货（转述）",
    "jtbd": "先发现问题，再看治疗有没有效果，数据能给医生看",
    "pain": "功能读不出数、耗电；医生不认",
    "frequency": "25 条提及，17 条行为",
    "intensity": "高，但涉及医疗器械边界",
    "current_solution": "医用血氧戒指、呼吸机数据、苹果手表",
    "payment_behavior": "有人退货；也有人由此去做检查并接受治疗",
    "sampling": "266 条公开第一手陈述（149 条行为、117 条看法），2024-06 至 2026-12；Trustpilot 144、苹果应用商店 59、Hacker News 47、其他 16；有关键词引导，中文仅 8 条",
    "status": "partial",
    "scope": "公开评论中的已购用户",
    "limitations": "任务书排除需要医疗器械注册的功能",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN-APNEA",
        "version": 1
      },
      {
        "id": "EVD-UR-TPR",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-CN-LOCAL",
    "version": 1,
    "user_segment": "中国大陆和港台用户",
    "scenario_refs": [],
    "raw_expression": "会员费一样，中文版功能少，AI 功能被拿掉（转述）",
    "jtbd": "在本地买得到、修得了、功能不缩水",
    "pain": "头部不在当地销售和售后；本地化缩水",
    "frequency": "8 条提及，3 条行为",
    "intensity": "未知",
    "current_solution": "不明",
    "payment_behavior": "无",
    "sampling": "266 条公开第一手陈述（149 条行为、117 条看法），2024-06 至 2026-12；Trustpilot 144、苹果应用商店 59、Hacker News 47、其他 16；有关键词引导，中文仅 8 条",
    "status": "pending",
    "scope": "中文应用商店评论",
    "limitations": "中文渠道几乎没有读到，证据很弱",
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-OURA-CN",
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
    "id": "OPP-DURABLE-MEMBER",
    "version": 1,
    "name": "会员含换新：电池衰减或损坏时以旧换新，数据不断档",
    "requirement_refs": [
      {
        "id": "REQ-BATTERY-LONGEVITY",
        "version": 1
      },
      {
        "id": "REQ-DATA-CONTINUITY",
        "version": 1
      },
      {
        "id": "REQ-NO-SUBSCRIPTION",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-OURA-RING-5",
        "version": 1
      },
      {
        "id": "PROD-GALAXY-RING",
        "version": 1
      },
      {
        "id": "PROD-ULTRAHUMAN-RING-PRO",
        "version": 1
      },
      {
        "id": "PROD-RINGCONN-GEN-3",
        "version": 1
      },
      {
        "id": "PROD-AMAZFIT-HELIO-RING",
        "version": 1
      },
      {
        "id": "PROD-ISHO-RING",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "所有品牌都在 10 到 18 个月出现电池衰减，戒指密封无法换电池；更换政策不一，有人被拒或拿到翻新机，换机时数据断档。订阅费被反感，部分原因是付了钱却得不到硬件保障。没有一家把“电池衰减就换新”写进会员权益。",
    "scores": {
      "user_value": 4,
      "demand_intensity": 4,
      "differentiation": 3,
      "technical_feasibility": 3,
      "business_value": null,
      "market_space": null
    },
    "score_basis": {
      "user_value": "故障时产品不可用，导致重买或放弃；会员费也因此显得不值。",
      "demand_intensity": "电池 64 条（40 条行为）、售后 56 条，是提及最多的两类，横跨所有品牌；但 Trustpilot 和三星社区偏向故障。",
      "differentiation": "头部的会员费不含换新（从评论推断，未核对条款）；把会员费和硬件保障绑在一起，正好回应订阅反感。对手容易跟进，所以只给 3 分。",
      "technical_feasibility": "不需要新硬件技术，难点在换新物流、翻新和数据迁移；澄序在国内有订阅运营经验（任务书假设），售后体系没有。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-UR-TPO",
        "version": 1
      },
      {
        "id": "EVD-UR-TPU",
        "version": 1
      },
      {
        "id": "EVD-UR-SC",
        "version": 1
      },
      {
        "id": "EVD-UR-HN-DRAWER",
        "version": 1
      },
      {
        "id": "EVD-UR-TPO-CYCLE",
        "version": 1
      }
    ],
    "counterevidence_refs": [
      {
        "id": "EVD-UR-TPO",
        "version": 1
      }
    ],
    "hard_gates": {
      "demand": "Conditional",
      "engineering": "Conditional",
      "business": "Unknown",
      "privacy_safety": "Pass",
      "strategy_resources": "Conditional",
      "ip": "Unknown"
    },
    "falsifier": "核算显示每位会员在会员期内的换新成本超过会员收入；或访谈显示用户不愿为“保障”付会员费。",
    "next_validation": "用公开拆机和器件价格估算单枚成本，按 12 到 18 个月衰减算出换新成本，再看会员价需要多高。",
    "status": "Shortlisted"
  },
  {
    "id": "OPP-CYCLE-TEMP",
    "version": 1,
    "name": "记录周期和备孕的女性：真正用体温、支持不规律周期、换机不断档",
    "requirement_refs": [
      {
        "id": "REQ-CYCLE-TEMP",
        "version": 1
      },
      {
        "id": "REQ-DATA-CONTINUITY",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-OURA-RING-5",
        "version": 1
      },
      {
        "id": "PROD-RINGCONN-GEN-3",
        "version": 1
      },
      {
        "id": "PROD-GALAXY-RING",
        "version": 1
      },
      {
        "id": "PROD-ISHO-RING",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "低价和不收费的戒指按日历推算周期，不用测到的体温，不支持 30 天以上的不规律周期和怀孕；备孕期换机断档。Oura 的同类功能多数被称赞。",
    "scores": {
      "user_value": 4,
      "demand_intensity": 3,
      "differentiation": 2,
      "technical_feasibility": 3,
      "business_value": 3,
      "market_space": null
    },
    "score_basis": {
      "user_value": "备孕和周期管理是每天都看的用途，断档直接影响判断。",
      "demand_intensity": "32 条，15 条行为；条数受关键词搜索影响，更年期证据很少。",
      "differentiation": "Oura 在这里最强（约 72% 会员是女性），唯一专做女性的戒指品牌已退出。在中国大陆头部不销售，但国内品牌是否已做好周期功能未知。",
      "technical_feasibility": "体温传感是标配；澄序的强项是睡眠分期和心率变异，没有周期算法，需要验证数据。",
      "business_value": "周期管理适合会员制，与澄序的订阅运营相符；但订阅本身被反感。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-QRING",
        "version": 1
      },
      {
        "id": "EVD-UR-TPO-CYCLE",
        "version": 1
      },
      {
        "id": "EVD-UR-TPR",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-EVIE",
        "version": 1
      }
    ],
    "counterevidence_refs": [
      {
        "id": "EVD-OURA-MEMBER",
        "version": 1
      },
      {
        "id": "EVD-UR-TPO-CYCLE",
        "version": 1
      }
    ],
    "hard_gates": {
      "demand": "Conditional",
      "engineering": "Conditional",
      "business": "Unknown",
      "privacy_safety": "Conditional",
      "strategy_resources": "Conditional",
      "ip": "Unknown"
    },
    "falsifier": "中文渠道显示国内女性用户对现有周期功能满意；或周期预测必须宣称避孕或辅助生育才有人买（触碰医疗器械边界）。",
    "next_validation": "读京东和小红书上国内戒指的周期功能评价；访谈 8 至 10 位用戒指或手表记录周期的女性。",
    "status": "Shortlisted"
  },
  {
    "id": "OPP-SHIFT-CN",
    "version": 1,
    "name": "中国大陆的轮班者：白天和分段睡眠被正确记录",
    "requirement_refs": [
      {
        "id": "REQ-SHIFT-SLEEP",
        "version": 1
      },
      {
        "id": "REQ-CN-LOCAL",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-OURA-RING-5",
        "version": 1
      },
      {
        "id": "PROD-ULTRAHUMAN-RING-PRO",
        "version": 1
      },
      {
        "id": "PROD-AMAZFIT-HELIO-RING",
        "version": 1
      },
      {
        "id": "PROD-ISHO-RING",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "Oura、低价白牌和 Zepp 的应用会丢弃白天睡眠或记到错误日期；Ultrahuman 已有倒班模式，用户满意。它在中国大陆是否可买未知。",
    "scores": {
      "user_value": 3,
      "demand_intensity": 2,
      "differentiation": 3,
      "technical_feasibility": 4,
      "business_value": 2,
      "market_space": 1
    },
    "score_basis": {
      "user_value": "数据缺失让产品对这群人基本没用，但不至于有健康后果。",
      "demand_intensity": "12 条，3 条行为，5 条来自同一个白牌应用；没有找到护士。",
      "differentiation": "海外已有对手；国内是否有对手未知。",
      "technical_feasibility": "分段睡眠识别正是澄序的睡眠算法强项（任务书假设）。",
      "business_value": "首年可得量约 1 万人，测算三档相差近 8 倍，撑不起 1200 万元的投入。",
      "market_space": "可服务人群约 9.5 万人（只算了护士），是六个候选里最小的。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-UR-TPO-SHIFT",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-QRING",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-ZEPP",
        "version": 1
      },
      {
        "id": "EVD-NHC-2024",
        "version": 1
      }
    ],
    "counterevidence_refs": [
      {
        "id": "EVD-UR-AS-UH",
        "version": 1
      },
      {
        "id": "EVD-UR-TPU-SHIFT",
        "version": 1
      }
    ],
    "hard_gates": {
      "demand": "Unknown",
      "engineering": "Pass",
      "business": "Conditional",
      "privacy_safety": "Pass",
      "strategy_resources": "Pass",
      "ip": "Unknown"
    },
    "falsifier": "国内访谈找到大量轮班者对现有产品的具体不满，且 Ultrahuman 在国内买不到：差异化和需求强度都要上调。",
    "next_validation": "不单独立项；把倒班模式作为任何概念都要有的功能，代价低，又能顺带验证这个人群。",
    "status": "Evaluated"
  },
  {
    "id": "OPP-TRAINING-WEAR",
    "version": 1,
    "name": "力量训练者：训练时也能戴、训练也被记录",
    "requirement_refs": [
      {
        "id": "REQ-TRAINING-WEAR",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-OURA-RING-5",
        "version": 1
      },
      {
        "id": "PROD-ULTRAHUMAN-RING-PRO",
        "version": 1
      },
      {
        "id": "PROD-AMAZFIT-HELIO-RING",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "金属戒指握杠刮花、不舒服，只能摘下；没有力量训练模式。厂商自己用与手表、胸带合并数据来弥补。",
    "scores": {
      "user_value": 3,
      "demand_intensity": 3,
      "differentiation": 2,
      "technical_feasibility": 2,
      "business_value": null,
      "market_space": null
    },
    "score_basis": {
      "user_value": "最该记录的时候没记录。",
      "demand_intensity": "24 条，13 条行为。",
      "differentiation": "厂商已在用多设备合并数据补这个短板。",
      "technical_feasibility": "握持时的佩戴和运动心率是戒指形态的共同短板，澄序没有运动算法。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN-GYM",
        "version": 1
      },
      {
        "id": "EVD-UR-TPO",
        "version": 1
      }
    ],
    "counterevidence_refs": [],
    "hard_gates": {
      "demand": "Conditional",
      "engineering": "Fail",
      "business": "Unknown",
      "privacy_safety": "Pass",
      "strategy_resources": "Fail",
      "ip": "Unknown"
    },
    "falsifier": "出现能在握持时稳定测心率的新结构。",
    "next_validation": "不推进。",
    "status": "Rejected"
  },
  {
    "id": "OPP-APNEA",
    "version": 1,
    "name": "睡眠呼吸暂停的发现和治疗跟踪",
    "requirement_refs": [
      {
        "id": "REQ-APNEA-CREDIBLE",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-RINGCONN-GEN-3",
        "version": 1
      },
      {
        "id": "PROD-OURA-RING-5",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "有人用戒指看哪几晚没戴呼吸机，也有人因医生不认数据而退货。",
    "scores": {
      "user_value": 4,
      "demand_intensity": 3,
      "differentiation": 2,
      "technical_feasibility": 2,
      "business_value": null,
      "market_space": null
    },
    "score_basis": {
      "user_value": "有健康后果。",
      "demand_intensity": "25 条，17 条行为。",
      "differentiation": "已有品牌提供呼吸暂停提示。",
      "technical_feasibility": "要做到医生认可，需要临床验证。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN-APNEA",
        "version": 1
      },
      {
        "id": "EVD-UR-TPR",
        "version": 1
      }
    ],
    "counterevidence_refs": [],
    "hard_gates": {
      "demand": "Conditional",
      "engineering": "Conditional",
      "business": "Unknown",
      "privacy_safety": "Fail",
      "strategy_resources": "Conditional",
      "ip": "Unknown"
    },
    "falsifier": "任务书放开医疗器械注册的限制。",
    "next_validation": "不推进；任务书排除需要医疗器械注册的功能。",
    "status": "Rejected"
  },
  {
    "id": "OPP-NO-FEE",
    "version": 1,
    "name": "买断、不收订阅费的戒指",
    "requirement_refs": [
      {
        "id": "REQ-NO-SUBSCRIPTION",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-RINGCONN-GEN-3",
        "version": 1
      },
      {
        "id": "PROD-GALAXY-RING",
        "version": 1
      },
      {
        "id": "PROD-AMAZFIT-HELIO-RING",
        "version": 1
      },
      {
        "id": "PROD-ULTRAHUMAN-RING-PRO",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "订阅费被反感，但五款里四款已经不收订阅费，换过去的人有人抱怨硬件更差又换回来。",
    "scores": {
      "user_value": 3,
      "demand_intensity": 3,
      "differentiation": 1,
      "technical_feasibility": 4,
      "business_value": 1,
      "market_space": null
    },
    "score_basis": {
      "user_value": "省钱。",
      "demand_intensity": "38 条，26 条行为。",
      "differentiation": "追赶者的共同卖点，不构成差异。",
      "technical_feasibility": "没有技术难点。",
      "business_value": "放弃了澄序唯一的商业强项（订阅运营）。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN-SUB",
        "version": 1
      },
      {
        "id": "EVD-UR-TPR",
        "version": 1
      }
    ],
    "counterevidence_refs": [
      {
        "id": "EVD-UR-TPU",
        "version": 1
      }
    ],
    "hard_gates": {
      "demand": "Pass",
      "engineering": "Pass",
      "business": "Fail",
      "privacy_safety": "Pass",
      "strategy_resources": "Fail",
      "ip": "Unknown"
    },
    "falsifier": "国内用户对会员制的接受度远低于海外。",
    "next_validation": "不推进。",
    "status": "Rejected"
  }
]
```

## concepts 版本化记录

```json
[
  {
    "id": "CON-APP-ONLY",
    "version": 1,
    "name": "概念一：先不做硬件",
    "opportunity_refs": [
      {
        "id": "OPP-CYCLE-TEMP",
        "version": 1
      }
    ],
    "requirement_refs": [
      {
        "id": "REQ-CYCLE-TEMP",
        "version": 1
      },
      {
        "id": "REQ-DATA-CONTINUITY",
        "version": 1
      },
      {
        "id": "REQ-BATTERY-LONGEVITY",
        "version": 1
      }
    ],
    "icp": "中国大陆 25 至 40 岁、记录周期或正在备孕的女性，已在用手机周期应用、手环或手表；首选澄序睡眠应用里的女性付费会员",
    "jtbd": "每天早上不用操作就知道自己处在周期哪个阶段、昨晚睡得怎样，换设备时记录不中断",
    "value_proposition": "不换设备就能用体温和睡眠数据看周期",
    "form": "澄序应用接入用户已有设备的体温和睡眠数据，不做硬件",
    "core_features": [
      "接入已有设备的体温与睡眠数据",
      "体温辅助的周期预测",
      "倒班模式"
    ],
    "excluded_features": [
      "任何新硬件",
      "会员换新"
    ],
    "alternatives": [
      "手机周期应用手动记录",
      "手环或手表",
      "Oura 等海外戒指（国内不销售）",
      "不收订阅费的低价戒指"
    ],
    "differentiation": "只能测周期分析有没有人用，测不到换新；国内设备能否导出体温未核实",
    "hypothesis_refs": [
      {
        "id": "HYP-D-CN-PAIN",
        "version": 1
      },
      {
        "id": "HYP-D-CYCLE-MEMBERS",
        "version": 1
      },
      {
        "id": "HYP-F-CYCLE-ALGO",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-QRING",
        "version": 1
      },
      {
        "id": "EVD-UR-TPO-CYCLE",
        "version": 1
      },
      {
        "id": "EVD-UR-TPO",
        "version": 1
      },
      {
        "id": "EVD-BRIEF",
        "version": 1
      }
    ]
  },
  {
    "id": "CON-ODM-MEMBER",
    "version": 1,
    "name": "概念二：公版戒指加会员换新",
    "opportunity_refs": [
      {
        "id": "OPP-CYCLE-TEMP",
        "version": 1
      },
      {
        "id": "OPP-DURABLE-MEMBER",
        "version": 1
      }
    ],
    "requirement_refs": [
      {
        "id": "REQ-CYCLE-TEMP",
        "version": 1
      },
      {
        "id": "REQ-DATA-CONTINUITY",
        "version": 1
      },
      {
        "id": "REQ-BATTERY-LONGEVITY",
        "version": 1
      }
    ],
    "icp": "中国大陆 25 至 40 岁、记录周期或正在备孕的女性，已在用手机周期应用、手环或手表；首选澄序睡眠应用里的女性付费会员",
    "jtbd": "每天早上不用操作就知道自己处在周期哪个阶段、昨晚睡得怎样，换设备时记录不中断",
    "value_proposition": "一枚真正用体温看周期和睡眠的戒指；会员期内电池衰减就换新，数据不断档",
    "form": "代工厂现成的戒指方案；澄序做算法、应用和会员",
    "core_features": [
      "体温、心率、心率变异和睡眠分期连续记录",
      "体温辅助的周期预测，支持不规律周期与怀孕标记",
      "倒班模式",
      "会员期内电池衰减或非人为损坏以旧换新",
      "换新与更新时数据完整迁移，新戒指激活后旧戒指才停用",
      "数据可导出",
      "试戴尺码套装"
    ],
    "excluded_features": [
      "避孕、辅助生育、疾病诊断等需要医疗器械注册的宣称",
      "血压、呼吸暂停、血氧异常提示",
      "力量训练和运动模式",
      "美国市场",
      "买断不收会员费的版本"
    ],
    "alternatives": [
      "手机周期应用手动记录",
      "手环或手表",
      "Oura 等海外戒指（国内不销售）",
      "不收订阅费的低价戒指"
    ],
    "differentiation": "差异在“国内可买可修 + 澄序已有的会员关系”，属于位置优势，不是技术壁垒；会员换新容易被模仿",
    "hypothesis_refs": [
      {
        "id": "HYP-D-CN-PAIN",
        "version": 1
      },
      {
        "id": "HYP-V-REPLACE-COST",
        "version": 1
      },
      {
        "id": "HYP-D-CYCLE-MEMBERS",
        "version": 1
      },
      {
        "id": "HYP-F-ODM",
        "version": 1
      },
      {
        "id": "HYP-F-CYCLE-ALGO",
        "version": 1
      },
      {
        "id": "HYP-F-NONMEDICAL",
        "version": 1
      },
      {
        "id": "HYP-U-SIZING",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-QRING",
        "version": 1
      },
      {
        "id": "EVD-UR-TPO-CYCLE",
        "version": 1
      },
      {
        "id": "EVD-UR-TPO",
        "version": 1
      },
      {
        "id": "EVD-BRIEF",
        "version": 1
      }
    ]
  },
  {
    "id": "CON-RENTAL",
    "version": 1,
    "name": "概念三：戒指只租不卖",
    "opportunity_refs": [
      {
        "id": "OPP-DURABLE-MEMBER",
        "version": 1
      }
    ],
    "requirement_refs": [
      {
        "id": "REQ-CYCLE-TEMP",
        "version": 1
      },
      {
        "id": "REQ-DATA-CONTINUITY",
        "version": 1
      },
      {
        "id": "REQ-BATTERY-LONGEVITY",
        "version": 1
      }
    ],
    "icp": "中国大陆 25 至 40 岁、记录周期或正在备孕的女性，已在用手机周期应用、手环或手表；首选澄序睡眠应用里的女性付费会员",
    "jtbd": "每天早上不用操作就知道自己处在周期哪个阶段、昨晚睡得怎样，换设备时记录不中断",
    "value_proposition": "入门门槛最低，只付会员费",
    "form": "戒指归澄序所有，退订时归还",
    "core_features": [
      "会员即含戒指",
      "退订回收与翻新"
    ],
    "excluded_features": [
      "避孕、辅助生育、疾病诊断等需要医疗器械注册的宣称",
      "血压、呼吸暂停、血氧异常提示",
      "力量训练和运动模式",
      "美国市场",
      "买断不收会员费的版本"
    ],
    "alternatives": [
      "手机周期应用手动记录",
      "手环或手表",
      "Oura 等海外戒指（国内不销售）",
      "不收订阅费的低价戒指"
    ],
    "differentiation": "前期占用大量现金，回收和翻新体系要从零建，可能超出 1200 万元约束",
    "hypothesis_refs": [
      {
        "id": "HYP-D-CN-PAIN",
        "version": 1
      },
      {
        "id": "HYP-V-REPLACE-COST",
        "version": 1
      },
      {
        "id": "HYP-F-ODM",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-QRING",
        "version": 1
      },
      {
        "id": "EVD-UR-TPO-CYCLE",
        "version": 1
      },
      {
        "id": "EVD-UR-TPO",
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
    "id": "HYP-D-CN-PAIN",
    "version": 1,
    "statement": "国内戒指用户的主要痛点与英文渠道相同：电池衰减、换新和数据断档",
    "category": "desirability",
    "importance": 5,
    "uncertainty": 5,
    "concept_refs": [
      {
        "id": "CON-APP-ONLY",
        "version": 1
      },
      {
        "id": "CON-ODM-MEMBER",
        "version": 1
      },
      {
        "id": "CON-RENTAL",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-OURA-CN",
        "version": 1
      },
      {
        "id": "EVD-UR-TPO",
        "version": 1
      }
    ],
    "success_criteria": "京东、小红书、什么值得买上至少 200 条有效评价中，电池、换新、断档相关的抱怨排在前三类",
    "failure_criteria": "排在前五类之外",
    "experiment_refs": [],
    "status": "pending"
  },
  {
    "id": "HYP-V-REPLACE-COST",
    "version": 1,
    "statement": "会员期内的换新成本能被会员收入覆盖",
    "category": "viability",
    "importance": 5,
    "uncertainty": 5,
    "concept_refs": [
      {
        "id": "CON-ODM-MEMBER",
        "version": 1
      },
      {
        "id": "CON-RENTAL",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-TI-BOM",
        "version": 1
      },
      {
        "id": "EVD-IFIXIT-RING5",
        "version": 1
      },
      {
        "id": "EVD-UR-SC",
        "version": 1
      }
    ],
    "success_criteria": "按两家代工报价和 12 至 18 个月衰减假设，会员期内预期换新成本不超过会员收入的 40%",
    "failure_criteria": "超过 70%",
    "experiment_refs": [],
    "status": "pending"
  },
  {
    "id": "HYP-D-CYCLE-MEMBERS",
    "version": 1,
    "statement": "澄序的女性付费会员愿意为体温周期功能买戒指",
    "category": "desirability",
    "importance": 5,
    "uncertainty": 4,
    "concept_refs": [
      {
        "id": "CON-APP-ONLY",
        "version": 1
      },
      {
        "id": "CON-ODM-MEMBER",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-QRING",
        "version": 1
      },
      {
        "id": "EVD-UR-TPO-CYCLE",
        "version": 1
      }
    ],
    "success_criteria": "访谈 10 位中至少 6 位能说出对现有周期工具的具体不满，且愿意试用",
    "failure_criteria": "不超过 3 位",
    "experiment_refs": [],
    "status": "pending"
  },
  {
    "id": "HYP-F-ODM",
    "version": 1,
    "statement": "公版戒指方案能在 12 个月、1200 万元内上市",
    "category": "feasibility",
    "importance": 4,
    "uncertainty": 4,
    "concept_refs": [
      {
        "id": "CON-ODM-MEMBER",
        "version": 1
      },
      {
        "id": "CON-RENTAL",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-BRIEF",
        "version": 1
      }
    ],
    "success_criteria": "两家代工厂排期不超过 9 个月，研发加模具报价不超过 900 万元",
    "failure_criteria": "排期超过 12 个月或报价超过 1200 万元",
    "experiment_refs": [],
    "status": "pending"
  },
  {
    "id": "HYP-F-CYCLE-ALGO",
    "version": 1,
    "statement": "体温辅助的周期预测对 30 天以上的不规律周期有效",
    "category": "feasibility",
    "importance": 4,
    "uncertainty": 4,
    "concept_refs": [
      {
        "id": "CON-APP-ONLY",
        "version": 1
      },
      {
        "id": "CON-ODM-MEMBER",
        "version": 1
      },
      {
        "id": "CON-RENTAL",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-QRING",
        "version": 1
      }
    ],
    "success_criteria": "20 位周期 30 天以上的志愿者戴样机 3 个周期，预测下次经期误差的中位数不超过 3 天",
    "failure_criteria": "超过 5 天",
    "experiment_refs": [],
    "status": "pending"
  },
  {
    "id": "HYP-F-NONMEDICAL",
    "version": 1,
    "statement": "周期功能的表述可以不按医疗器械管理",
    "category": "feasibility",
    "importance": 4,
    "uncertainty": 3,
    "concept_refs": [
      {
        "id": "CON-APP-ONLY",
        "version": 1
      },
      {
        "id": "CON-ODM-MEMBER",
        "version": 1
      },
      {
        "id": "CON-RENTAL",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-FDA-WELLNESS",
        "version": 1
      },
      {
        "id": "EVD-BRIEF",
        "version": 1
      }
    ],
    "success_criteria": "法务对照国内医疗器械分类规则审查宣传和应用文案后确认不需注册",
    "failure_criteria": "法务认为需要注册",
    "experiment_refs": [],
    "status": "pending"
  },
  {
    "id": "HYP-U-SIZING",
    "version": 1,
    "statement": "试戴套装能让大多数人一次选对尺码",
    "category": "usability",
    "importance": 3,
    "uncertainty": 3,
    "concept_refs": [
      {
        "id": "CON-ODM-MEMBER",
        "version": 1
      },
      {
        "id": "CON-RENTAL",
        "version": 1
      }
    ],
    "evidence_refs": [
      {
        "id": "EVD-BRIEF",
        "version": 1
      }
    ],
    "success_criteria": "小批量试戴中至少 85% 一次选对",
    "failure_criteria": "低于 70%",
    "experiment_refs": [],
    "status": "pending"
  }
]
```

## 来源

- EVD-BRIEF@1: 任务书：智能戒指，龙头之外还有哪个人群值得切（虚构公司画像与约束） — showcase 任务书；evidence/originals/brief.md；定位 全文；采集 2026-12-04T00:00:00Z；同源组 showcase-brief；摘录：我方画像与团队约束，均为假设

- EVD-OURA-S1-TNW@1: Oura IPO filing coverage — The Next Web；https://thenextweb.com/news/oura-ipo-filing-924m-loss-preferred-share-buyback；定位 正文；采集 2026-12-04T00:00:00Z；同源组 oura-s1；摘录：2026 财年前九个月收入 12.145 亿美元（同比 +74%）：硬件 9.74 亿，会员费 2.405 亿；最近一季经营亏损 500 万美元；每枚戒指平均收入 311、326、332 美元

- EVD-OURA-S1-5K@1: Oura IPO S-1 revenue — the5krunner；https://the5krunner.com/2026/09/04/oura-ipo-s1-revenue/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 oura-s1；摘录：2025 财年收入 9.079 亿美元，2024 财年 4.068 亿；毛利率 55%，会员费毛利率 89%；专利及申请超过 1140 项

- EVD-OURA-S1-MTD@1: 5 takeaways from Oura's IPO filing — MedTech Dive；https://www.medtechdive.com/news/5-takeaways-from-ouras-ipo-filing/829858/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 oura-s1；摘录：付费会员 500 万；约 94% 激活转付费；12 个月留存约 85%；约 72% 会员为女性；无自有工厂；销售集中于少数零售商；现有功能均按一般健康产品处理

- EVD-OURA-S1-TC@1: Oura files to go public — TechCrunch；https://techcrunch.com/2026/09/03/oura-files-to-go-public/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 oura-s1；摘录：过去十二个月售出 360 万枚戒指

- EVD-OURA-IPO-POSTPONE@1: Oura shelves its IPO — TechCrunch；https://techcrunch.com/2026/09/29/oura-shelves-its-2-2b-ipo-citing-uncertainty-in-the-market/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-oura-ipo-postpone；摘录：以市场不确定为由推迟上市

- EVD-OURA-55M@1: Oura surpasses 5.5 million rings sold — Business Wire；https://www.businesswire.com/news/home/20250922351288/en/URA-Surpasses-5.5-Million-Rings-Sold-and-Doubles-Revenue-for-the-Second-Year-in-a-Row-Empowering-Millions-to-Live-Better-Longer；定位 正文；采集 2026-12-04T00:00:00Z；同源组 oura-pr；摘录：累计售出超过 550 万枚；2024 年收入超过 5 亿美元

- EVD-UH-FY25@1: Ultrahuman FY25 results — Fitt Insider（新闻稿）；https://insider.fitt.co/press-release/ultrahuman-posts-breakout-fy25-results-with-profits-powered-by-a-growing-subscription-engine/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ultrahuman-statements；摘录：截至 2025 年 3 月的财年收入 6400 万美元，其中戒指 5840 万，订阅 320 万；净利润 820 万

- EVD-UH-TC-MAR@1: Ultrahuman ramps up U.S. push with Ring Pro — TechCrunch；https://techcrunch.com/2026/03/24/ultrahuman-ramps-up-u-s-push-with-ring-pro-as-oura-tightens-grip/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ultrahuman-statements；摘录：负责人称美国进口限制造成最多 5000 万美元销售损失；改设计的新款通过海关认定；Oura 称该认定不是最终结论

- EVD-UH-TC-SEP@1: Qualcomm backs Ultrahuman in $70M round — TechCrunch；https://techcrunch.com/2026/09/03/qualcomm-backs-ultrahuman-in-70m-round-on-bet-to-turn-smart-rings-into-computers/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ultrahuman-statements；摘录：年化收入约 1.4 亿美元，同比约 +45%；融资 7000 万美元

- EVD-UH-SUIT2@1: Oura sues rival Ultrahuman again — TechCrunch；https://techcrunch.com/2026/10/22/oura-sues-rival-ultrahuman-again-threatening-its-u-s-smart-ring-comeback/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-uh-suit2；摘录：Oura 以两天前授权的新专利和一项外观专利再次起诉，并把美国代工厂列为被告

- EVD-RC-800K@1: RingConn Gen 3 发布会报道 — Saiga NAK；https://saiganak.com/en/event/ringconn-gen-3-presentation/amp/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ringconn-statements；摘录：公司称累计销量超过 80 万枚，同比约 +300%

- EVD-RC-150K@1: RingConn at CES 2025 — PR Newswire；https://www.prnewswire.com/news-releases/ringconn-takes-center-stage-at-ces-2025-with-innovative-wearables-gen-2-and-gen-2-air-302347780.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ringconn-statements；摘录：公司称 2024 年底有超过 15 万用户

- EVD-MOVANO-FY25@1: Movano Q4 2025 summary — Quartr；https://quartr.com/events/movano-inc-move-q4-2025_FenPPdWk；定位 正文；采集 2026-12-04T00:00:00Z；同源组 movano；摘录：2025 年收入 40 万美元，上年 100 万；其后通过反向并购退出

- EVD-ITC-1398@1: Inv. No. 337-TA-1398 notice of final determination — USITC；https://www.usitc.gov/system/files/secretary/fed_reg_notices/337/337_1398_notice08212025sgl.pdf；定位 正文；采集 2026-12-04T00:00:00Z；同源组 itc-1398；摘录：认定 Ultrahuman 与 RingConn 违反 337 条款，发布有限排除令和停止令

- EVD-OURA-LICENSE@1: ITC action and patent licensing — Oura；https://ouraring.com/blog/itc-action-patent-infringement；定位 正文；采集 2026-12-04T00:00:00Z；同源组 oura-blog；摘录：Circular、RingConn、Omate 为付费被许可方；Noise 以同意令退出美国

- EVD-FDA-WELLNESS@1: New FDA guidance — Oura；https://ouraring.com/blog/new-fda-guidance/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 oura-blog；摘录：2026-01-06 的一般健康产品政策：血压等估计值在限于健康宣称、不提疾病和诊断阈值时可不按医疗器械管理

- EVD-HAPPY-BP@1: Happy Health cuffless BP clearance — MedCity News；https://medcitynews.com/2026/10/happy-healths-cuffless-bp-device-wins-fda-clearance/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-happy-bp；摘录：戒指形态的无袖带血压测量取得美国医疗器械许可

- EVD-IFIXIT-RING5@1: Oura Ring 5 teardown — Notebookcheck（转述 iFixit）；https://www.notebookcheck.net/Oura-Ring-5-teardown-reveals-ARM-chip-384-KB-RAM-and-impossible-repairs.1326712.0.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-ifixit-ring5；摘录：Ambiq Apollo 3 Blue 主控，10.2 毫安时电池，钛壳树脂灌封，无法维修

- EVD-TI-BOM@1: Oura Ring 4 cost summary — TechInsights（公开摘要）；https://www.techinsights.com/ja/node/59803；定位 正文；采集 2026-12-04T00:00:00Z；同源组 techinsights；摘录：拆机成本估算：物料成本低于 349 美元售价的 39%

- EVD-ZEPP-CUT@1: Amazfit slashes Helio Ring price — Notebookcheck；https://www.notebookcheck.net/Amazfit-slashes-Helio-Ring-s-price-by-up-to-43-in-Europe-and-the-US-makes-premium-services-free-for-existing-owners.895261.0.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-zepp-cut；摘录：降价最多 43%，高级服务对已有用户免费

- EVD-WHOOP-G@1: WHOOP raises $575 million — Business Wire；https://www.businesswire.com/news/home/20260331399622/en/WHOOP-Raises-$575-Million-at-$10.1-Billion-Valuation-to-Advance-Global-Health-Platform；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-whoop-g；摘录：会员超过 250 万；2025 年订单额增长 103%

- EVD-OURA-RING5@1: Oura unveils its Ring 5 — TechCrunch；https://techcrunch.com/2026/05/28/oura-unveils-its-ring-5-with-a-thinner-lighter-design-starting-at-399/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-oura-ring5；摘录：399 美元起；会员费每月 5.99 美元或每年 69.99 美元；血压趋势和夜间呼吸为健康功能

- EVD-NHC-2024@1: 2024 年我国卫生健康事业发展统计公报（摘要） — 中国政府网；https://www.gov.cn/lianbo/bumen/202512/content_7050152.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 nhc-2024；摘录：2024 年底注册护士 585.5 万，执业（助理）医师 508.2 万

- EVD-CENSUS-CN@1: 中国人口普查年鉴 2020 表 3-1 — 国家统计局；https://www.stats.gov.cn/sj/pcsj/rkpc/7rp/zk/html/A0301.xls；定位 正文；采集 2026-12-04T00:00:00Z；同源组 census-2020；摘录：女性 20 至 39 岁约 1.873 亿，40 至 54 岁约 1.614 亿（五岁组相加）

- EVD-CGSS-SHIFT@1: Shift work and wellbeing, CGSS 2021 — Frontiers in Psychology；https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2025.1561653/full；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-cgss-shift；摘录：1857 名受雇者：轮班 11.1%，固定夜班 1.3%；样本比例，未加权

- EVD-BLS-SHIFT@1: Job Flexibilities and Work Schedules 2017-2018 — US BLS；https://www.bls.gov/news.release/flex2.t07.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 bls-flex；摘录：夜班 3.6%，轮班 2.4%，合计约 850 万人；仅见搜索摘要

- EVD-WST313@1: 医务人员手卫生规范 WS/T 313-2019（转载） — 中国感染控制杂志；https://html.rhhz.net/ZGGRKZZZ/2020-1-93.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-wst313；摘录：只在外科手消毒一章要求先摘除手部饰物；未区分戒指与手表

- EVD-CDC-HH@1: Guideline for Hand Hygiene in Health-Care Settings — US CDC；https://www.cdc.gov/mmwr/preview/mmwrhtml/rr5116a1.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-cdc-hh；摘录：外科刷手前摘除戒指、手表和手镯；日常诊疗中戴戒指列为未解决的问题

- EVD-NIPCM@1: National Infection Prevention and Control Manual, chapter 1 — NHS Scotland；https://www.nipcm.hps.scot.nhs.uk/chapter-1-standard-infection-control-precautions-sicps/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-nipcm；摘录：手卫生前摘除手和手腕的饰物；允许一枚素圈金属戒指

- EVD-CSRS-2025@1: 2025 年中国睡眠健康调查报告（新华网报道） — 中国睡眠研究会；https://www.news.cn/digital/20250317/57c2d71307be40089fa6e0aeb137b623/c.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-csrs-2025；摘录：18 岁以上睡眠困扰率 48.5%，女性 51.1%；口径宽，含夜间如厕

- EVD-ISHO-SALES@1: ISHO 戒指首发销量的媒体统计 — 同花顺（转北京商报）；https://news.10jqka.com.cn/20261110/c681676544.shtml；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-isho-sales；摘录：截至 2026-11-10 京东约 1200 枚、天猫约 600 枚；媒体统计，未核实

- EVD-OURA-STORE@1: Oura Ring 5 product page — Oura；https://ouraring.com/store/rings/oura-ring-5；定位 正文；采集 2026-12-04T00:00:00Z；同源组 oura-site；摘录：399 / 499 美元；宽 6.09 毫米、厚 2.28 毫米、2 克起；钛；续航 6 至 9 天；红光、红外、绿光传感器与体温传感器；iOS 与 Android；自称全球最小的智能戒指

- EVD-OURA-MEMBER@1: Oura Membership — Oura 帮助中心；https://support.ouraring.com/hc/en-us/articles/4409086524819-Oura-Membership；定位 正文；采集 2026-12-04T00:00:00Z；同源组 oura-site；摘录：美国每月 5.99 美元或每年 69.99 美元；不付费只能看三项每日分数；首月包含

- EVD-ENG-RING5@1: Oura Ring 5 review — Engadget；https://engadget.com/2201675/oura-ring-5-review；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-eng-ring5；摘录：评分 9；实测约 9 天；必须订阅、高端配色加 100 美元；血压为算法推断；部分功能限美国；一夜未睡仍得睡眠 84 分

- EVD-AA-RING5@1: Oura Ring 5 review — Android Authority；https://www.androidauthority.com/oura-ring-5-review-3681682/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-aa-ring5；摘录：约每周充一次；夜间心率与参考设备接近；握划船把手时运动心率下降；充电盒另售；尺码与上一代不同

- EVD-OURA-PSG@1: Oura Gen3 与多导睡眠图的对比研究 — Sensors（PubMed）；https://pubmed.ncbi.nlm.nih.gov/39460013/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-oura-psg；摘录：35 名成人、一晚：各睡眠阶段灵敏度 76.0% 至 79.5%；由 Oura 资助、医院团队设计执行；仅见摘要

- EVD-5KR-BEST@1: Best smart ring roundup — the5krunner；https://the5krunner.com/best/best-wearables/best-smart-ring/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-5kr-best；摘录：多款横评：Ring 5 尺码 6 至 13，无法维修；Galaxy Ring 不支持 iPhone；RingConn 无公开验证研究、运动心率偏弱；Helio 仅三个尺码

- EVD-SAM-SUPPORT@1: Galaxy Ring specifications — 三星美国支持页；https://www.samsung.com/us/support/answer/ANS10003278；定位 正文；采集 2026-12-04T00:00:00Z；同源组 samsung-site；摘录：钛；尺码 5 至 15；宽 7 毫米、厚 2.6 毫米；2.3 至 3.2 克；电池 18 至 23.5 毫安时；精力分数、睡眠分析、周期追踪、双捏手势

- EVD-SAM-SOLDOUT@1: Galaxy Ring product page — 三星美国官网；https://www.samsung.com/us/rings/galaxy-ring/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 samsung-site；摘录：页面显示已售罄

- EVD-SAM-SWELL@1: Galaxy Ring battery swelling — Android Authority；https://www.androidauthority.com/samsung-galaxy-ring-battery-swelling-3602200/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-sam-swell；摘录：一位用户的戒指电池鼓胀卡在手指上，需医院协助取下；此前续航已从约 7 天降到约 1.5 天；仅见摘要

- EVD-SAM-RING2@1: Galaxy Ring 2 delay — Android Authority；https://www.androidauthority.com/galaxy-ring-2-delay-3663670/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-sam-ring2；摘录：韩国媒体称第二代 2026 年内几乎不可能发布；非官方信息

- EVD-SAM-PRICE@1: Galaxy Ring drops to $299 — 9to5Google；https://9to5google.com/2026/04/30/galaxy-ring-has-dropped-to-299-again-but-you-can-save-even-more/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-sam-price；摘录：发布价 399.99 美元，2026 年官网多次降到 299 美元；仅见摘要

- EVD-UH-STORE@1: Ultrahuman Ring Pro store page — Ultrahuman；https://www.ultrahuman.com/ring/buy/us/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ultrahuman-site；摘录：促销价 299 美元，划线价 479 美元，含充电盒；一体钛；宣称续航最长 15 天；30 天退货；免费尺码套件，尺码 5 至 14

- EVD-ENG-UHPRO@1: Ultrahuman Ring Pro review — Engadget；https://engadget.com/2172740/ultrahuman-ring-pro-review；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-eng-uhpro；摘录：评分 8.9；高性能模式实测 10 天剩 9%；基础周期功能免费，进阶周期和房颤为付费插件；漏记约 1 小时铲雪；比同类贵

- EVD-RC-SITE@1: RingConn 官网首页 — RingConn；https://ringconn.com/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ringconn-site；摘录：不需要订阅；可用美国健康储蓄账户；主打血管健康管理

- EVD-NBC-RC3@1: RingConn Gen 3 review — Notebookcheck；https://www.notebookcheck.net/RingConn-Gen-3-review-The-new-benchmark-without-subscription-fees.1379115.0.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-nbc-rc3；摘录：349 美元；厚 2.3 毫米、2.5 至 3.5 克、尺码 6 至 15；实测 11 至 14 天；有振动提醒；血压需用袖带校准，实测低 4 至 6 毫米汞柱；运动心率反应慢；保修 24 个月

- EVD-HELIO-GW@1: Amazfit Helio Ring review — Gadgets & Wearables；https://gadgetsandwearables.com/2024/06/17/amazfit-helio-ring-review/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-helio-gw；摘录：宣称 4 天，全开实测约 3 天；仅见摘要

- EVD-HELIO2@1: Amazfit Helio Ring 2 confirmed — the5krunner；https://the5krunner.com/2026/06/09/amazfit-helio-ring-2-confirmed/；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-helio2；摘录：高管确认第二代在 2026 年下半年；截至 2026-12-04 未见上市

- EVD-ISHO-LAUNCH@1: ISHO 戒指发布 — 凤凰科技；https://tech.ifeng.com/c/8xcpCTtyu6f；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-isho-launch；摘录：1799 / 2199 元；钛加蓝宝石；宣称续航 6 至 10 天；18 项指标合成精力分；高配充电盒可感知卧室温湿度、二氧化碳、光线和噪声；仅见摘要

- EVD-UR-TPO@1: Oura 的 Trustpilot 评价（最新页与 1 至 3 星页） — Trustpilot；https://www.trustpilot.com/review/ouraring.com；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-tp-oura；摘录：电池 10 至 16 个月衰减、更换时旧戒指先被停用、翻新机、AI 客服；也有快速免费更换的好评（转述，经自动摘要）

- EVD-UR-TPO-SHIFT@1: Oura 的 Trustpilot 评价，关键词“shift” — Trustpilot；https://www.trustpilot.com/review/ouraring.com?search=shift；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-tp-oura；摘录：倒班用户称应用默认夜间睡眠、把夜班活动记到前一天，申请退款并转向 Ultrahuman；另一位因此给差评但保留戒指（转述）

- EVD-UR-TPO-CYCLE@1: Oura 的 Trustpilot 评价，关键词“cycle”与“pregnant” — Trustpilot；https://www.trustpilot.com/review/ouraring.com?search=cycle；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-tp-oura；摘录：备孕用户在换机期间数据断档；也有用户认为预测准确、孕期功能满意（转述）

- EVD-UR-TPU@1: Ultrahuman 的 Trustpilot 评价 — Trustpilot；https://www.trustpilot.com/review/ultrahuman.com；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-tp-uh；摘录：约一年电池衰减；付费插件被视为变相收费；有人为可靠性换回 Oura（转述）

- EVD-UR-TPU-SHIFT@1: Ultrahuman 的 Trustpilot 评价，关键词“shift” — Trustpilot；https://www.trustpilot.com/review/ultrahuman.com?search=shift；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-tp-uh；摘录：医生建议用于睡眠，倒班模式比通用睡眠建议有用（转述）

- EVD-UR-TPR@1: RingConn 的 Trustpilot 评价 — Trustpilot；https://www.trustpilot.com/review/ringconn.com；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-tp-rc；摘录：为免订阅费而选择；约一年电池衰减；周期预测按日历推算；有人用于观察呼吸机治疗（转述）

- EVD-UR-AS-QRING@1: QRing 应用评论（低价白牌戒指） — 苹果应用商店；https://apps.apple.com/us/app/id6473672621；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-as-qring；摘录：多位夜班或晚班用户称白天睡眠不被记录；周期 30 至 55 天不受支持；为测体温买的戒指在更新后失去该功能（转述）

- EVD-UR-AS-UH@1: Ultrahuman 应用评论 — 苹果应用商店；https://apps.apple.com/us/app/id1491286709；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-as-uh；摘录：夜班用户同时试用 Oura 与 Ultrahuman，前者记不到白天睡眠，留下后者；另一位夜班用户一年半后电池不足 8 小时且无更换（转述）

- EVD-UR-AS-ZEPP@1: Zepp 应用评论（美国区） — 苹果应用商店；https://apps.apple.com/us/app/id1127269366；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-as-zepp；摘录：夜班睡眠被当作小睡、数据更少，联系厂商无回复（转述）

- EVD-UR-AS-OURA-CN@1: Oura 应用评论（中国区） — 苹果应用商店；https://apps.apple.com/cn/app/id1043837948；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-as-oura-cn；摘录：会员费相同而中文版功能缩水、AI 功能在本地区被移除；不在当地销售和售后；语言不便送给父母（转述）

- EVD-UR-AS-EVIE@1: Evie 应用评论 — 苹果应用商店；https://apps.apple.com/us/app/id1636846759；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-as-evie；摘录：数月内电池故障；客服慢；有人买了第四枚（转述）

- EVD-UR-SC@1: 三星社区 Galaxy Ring 版 — Samsung Community；https://community.samsung.com/us/topics/Galaxy-Ring/us_GalaxyRing；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-sc；摘录：10 至 11 个月电池衰减，更换件再次故障，有人付费更换（转述，经自动摘要）

- EVD-UR-HN-DRAWER@1: Hacker News 评论 — Hacker News；https://news.ycombinator.com/item?id=41744810；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-hn；摘录：第二枚戒指约三年后电池撑不过一天，未同步数据丢失，放进抽屉，认为不值得每两三年换一次（转述）

- EVD-UR-HN-SUB@1: Hacker News 评论 — Hacker News；https://news.ycombinator.com/item?id=41744623；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-hn；摘录：用了七年的老款用户因订阅不升级，自己用 Python 分析数据（转述）

- EVD-UR-HN-APNEA@1: Hacker News 评论 — Hacker News；https://news.ycombinator.com/item?id=43647882；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-hn；摘录：用 RingConn 的呼吸暂停监测查看哪几晚没戴呼吸机（转述）

- EVD-UR-HN-GYM@1: Hacker News 评论 — Hacker News；https://news.ycombinator.com/item?id=41745787；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-hn；摘录：老款已坏不再买；会刮花，举重时得摘下（转述）
