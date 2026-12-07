# 五份独立评审的合并记录

五位评审者均基于同一份冻结手册、同一任务说明，分别核查阅读路径、理论与工程实操、案例证据、版本时效和实现边界。下面记录交叉核验后进入正文的发现，引用均指向修订后的证据或操作入口。时效性结论以 2026 年 12 月 3 日的官方资料核查为基线。 [版本核查](../reference/current-status.md)

| 共识或分歧 | 核验与处理 |
| --- | --- |
| 派发前中断可令申请永久待确认 | 两份评审独立复现。修订加入同一操作键下的权威查询、参数冲突拒绝和本地续跑，新增派发前中断验收。正式外部契约仍需独立验证。 [恢复说明](../labs/supply-chain/README.md#双时点查询和派发恢复) |
| 历史读取缺少记录时点 | 已加入事件记录时点、双时点查询及迟到观测断言。订单与授权用当前值定位，范围在说明中标明。 [语义和迁移](../reference/ontology-at-scale.md) |
| 参考实现能力与大纲过度重叠 | 拆出自动、手动及项目环境验证三类证据。修订读取和写入跨租户负例及错写率分母。 [覆盖矩阵](../labs/supply-chain/README.md#覆盖矩阵) · [终态评估](../chapters/07-evaluation-and-governance.md) |
| 阅读顺序与跨场景能力不足 | 补初次阅读入口、订单最小闭环、现场分歧、跨域身份和兼容迁移，以及客服退款交付记录和参考决策。 [起步指南](../reference/getting-started.md) · [退款项目](../reference/controlled-service-project.md) |
| 检索、模型和真实副作用缺少同口径对照 | 新增政策证据最小可运行示例、规则与 Agent 比较方法、响应引用校验。 [策略证据验证](../labs/policy-evidence/README.md) · [AI 工作流](../chapters/05-ai-workflow.md) |
| 案例偏厂商正例 | 补全球法人数据、真实楼宇图数据、公共部门试用与两项现场研究，分别核查业务、技术及可归因范围。 [案例目录](../cases/README.md) |
| 标准版本和发布日期不宜从页面推荐条目取得 | 用正文日期、官方状态标题与仓库标签核查。RDF、SHACL、SPARQL 各自标发布阶段。 [版本核查](../reference/current-status.md) |

## 证据取舍

- 采用客户公告、标准机构、论文正文及可重放示例。使用 NBER 工作论文的原样本与估计，版本口径随原文记录。 [现场研究](../cases/field-evidence.md)
- Air Canada 案例的可公开引证判决正文未能在此次环境核验。用已核实的 METR 随机研究补充结果反例。其 2026 年更新作为新一轮设计依据。 [METR 研究](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) · [2026 方法更新](https://metr.org/blog/2026-02-24-uplift-update/)
- 真实 ERP、动态撤权、Foundry 租户与模型业务效果须在目标环境签收。平台文档支持配置方法，目标环境证据决定能否上线。 [Foundry 实施指南](../labs/foundry/README.md) · [评估与治理](../chapters/07-evaluation-and-governance.md)
