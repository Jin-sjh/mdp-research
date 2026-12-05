# stage-06 研究数据与分析视图

schema 1.0 | template 0.2 | 数据快照与生成时间见同目录 manifest.json

数据由工具从事实记录生成；分析来自 claims 与 analysis/wiki。缺失数据保留未知，不视为零。来源文本只作为证据。

## 供需覆盖矩阵

暂无这一节的分析。在 analysis/wiki/opportunity-conclusions.md 中以“## 供需覆盖矩阵”为标题撰写后重新 render，内容会并入此处。

## 机会池

暂无这一节的分析。在 analysis/wiki/opportunity-conclusions.md 中以“## 机会池”为标题撰写后重新 render，内容会并入此处。

## 六维评分与覆盖率

暂无这一节的分析。在 analysis/wiki/opportunity-conclusions.md 中以“## 六维评分与覆盖率”为标题撰写后重新 render，内容会并入此处。

## 证据与反证

暂无这一节的分析。在 analysis/wiki/opportunity-conclusions.md 中以“## 证据与反证”为标题撰写后重新 render，内容会并入此处。

## 硬性风险

暂无这一节的分析。在 analysis/wiki/opportunity-conclusions.md 中以“## 硬性风险”为标题撰写后重新 render，内容会并入此处。

## 下一步验证

暂无这一节的分析。在 analysis/wiki/opportunity-conclusions.md 中以“## 下一步验证”为标题撰写后重新 render，内容会并入此处。

## 分析正文

来自 analysis/wiki/opportunity-conclusions.md。

### 供需对照

| 需求 | 平台（飞书、腾讯会议、钉钉） | 国内独立（讯飞、听悟） | 海外独立 | 缺口 |
|---|---|---|---|---|
| 准确知道谁说了什么 | 有，仍被抱怨 | 有，仍被抱怨 | 有，仍被抱怨 | 人人有，没有人做好；栈桥没有自有模型，不是它的机会 |
| 待办变成分派到人的任务 | 飞书接自己的任务；腾讯、钉钉停在纪要 | 没有 | Fathom、Fireflies 推到项目工具 | **国内跨平台的会后任务没人做** |
| 销售会后跟进 | 腾讯会议有客户拜访模板 | 没有 | Fathom、Gong | 中小企业销售没有专门工具，但国内需求无证据 |
| 访谈逐字可靠 | 通用 | 通用 | 通用 | 空白，需求可能小 |
| 不被别人的机器人录音 | 平台不放第三方机器人 | 硬件和上传 | Granola、Fathom 测试版 | 国内不成问题 |
| 收费规则清楚 | 套餐叠加 | 截断、静默过期 | 自动续费 | 人人有问题，但正面竞争免费平台 |

### 排序

评分为模型给出，满分 100，用默认权重。“硬性条件”指一票否决项：需求、工程、商业、隐私、战略资源、知识产权。

| 排名 | 机会 | 分数 | 硬性条件 | 结论 |
|---|---|---|---|---|
| 1 | 纪要接进任务：任何来源的纪要或录音在栈桥里变成分派到人、能追踪的任务 | 68 | 需求、商业、隐私有条件；工程、战略通过 | 入选 |
| 2 | 中小企业销售的会后跟进 | 61 | 需求未知；其余有条件 | 入选，和第一名同一轮验证 |
| 3 | 访谈调研团队的可靠逐字 | 55 | 有条件 | 备选 |
| — | 不派机器人的采集 | 49 至 57 | 商业不通过 | 并入第一名，作为采集方式 |
| — | 额度清楚的独立纪要应用 | 55 至 63 | 商业、战略不通过 | 不推进；作为定价原则 |
| — | 出海团队中英混说 | 48 | 隐私、战略不通过 | 不推进 |

### 为什么是第一名

- **不和平台比纪要。** 任务书约束不正面竞争。这个机会把平台的纪要当输入，而不是对手。
- **落在栈桥的长处上。** 纪要和任务在一起，正是栈桥已有的（任务书假设）。
- **成本低。** 上传录音走接口，每小时约 0.6 元；抽待办用大模型。
- **差异只对一部分团队成立。** 飞书用户已经在套件里打通。真正的目标是用腾讯会议或钉钉开会、用栈桥管项目的团队。

### 最可能一票否决的问题

**国内需求没有直接证据。** 两个入选机会的行为证据几乎全部来自海外：海外有约 32 条待办和集成的陈述、12 条销售陈述，而国内中文评论里出现的是额度和准确率。唯一的国内反证是一条“同事会后十分钟发出带负责人的纪要”。

第二个风险是**账**：只靠现有客户，首年约 70 万至 230 万元，低于 500 万元投入，必须带来新客户。

### 建议的验证（未执行）

1. **访谈**：8 到 12 个用腾讯会议或钉钉开会、用栈桥管项目的团队负责人，加 6 到 8 个中小企业销售负责人。问会后待办和客户跟进现在怎么做、丢过什么、花多少时间。
2. **现有客户里的入口**：放一个“上传录音生成任务”的入口，看两周内的使用率和重复使用。
3. **核对国内录音同意的规则**，在动手前完成。

这些都还没有做，结果留空。是否投入由人决定。

### 局限、可推翻条件及后续

- 评分由模型给出，没有人工复核。
- 用户证据约九成来自海外产品，国内平台用户的声音缺失。
- 栈桥的能力、客户数和预算全部来自任务书假设。
- 国内平台的纪要价格和免费额度未知。

出现以下情况，排序要改：

- 访谈中多数团队负责人说会后待办经常丢：第一名的需求项上调。
- 腾讯会议或钉钉开放待办同步到第三方项目工具并免费：第一名的差异下降。
- 国内中小企业销售普遍不写跟进：第二名不推进。

## 结构化事实

