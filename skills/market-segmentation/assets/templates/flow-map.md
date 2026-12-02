# Flow Map（开工统一口径）

开工时填写并保存到 workspace/deliverables/review/flow-map.md；review 视图的"流程地图"页直接渲染本文件。口径渐进式：开工先落骨架，阶段推进中刷新，收尾即完整版。

## 任务定义

研究目标、地区/时间/版本边界、待决策问题、已有证据与项目路径。只记录会改变决策的问题；其余未知项明确保留。

## 入口选择与阶段串联

所选入口（full-research / market-research / competitor-only / user-only / opportunity-discovery / product-validation）：

| 阶段 | skill | 依赖（depends_on） | 产出 |
|------|-------|--------------------|------|
| stage-01 | industry-definition | — | IND 实体与 scope.md |
| stage-02 | industry-research | stage-01 | 行业报告 |
| stage-03 | market-segmentation | stage-02 | 细分与赛道 |
| stage-04 | competitor-research | （按入口） | 竞品画像 |
| stage-05 | user-research | （与04并行隔离） | 用户需求 |
| stage-06 | opportunity-discovery | stage-04+05 | 机会裁决 |
| stage-07 | product-concept | stage-06 | 概念与定位 |
| stage-08 | feasibility-analysis | stage-07 | 可行性与成本 |
| gate-01 | 人审批 | stage-08 | 有限探索授权（仅人可授） |
| stage-09 | mvp-validation | gate-01 | 实验方案与验证 |
| gate-02 | 人审批 | stage-09 | 正式研发授权（仅人可授） |

局部任务删除不涉及的行，保持真实依赖顺序；04/05 逻辑隔离，不建立互相前置。

## 统一查看口径

- 单文件审批包：`mdp.py review --project <workspace>`（默认 deliverables/review/index.html）。
- 实时视图：加 `--watch --port 8765`，数据变更自动刷新。
- 渐进节奏：开工生成骨架 → 每 checkpoint 后重新生成 → 收尾生成完整版。
