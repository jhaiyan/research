# 企业 AI 生产架构与扩展决策

以下架构是对本地实现的企业化推导。其职责和故障边界以公开工程实践为依据，具体选型由系统所有者签核。 [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/) · [Anthropic 工作流与 Agent](https://www.anthropic.com/research/building-effective-agents) · [AWS Transactional Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

## 一条请求的信任边界

| 平面 | 主服务 | 该服务拥有的事实与输出 | 主要隔离措施 |
| --- | --- | --- | --- |
| 数据平面 | ERP、WMS、批量或 CDC 管线 | 源系统事实、事件水位、映射版本 | 源系统租户、写入凭证与保留期限 |
| 语义平面 | 对象服务、索引与指标服务 | 当前或历史对象、证据及业务上下文 | 租户、字段、对象及授权关系 |
| 决策平面 | 工作流、规则服务、模型网关 | 经验证的建议、输出和模型元数据 | 输入最小化、模型配额、可访问工具 |
| 执行平面 | 审批、动作策略、出站执行器 | 当前许可、批准内容、执行意图和回执 | 业务幂等键、条件更新、目标身份 |
| 运行平面 | 可观测、审计和值班 | 遥测、业务记录、变更和恢复 | 分离管理员、日志与业务审计访问 |

以“读取订单并建议补货”为例，工作台将现有用户身份交给服务端。对象服务根据身份推导可访问范围，查询订单与证据。模型网关只接收任务所需事实和语义，生成建议。根据批准和业务约束，动作服务选择目标资源与执行账号。服务账户的访问凭证由运行配置管理，模型输出仅携带可验证的业务标识。审计记录原始发起者、委托身份、批准、执行结果。上述分工由企业零信任和对象授权模型推导。 [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) · [Google Zanzibar](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/) · [Foundry Object Permissioning](https://www.palantir.com/docs/foundry/object-permissioning/overview)

## 授权策略何时采用角色、属性或关系

同一机构内只区分计划员、审批人和值班时，可以用角色控制操作集合。域、金额、区域或数据分类变化后，可引入按属性匹配的策略，例如采购额度由角色、部门和目标金额共同决定。访问取决于业务关系时，采用关系授权更自然，例如客户经理可以读其负责账户的关联订单，离开账户组就失去访问。组合策略明确规则优先级、拒绝默认值、审计和修改责任。 [Open Policy Agent](https://www.openpolicyagent.org/docs/) · [Google Zanzibar](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/)

撤权需要定义一致性目标。若权限数据库立即更新，而索引的授权标签十分钟才更新，可在索引召回后按当前授权复查。首选将候选检索缩小在允许范围，防止未授权内容进入重排、模型上下文或共享缓存。将策略版本、身份和授权快照纳入结果缓存。对批准后撤岗的敏感动作，在执行时查当前资格。以上为基于一致性授权与模型风险的工程建议。 [Google Zanzibar](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/) · [OWASP GenAI Risks](https://genai.owasp.org/llm-top-10/)

## 延迟、容量与成本的联合估算

下文数字为合成设计预算。假设交互目标为 P95 两秒，可先为认证、对象和权限查询合计预留 350 毫秒，检索 350 毫秒，模型 1000 毫秒，输出和保留余量 300 毫秒。各阶段 P95 不能简单相加推导端到端 P95。用生产相似并发测整条路径，定位是队列、服务尾延迟还是超时导致违约。写动作另用排队时间、业务回执完成时间和未知结果年龄度量。 [Google SRE SLO 方法](https://sre.google/workbook/implementing-slos/)

对每段计算饱和和隔离策略。模型并发耗尽时优先保留证据查看与批准流程，低风险分类可走规则或转人工。平滑显示积压并限制同一租户并发。模型网关保留输入输出量、耗时、区域、失败码及费用分摊。比较小模型、调优或混合时，以可正确完成的任务为分母，累计人工核查、调用和变更后的回归支出。此建议结合规则基线与评估实践。 [Google Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml) · [Anthropic Agent Evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

## 多业务域迁移和反模式

| 变化 | 设计决策 | 可复核的证据 |
| --- | --- | --- |
| 第二个区域导入相同订单号 | 用源域及租户组成稳定标识，跨域共享通过受控映射 | 无权限查询返回不可见，历史审批仍链接原单 |
| 增加多仓调拨 | 增加带数量与有效期的 Allocation 关系及调拨动作 | 分配量合计校验、源仓扣减、目标仓接收 |
| 新区域需独立发布 | 分离配置、身份和数据位点，保留公共契约 | 同一业务负例在两区结果一致，能单区停写 |
| 更换模型 | 记录模型供应商、版本、提示与评估基线 | 引用、动作参数和时效保持有效 |
| 更换运营平台 | 导出对象 ID、历史、批准、回执和策略映射 | 在替代平台回放并复核审计链 |

表中为本手册依据领域边界、可溯源模型及软件变更实践所作的推导。跨域共享以接入契约为边界，新增对象允许各域独立演进。产品能力与数据主权、部署区域、恢复要求同时核验。 [DDD Reference](https://www.domainlanguage.com/ddd/reference/) · [PROV-O](https://www.w3.org/TR/prov-o/) · [Google SRE 灰度发布](https://sre.google/workbook/canarying-releases/)