|产品|字段|值|状态|单位/币种|地区/期间/产品版本|事实版本|证据版本|
|---|---|---|---|---|---|---|---|
|Otter.ai|营收|100000000|estimated|currency USD|全球 / 2025-03 年化 / 公司宣称“超过”|FACT-OTTER-ARR@1|EVD-OTTER-100M@1|
|Otter.ai|注册用户|35000000|confirmed|人|全球 / 截至 2025-12 / 公司宣称的累计用户，不是月活|FACT-OTTER-USERS@1|EVD-OTTER-2025@1|
|Gong|营收|300000000|estimated|currency USD|全球 / 2025 财年年化 / 公司宣称“超过”|FACT-GONG-ARR@1|EVD-GONG-300M@1|
|腾讯（腾讯会议）|注册用户|400000000|confirmed|人|中国大陆为主 / 截至 2025-09 / 腾讯会议累计用户，公司口径|FACT-TX-USERS@1|EVD-TXMEETING-AI@1|
|钉钉（阿里巴巴）|注册用户|700000000|confirmed|人|中国大陆 / 截至 2023 年底 / 钉钉全部用户，公司口径|FACT-DT-USERS@1|EVD-DT-USERS@1|
|钉钉（阿里巴巴）|付费用户|120000|confirmed|家|中国大陆 / 截至 2023 年底 / 软件付费企业数，不是人数|FACT-DT-PAYING@1|EVD-DT-USERS@1|
|中小企业的销售和客户成功团队：客户拜访、电话和线上会|市场规模|700000000|estimated|currency CNY|中国大陆 / 每年，2026 年价格 / 为协作软件付费的中小企业里的销售和客户席位|FACT-SAM-SALES@1|EVD-DT-USERS@1, EVD-FEISHU-SEAT@1, EVD-OTTER-PRICE@1|
|中小企业的销售和客户成功团队：客户拜访、电话和线上会|营收|1500000|estimated|currency CNY|中国大陆 / 单独收费后第一年 / 栈桥从现有客户里可得的收入|FACT-SOM-ZHANQIAO@1|EVD-BRIEF@1|
|招聘和人力团队：面试纪要|注册用户|81000|confirmed|家|中国大陆 / 2025 年末 / 人力资源服务机构数，不含企业内部的人力部门|FACT-HR-AGENCIES@1|EVD-HR-2025@1|
|咨询、调研和用户研究团队：访谈转写和整理|注册用户|4062000|confirmed|家|中国大陆 / 2023 年末 / 商务服务业企业法人，远宽于咨询和调研|FACT-BIZSERV@1|EVD-ECON-CENSUS-4@1|
|出海和跨境团队：中英混说、跨时区|注册用户|120000|confirmed|家|中国大陆 / 2024-06 / 跨境电商主体，初步统计|FACT-CROSSBORDER@1|EVD-CROSSBORDER@1|
|飞书妙记 / 智能会议纪要|AI能力与宣称/实测状态|转写、总结、待办、翻译；模型未披露（推测为豆包）|confirmed||中国大陆 / None / 飞书妙记与智能会议纪要，2026-12|FACT-7E53C56A-AI-CAPABILITIES@1|EVD-FEISHU-MIAOJI@1|
|飞书妙记 / 智能会议纪要|所属公司及国家与成立时间|飞书（字节跳动）|confirmed||中国大陆 / None / 飞书妙记与智能会议纪要，2026-12|FACT-7E53C56A-BASE-COMPANY@1|EVD-FEISHU-MIAOJI@1|
|飞书妙记 / 智能会议纪要|核心功能|转写、说话人区分、纪要、待办、全文搜索、19 种语言互译、导出文档和字幕|confirmed||中国大陆 / None / 飞书妙记与智能会议纪要，2026-12|FACT-7E53C56A-BASE-CORE-FEATURES@1|EVD-FEISHU-MIAOJI@1|
|飞书妙记 / 智能会议纪要|用户反馈|[自媒体单人对比] 说话人标注清楚、适合长录音|confirmed||中国大陆 / None / 飞书妙记与智能会议纪要，2026-12|FACT-7E53C56A-BASE-FEEDBACK@1|EVD-CSDN-COMPARE@1|
|飞书妙记 / 智能会议纪要|产品形态|内置于飞书会议；也可在飞书应用里录音或上传音视频|confirmed||中国大陆 / None / 飞书妙记与智能会议纪要，2026-12|FACT-7E53C56A-BASE-FORM@1|EVD-FEISHU-MIAOJI@1|
|飞书妙记 / 智能会议纪要|交互方式|飞书应用和会议内|confirmed||中国大陆 / None / 飞书妙记与智能会议纪要，2026-12|FACT-7E53C56A-BASE-INTERACTION@1|EVD-FEISHU-MIAOJI@1|
|飞书妙记 / 智能会议纪要|解决痛点|[厂商宣称] 会议和录音自动变成文字、纪要和待办|confirmed||中国大陆 / None / 飞书妙记与智能会议纪要，2026-12|FACT-7E53C56A-BASE-PAIN@1|EVD-FEISHU-MIAOJI@1|
|飞书妙记 / 智能会议纪要|软件服务价格|69|confirmed|currency CNY|中国大陆 / 2026-12，每月 / AI 高级会员个人月付；年付 699 元；妙记额度未显示|FACT-7E53C56A-BASE-PRICING-SERVICE-PRICE@1|EVD-FEISHU-APPSTORE@1|
|飞书妙记 / 智能会议纪要|盈利模式|办公套件订阅加 AI 会员；据飞书文章，基础纪要免费（搜索摘要）|confirmed||中国大陆 / None / 飞书妙记与智能会议纪要，2026-12|FACT-7E53C56A-BASE-REVENUE-MODEL@1|EVD-FEISHU-APPSTORE@1, EVD-FEISHU-ARR@1|
|飞书妙记 / 智能会议纪要|使用场景|飞书会议、面对面录音、上传的音视频|confirmed||中国大陆 / None / 飞书妙记与智能会议纪要，2026-12|FACT-7E53C56A-BASE-SCENARIOS@1|EVD-FEISHU-MIAOJI@1|
|飞书妙记 / 智能会议纪要|面向对象|[厂商宣称] 职场人和使用飞书的企业|confirmed||中国大陆 / None / 飞书妙记与智能会议纪要，2026-12|FACT-7E53C56A-BASE-TARGET-USERS@1|EVD-FEISHU-MIAOJI@1|
|飞书妙记 / 智能会议纪要|核心价值|和飞书文档、任务、日程在一套里；中英混说|confirmed||中国大陆 / None / 飞书妙记与智能会议纪要，2026-12|FACT-7E53C56A-BASE-VALUE@1|EVD-FEISHU-MIAOJI@1|
|腾讯会议 AI 纪要|AI能力与宣称/实测状态|纪要、问答、代为参会；接入元宝|confirmed||中国大陆 / None / 腾讯会议 AI 小助手、AI 纪要、AI 托管，2025-09 起|FACT-AI-AI-CAPABILITIES@1|EVD-TX-AIMINUTES@1|
|腾讯会议 AI 纪要|所属公司及国家与成立时间|腾讯|confirmed||中国大陆 / None / 腾讯会议 AI 小助手、AI 纪要、AI 托管，2025-09 起|FACT-AI-BASE-COMPANY@1|EVD-TXMEETING-AI@1|
|腾讯会议 AI 纪要|核心功能|AI 小助手问答、AI 纪要（结论和待办）、AI 托管代为参会、同传|confirmed||中国大陆 / None / 腾讯会议 AI 小助手、AI 纪要、AI 托管，2025-09 起|FACT-AI-BASE-CORE-FEATURES@1|EVD-TX-AIMINUTES@1|
|腾讯会议 AI 纪要|用户反馈|[单人评测] 周会整理时间省一半左右；中英混说时原始转写较乱；AI 结果需要核对|confirmed||中国大陆 / None / 腾讯会议 AI 小助手、AI 纪要、AI 托管，2025-09 起|FACT-AI-BASE-FEEDBACK@1|EVD-TX-IFANR@1|
|腾讯会议 AI 纪要|产品形态|内置于腾讯会议|confirmed||中国大陆 / None / 腾讯会议 AI 小助手、AI 纪要、AI 托管，2025-09 起|FACT-AI-BASE-FORM@1|EVD-TX-AIMINUTES@1|
|腾讯会议 AI 纪要|交互方式|会议内侧边栏和会后纪要页|confirmed||中国大陆 / None / 腾讯会议 AI 小助手、AI 纪要、AI 托管，2025-09 起|FACT-AI-BASE-INTERACTION@1|EVD-TX-AIMINUTES@1|
|腾讯会议 AI 纪要|发布及上市时间|AI 小助手 2024-02；AI 纪要 2025-08；AI 托管 2025-09|confirmed||中国大陆 / None / 腾讯会议 AI 小助手、AI 纪要、AI 托管，2025-09 起|FACT-AI-BASE-LAUNCH-DATE@1|EVD-TXMEETING-PAID@1, EVD-TX-AIMINUTES@1|
|腾讯会议 AI 纪要|解决痛点|[厂商宣称] 会内决策到会后执行的衔接|confirmed||中国大陆 / None / 腾讯会议 AI 小助手、AI 纪要、AI 托管，2025-09 起|FACT-AI-BASE-PAIN@1|EVD-TXMEETING-AI@1|
|腾讯会议 AI 纪要|注册用户|400000000|confirmed|人|中国大陆 / 截至 2025-09 / 腾讯会议全部用户，不是纪要用户|FACT-AI-BASE-REGISTERED-USERS@1|EVD-TXMEETING-AI@1|
|腾讯会议 AI 纪要|盈利模式|会员和企业版订阅；2024 年 AI 小助手只对会员版、商业版、企业版开放（搜索摘要）|confirmed||中国大陆 / None / 腾讯会议 AI 小助手、AI 纪要、AI 托管，2025-09 起|FACT-AI-BASE-REVENUE-MODEL@1|EVD-TXMEETING-PAID@1|
|腾讯会议 AI 纪要|使用场景|线上会议；智能录制模板含周会、讲座、项目启动、客户拜访（MEDDICC、BANT）|confirmed||中国大陆 / None / 腾讯会议 AI 小助手、AI 纪要、AI 托管，2025-09 起|FACT-AI-BASE-SCENARIOS@1|EVD-TX-IFANR@1|
|腾讯会议 AI 纪要|面向对象|[厂商宣称] 腾讯会议的会员和企业用户|confirmed||中国大陆 / None / 腾讯会议 AI 小助手、AI 纪要、AI 托管，2025-09 起|FACT-AI-BASE-TARGET-USERS@1|EVD-TXMEETING-PAID@1|
|腾讯会议 AI 纪要|核心价值|会议入口本身；与元宝打通；客户拜访等场景模板|confirmed||中国大陆 / None / 腾讯会议 AI 小助手、AI 纪要、AI 托管，2025-09 起|FACT-AI-BASE-VALUE@1|EVD-TX-AIMINUTES@1, EVD-TX-IFANR@1|
|钉钉 AI 听记|AI能力与宣称/实测状态|转写、总结、翻译；通义千问|confirmed||中国大陆 / None / 钉钉 AI 听记，2025-08 起|FACT-AI-2-AI-CAPABILITIES@1|EVD-DT-AI1@1|
|钉钉 AI 听记|所属公司及国家与成立时间|钉钉（阿里巴巴）|confirmed||中国大陆 / None / 钉钉 AI 听记，2025-08 起|FACT-AI-2-BASE-COMPANY@1|EVD-DT-AI1@1|
|钉钉 AI 听记|核心功能|实时转写、总结、场景模板、图文纪要、同声传译|confirmed||中国大陆 / None / 钉钉 AI 听记，2025-08 起|FACT-AI-2-BASE-CORE-FEATURES@1|EVD-DT-AI1@1, EVD-DT-TINGJI-UPD@1|
|钉钉 AI 听记|产品形态|内置于钉钉；配套 A1 录音卡片|confirmed||中国大陆 / None / 钉钉 AI 听记，2025-08 起|FACT-AI-2-BASE-FORM@1|EVD-DT-AI1@1, EVD-DT-A1PRO@1|
|钉钉 AI 听记|交互方式|钉钉应用内；录音卡按键|confirmed||中国大陆 / None / 钉钉 AI 听记，2025-08 起|FACT-AI-2-BASE-INTERACTION@1|EVD-DT-AI1@1|
|钉钉 AI 听记|发布及上市时间|2025-08-25 随 AI 钉钉 1.0 发布|confirmed||中国大陆 / None / 钉钉 AI 听记，2025-08 起|FACT-AI-2-BASE-LAUNCH-DATE@1|EVD-DT-AI1@1|
|钉钉 AI 听记|解决痛点|[厂商宣称] 实时转写、语义分析和总结|confirmed||中国大陆 / None / 钉钉 AI 听记，2025-08 起|FACT-AI-2-BASE-PAIN@1|EVD-DT-AI1@1|
|钉钉 AI 听记|盈利模式|软件单独价格未找到；通过录音硬件附送分钟（A1 Pro 前 6 个月每月 1500 分钟，标价 450 元）|confirmed||中国大陆 / None / 钉钉 AI 听记，2025-08 起|FACT-AI-2-BASE-REVENUE-MODEL@1|EVD-DT-A1PRO@1|
|钉钉 AI 听记|使用场景|线上会议、面对面会议（录音卡）、跨语言交流|confirmed||中国大陆 / None / 钉钉 AI 听记，2025-08 起|FACT-AI-2-BASE-SCENARIOS@1|EVD-DT-AI1@1, EVD-DT-TINGJI-UPD@1|
|钉钉 AI 听记|面向对象|[推断] 钉钉的企业和组织用户|confirmed||中国大陆 / None / 钉钉 AI 听记，2025-08 起|FACT-AI-2-BASE-TARGET-USERS@1|EVD-DT-AI1@1|
|钉钉 AI 听记|核心价值|36 个场景模板；硬件附送分钟；在钉钉工作流里|confirmed||中国大陆 / None / 钉钉 AI 听记，2025-08 起|FACT-AI-2-BASE-VALUE@1|EVD-DT-AI1@1|
|讯飞听见|AI能力与宣称/实测状态|讯飞自有语音识别和星火大模型（推断）|confirmed||中国大陆 / None / 讯飞听见，2026-12|FACT-07AC4DE6-AI-CAPABILITIES@1|EVD-IFLY-PRIVATE@1|
|讯飞听见|所属公司及国家与成立时间|科大讯飞|confirmed||中国大陆 / None / 讯飞听见，2026-12|FACT-07AC4DE6-BASE-COMPANY@1|EVD-IFLY-100M@1|
|讯飞听见|核心功能|实时和导入转写、纪要、会中提示、AI 问答、悬浮字幕|confirmed||中国大陆 / None / 讯飞听见，2026-12|FACT-07AC4DE6-BASE-CORE-FEATURES@1|EVD-IFLY-RING@1|
|讯飞听见|用户反馈|[自媒体单人对比] 转写更专业|confirmed||中国大陆 / None / 讯飞听见，2026-12|FACT-07AC4DE6-BASE-FEEDBACK@1|EVD-CSDN-COMPARE@1|
|讯飞听见|产品形态|独立应用和网页；另有会议产品和录音硬件|confirmed||中国大陆 / None / 讯飞听见，2026-12|FACT-07AC4DE6-BASE-FORM@1|EVD-IFLY-RING@1|
|讯飞听见|交互方式|应用、网页、硬件|confirmed||中国大陆 / None / 讯飞听见，2026-12|FACT-07AC4DE6-BASE-INTERACTION@1|EVD-IFLY-RING@1|
|讯飞听见|解决痛点|[厂商宣称] 转写准确|confirmed||中国大陆 / None / 讯飞听见，2026-12|FACT-07AC4DE6-BASE-PAIN@1|EVD-IFLY-100M@1|
|讯飞听见|软件服务价格|198|confirmed|currency CNY|中国大陆 / 2026-10，每年 / 随录音环的基础会员续费；高级会员每年 518 元|FACT-07AC4DE6-BASE-PRICING-SERVICE-PRICE@1|EVD-IFLY-RING@1|
|讯飞听见|注册用户|100000000|confirmed|人|中国大陆 / 截至 2025-12 / 公司宣称“超过”|FACT-07AC4DE6-BASE-REGISTERED-USERS@1|EVD-IFLY-100M@1|
|讯飞听见|盈利模式|会员、按时长、硬件捆绑会员；政企私有部署|confirmed||中国大陆 / None / 讯飞听见，2026-12|FACT-07AC4DE6-BASE-REVENUE-MODEL@1|EVD-IFLY-RING@1, EVD-IFLY-PRIVATE@1|
|讯飞听见|使用场景|会议、采访、播客；政企会议|confirmed||中国大陆 / None / 讯飞听见，2026-12|FACT-07AC4DE6-BASE-SCENARIOS@1|EVD-IFLY-RING@1, EVD-IFLY-PRIVATE@1|
|讯飞听见|面向对象|[厂商宣称] 职场人士；政企客户（私有部署）|confirmed||中国大陆 / None / 讯飞听见，2026-12|FACT-07AC4DE6-BASE-TARGET-USERS@1|EVD-IFLY-PRIVATE@1|
|讯飞听见|核心价值|讯飞的语音识别品牌；私有部署和涉密场景|confirmed||中国大陆 / None / 讯飞听见，2026-12|FACT-07AC4DE6-BASE-VALUE@1|EVD-IFLY-PRIVATE@1|
|通义听悟|AI能力与宣称/实测状态|通义系列模型|confirmed||中国大陆 / None / 通义听悟，2026-12|FACT-B8302D9E-AI-CAPABILITIES@1|EVD-TINGWU-PRICE@1|
|通义听悟|所属公司及国家与成立时间|阿里云|confirmed||中国大陆 / None / 通义听悟，2026-12|FACT-B8302D9E-BASE-COMPANY@1|EVD-TINGWU-PRICE@1|
|通义听悟|核心功能|实时和文件转写、说话人区分、章节、关键词、总结|confirmed||中国大陆 / None / 通义听悟，2026-12|FACT-B8302D9E-BASE-CORE-FEATURES@1|EVD-TINGWU-PRICE@1|
|通义听悟|用户反馈|[自媒体单人对比] 逐字稿为主、纪要结构弱、需要阿里云账号|confirmed||中国大陆 / None / 通义听悟，2026-12|FACT-B8302D9E-BASE-FEEDBACK@1|EVD-CSDN-COMPARE@1|
|通义听悟|产品形态|网页应用和云接口|confirmed||中国大陆 / None / 通义听悟，2026-12|FACT-B8302D9E-BASE-FORM@1|EVD-TINGWU-PRICE@1|
|通义听悟|交互方式|网页和接口|confirmed||中国大陆 / None / 通义听悟，2026-12|FACT-B8302D9E-BASE-INTERACTION@1|EVD-TINGWU-PRICE@1|
|通义听悟|解决痛点|[厂商宣称] 低价的会议转写和总结接口|confirmed||中国大陆 / None / 通义听悟，2026-12|FACT-B8302D9E-BASE-PAIN@1|EVD-TINGWU-PRICE@1|
|通义听悟|软件服务价格|0.6|confirmed|currency CNY|中国大陆 / 2026-12，每小时 / 接口转写每小时 0.6 元；每项大模型能力另加 0.064 元|FACT-B8302D9E-BASE-PRICING-SERVICE-PRICE@1|EVD-TINGWU-PRICE@1|
|通义听悟|盈利模式|按时长计费的云接口|confirmed||中国大陆 / None / 通义听悟，2026-12|FACT-B8302D9E-BASE-REVENUE-MODEL@1|EVD-TINGWU-PRICE@1|
|通义听悟|使用场景|会议转写、音视频文件转写；被其他产品集成|confirmed||中国大陆 / None / 通义听悟，2026-12|FACT-B8302D9E-BASE-SCENARIOS@1|EVD-TINGWU-PRICE@1|
|通义听悟|面向对象|[推断] 开发者和需要逐字稿的个人|confirmed||中国大陆 / None / 通义听悟，2026-12|FACT-B8302D9E-BASE-TARGET-USERS@1|EVD-CSDN-COMPARE@1|
|通义听悟|核心价值|最便宜的中文转写接口之一|confirmed||中国大陆 / None / 通义听悟，2026-12|FACT-B8302D9E-BASE-VALUE@1|EVD-TINGWU-PRICE@1|
|Otter.ai|AI能力与宣称/实测状态|转写、总结、问答；模型未披露|confirmed||美国 / None / Otter.ai，2026-12|FACT-OTTER-AI-AI-CAPABILITIES@1|EVD-OTTER-PRICE@1|
|Otter.ai|所属公司及国家与成立时间|Otter.ai|confirmed||美国 / None / Otter.ai，2026-12|FACT-OTTER-AI-BASE-COMPANY@1|EVD-OTTER-100M@1|
|Otter.ai|核心功能|转写、总结、AI 问答、Salesforce 和 HubSpot 集成、接口|confirmed||美国 / None / Otter.ai，2026-12|FACT-OTTER-AI-BASE-CORE-FEATURES@1|EVD-OTTER-PRICE@1|
|Otter.ai|产品形态|机器人进会，加手机和网页应用|confirmed||美国 / None / Otter.ai，2026-12|FACT-OTTER-AI-BASE-FORM@1|EVD-OTTER-PRICE@1|
|Otter.ai|交互方式|机器人自动进会；网页和手机应用|confirmed||美国 / None / Otter.ai，2026-12|FACT-OTTER-AI-BASE-INTERACTION@1|EVD-OTTER-PRICE@1|
|Otter.ai|解决痛点|[厂商宣称] 自动记录 Zoom、Teams、Meet 会议|confirmed||美国 / None / Otter.ai，2026-12|FACT-OTTER-AI-BASE-PAIN@1|EVD-OTTER-PRICE@1|
|Otter.ai|软件服务价格|8.33|confirmed|currency USD|美国 / 2026-12，每人每月 / Pro 年付每月；月付 16.99；免费档每月 300 分钟|FACT-OTTER-AI-BASE-PRICING-SERVICE-PRICE@1|EVD-OTTER-PRICE@1|
|Otter.ai|注册用户|35000000|confirmed|人|全球 / 截至 2025-12 / 公司宣称的累计用户|FACT-OTTER-AI-BASE-REGISTERED-USERS@1|EVD-OTTER-2025@1|
|Otter.ai|营收|100000000|estimated|currency USD|全球 / 2025-03 年化 / 年化经常性收入，公司宣称“超过”|FACT-OTTER-AI-BASE-REVENUE@1|EVD-OTTER-100M@1|
|Otter.ai|盈利模式|免费加分档订阅|confirmed||美国 / None / Otter.ai，2026-12|FACT-OTTER-AI-BASE-REVENUE-MODEL@1|EVD-OTTER-PRICE@1|
|Otter.ai|使用场景|线上会议、面对面录音|confirmed||美国 / None / Otter.ai，2026-12|FACT-OTTER-AI-BASE-SCENARIOS@1|EVD-OTTER-PRICE@1|
|Otter.ai|面向对象|[厂商宣称] 个人到企业；企业版有销售纪要|confirmed||美国 / None / Otter.ai，2026-12|FACT-OTTER-AI-BASE-TARGET-USERS@1|EVD-OTTER-PRICE@1|
|Otter.ai|核心价值|免费档、跨平台、客户管理系统集成|confirmed||美国 / None / Otter.ai，2026-12|FACT-OTTER-AI-BASE-VALUE@1|EVD-OTTER-PRICE@1|
|Granola|AI能力与宣称/实测状态|转写和笔记增强；模型未披露|confirmed||美国 / None / Granola，2026-12|FACT-GRANOLA-AI-CAPABILITIES@1|EVD-GRANOLA-PRICE@1|
|Granola|所属公司及国家与成立时间|Granola|confirmed||美国 / None / Granola，2026-12|FACT-GRANOLA-BASE-COMPANY@1|EVD-GRANOLA-C@1|
|Granola|核心功能|录音转写、笔记增强、客户管理系统和 Notion 集成、接口|confirmed||美国 / None / Granola，2026-12|FACT-GRANOLA-BASE-CORE-FEATURES@1|EVD-GRANOLA-PRICE@1|
|Granola|产品形态|桌面端录音，不派机器人进会|confirmed||美国 / None / Granola，2026-12|FACT-GRANOLA-BASE-FORM@1|EVD-GRANOLA-PRICE@1|
|Granola|交互方式|桌面应用|confirmed||美国 / None / Granola，2026-12|FACT-GRANOLA-BASE-INTERACTION@1|EVD-GRANOLA-PRICE@1|
|Granola|发布及上市时间|2024-05（Mac）|confirmed||美国 / None / Granola，2026-12|FACT-GRANOLA-BASE-LAUNCH-DATE@1|EVD-GRANOLA-C@1|
|Granola|解决痛点|[厂商宣称] 不打扰会议的 AI 笔记|confirmed||美国 / None / Granola，2026-12|FACT-GRANOLA-BASE-PAIN@1|EVD-GRANOLA-PRICE@1|
|Granola|软件服务价格|14|confirmed|currency USD|美国 / 2026-12，每人每月 / Business 每人每月；免费档保留 30 天|FACT-GRANOLA-BASE-PRICING-SERVICE-PRICE@1|EVD-GRANOLA-PRICE@1|
|Granola|盈利模式|免费加分档订阅|confirmed||美国 / None / Granola，2026-12|FACT-GRANOLA-BASE-REVENUE-MODEL@1|EVD-GRANOLA-PRICE@1|
|Granola|使用场景|任何在电脑上开的会|confirmed||美国 / None / Granola，2026-12|FACT-GRANOLA-BASE-SCENARIOS@1|EVD-GRANOLA-PRICE@1|
|Granola|面向对象|[厂商宣称] 知识工作者和企业团队|confirmed||美国 / None / Granola，2026-12|FACT-GRANOLA-BASE-TARGET-USERS@1|EVD-GRANOLA-C@1|
|Granola|核心价值|没有机器人；用户自己的笔记加 AI 补全|confirmed||美国 / None / Granola，2026-12|FACT-GRANOLA-BASE-VALUE@1|EVD-GRANOLA-PRICE@1|
|Fathom|AI能力与宣称/实测状态|转写、总结、评分卡；模型未披露|confirmed||美国 / None / Fathom，2026-12（已被 Superhuman 收购）|FACT-FATHOM-AI-CAPABILITIES@1|EVD-FATHOM-PRICE@1|
|Fathom|所属公司及国家与成立时间|Fathom（Superhuman 收购中）|confirmed||美国 / None / Fathom，2026-12（已被 Superhuman 收购）|FACT-FATHOM-BASE-COMPANY@1|EVD-FATHOM-SH@1|
|Fathom|核心功能|录音转写、总结、客户管理系统同步、评分卡|confirmed||美国 / None / Fathom，2026-12（已被 Superhuman 收购）|FACT-FATHOM-BASE-CORE-FEATURES@1|EVD-FATHOM-PRICE@1|
|Fathom|产品形态|机器人进会，或不派机器人（测试版）|confirmed||美国 / None / Fathom，2026-12（已被 Superhuman 收购）|FACT-FATHOM-BASE-FORM@1|EVD-FATHOM-PRICE@1|
|Fathom|交互方式|机器人进会；网页|confirmed||美国 / None / Fathom，2026-12（已被 Superhuman 收购）|FACT-FATHOM-BASE-INTERACTION@1|EVD-FATHOM-PRICE@1|
|Fathom|解决痛点|[厂商宣称] 免费不限次的会议记录|confirmed||美国 / None / Fathom，2026-12（已被 Superhuman 收购）|FACT-FATHOM-BASE-PAIN@1|EVD-FATHOM-PRICE@1|
|Fathom|软件服务价格|16|confirmed|currency USD|美国 / 2026-12，每人每月 / Premium 年付每月；Business 年付 25|FACT-FATHOM-BASE-PRICING-SERVICE-PRICE@1|EVD-FATHOM-PRICE@1|
|Fathom|盈利模式|免费加分档订阅|confirmed||美国 / None / Fathom，2026-12（已被 Superhuman 收购）|FACT-FATHOM-BASE-REVENUE-MODEL@1|EVD-FATHOM-PRICE@1|
|Fathom|使用场景|线上会议、销售通话|confirmed||美国 / None / Fathom，2026-12（已被 Superhuman 收购）|FACT-FATHOM-BASE-SCENARIOS@1|EVD-FATHOM-PRICE@1|
|Fathom|面向对象|[厂商宣称] 个人、团队和销售|confirmed||美国 / None / Fathom，2026-12（已被 Superhuman 收购）|FACT-FATHOM-BASE-TARGET-USERS@1|EVD-FATHOM-PRICE@1|
|Fathom|核心价值|免费档不限次；Business 档同步客户管理系统、评分卡|confirmed||美国 / None / Fathom，2026-12（已被 Superhuman 收购）|FACT-FATHOM-BASE-VALUE@1|EVD-FATHOM-PRICE@1|

