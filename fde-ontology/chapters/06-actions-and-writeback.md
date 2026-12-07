# 06 · 动作契约、审批和可靠写回

## 从业务动作定义接口

用动词加目标定义动作，例如“为北区订单行创建补货申请”。契约应包含发起者与执行身份、业务 ID、已审核参数、版本、审批有效期、授权、幂等键、可见回执、失败和人工处置。将批准绑定不可变草稿和特定参数，执行时复检权限、对象状态和库存时效。规定异常处理人，用同一业务操作 ID 关联业务状态与审计。 [Foundry Action Types](https://www.palantir.com/docs/foundry/action-types/overview)

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Approved : 独立人工批准
    Draft --> Stale : 数据变化
    Approved --> Stale : 批准过期或版本变化
    Approved --> Pending : 记录执行意图
    Pending --> Approved : 写入关闭且尚未提交
    Pending --> Stale : 提交前复查失败
    Pending --> Committed : 取得同一操作的外部回执
    Pending --> Pending : 结果未知，保持待核对
```

## 把两侧状态和故障一起设计

| 观察到的结果 | 操作规则 | 核对证据 |
| --- | --- | --- |
| 有业务回执 | 校验订单、租户、数量及操作 ID，再标为提交成功 | ERP 记录与审计链 |
| 批准后版本或时间变化 | 保持写入关闭并作废草稿，重新获取证据和批准 | 新快照、旧版本、失效原因 |
| 接入端超时 | 记为结果未知，查询 ERP 确认或升级给 ERP 负责人 | 幂等键、请求时刻、外部查询结果 |
| 业务已提交但需撤销 | 调用获批的业务补偿动作，保留原记录 | 新补偿编号、理由、原交易 ID |
| 重复或并发提交 | 发起意图持久化，执行侧对同一业务键去重 | 单一外部回执及最终状态 |

生产可采用 Outbox 让本地业务修改与发送记录处于同一事务，再由独立执行器投递。外部 ERP 独立提交，权限、重试和对账须覆盖异常分支。接入方是否接受重试取决于外部幂等契约和查询可靠性。更长的跨系统流程可以用持久工作流编排、超时和 Saga 补偿。回滚代码版本和撤销已发生业务变更需要各自的手册。 [AWS Transactional Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) · [Foundry Webhooks](https://www.palantir.com/docs/foundry/action-types/webhooks)

## 交付和验收

用参考实现的 API 创建、批准并执行一张缺货草稿。演练第二次提交与并发提交，再触发模拟回执丢失。用审批、执行意图、外部回执和最终状态解释每一次状态转换。在待核对场景中始终用原操作 ID 查询。无法取得权威状态时，保留执行意图并升级处理。模拟 ERP 能以同一操作键复核并安全恢复派发。交动作契约、状态图、故障日志和外部对账结果。 [动作契约模板](../templates/action-contract.md) · [第 07 章](07-evaluation-and-governance.md)

## 执行动作时逐一处理原子性边界

![外部提交与对账的可观察阶段](../figures/writeback.svg)

<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="205" viewBox="0 0 1000 205" role="img" aria-label="外部提交与对账的可观察阶段"><title>外部提交与对账的可观察阶段</title><rect x="1" y="1" width="998" height="203" rx="14" fill="#f8fafc" stroke="#bfcedd"/><g font-family="PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif"><text x="28" y="49" fill="#163351" font-size="25" font-weight="700">外部提交与对账的可观察阶段</text><rect x="28.0" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="41.0" y="111" fill="#154653" font-size="20" font-weight="700">批准</text><text x="41.0" y="139" fill="#31536c" font-size="15">固化入参与版本</text><path d="M200.8,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="221.8" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="234.8" y="111" fill="#154653" font-size="20" font-weight="700">意图持久化</text><text x="234.8" y="139" fill="#31536c" font-size="15">锁定原操作 ID</text><path d="M394.6,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="415.6" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="428.6" y="111" fill="#154653" font-size="20" font-weight="700">目标系统提交</text><text x="428.6" y="139" fill="#31536c" font-size="15">核定真实回执</text><path d="M588.4,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="609.4" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="622.4" y="111" fill="#154653" font-size="20" font-weight="700">回执缺失</text><text x="622.4" y="139" fill="#31536c" font-size="15">查询原 ID</text><path d="M782.2,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="803.2" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="816.2" y="111" fill="#154653" font-size="20" font-weight="700">记录终态</text><text x="816.2" y="139" fill="#31536c" font-size="15">确认或交人工</text></g></svg>

应用端事务可以原子提交状态与执行意图，ERP 也有自己的事务。通过网络调用后，客户端超时既可能意味着请求未到达，也可能意味着 ERP 已提交、回执未到达。设计时先取得目标系统能力。它支持什么幂等键，保留多久，是否能按业务关联键查询，查询是否会读到延迟的数据，回执能否区分接受与完成。把这些回答写进契约，并用测试系统模拟状态转移。 [AWS Transactional Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

```mermaid
sequenceDiagram
    participant Approver as 审批人
    participant App as 动作服务
    participant Store as 应用状态与审计
    participant ERP as ERP
    Approver->>App: 执行批准的操作 UUID
    App->>Store: 补验版本、权限与批准，持久化执行意图
    App->>ERP: 使用同一 UUID 请求创建
    ERP->>ERP: 在本系统提交并绑定业务键
    Note over App,ERP: 首次响应可能丢失
    Approver->>App: 查询或重试同一操作
    App->>ERP: 按操作 UUID 查回执
    ERP-->>App: 返回业务单据或待确认
    App->>Store: 对账通过后置为已提交
```

| 对账发现 | 判断 | 允许后续操作 |
| --- | --- | --- |
| 目标记录与租户、订单、数量一致 | 已提交 | 更新本地回执，关闭重复请求 |
| ERP 返回“已接收”但无业务单据 | 在途 | 保持待确认，按约定间隔查询 |
| 没有返回且查询可能读到延迟数据 | 结果未知 | 保留审计并升级；是否能重投取决于幂等契约 |
| 同一业务键对应不同参数 | 幂等冲突 | 锁定业务记录，由系统负责人处理 |
| 经源系统确认没有提交 | 真实未执行 | 依照契约检查批准是否仍有效，再决定重试或重新批准 |
| 成功以后需要撤销 | 已产生可见副作用 | 按独立业务动作申请补偿 |

操作键确定“这是同一次办理”。它应跨重试稳定，服务端拒绝同键不同参数。并发者争抢同一草稿时通过行级锁、状态比较或唯一约束决定唯一执行者。如果用户将同样的目标起草为第二张申请，单独的操作 UUID 无法防止业务上的重复，需以领域唯一性或互斥状态校验。预算、单据生命周期和真实订单取消往往要再引入领域锁或竞争版本。选择是否重试时，分开传输错误、业务拒绝和结果未知。

图和状态表是基于本地实现与外部目标契约推导的时序。安全重试和业务幂等参考 HTTP 规范与 Outbox 模式。 [本地代码](../labs/supply-chain/app.py) · [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) · [AWS Transactional Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

## 审批绑定与授权逐步收紧

一次批准包含审批人、租户、对象、动作类型、入参摘要、证据版本、角色及有效期。规模化时可补充审批政策版本和配置来源。更新仓库或数量应生成新的批准。执行时由服务端校验调用身份、业务角色和当前状态。让自动化使用面向目标的最小权限服务身份，并携带可信的发起者和批准链。暂停开关应能区分“阻止发起”“不给新任务拿许可”和“等待在途请求结束”。长时间等待批准的队列同时要处理撤岗、策略变更、数据过期和用户取消。

参考实现用本地行锁在最后一次状态核查和模拟 ERP 独立提交之间保护本地投影。在真实源系统，仓库仍可能由第三方更新。需要 ERP 或权威状态服务支持条件更新、预留或 CAS，用服务端版本拒绝旧值。对持久意图已写入而执行器崩溃的场景，生产可以用 Outbox 和可安全重投的适配器，或将终态未知的项目移交人工核查。把实际采用的保证写进运行手册。 [供应链动作契约样例](../reference/supply-chain-project.md#动作契约与故障回放) · [本地验证](../labs/supply-chain/README.md)
