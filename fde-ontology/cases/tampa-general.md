# Tampa General Hospital · 用运营本体协调患者流转

## 公开实施

Tampa General Hospital 披露从 2021 年开始使用 Foundry，随后扩展到超过十个用例。院方于 2024 年公布基于 AIP 扩展协调系统的计划。Palantir 的案例将护士排班、患者流量和手术日程接入 Foundry Ontology。院方后续合作新闻稿披露患者安置时间下降 83%，麻醉后护理单元（PACU）滞留减少 28%（院方原文使用 holds）。这些是院方对合作项目的披露，应结合观察期、分母、容量和同期流程变化检查归因。 [医院部署公告](https://www.tgh.org/news/tgh-press-releases/2024/june/tgh-selects-palantir-ai-software-connected-care-coordination) · [医院成果披露](https://www.tgh.org/news/tgh-press-releases/2025/december/tampa-general-hospital-and-palantir-technologies-honored-with-inno-award-for-partnership) · [Palantir 案例](https://www.palantir.com/impact/tampa-general-hospital/)

## 可迁移的实施方案

1. 按入院计划、手术排程、术后转运、床位准备与实际接收建模。记录时间戳、记录方与负责确认的岗位。
2. 将床位、可用护理人员和病区能力接成受权限约束的操作视图。工位先展示建议和约束，排班或资源协调由业务人员确认。
3. 对晚到床位更新、护理角色撤销和没有合适床位的样本测试降级。用转出和接收事件计算等待。
4. 分病区与手术类型报告均值、分位数和患者数量，说明并行措施及数据覆盖的影响。

提交最小对象图、匿名时间线、指标口径和人工覆盖策略。

## 把披露指标转成可复核时间线

院方新闻稿披露了患者安置和 PACU 滞留的改善结果。迁移项目应索取起止事件、历史基线、观察期、队列纳入条件及同期干预。可设计一条最小事件链，对同一次术后转运记录准备完成、床位请求、接收确认和患者抵达。以发出请求到接收确认为安置时长的候选口径，并请医院负责人决定是否纳入取消和改变病区。PACU 等候的统计起点应独立定义。公开结果的项目背景以院方报道为准。 [医院成果披露](https://www.tgh.org/news/tgh-press-releases/2025/december/tampa-general-hospital-and-palantir-technologies-honored-with-inno-award-for-partnership)

若建议分配床位，先让确定性规则处理资质、隔离要求、可用时间和病区边界，再让模型归纳候选与原因。最后由相关岗位确认。假设护士系统延迟 40 分钟，系统只显示带时效来源的候选和人工路径。该数字是用于验证的合成设定。上线前比对日间与夜间、手术类型及资源供给变化，并记录过期证据的拒绝结果。这是本手册的迁移设计，数据访问需由医院按业务角色评估。 [Palantir 对象权限](https://www.palantir.com/docs/foundry/object-permissioning/overview) · [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)