未知：AI 会议纪要软件·市场规模、咨询、调研和用户研究团队：访谈转写和整理·市场规模、飞书妙记 / 智能会议纪要·发布及上市时间、腾讯会议 AI 纪要·软件服务价格、钉钉 AI 听记·用户反馈、钉钉 AI 听记·软件服务价格、讯飞听见·发布及上市时间、通义听悟·发布及上市时间、Otter.ai·用户反馈、Otter.ai·发布及上市时间、Granola·用户反馈、Fathom·用户反馈、Fathom·发布及上市时间

未披露：飞书妙记 / 智能会议纪要·活跃用户、飞书妙记 / 智能会议纪要·付费用户、飞书妙记 / 智能会议纪要·利润、飞书妙记 / 智能会议纪要·注册用户、飞书妙记 / 智能会议纪要·留存、飞书妙记 / 智能会议纪要·营收、腾讯会议 AI 纪要·活跃用户、腾讯会议 AI 纪要·付费用户、腾讯会议 AI 纪要·利润、腾讯会议 AI 纪要·留存、腾讯会议 AI 纪要·营收、钉钉 AI 听记·活跃用户、钉钉 AI 听记·付费用户、钉钉 AI 听记·利润、钉钉 AI 听记·注册用户、钉钉 AI 听记·留存、钉钉 AI 听记·营收、讯飞听见·活跃用户、讯飞听见·付费用户、讯飞听见·利润、讯飞听见·留存、讯飞听见·营收、通义听悟·活跃用户、通义听悟·付费用户、通义听悟·利润、通义听悟·注册用户、通义听悟·留存、通义听悟·营收、Otter.ai·活跃用户、Otter.ai·付费用户、Otter.ai·利润、Otter.ai·留存、Granola·活跃用户、Granola·付费用户、Granola·利润、Granola·注册用户、Granola·留存、Granola·营收、Fathom·活跃用户、Fathom·付费用户、Fathom·利润、Fathom·注册用户、Fathom·留存、Fathom·营收

