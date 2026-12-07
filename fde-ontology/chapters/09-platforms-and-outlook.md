# 09 · 平台选型、产业进展与技术判断

## 在同一业务场景验证候选方案

| 路线 | 先验证的能力 | 采购与工程界面 |
| --- | --- | --- |
| Palantir Foundry + AIP | 对象、关系、接口、Object Permissioning、Workshop、动作、评估与外部回执 | 核对租户能力、权限、模型选项、出口及多环境发布。Apollo 用于部署管理。 [Foundry](https://www.palantir.com/docs/foundry/ontology/overview) · [Apollo](https://www.palantir.com/docs/apollo/core/overview) |
| Microsoft Fabric IQ | 绑定实体关系、预览 Ontology、实时场景与审批 | 实测权限、状态与写动作的边界，逐项查所在地和正式可用性。 [Fabric IQ](https://learn.microsoft.com/en-us/fabric/iq/overview) · [Ontology](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview) |
| 分析语义层 | 指标口径、权限和业务查询 | 保留指标资产，核实需补充的交易、审批和领域 API。 [Databricks Metric Views](https://docs.databricks.com/aws/en/uc-semantics/metric-views) · [Snowflake Semantic Views](https://docs.snowflake.com/en/user-guide/views-semantic/overview) |
| 业务系统或 Agent 平台 | 内置应用动作、运行身份、评估、上下文和追踪 | 画出平台与 ERP 的审批、状态和故障边界。 [Salesforce Agentforce](https://www.salesforce.com/agentforce/) · [OpenAI Frontier](https://openai.com/index/introducing-openai-frontier/) |
| 自建或混合 | 关系对象 API、策略、事务和可移植业务契约 | 确认接入、权限、运维和迁移的团队成本。按查询需要加图存储或形式本体。 [AWS Neptune](https://docs.aws.amazon.com/neptune/latest/userguide/intro.html) · [Open Policy Agent](https://www.openpolicyagent.org/docs/) |

拿出同一份合成数据和失败用例，要求每个平台演示同号跨租户对象、库存版本改变、外部结果未知、紧急停止和操作审计。记录版本、权限、是否依赖第三方、实际回执，以及需要自建的接口。用一次导出和替代执行链验证退出成本。决定采购、自建或混合时，同时审查三年运维、人员上手、许可、数据驻留和内部所有权。 [Foundry 实施指南](../labs/foundry/README.md)

## 公开进展及展望

- **FDE 服务组织化**。OpenAI 公布 DeployCo，Anthropic 的 Claude Frontier Academy 公布模拟交付、实操评测和导师参与的真实项目培养模式。用客户接管能力、跨项目复用和可衡量的业务结果观察这类组织的产出。 [OpenAI DeployCo](https://openai.com/index/openai-launches-the-deployment-company/) · [Claude Frontier Academy](https://www.anthropic.com/news/claude-frontier-academy)
- **平台能力往查询、评估和审计延伸**。Palantir 2026 年 11 月公告列出 Ontology SQL、工作流血缘内的评估结果及审计查询相关更新。项目选型时核对功能在具体租户的开放范围和投产条件。 [Palantir 2026 年 11 月公告](https://www.palantir.com/docs/foundry/announcements/2026-11/)
- **语义、协议和运行治理的互操作各有进度**。Apache Ossie（孵化）探索跨平台语义交换。MCP 支持工具与上下文接入，A2A 关注 Agent 协调，OpenTelemetry 提供 GenAI 遥测约定。验证应分别覆盖语义系谱、操作许可和状态一致性。 [Apache Ossie](https://github.com/apache/ossie) · [MCP](https://github.com/modelcontextprotocol/modelcontextprotocol) · [A2A](https://a2a-protocol.org/latest/specification/) · [OpenTelemetry GenAI](https://github.com/open-telemetry/semantic-conventions-genai)
- **将历史决定用作上下文是待验证方向**。讨论决策轨迹、流程事件、政策和批准证据如何进入后续任务。可用可查证、支持按保留政策删除的复盘记录评估其价值。 [Context Graphs 产业观点](https://foundationcapital.com/ideas/context-graphs-ais-trillion-dollar-opportunity) · [OCEL](https://www.ocel-standard.org/)

## 选型交付与评审

提交一页选型决定，附两种候选的验收记录及三项仍需核对的约束。任选制造、医疗、金融、客服或供应链，说明哪些动作需要人工签核，哪些对象可复用，哪些需对接领域标准。可参考金融 FIBO、医疗 FHIR 和制造 ISA-95。 [FIBO](https://spec.edmcouncil.org/fibo/) · [FHIR](https://hl7.org/fhir/) · [ISA-95](https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard)

## 一次可以重复的平台对照

![候选平台共享数据、权限和失败用例](../figures/platform.svg)

<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="205" viewBox="0 0 1000 205" role="img" aria-label="候选平台共享数据、权限和失败用例"><title>候选平台共享数据、权限和失败用例</title><rect x="1" y="1" width="998" height="203" rx="14" fill="#f8fafc" stroke="#bfcedd"/><g font-family="PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif"><text x="28" y="49" fill="#163351" font-size="25" font-weight="700">候选平台共享数据、权限和失败用例</text><rect x="28.0" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="41.0" y="111" fill="#154653" font-size="20" font-weight="700">共同样本</text><text x="41.0" y="139" fill="#31536c" font-size="15">角色与订单</text><path d="M249.2,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="270.2" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="283.2" y="111" fill="#154653" font-size="20" font-weight="700">候选平台</text><text x="283.2" y="139" fill="#31536c" font-size="15">实现同一动作</text><path d="M491.5,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="512.5" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="525.5" y="111" fill="#154653" font-size="20" font-weight="700">故障验证</text><text x="525.5" y="139" fill="#31536c" font-size="15">超时、撤权、停写</text><path d="M733.8,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="754.8" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="767.8" y="111" fill="#154653" font-size="20" font-weight="700">采购决定</text><text x="767.8" y="139" fill="#31536c" font-size="15">证据、成本、退出</text></g></svg>

采购时给候选平台相同的种子数据、身份和批准动作。让方案负责人独立完成配置，开发人员观察实现证据和故障行为。不能演示的能力记实际依赖、交付人和验证目标。模型效果以共同样本测，平台能力以权限、动作终态和可移植证据测。选型中按现有资产、合规驻留、运维技能、时延、容量和成本排序。涉及多区域的场景要同时核算应急响应、数据同步和退出。

| 验证项 | 输入 | 通过证据 |
| --- | --- | --- |
| 对象与历史 | 两个租户同名订单，库存晚到 | 找到各自证据，可查询审批当时的快照 |
| 授权与派生 | 读取普通订单，沿链接访问受限对象 | 对象遍历、缓存、导出、业务动作一致执行权限 |
| 受控写回 | 已批准草稿，ERP 首次响应丢失 | 同一操作 ID 可查外部结果，超时后保持可核对 |
| 运行与恢复 | 关闭某一域的执行，随后恢复 | 已发可对账，未发受控，业务和平台日志可解释 |
| 退出与迁移 | 导出对象、类型、政策、批准及回执 | 替代平台可读取关键对象并独立重放一个用例 |

估算三年总成本时，将持续 license 或运行费、模型费、集成开发、数据平台重复建设、客户接管和数据导出分开核算。一体化平台可能节省首条纵切的接入和应用编排工作。组合架构可保留现有投入与独立演进，但需要明确跨组件的身份、运行负责人和数据一致性。采购合同前验证出境、加密、保留、发布节奏与额外环境费用。数据量翻倍、调用峰值和移植要求分别做场景敏感性分析。将权重由业务和运行方共同确认。

本表定义选型验证场景。参考实现提供本地基线，Foundry 指南提供相同的现场核查目标。 [本地实现](../labs/supply-chain/README.md) · [Foundry 实施指南](../labs/foundry/README.md)

## Palantir 运营层的技术边界

Foundry 在数据和模型之上构建对象类型、链接、接口及动作，数据读取可通过工作台或 OSDK。Object Permissioning 区分模型资源权限与对象、链接、属性的数据访问。操作中的本体更新与外部系统的副作用分别验证。Workshop 的按钮是否可见和动作服务是否允许提交各有控制点。AIP 的生成和评估可复用本体验证事实，但业务执行条件必须可解释。Apollo 管部署发布。全链路权限、外部幂等、回执和现场接管仍依赖项目配置与目标系统。 [Foundry Ontology](https://www.palantir.com/docs/foundry/ontology/overview) · [Object Permissioning](https://www.palantir.com/docs/foundry/object-permissioning/overview) · [Action Webhooks](https://www.palantir.com/docs/foundry/action-types/webhooks) · [Apollo](https://www.palantir.com/docs/apollo/core/overview)

## 追踪三类前沿能力

1. **可迁移语义**。跟踪对象、指标、约束、关系和查询接口如何交换，记录哪些字段在往返导出后丢失。Apache Ossie 的孵化方向可用于试验语义可移植性。 [Apache Ossie](https://github.com/apache/ossie)
2. **可验证的执行**。观察平台是否能证明权限、状态一致性、运行隔离、停止和审计。协议接口开放以后，还要跨运行时做同一组控制验证。 [MCP](https://github.com/modelcontextprotocol/modelcontextprotocol) · [A2A](https://a2a-protocol.org/latest/specification/)
3. **历史决策和语义维护**。评估将决策、政策及证据关联起来，是否减少了同类问题的核查时间。用事实出处、保留期限、更新责任和可回溯的修订评估 AI 辅助的本体生成。Fabric 的预览文档描述了带提案审查的本体编辑能力。 [Microsoft Fabric Ontology](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview)

每次引入新平台特性，应保存日期、产品状态、地区、租户权限、能重跑的用例和文档快照。GA、预览、合作公告与正式部署有不同证据要求。将可核实的生产指标、产品路线图和产业观点在选型记录中分别注明。

版本、发布状态与检查项随证据维护。 [版本核查基线](../reference/current-status.md)
