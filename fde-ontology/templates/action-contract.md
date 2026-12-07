# 模板 · 动作契约

| 字段 | 填写内容 |
| --- | --- |
| 动作及目标 | 名称、租户、对象 ID、目标系统 |
| 业务参数 | 类型、单位、范围、证据版本及对象版本 |
| 人与身份 | 发起、批准、执行、撤销、查询及委托范围 |
| 生效条件 | 当前授权、对象状态、参数、审批绑定与有效期 |
| 外部执行 | 幂等键、确认接口、超时、可重试条件 |
| 结果与审计 | 最终状态、外部回执、各环节证据和追踪键 |
| 停止与恢复 | 权限开关、积压处理、对账和业务补偿 |
| 实测样本 | 正常、重复、并发、过期、拒绝、超时、回执丢失 |

在评审会上说明系统如何区分“失败且未执行”和“结果未知”，明确人工核对人。

模板综合了业务动作、外部可靠写入和本地实例。 [Foundry Action Types](https://www.palantir.com/docs/foundry/action-types/overview) · [AWS Transactional Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) · [动作契约样例](../reference/supply-chain-project.md#动作契约与故障回放)