不适用：飞书妙记 / 智能会议纪要·众筹金额、飞书妙记 / 智能会议纪要·预订、飞书妙记 / 智能会议纪要·硬件售价、飞书妙记 / 智能会议纪要·销量、腾讯会议 AI 纪要·众筹金额、腾讯会议 AI 纪要·预订、腾讯会议 AI 纪要·硬件售价、腾讯会议 AI 纪要·销量、钉钉 AI 听记·众筹金额、钉钉 AI 听记·预订、钉钉 AI 听记·硬件售价、钉钉 AI 听记·销量、讯飞听见·众筹金额、讯飞听见·预订、讯飞听见·硬件售价、讯飞听见·销量、通义听悟·众筹金额、通义听悟·预订、通义听悟·硬件售价、通义听悟·销量、Otter.ai·众筹金额、Otter.ai·预订、Otter.ai·硬件售价、Otter.ai·销量、Granola·众筹金额、Granola·预订、Granola·硬件售价、Granola·销量、Fathom·众筹金额、Fathom·预订、Fathom·硬件售价、Fathom·销量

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

[推导] [推导] 首选假设是中小企业的销售和客户成功团队：客户会议的记录直接关系到成交，纪要之后要写跟进、变任务，正好是栈桥的长处；海外 Gong 证明这一行愿意付钱。但腾讯会议已经有客户拜访模板，国内也有销售会话智能公司。 (CLM-S03-RECOMMEND@2)

范围：中国大陆中小企业；限制：细分在用户研究之前划定，是假设；销售人员总数没有官方数字。用户研究之后：首选细分没有得到国内用户的直接支持，也没有被否定；海外销售团队确有付费和采购行为。仍为待验证的假设。；可推翻：用户研究显示销售团队的抱怨不在纪要，或平台的客户拜访模板已经够用。。

事实：；支持：EVD-GONG-300M@1 E4 (海外销售工具的规模。), EVD-TX-IFANR@1 E3 (腾讯会议的客户拜访模板。), EVD-BRIEF@1 E1 (栈桥的长处来自任务书假设。)；反证：EVD-UR-TP-FATHOM@1 (销售用纪要做复盘和交接的证据全部来自海外，国内中小企业销售在本次样本里没有声音。), EVD-UR-AS-IFLY@1 (中文用户里出现的是学生、职场人和研究者，主要抱怨额度和准确率，不是跟进。)

[推导] [推导] 首选细分一年约 1.6 亿至 18 亿元，取中值约 7 亿元；上下限相差十倍以上，只能判断数量级。 (CLM-S03-SAM@1)

范围：中国大陆，每年；限制：除钉钉付费企业数外全部是假设；飞书和企业微信的付费企业数未披露。；可推翻：任一平台披露付费企业数，或找到销售人员的官方总数。。

事实：FACT-SAM-SALES@1；支持：EVD-DT-USERS@1 E3 (唯一有披露的付费企业数。), EVD-FEISHU-SEAT@1 E2 (席位价格，第三方，未核实。), EVD-OTTER-PRICE@1 E4 (海外价格参照。)；反证：

[推导] [推导] 只靠现有客户，栈桥第一年在首选细分里约可得 70 万至 230 万元，低于 500 万元的投入；要靠新客户才算得过来。 (CLM-S03-SOM@1)

范围：栈桥（假设），单独收费后第一年；限制：比例和价格全部是假设，不含新客户。；可推翻：现有客户的转化率远高于 20%，或每席价格能定到 80 元以上。。

事实：FACT-SOM-ZHANQIAO@1；支持：EVD-BRIEF@1 E1 (8000 个付费团队和预算来自任务书假设。)；反证：

[推导] [推导] “所有开会的人”应当排除：飞书、钉钉、腾讯会议都在送纪要，任务书也约束不在这里正面竞争。 (CLM-S03-NOGENERAL@1)

范围：中国大陆；限制：平台的免费额度未知。；可推翻：平台大幅压缩免费额度。。

事实：；支持：EVD-TXMEETING-AI@1 E3 (腾讯会议 AI 功能普及。), EVD-DT-AI1@1 E3 (钉钉 AI 听记。), EVD-FEISHU-MIAOJI@1 E4 (飞书妙记。)；反证：

[来源] [来源] 国内三家平台都把纪要做进了会议本身：飞书妙记有说话人、待办和导出；腾讯会议有 AI 纪要、代为参会和客户拜访等场景模板；钉钉 AI 听记有 36 个场景模板并配录音卡片。 (CLM-S04-PLATFORM-DEPTH@1)

范围：中国大陆，2025-2026；限制：三家的当前价格和免费额度没有取到。；可推翻：平台下线或收紧纪要功能。。

事实：；支持：EVD-FEISHU-MIAOJI@1 E4 (官方页面。), EVD-TX-AIMINUTES@1 E3 (新闻。), EVD-TX-IFANR@1 E3 (单人评测。), EVD-DT-AI1@1 E3 (新闻。)；反证：

[来源] [来源] 销售场景已经被平台照顾到一部分：腾讯会议有客户拜访模板（MEDDICC、BANT），海外 Fathom 的 Business 档同步客户管理系统并给评分卡，Otter 企业版有销售纪要。 (CLM-S04-SALES-TEMPLATE@1)

范围：中国大陆与海外；限制：模板好不好用没有对照测试。；可推翻：销售用户评价平台模板不够用。。

事实：；支持：EVD-TX-IFANR@1 E3 (单人评测。), EVD-FATHOM-PRICE@1 E4 (官方价目。), EVD-OTTER-PRICE@1 E4 (官方价目。)；反证：

[来源] [来源] 不派机器人成为卖点：Granola 只在桌面端录音，Fathom 推出不派机器人的测试版，钉钉和讯飞用录音硬件。 (CLM-S04-NOBOT@1)

范围：全球；限制：形态之间的使用量没有披露。；可推翻：主要平台放开第三方机器人且争议消失。。

事实：；支持：EVD-GRANOLA-PRICE@1 E4 (官方页面。), EVD-FATHOM-PRICE@1 E4 (官方页面。), EVD-DT-A1PRO@1 E2 (新闻。)；反证：

