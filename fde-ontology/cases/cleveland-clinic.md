# Cleveland Clinic · 病区容量与护理协调

## 公开实施

Palantir 的 Hospital 360 案例描述病床需求、人员排班和病区预测的结合，并讲到护士经理利用信息协调跨病区资源。下节展示如何将技能、资格和班次约束纳入调配决策。 [Palantir 案例](https://www.palantir.com/impact/cleveland-clinic/)

## 可迁移的实施方案

以一张“今晚病区可能超过容量”的任务卡开始。建模病区、班次、资质、可用床和人员调配请求。标出预测和人员资质的来源，以角色校验建议权限。将人员资质和强制休息政策编码为硬约束，把交接连续性当作可评审的业务偏好。护士经理分别处理两个有相同容量预测、资质约束不同的场景。

定义紧急调配率、未满足班次及人工改判率。列出阈值前后护士长的职责。与 Tampa General 对照同一“患者流转”对象如何服务不同操作和指标。交规则矩阵、人工确认界面草图与一次调配失败的处理记录。

## 用同一容量预测检验不同约束

示例采用合成班次。两个病区均预计缺 2 个护理工位。A 病区要求特定资质，调配池只有一人满足。B 病区有候选，但调配会使来源病区跌破最低配置。两者都应进入人工协调。系统先输出证据与阻断条件，将最终选择与护士经理关联。复核时将需求预测准确度和调配可执行性分别计量。设计依据是 Palantir 案例对床位、排班、预测和护士经理协调的描述。 [Palantir 案例](https://www.palantir.com/impact/cleveland-clinic/)

两家医院的对照聚焦操作终态。Tampa General 的迁移示例可以“患者被病区接收”作为闭环。Cleveland Clinic 的调配示例以“批准调配且来源、目标病区都符合当班政策”作为闭环。同一床位对象可以复用标识，却需要不同审批、证据时效和回执。该对照是基于两份公开案例的工程推导。 [Tampa General 部署公告](https://www.tgh.org/news/tgh-press-releases/2024/june/tgh-selects-palantir-ai-software-connected-care-coordination) · [Cleveland Clinic 案例](https://www.palantir.com/impact/cleveland-clinic/)
