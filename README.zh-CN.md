# MDP 产品调研 Skills

**已实现 1 个主控、9 个阶段、2 个公共技能，以及离线数据工具和合成示例。**
当前为 `0.1.0-alpha.1`，公开发布与跨宿主实测尚未完成。

研究主线：看行业 → 选赛道 → 分别看供给和找需求 → 识别机会 → 定概念 → 评可行性 → 验证 → 决策。
主控不重新实现模型、浏览器或 Agent Runtime；宿主负责搜索和分析，Python处理确定性计算、数据与状态。

## 获取源码

项目已托管于私有仓库：https://github.com/Jin-sjh/mdp-research 。使用有访问权限的账号执行：

```bash
gh repo clone Jin-sjh/mdp-research
cd mdp-research
```

## 安装和开始

需 Python 3.11+。先审查依赖，再自行安装：

```bash
python -m pip install -e ".[dev]"
```

通过宿主已有机制安装 `skills/` 下的整个工具集或单个目录；各技能资源独立，不引用仓库外文件。
`src/skills/*/SKILL.md.in` 是源码，避免安装器重复发现；修改源码后用 build 重建。

在 ChatGPT 中可直接选已安装的 MDP 产品调研主控，输入：

```text
用 mdp-research 调研面向知识工作者的 AI 穿戴产品机会。
先确认边界，再分别研究竞品与用户需求。所有未知营收、未验证能力、
需求假设单独标记。形成机会评估和最小验证计划。
```

专项任务可以直接选择 competitor-research 或 user-research，不必先跑九阶段。
技能与阶段对应表见英文 README；接口细节见 [入门指南](docs/getting-started.md)。

## 交付物与规则

- 竞品：11模块单品报告、12章综合报告、5 Sheet 横向视图。
- 用户：原始表达、采样、JTBD、场景、需求状态、反例。
- 机会：供需覆盖、六维评分区间、证据、硬风险、4 Sheet机会管理视图。
- 验证：概念、技术商业模型、预登记实验、实际结果和Gate评审资料。
- 证据、事实、分析、报告四层隔离；同ID新版本追加，不覆盖原始材料。
- 未知不是0，厂商宣称不是实测，融资不是收入，立项不是PMF。
- Gate1批准有限探索，Gate2批准正式研发；技能仅提出建议，不代替人类批准。

机会评分示例 `[4,4,3,3,null,null]` 得到 **61–77、覆盖率80%、单值为空**；
该区间是未知维度上下界，不是统计置信区间，证据等级不乘进分数。

## 开发验收

```bash
python scripts/build_skills.py
python scripts/validate_skills.py
python -m ruff check .
python -m pytest -q
```

测试包括双产品纵向闭环、九阶段与两个模拟Gate、冲突/未知/引用、并发修订、
上游变化传播、审批快照、空实验拒绝、路径与公式注入及独立包执行。
两个示例全部为合成数据；测试中的人类审批也是模拟fixture，不是实际授权。

## 已知边界

已验证本地Linux/Python3.12、两项宿主行为任务，以及GitHub CI的Linux/Python3.11和3.12。
Windows首轮暴露的中文编码问题已修正；当前矩阵结果以仓库Actions为准。
Claude Code、Codex CLI和Skills CLI的实际安装、触发、恢复仍未验证。人工/模型仍需核原文、因果与抽样偏差；
本地审批文件没有可信身份认证。检查点是manifest，不是原始资料备份。
通用阶段render负责数据段与已记录分析，不会自动编造章节洞察；研究结论由宿主写入claims/wiki。

公开远程仓库、tag和Release均未创建；许可证待权利人决定，不能当作已经MIT开源。
若真实项目反复出现技能发现失败、恢复错误或维护成本超过收益，应调整模块或增加轻量执行器。