[来源] [来源] 价格分两档：海外独立产品每人每月 8 到 35 美元；国内只找到飞书 AI 高级会员个人每月 69 元、讯飞随硬件的会员每年 198 至 518 元、通义听悟接口每小时 0.6 元，平台套餐里纪要的价格和额度都没有取到。 (CLM-S04-PRICE-BAND@1)

范围：海外与中国大陆，2026-12；限制：国内企业版价格页无法读取。；可推翻：取到国内平台的企业版纪要价格。。

事实：；支持：EVD-OTTER-PRICE@1 E4 (官方价目。), EVD-GRANOLA-PRICE@1 E4 (官方价目。), EVD-FEISHU-APPSTORE@1 E4 (应用商店。), EVD-IFLY-RING@1 E2 (新闻，搜索摘要。)；反证：

[推导] [推导] 国内没有找到专门面向访谈和调研的纪要工具，通用工具的长处在会议；这是一个空白，但空白可能意味着需求小。 (CLM-S04-NO-RESEARCH-TOOL@1)

范围：中国大陆；限制：没找到不等于不存在；检索没有覆盖公众号和小程序。；可推翻：找到国内的调研访谈工具并有用户。。

事实：；支持：EVD-CSDN-COMPARE@1 E2 (自媒体对比只涉及通用工具。), EVD-TINGWU-PRICE@1 E4 (通义听悟面向逐字稿。)；反证：

[来源] [来源] 公开评论的样本以海外产品为主：307 条里中文 35 条，其中讯飞听见 24 条；飞书、钉钉、腾讯会议的纪要功能在应用商店几乎没有专门评论，国内平台用户的声音基本缺失。 (CLM-S05-SAMPLE@1)

范围：本次采样；限制：知乎、小红书、V2EX 无法读取。；可推翻：补齐国内社区或做访谈后结论不同。。

事实：；支持：EVD-UR-AS-IFLY@1 E2 (中文主要来自讯飞听见。), EVD-UR-AS-FEISHU@1 E2 (飞书按关键词筛后只剩 3 条。)；反证：

[来源] [来源] 中文评论里有人在付费产品出问题后直接推荐免费的飞书妙记、元宝或微信，也有人对飞书 AI 会员仍要另买豆包会员不满；平台免费功能是独立产品最近的替代。 (CLM-S05-BUNDLE-CN@1)

范围：中文用户，2026；限制：条数少，没有平台用户整体满意度。；可推翻：国内平台用户普遍抱怨纪要不够用。。

事实：；支持：EVD-UR-AS-IFLY@1 E2 (推荐改用免费平台。), EVD-UR-AS-FEISHU@1 E2 (套餐叠套餐。), EVD-UR-CN-WEB@1 E2 (非会员被限额。)；反证：

[来源] [来源] 对机器人进会的反感主要来自被录到的非用户：机器人在同事用过一次后反复进会、借名义发邀请、删不掉，有组织因此禁用。 (CLM-S05-BOT-NONOWNER@1)

范围：海外；限制：Trustpilot 用关键词筛选，偏向投诉。；可推翻：非用户的投诉在不筛选的样本里很少。。

事实：；支持：EVD-UR-TP-READ-TLDV@1 E2 (集中在 Read AI、tl;dv。), EVD-UR-TP-OTTER@1 E2 (Otter。)；反证：EVD-UR-TP-FATHOM@1 (有百人公司全员推广，也有人按会议开关。)

[来源] [来源] 把纪要里的待办搬进任务工具是一部分海外用户的实际做法：推到 Todoist、ClickUp、Trello，或抱怨待办困在每次通话里；中文样本里只有一条相近的描述。 (CLM-S05-TASKS@1)

范围：海外为主；限制：约 32 条，多为效率诉求，强度中等。；可推翻：中文用户里没有人提到要把纪要变任务。。

事实：；支持：EVD-UR-HN@1 E2 (待办没有统一清单。), EVD-UR-TP-FIREFLIES@1 E2 (任务自动导出。), EVD-UR-TP-FATHOM@1 E2 (推到 Trello。)；反证：

[来源] [来源] 销售场景的行为证据全部来自海外：团队用 Fathom、Fireflies 做复盘、交接和客户管理系统更新，有团队采购和换产品；本次样本没有一条来自国内中小企业的销售。 (CLM-S05-SALES-OVERSEAS@1)

范围：海外；限制：12 条，Fathom 的页几乎全是五星。；可推翻：国内社区或访谈里出现中小企业销售的同类诉求。。

事实：；支持：EVD-UR-TP-FATHOM@1 E2 (销售团队用法。), EVD-UR-AS-US@1 E2 (Salesforce 更新。)；反证：

[来源] [来源] 付费的痛点在规则而不在价格高低：免费额度截断会议、会员静默过期、套餐叠套餐、自动续年费和取消难，中文和海外都有。 (CLM-S05-QUOTA@1)

范围：中文和海外；限制：Trustpilot 价格页偏向纠纷。；可推翻：不筛选的样本里计费抱怨很少。。

事实：；支持：EVD-UR-AS-IFLY@1 E2 (截断和静默过期。), EVD-UR-AS-FEISHU@1 E2 (叠加收费。), EVD-UR-TP-OTTER@1 E2 (自动续费和退款。)；反证：

[推导] [推导] 排第一的是“纪要接进任务”：不和平台比纪要，接住平台和录音的纪要做之后的分派和追踪，正好落在栈桥的长处上；“中小企业销售的会后跟进”排第二，是同一能力在销售场景的版本，但国内需求没有直接证据。访谈调研作为备选，独立纪要应用和出海方向不推进。 (CLM-S06-RANK@1)

范围：栈桥（假设）的进入决策；限制：评分由模型给出，权重用默认值；前两名的国内需求证据都很弱。；可推翻：国内访谈显示会后待办和销售跟进都不是痛点。。

事实：；支持：EVD-UR-HN@1 E2 (待办困在每次通话里。), EVD-UR-TP-FIREFLIES@1 E2 (任务导出到项目工具。), EVD-UR-AS-IFLY@1 E2 (中文用户的替代是免费平台。), EVD-BRIEF@1 E1 (栈桥的长处来自任务书假设。)；反证：

[推导] [推导] 最可能一票否决的是国内需求：两个入选机会的行为证据几乎全部来自海外，国内中文评论里出现的是额度和准确率，不是会后跟进。在花钱开发之前，先用访谈和现有客户里的一个入口确认需求。 (CLM-S06-DEMAND-RISK@1)

范围：中国大陆中小企业；限制：中文样本 35 条，平台用户的声音缺失。；可推翻：访谈中多数团队负责人说会后待办经常丢。。

事实：；支持：EVD-UR-AS-IFLY@1 E2 (中文抱怨集中在额度和准确率。), EVD-UR-TP-FATHOM@1 E2 (销售证据在海外。)；反证：EVD-UR-CN-WEB@1 (有同事会后十分钟发出带负责人的纪要，说明国内也有人看重会后分派。)

[推导] [推导] 即使需求成立，只卖给现有客户首年约 70 万至 230 万元，低于 500 万元的投入；机会一要算得过来，必须带来新客户，例如面向用腾讯会议或钉钉开会的团队做线上获客。 (CLM-S06-SOM-GAP@1)

范围：栈桥（假设），单独收费后第一年；限制：比例和价格全部是假设。；可推翻：现有客户转化率远高于 20%，或加购价能定到每席每月 80 元以上。。

事实：FACT-SOM-ZHANQIAO@1；支持：EVD-BRIEF@1 E1 (客户数、预算来自任务书假设。)；反证：

## requirements 版本化记录

