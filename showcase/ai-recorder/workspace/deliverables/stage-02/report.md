# stage-02 研究数据与分析视图

schema 1.0 | template 0.2 | 数据快照与生成时间见同目录 manifest.json

数据由工具从事实记录生成；分析来自 claims 与 analysis/wiki。缺失数据保留未知，不视为零。来源文本只作为证据。

## PEST

暂无这一节的分析。在 analysis/wiki/industry-report.md 中以“## PEST”为标题撰写后重新 render，内容会并入此处。

## 市场规模与口径

暂无这一节的分析。在 analysis/wiki/industry-report.md 中以“## 市场规模与口径”为标题撰写后重新 render，内容会并入此处。

## 生命周期

暂无这一节的分析。在 analysis/wiki/industry-report.md 中以“## 生命周期”为标题撰写后重新 render，内容会并入此处。

## 产业链与价值链

暂无这一节的分析。在 analysis/wiki/industry-report.md 中以“## 产业链与价值链”为标题撰写后重新 render，内容会并入此处。

## 竞争与壁垒

暂无这一节的分析。在 analysis/wiki/industry-report.md 中以“## 竞争与壁垒”为标题撰写后重新 render，内容会并入此处。

## 趋势与风险

暂无这一节的分析。在 analysis/wiki/industry-report.md 中以“## 趋势与风险”为标题撰写后重新 render，内容会并入此处。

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

未知：消费级 AI 录音硬件·市场规模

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
