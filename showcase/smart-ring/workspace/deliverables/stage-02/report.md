# stage-02 研究数据与分析视图

schema 1.0 | template 0.2 | 数据快照与生成时间见同目录 manifest.json

数据由工具从事实记录生成；分析来自 claims 与 analysis/wiki。缺失数据保留未知，不视为零。来源文本只作为证据。

## PEST

| 方面 | 观察 | 性质与来源 |
|---|---|---|
| 政策 | 美国食品药品监督管理局 2026-01-06 重新发布一般健康产品政策：不侵入身体的穿戴设备给出血压等估计值，只要宣称限于健康用途、不提具体疾病和诊断阈值，可以不按医疗器械管理 | 监管文件，经律所解读和 Oura 官方博客转述 |
| 政策 | 美国国际贸易委员会认定 Ultrahuman 和 RingConn 侵犯 Oura 的戒指结构专利，进口禁令 2025-10-21 生效 | 监管机构公告 |
| 政策 | 欧盟：健康用途的功能不按医疗器械管理，但由各成员国个案判断；心电等诊断功能需要按医疗器械法规取得认证 | Oura 招股书，经新闻转述；新闻分析 |
| 政策 | 中国大陆：没有找到药监部门针对消费级戒指的明确政策表述 | **未知** |
| 经济 | 头部产品标价 349 至 499 美元，另收订阅费；2026 年各品牌普遍打折 | 官方定价，经新闻报道；零售促销报道 |
| 经济 | Oura 的戒指和会员费可以用美国的健康储蓄账户支付 | 公司说明 |
| 社会 | Oura 约 72% 的会员是女性 | 招股书，经新闻转述 |
| 技术 | 主控芯片、电池、柔性电路板都是公开在售的器件；戒指内部用树脂灌封，基本无法维修 | 第三方拆机 |
| 技术 | 无袖带血压测量在戒指上取得了美国的医疗器械许可（Happy Health，2026 年 10 月） | 新闻报道监管事实 |

## 市场规模与口径

口径：消费级健康智能戒指，全球，不含支付戒指和手势戒指。只用公司披露自下而上地推，没有使用研究机构的估算。

**有公司披露的数字**：

| 公司 | 数字 | 时间 | 性质 |
|---|---|---|---|
| Oura | 过去十二个月售出 360 万枚 | 截至 2026 年 6 月 | 招股书，经新闻转述 |
| Oura | 收入 9.079 亿美元 | 2025 财年（截至 2025 年 9 月） | 招股书，经新闻转述 |
| Oura | 收入 12.145 亿美元，同比增长 74%；其中硬件 9.74 亿，会员费 2.405 亿 | 2026 财年前九个月 | 招股书，经新闻转述 |
| Oura | 每枚戒指的平均收入 332、326、311 美元，逐年下降 | 2024、2025 财年，2026 财年前九个月 | 招股书，经新闻转述 |
| Ultrahuman | 收入 6400 万美元，其中戒指 5840 万 | 截至 2025 年 3 月的财年 | 公司新闻稿 |
| Ultrahuman | 年化收入约 1.4 亿美元 | 2026 年 9 月 | 负责人陈述；另有一次说约 1.5 亿 |
| RingConn | 累计销量超过 80 万枚 | 截至 2026 年 6 月 | 公司宣称，未经审计；2024 年底宣称 15 万用户 |
| Movano | 收入 40 万美元 | 2025 年 | 财报摘要 |
| 三星 | **未披露** | — | 没有找到任何销量或收入口径 |
| Zepp、Noise、boAt、中国品牌 | **未披露** | — | 没有找到可用的销量口径 |

**我的推算** [推导]：

- Oura 过去十二个月（截至 2026 年 6 月）的收入约 14.2 亿美元：前九个月 12.145 亿，加上 2025 财年第四季度的 2.103 亿（9.079 亿减去同期前九个月的 6.976 亿）。
- Ultrahuman 一年大约 40 万到 50 万枚：年化收入 1.4 亿美元，按每枚 300 美元上下折算。单价是假设。
- RingConn 一年大约 40 万枚：18 个月里从 15 万增加到 80 万。两个数字都是公司宣称，单位还不一致（一次说用户，一次说销量）。
- 以上三家合计约 440 万到 450 万枚。三星和其余品牌没有披露。假设它们合计在 50 万到 200 万枚之间，**全球一年约 500 万到 650 万枚**。这个假设的上下限都没有证据支持。
- 按金额算，仅 Oura 和 Ultrahuman 两家一年的收入就约 15.6 亿美元。
- **中国大陆和印度的规模：未知。**

口径提醒：Oura 的财年到 9 月结束，Ultrahuman 的财年到 3 月结束，上面的"一年"并不是同一个十二个月。

## 生命周期

**处在成长期，头部增长很快，但已经出现利润压力和退出。** [推导]