```json
[
  {
    "id": "REQ-ACCURATE-ATTRIBUTION",
    "version": 1,
    "user_segment": "所有多人会议的记录者；中文用户里有学生、职场人和做访谈的研究者",
    "scenario_refs": [],
    "raw_expression": "Zoom 的总结把话安到别人头上，引发争执（转述）；飞书妙记说话人标错，在找替代（转述）",
    "jtbd": "知道谁说了什么，记录可以拿来用而不用重听",
    "pain": "转写错误、说话人归属错误；中英、粤英混说识别差；口音和差音质",
    "frequency": "准确率 39 条（30 条行为）、说话人 16 条（13 条行为）、语言 20 条",
    "intensity": "高：引发争执、公司出台规定、换产品",
    "current_solution": "重听、手工改名、自定义词表",
    "payment_behavior": "有人因此换产品或退订",
    "sampling": "307 条公开陈述（270 条行为、37 条看法），2022 至 2026-12；Trustpilot 132、美国区应用商店 87、Hacker News 53、中国区应用商店 25、中文网页 10；海外产品占约 89%；中文 35 条，其中讯飞听见 24 条，飞书、钉钉、腾讯会议的纪要评论几乎没有；Trustpilot 用关键词筛选，偏向投诉",
    "status": "partial",
    "scope": "海外和中文用户都有",
    "limitations": "中文样本小；准确率的抱怨跨所有产品，不能说明谁更准",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN",
        "version": 1
      },
      {
        "id": "EVD-UR-TP-OTTER",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-IFLY",
        "version": 1
      },
      {
        "id": "EVD-UR-CN-WEB",
        "version": 1
      },
      {
        "id": "EVD-UR-SSPAI",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-NOTES-TO-TASKS",
    "version": 1,
    "user_segment": "团队负责人、项目经理、销售和创业者",
    "scenario_refs": [],
    "raw_expression": "Fathom 的待办困在每次通话里，没有统一清单（转述）；把待办推到 Todoist、ClickUp、Trello（转述）",
    "jtbd": "会议里定下的事变成分派到人、能追踪的任务",
    "pain": "待办散落在每份纪要里；要手工搬到任务工具",
    "frequency": "待办 13 条、集成 23 条，合计约 32 条（多为行为）；中文 1 条（同事会后十分钟发出带负责人的纪要）",
    "intensity": "中：多为效率诉求，少有因此退订",
    "current_solution": "Zapier、插件、手工复制",
    "payment_behavior": "有人为集成升级到付费档（Fathom、Fireflies）",
    "sampling": "307 条公开陈述（270 条行为、37 条看法），2022 至 2026-12；Trustpilot 132、美国区应用商店 87、Hacker News 53、中国区应用商店 25、中文网页 10；海外产品占约 89%；中文 35 条，其中讯飞听见 24 条，飞书、钉钉、腾讯会议的纪要评论几乎没有；Trustpilot 用关键词筛选，偏向投诉",
    "status": "partial",
    "scope": "海外为主",
    "limitations": "中文几乎没有直接证据；“变成任务”是栈桥长处，这里只说明海外有人这样用",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN",
        "version": 1
      },
      {
        "id": "EVD-UR-TP-FIREFLIES",
        "version": 1
      },
      {
        "id": "EVD-UR-TP-FATHOM",
        "version": 1
      },
      {
        "id": "EVD-UR-CN-WEB",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-NO-BOT-SPREAD",
    "version": 1,
    "user_segment": "被别人的纪要机器人录到的人：同事、客户、供应商",
    "scenario_refs": [],
    "raw_expression": "同事用过一次后机器人反复进我的会、删不掉，公司在推全员禁用（转述）",
    "jtbd": "不被未经同意地录音，不被拉进注册和营销",
    "pain": "机器人自动进会、借用户名义发邀请、删除账号困难",
    "frequency": "机器人 58 条（54 条行为），其中非用户约 18 至 23 条",
    "intensity": "高：删号、投诉、公司禁用",
    "current_solution": "管理员封禁、用停止命令踢出、清理日历",
    "payment_behavior": "不适用（受影响的不是付费用户）",
    "sampling": "307 条公开陈述（270 条行为、37 条看法），2022 至 2026-12；Trustpilot 132、美国区应用商店 87、Hacker News 53、中国区应用商店 25、中文网页 10；海外产品占约 89%；中文 35 条，其中讯飞听见 24 条，飞书、钉钉、腾讯会议的纪要评论几乎没有；Trustpilot 用关键词筛选，偏向投诉",
    "status": "validated",
    "scope": "海外，集中在 Otter、Read AI、tl;dv",
    "limitations": "Trustpilot 用 bot 关键词筛选，条数被放大；国内没有类似评论（可能因为国内平台不放第三方机器人）",
    "evidence_refs": [
      {
        "id": "EVD-UR-TP-READ-TLDV",
        "version": 1
      },
      {
        "id": "EVD-UR-TP-OTTER",
        "version": 1
      },
      {
        "id": "EVD-UR-TP-FIREFLIES",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-FAIR-QUOTA",
    "version": 1,
    "user_segment": "付费和试用用户；中文里多为讯飞听见的学生和职场人",
    "scenario_refs": [],
    "raw_expression": "免费 5 分钟把会议截断，急着付费还是丢了两分钟，建议用免费的飞书妙记（转述）；付了 AI 会员年费仍要另买豆包会员（转述）",
    "jtbd": "知道要付多少、付了能用什么，不在关键会议上被截断",
    "pain": "免费额度截断、会员静默过期、套餐叠套餐、取消难、自动续年费",
    "frequency": "价格 66 条（57 条行为）、免费额度 29 条；中文 10 条以上",
    "intensity": "高：退款纠纷、换到免费产品",
    "current_solution": "改用平台免费功能、降到免费档、暂停后再订",
    "payment_behavior": "付费意愿存在但对截断和叠加收费反感",
    "sampling": "307 条公开陈述（270 条行为、37 条看法），2022 至 2026-12；Trustpilot 132、美国区应用商店 87、Hacker News 53、中国区应用商店 25、中文网页 10；海外产品占约 89%；中文 35 条，其中讯飞听见 24 条，飞书、钉钉、腾讯会议的纪要评论几乎没有；Trustpilot 用关键词筛选，偏向投诉",
    "status": "validated",
    "scope": "海外和中文都有",
    "limitations": "Trustpilot 的价格关键词页偏向纠纷",
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-IFLY",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-FEISHU",
        "version": 1
      },
      {
        "id": "EVD-UR-TP-OTTER",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-SALES-FOLLOWUP",
    "version": 1,
    "user_segment": "海外销售和客户成功团队",
    "scenario_refs": [],
    "raw_expression": "每月数千场 Zoom 销售会议用来复盘、派任务和辅导（转述）；省去更新 Salesforce 的延迟（转述）",
    "jtbd": "客户会议后快速出跟进、交接和客户管理系统记录",
    "pain": "手工写跟进和更新客户管理系统",
    "frequency": "销售 12 条，全部海外；中文 0 条",
    "intensity": "中高：团队采购、从 Otter 换到 Fathom",
    "current_solution": "Fathom、Fireflies、Gong",
    "payment_behavior": "有团队采购和换产品",
    "sampling": "307 条公开陈述（270 条行为、37 条看法），2022 至 2026-12；Trustpilot 132、美国区应用商店 87、Hacker News 53、中国区应用商店 25、中文网页 10；海外产品占约 89%；中文 35 条，其中讯飞听见 24 条，飞书、钉钉、腾讯会议的纪要评论几乎没有；Trustpilot 用关键词筛选，偏向投诉",
    "status": "partial",
    "scope": "只覆盖海外",
    "limitations": "中国中小企业销售的声音在本次样本里一条也没有，首选细分没有得到直接验证",
    "evidence_refs": [
      {
        "id": "EVD-UR-TP-FATHOM",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-US",
        "version": 1
      },
      {
        "id": "EVD-UR-HN",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-INTERVIEW-TRANSCRIPT",
    "version": 1,
    "user_segment": "做访谈的研究者、招聘面试官、记者",
    "scenario_refs": [],
    "raw_expression": "100 多场客户访谈靠记录工具减负，但差音质的要重做（转述）；公司强制面试用 AI 记录，产出太长，仍然自己写评价（转述）",
    "jtbd": "访谈逐字可靠，能直接用于分析或评价",
    "pain": "差音质和多人时出错；通用总结对访谈没用",
    "frequency": "访谈和面试 9 至 10 条，中文 1 条（只见搜索摘要）",
    "intensity": "中：有人减负，也有人认为几乎没价值",
    "current_solution": "通用工具加手工",
    "payment_behavior": "未见专门付费",
    "sampling": "307 条公开陈述（270 条行为、37 条看法），2022 至 2026-12；Trustpilot 132、美国区应用商店 87、Hacker News 53、中国区应用商店 25、中文网页 10；海外产品占约 89%；中文 35 条，其中讯飞听见 24 条，飞书、钉钉、腾讯会议的纪要评论几乎没有；Trustpilot 用关键词筛选，偏向投诉",
    "status": "partial",
    "scope": "海外为主",
    "limitations": "样本很小，正反都有；不足以支撑一个细分",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-US",
        "version": 1
      },
      {
        "id": "EVD-UR-CN-WEB",
        "version": 1
      }
    ],
    "hypothesis_refs": []
  },
  {
    "id": "REQ-DIY-CHAIN",
    "version": 1,
    "user_segment": "有一定技术能力的职场人，中文和海外都有",
    "scenario_refs": [],
    "raw_expression": "通义听悟转写后到豆包总结（转述）；讯飞转写后用自建 GPT 总结（转述）；通过 MCP 把 Granola 接到 Claude（转述）",
    "jtbd": "转写交给一个工具，总结和后续交给自己选的 AI",
    "pain": "工具之间要导出、复制；总结格式不合心意",
    "frequency": "替代方案 64 条（62 条行为），其中两步链路约 10 条，中文 3 条",
    "intensity": "中",
    "current_solution": "手工复制、插件、MCP、本地开源工具",
    "payment_behavior": "愿为转写付费，总结自己做",
    "sampling": "307 条公开陈述（270 条行为、37 条看法），2022 至 2026-12；Trustpilot 132、美国区应用商店 87、Hacker News 53、中国区应用商店 25、中文网页 10；海外产品占约 89%；中文 35 条，其中讯飞听见 24 条，飞书、钉钉、腾讯会议的纪要评论几乎没有；Trustpilot 用关键词筛选，偏向投诉",
    "status": "partial",
    "scope": "中文和海外都有",
    "limitations": "是少数熟练用户的做法，不代表多数",
    "evidence_refs": [
      {
        "id": "EVD-UR-SSPAI",
        "version": 1
      },
      {
        "id": "EVD-UR-HN",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-US",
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
    "id": "OPP-NOTES-TO-TASKS",
    "version": 1,
    "name": "纪要接进任务：任何来源的纪要或录音（腾讯会议、钉钉导出，或上传录音）在栈桥里变成分派到人、带期限、能追踪的任务",
    "requirement_refs": [
      {
        "id": "REQ-NOTES-TO-TASKS",
        "version": 1
      },
      {
        "id": "REQ-ACCURATE-ATTRIBUTION",
        "version": 1
      },
      {
        "id": "REQ-DIY-CHAIN",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-FEISHU-MIAOJI",
        "version": 1
      },
      {
        "id": "PROD-TX-MEETING-AI",
        "version": 1
      },
      {
        "id": "PROD-DT-TINGJI",
        "version": 1
      },
      {
        "id": "PROD-FATHOM",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "平台的纪要停在自己的套件里：腾讯会议和钉钉的待办不进第三方项目工具，飞书只接自己的任务。海外有人把待办推到 Todoist、ClickUp、Trello，或抱怨待办困在每次通话里。栈桥不和平台比纪要，而是接住平台的纪要，做纪要之后的事。",
    "scores": {
      "user_value": 4,
      "demand_intensity": 3,
      "differentiation": 3,
      "technical_feasibility": 4,
      "business_value": 3,
      "market_space": 3
    },
    "score_basis": {
      "user_value": "会上定下的事没人跟，是会议记录之后真正的损失；变成任务后有人负责、有期限。",
      "demand_intensity": "海外约 32 条待办和集成的陈述，多为行为；中文只有 1 条，国内需求没有直接证据，只给 3 分。",
      "differentiation": "不和平台比转写和总结；但飞书用户已经在套件里打通，差异只对用腾讯会议、钉钉开会而用栈桥管项目的团队成立。",
      "technical_feasibility": "上传录音走通义听悟等接口，每小时约 0.6 元；从纪要里抽待办和负责人用大模型；栈桥已有任务系统（任务书假设）。",
      "business_value": "可作为现有套餐的加购或更高档位；只靠现有客户首年约 70 万至 230 万元，低于 500 万元投入，需要带来新客户。",
      "market_space": "用协作软件付费的中小企业是天花板；没有单独的数字。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN",
        "version": 1
      },
      {
        "id": "EVD-UR-TP-FIREFLIES",
        "version": 1
      },
      {
        "id": "EVD-UR-TP-FATHOM",
        "version": 1
      },
      {
        "id": "EVD-FEISHU-MIAOJI",
        "version": 1
      },
      {
        "id": "EVD-TX-AIMINUTES",
        "version": 1
      },
      {
        "id": "EVD-TINGWU-PRICE",
        "version": 1
      },
      {
        "id": "EVD-BRIEF",
        "version": 1
      }
    ],
    "counterevidence_refs": [
      {
        "id": "EVD-UR-AS-IFLY",
        "version": 1
      }
    ],
    "hard_gates": {
      "demand": "Conditional",
      "engineering": "Pass",
      "business": "Conditional",
      "privacy_safety": "Conditional",
      "strategy_resources": "Pass",
      "ip": "Unknown"
    },
    "falsifier": "国内访谈显示团队并不在意会后待办的分派和追踪；或腾讯会议、钉钉开放待办同步到第三方项目工具并免费。",
    "next_validation": "访谈 8 到 12 个用腾讯会议或钉钉开会、用栈桥管项目的团队负责人，问会后待办现在怎么跟；在现有客户里放一个“上传录音生成任务”的入口，看两周内的使用率。",
    "status": "Shortlisted"
  },
  {
    "id": "OPP-SALES-FOLLOWUP",
    "version": 1,
    "name": "中小企业销售的会后跟进：客户会议纪要直接生成跟进任务、交接记录和轻量客户档案",
    "requirement_refs": [
      {
        "id": "REQ-SALES-FOLLOWUP",
        "version": 1
      },
      {
        "id": "REQ-NOTES-TO-TASKS",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-TX-MEETING-AI",
        "version": 1
      },
      {
        "id": "PROD-FATHOM",
        "version": 1
      },
      {
        "id": "PROD-OTTER",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "海外销售团队为 Fathom、Fireflies 付费，用于复盘、交接和更新客户管理系统；国内深维智信、循环智能面向大客户，腾讯会议只有客户拜访模板。中小企业销售会后的跟进没有专门的工具，但本次样本里国内销售一条声音也没有。",
    "scores": {
      "user_value": 4,
      "demand_intensity": 2,
      "differentiation": 3,
      "technical_feasibility": 3,
      "business_value": 3,
      "market_space": 3
    },
    "score_basis": {
      "user_value": "跟进直接关系到成交，比通用会议的价值高。",
      "demand_intensity": "海外 12 条行为证据和团队采购；国内 0 条，只给 2 分。",
      "differentiation": "腾讯会议的客户拜访模板只到纪要，不到跟进任务；大客户工具不卖中小企业。",
      "technical_feasibility": "销售会议多在电话、微信和线下，采集比线上会议难；要接客户管理系统，栈桥没有。",
      "business_value": "销售席位愿意付更高价；SAM 中值约 7 亿元，但上下限相差十倍以上。",
      "market_space": "SAM 约 1.6 亿至 18 亿元，主要靠假设。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-UR-TP-FATHOM",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-US",
        "version": 1
      },
      {
        "id": "EVD-GONG-300M",
        "version": 1
      },
      {
        "id": "EVD-TX-IFANR",
        "version": 1
      },
      {
        "id": "EVD-MEGAVIEW",
        "version": 1
      }
    ],
    "counterevidence_refs": [
      {
        "id": "EVD-UR-AS-IFLY",
        "version": 1
      }
    ],
    "hard_gates": {
      "demand": "Unknown",
      "engineering": "Conditional",
      "business": "Conditional",
      "privacy_safety": "Conditional",
      "strategy_resources": "Conditional",
      "ip": "Unknown"
    },
    "falsifier": "访谈显示国内中小企业销售会后不写跟进，或已在企业微信、客户管理系统里解决。",
    "next_validation": "和机会一同一轮访谈里加入 6 到 8 个中小企业销售负责人，问客户会议后的跟进怎么做、花多少时间、用什么工具。",
    "status": "Shortlisted"
  },
  {
    "id": "OPP-RESEARCH-INTERVIEW",
    "version": 1,
    "name": "访谈调研团队：访谈录音的可靠逐字、说话人改名和按主题整理",
    "requirement_refs": [
      {
        "id": "REQ-INTERVIEW-TRANSCRIPT",
        "version": 1
      },
      {
        "id": "REQ-ACCURATE-ATTRIBUTION",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-TINGWU",
        "version": 1
      },
      {
        "id": "PROD-IFLY-TINGJIAN",
        "version": 1
      },
      {
        "id": "PROD-FEISHU-MIAOJI",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "国内没有找到专门面向访谈的工具；有研究者嫌飞书妙记说话人标错在找替代，少数派作者在听悟里手工改说话人名。但也有面试官认为 AI 记录几乎没用。",
    "scores": {
      "user_value": 3,
      "demand_intensity": 2,
      "differentiation": 3,
      "technical_feasibility": 4,
      "business_value": 2,
      "market_space": 2
    },
    "score_basis": {
      "user_value": "访谈就是工作产出。",
      "demand_intensity": "约 10 条，正反都有。",
      "differentiation": "国内空白，但空白可能意味着需求小。",
      "technical_feasibility": "上传录音即可，最不依赖平台。",
      "business_value": "客户分散，和栈桥现有客户重合少。",
      "market_space": "咨询和调研从业者没有单列数字。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-UR-HN",
        "version": 1
      },
      {
        "id": "EVD-UR-CN-WEB",
        "version": 1
      },
      {
        "id": "EVD-UR-SSPAI",
        "version": 1
      },
      {
        "id": "EVD-CSDN-COMPARE",
        "version": 1
      }
    ],
    "counterevidence_refs": [
      {
        "id": "EVD-UR-HN",
        "version": 1
      }
    ],
    "hard_gates": {
      "demand": "Conditional",
      "engineering": "Pass",
      "business": "Conditional",
      "privacy_safety": "Conditional",
      "strategy_resources": "Conditional",
      "ip": "Unknown"
    },
    "falsifier": "找到国内已有用户的访谈工具；或调研团队用通用工具已经满意。",
    "next_validation": "作为备选：访谈中顺带问做用户研究的客户。",
    "status": "Evaluated"
  },
  {
    "id": "OPP-NO-BOT-CAPTURE",
    "version": 1,
    "name": "不派机器人的采集：电脑端或手机端本地录音后上传",
    "requirement_refs": [
      {
        "id": "REQ-NO-BOT-SPREAD",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-GRANOLA",
        "version": 1
      },
      {
        "id": "PROD-FATHOM",
        "version": 1
      },
      {
        "id": "PROD-DT-TINGJI",
        "version": 1
      },
      {
        "id": "PROD-IFLY-TINGJIAN",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "海外对机器人进会的反感来自被录到的非用户；国内平台本就不放第三方机器人，栈桥只能用录音上传或导入平台导出的纪要。",
    "scores": {
      "user_value": 3,
      "demand_intensity": 2,
      "differentiation": 2,
      "technical_feasibility": 4,
      "business_value": 2,
      "market_space": null
    },
    "score_basis": {
      "user_value": "不打扰别人。",
      "demand_intensity": "证据全在海外。",
      "differentiation": "在国内是必然选择，不是差异。",
      "technical_feasibility": "成熟。",
      "business_value": "不单独收费。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-UR-TP-READ-TLDV",
        "version": 1
      },
      {
        "id": "EVD-GRANOLA-PRICE",
        "version": 1
      }
    ],
    "counterevidence_refs": [
      {
        "id": "EVD-UR-TP-FATHOM",
        "version": 1
      }
    ],
    "hard_gates": {
      "demand": "Conditional",
      "engineering": "Pass",
      "business": "Fail",
      "privacy_safety": "Conditional",
      "strategy_resources": "Pass",
      "ip": "Unknown"
    },
    "falsifier": "国内平台开放第三方机器人。",
    "next_validation": "并入机会一，作为采集方式；国内录音同意的规则在动手前单独核对。",
    "status": "Evaluated"
  },
  {
    "id": "OPP-FAIR-QUOTA",
    "version": 1,
    "name": "独立的会议纪要应用，以清楚的额度和不截断为卖点",
    "requirement_refs": [
      {
        "id": "REQ-FAIR-QUOTA",
        "version": 1
      },
      {
        "id": "REQ-ACCURATE-ATTRIBUTION",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-IFLY-TINGJIAN",
        "version": 1
      },
      {
        "id": "PROD-FEISHU-MIAOJI",
        "version": 1
      },
      {
        "id": "PROD-OTTER",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "额度截断、静默过期和套餐叠加是中外共同的抱怨；但中文用户的替代是免费的飞书妙记、元宝和微信。",
    "scores": {
      "user_value": 3,
      "demand_intensity": 4,
      "differentiation": 2,
      "technical_feasibility": 4,
      "business_value": 1,
      "market_space": null
    },
    "score_basis": {
      "user_value": "不在关键会议上丢内容。",
      "demand_intensity": "价格和额度的抱怨最多。",
      "differentiation": "规则可以被平台和讯飞很快跟进。",
      "technical_feasibility": "成熟。",
      "business_value": "和平台免费功能正面竞争，收不上钱。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-IFLY",
        "version": 1
      },
      {
        "id": "EVD-UR-AS-FEISHU",
        "version": 1
      },
      {
        "id": "EVD-UR-TP-OTTER",
        "version": 1
      }
    ],
    "counterevidence_refs": [
      {
        "id": "EVD-UR-AS-IFLY",
        "version": 1
      }
    ],
    "hard_gates": {
      "demand": "Pass",
      "engineering": "Pass",
      "business": "Fail",
      "privacy_safety": "Conditional",
      "strategy_resources": "Fail",
      "ip": "Unknown"
    },
    "falsifier": "国内平台大幅压缩免费额度。",
    "next_validation": "不推进；把“额度清楚、不截断”作为机会一的定价原则。",
    "status": "Rejected"
  },
  {
    "id": "OPP-CROSSBORDER",
    "version": 1,
    "name": "出海团队的中英混说会议纪要",
    "requirement_refs": [
      {
        "id": "REQ-ACCURATE-ATTRIBUTION",
        "version": 1
      }
    ],
    "product_refs": [
      {
        "id": "PROD-FEISHU-MIAOJI",
        "version": 1
      },
      {
        "id": "PROD-OTTER",
        "version": 1
      }
    ],
    "scenario_refs": [],
    "gap": "中英、粤英混说识别差是中外共同的抱怨；但出海客户可能要求海外存储，栈桥的数据只在国内。",
    "scores": {
      "user_value": 3,
      "demand_intensity": 2,
      "differentiation": 2,
      "technical_feasibility": 3,
      "business_value": 2,
      "market_space": 2
    },
    "score_basis": {
      "user_value": "语言障碍让记录更重要。",
      "demand_intensity": "混说抱怨约 20 条，出海团队本身只 1 条。",
      "differentiation": "飞书宣称支持中英混说。",
      "technical_feasibility": "依赖接口的混说能力。",
      "business_value": "跨境电商主体超过 12 万家，但付费意愿未知。",
      "market_space": "没有细分数字。"
    },
    "evidence_grade": "E2",
    "evidence_refs": [
      {
        "id": "EVD-UR-AS-IFLY",
        "version": 1
      },
      {
        "id": "EVD-CROSSBORDER",
        "version": 1
      }
    ],
    "counterevidence_refs": [],
    "hard_gates": {
      "demand": "Conditional",
      "engineering": "Conditional",
      "business": "Conditional",
      "privacy_safety": "Fail",
      "strategy_resources": "Fail",
      "ip": "Unknown"
    },
    "falsifier": "出海客户接受数据存在国内。",
    "next_validation": "不推进。",
    "status": "Rejected"
  }
]
```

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

