# 常见工程决策与判定依据

这些情境使用合成事实。每项都给出一个可接受的决定、何时改变决定和必须验证的证据。项目可将其作为架构评审和上线验收的参考。 [供应链项目档案](supply-chain-project.md) · [发布评审模板](../templates/release-review.md)

## 只开指标层，还是引入运营本体

**情境** ／ 业务希望统一周报中的履约率，同时要求计划员直接从报表批准补货。

**可接受决定** ／ 在指标层定义履约率、时间窗口和维度。在订单对象与动作层处理审批、身份、库存版本和回执。共用订单语义和来源，明确聚合事实与可执行对象的关系。若暂时只有报表需求，可只交统一口径与授权。验收时分别检查指标计算、对象身份及拒绝过期审批。 [Snowflake Semantic Views](https://docs.snowflake.com/en/user-guide/views-semantic/overview) · [Foundry Actions](https://www.palantir.com/docs/foundry/action-types/overview)

## 三跳查询是否足以采用图数据库

**情境** ／ 供应链要查询受某批次影响的仓库、订单及客户，当前连接可在 PostgreSQL 执行。

**可接受决定** ／ 先用代表性数据比较现有索引、执行计划与图方案。固定路径与小量关系通常可以由关系查询承载。出现高频变长路径、动态关系或跨系统共享语义时，再评估图服务。把授权过滤、版本回放、同步延迟和运维纳入比较。若以图算法生成候选，仍用权威对象确认业务结果。 [知识图谱综述](https://arxiv.org/abs/2003.02320) · [SPARQL 属性路径](https://www.w3.org/TR/sparql11-query/#propertypaths)

## 谁可以在旧批准下继续执行

**情境** ／ 库存和订单未变，原审批人权限已撤销。

**可接受决定** ／ 执行端查询当前角色和审批政策。需要批准人持续有效的政策应阻断旧批准并请求新审批。部分企业允许已生效的批准保留效力，该例外须由政策明确并留审计。使用真实身份系统验证缓存、队列和服务账户经过的授权路径。参考实现的固定角色可复现职责分离，企业端还需验证动态撤权。 [NIST Zero Trust](https://csrc.nist.gov/pubs/sp/800/207/final) · [Google Zanzibar](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/) · [参考实现](../labs/supply-chain/app.py)

## 执行器崩溃后是否可以重新发单

**情境** ／ 本地已保存意图，ERP 查询无单；对方查询可能有延迟。

**可接受决定** ／ 保留为未知结果，核对幂等键的持久期限和 ERP 的查询一致性。对方保证同键同参数去重且仍在保证窗口内，可按契约重投同一操作。只能读到延迟副本、键已过期或无幂等保证时，交给 ERP 负责人取权威证据。完成验收时核对实际单据、同键参数和审计链。 [AWS Transactional Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) · [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)

## 模型总体正确率提高，是否可以上线

**情境** ／ 新版整体答对率提升，同时漏掉一个高风险权限拒绝用例，并提高了人工确认时长。

**可接受决定** ／ 先按阻断项拒绝发布，处理权限缺陷，独立重新运行回归。比较业务分层、最终状态、审核负担与收益。满足阻断项后，根据相同任务评估变更效果，选择影子或小范围灰度。 [Anthropic Agent Evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/) · [Google SRE 灰度发布](https://sre.google/workbook/canarying-releases/)

## 同一份本体能否复制到第二家客户

**情境** ／ 第二家客户也使用“可用库存”和“补货申请”，但库存含预留，补货动作由采购审批后自动锁预算。

**可接受决定** ／ 分开稳定语义、客户字段映射和本地操作约束。可复用订单行与动作契约的接口，针对库存公式、预算预留和审批状态做独立版本。让第二家客户团队用自己的证据重放订单、取消、过期审批和对账。复用成功以独立团队能变更、发布和恢复为依据。 [DDD Reference](https://www.domainlanguage.com/ddd/reference/) · [Foundry Ontology](https://www.palantir.com/docs/foundry/ontology/overview) · [项目评估与接管](supply-chain-project.md#评估与接管记录)