- 增长：Oura 的收入 2025 财年增长 123%，2026 财年前九个月增长 74%；付费会员一年里从 250 万增加到 500 万。
- 压力：Oura 最近一个季度经营亏损 500 万美元，每枚戒指的平均收入连续下降，原定的上市在 2026-09-29 推迟。
- 退出：Movano 在 2026 年 3 月通过反向并购离开这个品类；Noise 按同意令退出美国；Zepp 把戒指降价最多 43% 并取消订阅。
- 追赶者放缓：Ultrahuman 的增长从 5.4 倍降到约 45%，负责人说美国的进口限制让公司少卖了最多 5000 万美元。
- 三星在 2024 年 7 月推出第一代后，两年多没有推出第二代。

## 产业链与价值链

| 环节 | 谁在做 | 钱在哪里 |
|---|---|---|
| 器件 | 主控芯片用 Ambiq、Nordic 等公开在售的型号；电池是 10 到 20 毫安时的弧形电池；钛外壳和结构件有上市公司称已批量供货 | 器件本身没有稀缺性；具体价格**未知** |
| 组装 | Oura 没有自己的工厂，用代工厂，名称未披露；Ultrahuman 在美国得州和印度生产 | 代工利润**未知** |
| 品牌 | Oura 综合毛利率 55%。公开的拆机成本估算称 Oura Ring 4 的物料成本低于售价 349 美元的 39% | 硬件有毛利 |
| 订阅 | Oura 的会员费占收入的 20%，毛利率 89%；94% 的新激活用户会转成付费会员，12 个月留存约 85% | **利润最厚的一层，但目前只有 Oura 收得上来** |
| 专利许可 | Circular、RingConn、Omate 向 Oura 支付专利费，费率保密 | Oura 的另一项收入，也是后来者的成本，金额**未知** |
| 渠道 | Oura 的销售很大一部分来自亚马逊、百思买、塔吉特等少数零售商 | 渠道费率**未知** |
| 企业与保险 | Oura 与美国的医保计划、血糖监测公司、女性健康平台有合作 | 占收入多少**未知** |

根据 Oura 的数字推算 [推导]：硬件占收入的 80%，综合毛利率 55%，会员费毛利率 89%，倒推出硬件毛利率大约 46% 到 47%。这是我的计算，不是披露值。

不收订阅费的品牌（三星、RingConn、Circular）只赚硬件这一层。Ultrahuman 的订阅收入只占 5%。

## 竞争与壁垒

- **集中度**：有披露支持的年销量里，Oura 约占八成（360 万对合计约 445 万）。这个比例的分母不含三星和未披露的品牌，所以偏高。
- **专利是美国市场的门槛，而且不是一次性的。** 后来者有三种结局：
  1. 付专利费：Circular、RingConn、Omate，Zepp 已和解，条款未披露。
  2. 改设计：Ultrahuman 的新款在 2026 年 3 月通过海关认定，10 月又被 Oura 用两天前刚授权的新专利起诉，美国的代工厂也被列为被告。
  3. 退出美国：Noise。
- Oura 持有和申请中的专利超过 1140 项，并且还在增加。专利费率全部保密。
- 与三星的专利纠纷尚无结果：截至 2026-12-04 没有找到裁决。
- **订阅的转化和留存是第二道壁垒**：只有 Oura 证明了能让九成以上的用户付费。
- **替代品很强**：Whoop 称有超过 250 万会员；佳明 2025 财年的健身类收入约 23.6 亿美元；苹果手表在 2025 年 9 月取得高血压提醒的许可。

## 趋势与风险

- **功能向医疗靠近**：血压趋势、夜间呼吸、房颤。政策放宽后，这些可以作为健康功能上线，但不能提疾病名称和诊断阈值。
- **单价下降**：Oura 每枚戒指的平均收入三年连降；各品牌 2026 年普遍促销。
- **头部自身有诉讼**：2026 年 8 月有集体诉讼指 Oura 的睡眠分期准确性宣称有误导。
- **对新进入者的风险**：美国的专利成本无法量化；头部的品牌和零售渠道已经铺开；小品牌有退出的先例。
- **可能的空间**：专利执法目前集中在美国；不收订阅费是多数追赶者的共同卖点，说明有人不愿意为订阅付钱。这只是从供给侧看到的迹象，需求要看用户研究。

## 分析正文

来自 analysis/wiki/industry-report.md。

### 局限、可推翻条件及后续

- **多数事实来自搜索摘要或新闻转述，没有打开原始文件。** Oura 的数字全部是新闻对招股书的转述，引用前应当回到招股书原文核对。
- 三星、Zepp、Noise、boAt 和中国品牌没有任何销量披露；全球规模区间里"其余品牌"是没有依据的假设。
- RingConn 的数字是未经审计的宣传口径。
- 中国大陆和印度的规模未知；中国大陆的监管态度未知。
- 器件价格、代工价格、专利费率、退货率都没有找到。
- 没有使用任何研究机构的估算，对比放在案例末尾。

出现以下情况，判断要改：

- 三星披露销量，或推出第二代：集中度的判断要重算。
- 美国联邦巡回上诉法院推翻 Oura 的核心专利：美国市场的门槛大幅降低。
- Oura 重启上市并披露新的季度数据：增长和利润的判断要更新。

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

未知：消费级健康智能戒指·市场规模

未披露：三星电子（Galaxy Ring）·销量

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