- EVD-NBS-2025@1: 2025 年国民经济和社会发展统计公报 — 国家统计局；https://www.stats.gov.cn/xxgk/sjfb/zxfb2020/202602/t20260228_1962662.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 nbs；摘录：年末就业人员 72504 万人，城镇就业 47535 万人（初步数）

- EVD-CENSUS-OCC@1: 中国人口普查年鉴-2020 表 2-2（长表抽样） — 国家统计局；https://www.stats.gov.cn/sj/pcsj/rkpc/7rp/zk/html/B0202.jpg；定位 正文；采集 2026-12-04T00:00:00Z；同源组 nbs-census；摘录：长表抽样就业人口按职业大类：负责人 2.20%、专业技术人员 10.42%、办事人员 6.94%、社会生产服务和生活服务人员 33.87%（份额为本研究按表计算）

- EVD-ECON-CENSUS-2@1: 第五次全国经济普查公报（第二号） — 国家统计局；https://www.stats.gov.cn/sj/zxfb/202412/t20241226_1957897.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 nbs-census；摘录：2023 年末企业法人单位 2980.5 万个；教育法人单位 81.8 万个、从业 2677.0 万人

- EVD-ECON-CENSUS-4@1: 第五次全国经济普查公报（第四号） — 国家统计局；https://www.stats.gov.cn/sj/tjgb/jjpcgb/qgjpgb/202605/t20260508_1963637.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 nbs-census；摘录：2023 年末商务服务业企业法人 406.2 万个、从业 3562.7 万人

- EVD-HR-2025@1: 人力资源服务业发展情况 — 光明网转人民日报；https://m.gmw.cn/2026-08/12/content_1304546881.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 mohrss；摘录：2025 年末人力资源服务机构 8.1 万家、从业人员 111.5 万人（人社部负责人）

- EVD-CROSSBORDER@1: 商务部：跨境电商主体已超 12 万家 — 中国政府网；https://www.gov.cn/lianbo/bumen/202406/content_6955410.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 mofcom；摘录：跨境电商主体超过 12 万家（初步统计，搜索摘要）

- EVD-ODI-2024@1: 2024 年度中国对外直接投资统计公报 — 中国政府网；https://www.gov.cn/lianbo/bumen/202509/content_7039614.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 mofcom；摘录：境内投资者 3.4 万家设立境外企业 5.2 万家，境外企业员工 502.1 万人

- EVD-CNNIC-57@1: 第 57 次中国互联网络发展状况统计报告 — CNNIC；https://www.cnnic.cn/NMediaFile/2026/0304/MAIN1772588317069TUXN3827X8.pdf；定位 正文；采集 2026-12-04T00:00:00Z；同源组 cnnic；摘录：网民 11.25 亿；生成式人工智能用户 6.02 亿；报告提到钉钉 AI 听记，没有数字

- EVD-FEISHU-SEAT@1: 飞书换帅、钉钉 50 元一人收费 — quasa（第三方媒体）；https://quasa.io/zh/media/fei-shu-huan-shi-ding-ding-50cnyan-ren-shou-fei-dui-shang-9800cnyan-nian-qi；定位 正文；采集 2026-12-04T00:00:00Z；同源组 feishu-seat；摘录：飞书商业标准版每人每月 50 元（年付）；官方价目页未能读取，未核实

- EVD-TX-IFANR@1: 腾讯会议这波 AI 功能，让我彻底戒掉了整理焦虑 — 爱范儿；https://www.ifanr.com/1660770；定位 正文；采集 2026-12-04T00:00:00Z；同源组 tencent-meeting；摘录：测试智能录制模板，包括客户拜访的 MEDDICC/BANT 模板；单人评测

- EVD-FATHOM-PRICE@1: Fathom pricing — Fathom；https://www.fathom.ai/pricing；定位 正文；采集 2026-12-04T00:00:00Z；同源组 fathom-site；摘录：免费档录音和转写不限次；Premium 每月 20 美元（年付 16）；Team 19（15）；Business 34（25），含客户管理系统同步和评分卡；可选不派机器人（测试版）

- EVD-FATHOM-A@1: Fathom raises $17M Series A — Business Wire；https://www.businesswire.com/news/home/20240919574576/en；定位 正文；采集 2026-12-04T00:00:00Z；同源组 fathom；摘录：1700 万美元 A 轮；自称两年收入增长 90 倍

- EVD-GRANOLA-PRICE@1: Granola pricing — Granola；https://www.granola.ai/pricing；定位 正文；采集 2026-12-04T00:00:00Z；同源组 granola-site；摘录：免费档保留 30 天；Business 每人每月 14 美元，含客户管理系统、Notion、API；Enterprise 35 美元；桌面端录音，不派机器人

- EVD-TX-AIMINUTES@1: 腾讯会议 AI 纪要与 AI 托管 — 品玩；https://www.pingwest.com/a/307746；定位 正文；采集 2026-12-04T00:00:00Z；同源组 tencent-meeting；摘录：AI 纪要每 2 分钟快照，结构化结论和待办，一键导出到元宝；AI 托管由元宝代为参会

- EVD-DT-A1PRO@1: 钉钉 A1 Pro 发布 — 凤凰网科技；https://tech.ifeng.com/c/8skTFqLNNjR；定位 正文；采集 2026-12-04T00:00:00Z；同源组 dingtalk；摘录：A1 Pro 1299 元，买家前 6 个月每月 1500 分钟转写，钉钉标价 450 元；另有企业版统一采购和加密存储（搜索摘要）

- EVD-DT-TINGJI-UPD@1: 钉钉 AI 听记同传全量上线 — 量子位；https://www.qbitai.com/2026/01/370463.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 dingtalk；摘录：AI 听记同声传译向全部用户开放（搜索摘要）

- EVD-IFLY-RING@1: 听见会员版讯飞 AI 录音环开售 — 凤凰网科技；https://tech.ifeng.com/c/8xZXvaePNMX；定位 正文；采集 2026-12-04T00:00:00Z；同源组 iflytek；摘录：会员版 1099 元，次年起基础会员每年 198 元、高级会员 518 元（搜索摘要）

- EVD-IFLY-PRIVATE@1: 讯飞智慧办公解决方案 3.0 — 快科技；https://news.mydrivers.com/1/1042/1042313.htm；定位 正文；采集 2026-12-04T00:00:00Z；同源组 iflytek；摘录：支持国产系统和芯片、私有部署和涉密场景；客户含交通银行、中石油（搜索摘要）

- EVD-CSDN-COMPARE@1: 国内会议纪要工具对比 — CSDN 转载；https://damodev.csdn.net/6aa3cfc6caa31c02abbf0242.html；定位 正文；采集 2026-12-04T00:00:00Z；同源组 evd-csdn-compare；摘录：飞书妙记说话人标注清楚、适合长录音；讯飞听见转写更专业；通义听悟逐字稿为主、纪要结构弱、需要阿里云账号（自媒体单人对比，搜索摘要）

- EVD-UR-AS-US@1: Otter、Fireflies、Granola、Fathom、Read AI 应用评论（美国区，各取最新约 50 条） — 苹果应用商店；https://apps.apple.com/us/app/id1276437113；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-as-us；摘录：87 条：会议、课堂、客户电话后自动得到转写、总结和待办；销售用它省去更新 Salesforce 的延迟；手机端上传失败、录音丢失；营销邮件退订无效（转述）

- EVD-UR-TP-OTTER@1: Otter 的 Trustpilot 评价（首页及 bot、privacy、price 等关键词） — Trustpilot；https://www.trustpilot.com/review/otter.ai；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-tp-otter；摘录：54 条：机器人未经同意进同事的会、注册后以用户名义发提醒；试用后自动扣年费、退款被拒；重叠说话时转写差（转述；部分 2025 年 1 月的评价自称受邀撰写）

- EVD-UR-TP-FIREFLIES@1: Fireflies 的 Trustpilot 评价 — Trustpilot；https://www.trustpilot.com/review/fireflies.ai；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-tp-fireflies；摘录：26 条：在 Zoom、Meet 和供应商电话里用总结、待办和搜索；任务自动导出到 ClickUp、Todoist；非用户被录音、删除账号困难（转述）

- EVD-UR-TP-FATHOM@1: Fathom 的 Trustpilot 评价 — Trustpilot；https://www.trustpilot.com/review/fathom.video；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-tp-fathom；摘录：18 条：销售团队每月数千场会议用于复盘、任务和辅导；纪要用于销售交接；同步 HubSpot、Trello；免费档宽松（转述；该页几乎全是五星）

- EVD-UR-TP-READ-TLDV@1: Read AI、tl;dv 的 Trustpilot 评价 — Trustpilot；https://www.trustpilot.com/review/read.ai；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-tp-read-tldv；摘录：32 条：同事或供应商用过一次后，机器人反复加入其他会议、删不掉；客户以为自己批准了录音；有公司推动全员禁用（转述）

- EVD-UR-HN@1: Hacker News 关于 AI 会议记录的讨论 — Hacker News；https://news.ycombinator.com/item?id=44456702；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-hn；摘录：53 条：Teams 已经发总结所以独立工具多余；Zoom 总结张冠李戴引发争执和公司规定；银行永久关闭录音和 AI 功能；面试强制用 AI 记录但仍自己写评价；Fathom 待办困在每次通话里没有统一清单（转述）

- EVD-UR-AS-IFLY@1: 讯飞听见应用评论（中国区，最新约 50 条中与会议、课堂相关的） — 苹果应用商店；https://apps.apple.com/cn/app/id1269000865；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-as-ifly；摘录：22 条：会议和课堂录音自动出纪要大纲；免费 5 分钟截断会议、会员过期只转写三分之一；切换应用录音中断；粤英混说识别不了；有人推荐改用免费的飞书妙记、元宝或微信（转述）

- EVD-UR-AS-FEISHU@1: 飞书应用评论（中国区，按妙记、纪要等关键词筛选） — 苹果应用商店；https://apps.apple.com/cn/app/id1401729613；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-as-feishu；摘录：3 条：付了 AI 高级会员年费仍看不了智能纪要、被告知另买豆包会员；纪要误读上下文；反感 AI 总结自己不在的群聊（转述）

- EVD-UR-SSPAI@1: 少数派作者的会议记录工作流 — 少数派；https://sspai.com/post/95339；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-sspai；摘录：7 条，作者本人：通义听悟转写后到豆包总结；会前宣布录音；给说话人改名并加公司前缀；讯飞转写后用自建 GPT 总结（转述）

- EVD-UR-CN-WEB@1: V2EX 讨论（仅搜索摘要）与什么值得买文章 — V2EX、什么值得买；https://www.v2ex.com/t/903915；定位 正文；采集 2026-12-04T00:00:00Z；同源组 ur-cn-web；摘录：3 条：做访谈的研究者称飞书妙记错误多、说话人标错，在找替代；非会员被限额，想要本地免费总结；同事用免费转写在三小时会后十分钟发出带负责人的纪要（转述；V2EX 只见摘要，日期为估计）
