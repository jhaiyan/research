# FDE 与企业本体（Ontology）工程知识大纲

更新于 2026 年 12 月 3 日

本大纲梳理 FDE 与企业本体在企业 AI 项目中的背景、实施方法和产业进展，共 16 个模块。项目交付包括确认业务收益、对齐对象与数据、接入企业权限、实现受控操作，以及验证生产流程可恢复、可评估、可由客户团队接管。

方法、判断和示例的依据随各主题列出。项目关口与验收为工程设计示例，真实案例的结果按披露方及口径标注。 [证据索引](reference/sources.md) · [项目档案](reference/supply-chain-project.md)

## 一、项目实施阶段与交付关口

| 阶段 | 模块 | 评审关口及退出证据 |
| --- | --- | --- |
| 行业基础与项目发现 | 01–03 | 业务负责人确认目标、范围、基线、执行权限和停止条件 |
| 业务建模与数据接入 | 04–06 | 业务专家签核对象模型，源系统负责人确认字段权威性，代表性任务可以查询和回放 |
| 纵切交付与平台选型 | 07–09 | 端到端完成一次只读查询、建议生成、人工审批、合法写回与审计 |
| 评估、治理与生产上线 | 10–13 | 通过关键失效场景验收，小范围运行可监控、可对账、可停止，由值班团队接管 |
| 案例分析、综合验收与展望 | 14–16 | 完成真实案例复盘、跨实施路径验证、生产演练与扩展决策 |

## 二、知识模块

### 01 · FDE 的起源、行业演变与职责

- **知识点**：Palantir 驻场交付传统与生成式 AI 厂商的部署岗位。FDE、Forward Deployed Software Engineer（FDSE）、解决方案架构师、咨询顾问、驻场外包、客户成功及产品工程之间的职责与决策权。岗位名称与职责随企业变化。比较平台厂商、模型厂商、集成商与企业内部 FDE。 [Palantir FDSE 招聘](https://jobs.lever.co/palantir/dab396d4-2f14-4796-aac0-0d82883dccf0) · [OpenAI FDE 招聘](https://openai.com/careers/forward-deployed-engineer-dublin-dublin-ireland/) · [Anthropic FDE 招聘](https://job-boards.greenhouse.io/anthropic/jobs/5449229008)
- **工作方式**：跟岗观察、共同设计、现场调试、客户沟通、管理层汇报。明确客户与供应商的代码、数据、部署、值班和产品反馈责任。比较嵌入式交付、Bootcamp、实施伙伴和内部卓越中心的分工与退出条件。把现场临时处置沉淀为可维护的交付物和可复用的产品能力。
- **实施与验收** ／ 组织模拟项目启动会，产出责任矩阵、升级路径和现场反馈机制。能为一次数据质量事故与一次模型发布明确谁决策、谁执行、谁接手。

### 02 · 本体的知识根基与产业演变

- **知识点**：从 Gruber 的知识表示本体研究，到爱丁堡 Enterprise Ontology，再到 Palantir 的运营语义层。RDF 的三元组和标识符、OWL 的形式语义与推理、SPARQL 查询、SHACL 图约束。理解开放世界假设与业务校验之间的区别，辨析类、实例、分类体系、规则和约束。 [Gruber 论文](https://tomgruber.org/writing/ontolingua-kaj-1993/) · [爱丁堡 Enterprise Ontology](https://www.aiai.ed.ac.uk/project/enterprise/enterprise/ontology.html) · [RDF 1.1](https://www.w3.org/TR/rdf11-concepts/) · [OWL 2](https://www.w3.org/TR/owl2-overview/) · [SHACL](https://www.w3.org/TR/shacl/) · [SPARQL 1.1](https://www.w3.org/TR/sparql11-query/)
- **设计判断**：对照术语表、知识图谱、属性图、ER 模型、指标语义层、DDD 有界上下文、数字孪生、流程模型与运营本体。按查询、推理、约束、状态、操作、权限和血缘七个维度比较。理解同一语义模型如何投影到关系库、图存储、索引和应用 API。 [Foundry Ontology](https://www.palantir.com/docs/foundry/ontology/overview) · [AWS Neptune](https://docs.aws.amazon.com/neptune/latest/userguide/intro.html) · [Snowflake Semantic Views](https://docs.snowflake.com/en/user-guide/views-semantic/overview)
- **实施与验收** ／ 给同一个订单例外分别绘制关系模型、指标口径和运营对象模型，演示各自能回答的问题及跨模型衔接方式。

### 03 · 现场发现、用例优先级与价值验证

- **知识点**：跟岗与访谈、事件风暴、流程现状与异常分支、责任人与决策频率。把“上一个 Agent”改写为人、事件、可用证据、可选动作、失败代价和预期结果。按价值、数据准备度、系统接入难度、风险和组织采用成本筛选首个用例。
- **实施方法**：记录人工基线、样本时间窗、分母与例外口径。比较规则自动化、传统 ML、搜索、生成式辅助与 Agent。定义试点人群、验收指标、反馈机制和退出条件。评估席位、供应商、集成和持续运营的成本。
- **实施与验收** ／ 完成项目章程、现状流程图、数据可得性清单和收益假设。业务负责人能据此决定是否投资源，以及试点失败时何时停止。

### 04 · 从业务决策反推最小可用本体

- **知识点**：用能力问题约束范围。梳理对象类型、对象实例、属性、单位、关系方向与基数、事件、状态、角色、动作和不变量。建模业务标识、跨源身份、状态转换、复合关系和带时间的历史状态，区分业务发生时间、记录时间和实时数据新鲜度。
- **实施方法**：建模前确认权威系统、信息归属及读写边界。处理“客户”“产品”等跨域同名词，选择有界上下文、术语映射和共享标识。将确定性规则、预测结果、推断事实和人工判断分别标记，保留证据与版本。 [RDF 1.1](https://www.w3.org/TR/rdf11-concepts/) · [PROV-O](https://www.w3.org/TR/prov-o/) · [Foundry Ontology](https://www.palantir.com/docs/foundry/ontology/overview)
- **实施与验收** ／ 产出本体字典、关系图、状态机和能力问题集。覆盖部分发货、多仓库存、单位差异、历史回放以及跨租户同名对象。业务人员能用模型解释每个建议的证据及责任归属。

### 05 · 数据集成、语义映射与本体演进

- **知识点**：接入 ERP、WMS、CRM、工单、文件及事件。选用批处理、API、CDC 或事件流，设计回填、去重、缺失、迟到乱序、删除传播、单位转换与实体消歧。明确主数据、衍生属性、业务编辑和外部写回的权威来源。
- **实施方法**：定义源到对象映射、数据契约、新鲜度与质量 SLO、血缘、冲突仲裁和纠错。覆盖 Schema 兼容、增量迁移、历史重建、双读校验、弃用和消费者影响。理解不同角色对原始数据、索引与对象投影的访问权限。 [PROV-O](https://www.w3.org/TR/prov-o/) · [Foundry 对象权限](https://www.palantir.com/docs/foundry/object-permissioning/overview)
- **实施与验收** ／ 接入订单、库存及物流事件三类数据，提交字段映射与监控。用重复、乱序、断流和主数据冲突验证重跑收敛、处理归属和数据滞后的人工降级。

### 06 · 动作契约、人机协作与可靠写回

- **知识点**：读、建议、起草、审批、执行、确认及补偿。动作契约包含执行主体、目标资源、入参、前置条件、权限、风险等级、结果、超时、审计和责任人。审批必须绑定对象、动作参数和有效期，执行前复核最新状态和权限。
- **实施方法**：选择同步调用或持久化工作流。覆盖幂等键、乐观锁、去重、死信与重放、Outbox、Saga 补偿和定期对账。处理“本体状态已变更，外部 ERP 超时但可能成功”。区分回滚部署、补偿交易与转人工。 [Foundry Action Types](https://www.palantir.com/docs/foundry/action-types/overview) · [Foundry Webhooks](https://www.palantir.com/docs/foundry/action-types/webhooks) · [Temporal](https://github.com/temporalio/temporal) · [AWS 事务性 Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)
- **实施与验收** ／ 为“创建补货申请”定义契约并接入模拟 ERP。通过审批过期、重复提交、并发库存变化和外部结果不明测试。能够从审计流水复原完整决定与副作用。

### 07 · Palantir Foundry、Ontology、AIP 与 Apollo

- **能力地图**：Foundry 数据准备与治理，Ontology Manager 中的对象、链接、接口和动作，Functions 中的计算与可用于动作的业务逻辑，Workshop 工作台，Ontology SDK（OSDK）自定义应用，AIP Chatbot Studio、AIP Logic、AIP Evals 和 AIP Observability，Automate 的事件触发，以及 Apollo 的部署管理职责。Palantir 的产品功能 AI FDE 是面向 Foundry 的功能名称，工程师岗位名称为 Forward Deployed Engineer。 [Ontology Manager](https://www.palantir.com/docs/foundry/ontology-manager/overview) · [Functions](https://www.palantir.com/docs/foundry/functions/overview) · [Workshop](https://www.palantir.com/docs/foundry/workshop/overview) · [OSDK](https://www.palantir.com/docs/foundry/ontology-sdk/overview) · [AIP](https://www.palantir.com/docs/foundry/aip/overview) · [AIP Evals](https://www.palantir.com/docs/foundry/aip-evals/overview) · [Automate](https://www.palantir.com/docs/foundry/automate/overview) · [AIP Observability](https://www.palantir.com/docs/foundry/aip-observability/overview) · [Apollo](https://www.palantir.com/docs/apollo/core/overview) · [AI FDE](https://www.palantir.com/docs/foundry/ai-fde/security-and-governance)
- **平台实施路径** ／ 数据集映射对象与链接 → 对象权限 → Workshop 审批界面或 OSDK 工作台 → AIP 生成含证据的建议 → Action 验证并记录变更 → 外部回执和对账。分别追踪底层数据、对象编辑、动作与外部提交的授权和失败边界。 [对象权限](https://www.palantir.com/docs/foundry/object-permissioning/overview) · [Action Types](https://www.palantir.com/docs/foundry/action-types/overview)
- **验收**：现场演示授权与拒绝路径、内外部状态核对、评估重放与发布隔离。在获授权的 Foundry 测试租户中操作，配置所需产品权限及合成数据。Foundry 与开放技术栈参考实现共用业务模型和验收口径。

### 08 · 企业 AI 应用、Agent 与上下文工程

- **知识点**：从分类提取、权限过滤搜索、含引用问答、Copilot、固定工作流到受限 Agent。为每类任务选择 SQL、对象 API、向量检索、图遍历或混合检索。区分 GraphRAG 的知识检索、结构化事实查询，以及对业务动作的授权执行。 [Anthropic《Building Effective AI Agents》](https://www.anthropic.com/research/building-effective-agents) · [Microsoft GraphRAG](https://microsoft.github.io/graphrag/)
- **实施方法**：构造包含身份、对象快照、规则版本、来源、时效、工具和任务预算的上下文。用结构化输出、服务端校验、白名单、超时、限次与停止条件约束行为。设计审批交互、候选项、引用跳转、拒绝与找人工。结合任务设计模型路由、缓存、降级、多模态文档输入及受控记忆。按时延、数据边界和回归结果判断何时采用小模型、调优或备选供应商。提示、工具 Schema 和本体分别版本化。
- **协议实验**：通过 MCP 暴露只读对象上下文或显式动作工具，执行端重新认证与授权。理解 A2A 对委派和任务状态的作用，验证跨组织身份、信任、动作归属和追踪。 [MCP 规范](https://github.com/modelcontextprotocol/modelcontextprotocol) · [A2A 规范](https://a2a-protocol.org/latest/specification/)
- **实施与验收** ／ 同一任务实现规则工作流与受限 Agent，用任务准确率、成本、人工接管及错误后果选择架构。客户可在低置信、无证据、数据过期和模型不可用时继续处理任务。

### 09 · 产业路线、开放参考架构与选型

- **平台路线**：Palantir 的运营本体与应用执行。Microsoft Fabric IQ 的预览版 Ontology 及实时运营 Agent。Databricks Unity Catalog 指标视图与 Genie、Snowflake Semantic Views 侧重受治理的分析语义。比较 Salesforce Agentforce 的业务应用内执行与图平台的建模、推理和检索能力。逐项核对正式可用性、地区和许可。 [Fabric Ontology](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview) · [Microsoft Fabric Operations Agent](https://learn.microsoft.com/en-us/fabric/real-time-intelligence/operations-agent) · [Databricks Metric Views](https://docs.databricks.com/aws/en/uc-semantics/metric-views) · [Databricks Genie](https://docs.databricks.com/aws/en/genie/) · [Snowflake Semantic Views](https://docs.snowflake.com/en/user-guide/views-semantic/overview) · [Salesforce Agentforce](https://www.salesforce.com/agentforce/)
- **组合路线**：关系库或湖仓承载事实，类型化对象 API 承载运营语义，按需求增加属性图或 RDF 图与 SHACL 校验，工作流引擎执行有副作用的动作，策略服务和统一身份负责访问控制。展示薄语义层方案、正式知识图谱方案和企业现有平台扩展方案。 [SHACL](https://www.w3.org/TR/shacl/) · [AWS Neptune](https://docs.aws.amazon.com/neptune/latest/userguide/intro.html) · [Open Policy Agent](https://www.openpolicyagent.org/docs/) · [Temporal](https://github.com/temporalio/temporal)
- **实施与验收** ／ 用同一个场景证明深链接、时间点查询、执行权限、审批、重试和审计。提交采购、自建、混合三案决策记录，覆盖现有资产、驻留、团队能力、三年成本、迁移和退出演练。

### 10 · 评估、可观测性与业务价值

- **测试面**：数据质量与本体能力问题、检索命中及引用、模型输出和校准、工具选择和参数、权限负例、工作流状态和副作用、业务完成率。建设含歧义、罕见异常、权限和时间点样本的黄金集。处理评审一致性、自动评委偏差与样本泄漏。对含动作的任务同时检查最终业务状态与多次运行的稳定性。 [AIP Evals](https://www.palantir.com/docs/foundry/aip-evals/overview) · [τ-bench](https://arxiv.org/abs/2406.12045) · [NIST 生成式 AI 风险框架](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)
- **生产度量**：串联模型、检索、对象读取、审批、工具调用及写回回执的追踪。关注时延分位数、错写与拒绝率、权限错误、人工改判率、未对账量、单个已解决任务的成本。记录模型、提示、策略和本体版本，区分遥测日志与业务审计。 [OpenTelemetry GenAI 语义约定](https://github.com/open-telemetry/semantic-conventions-genai)
- **实施与验收** ／ 对历史样本重放、影子测试及受控灰度分别给出准入阈值。用分层对照或分批上线衡量相对人工基线的变化，标注季节性、人员变化和样本差异。演示从错误指标定位到责任环节与修复方案。

### 11 · 企业安全、权限及合规

- **权限与数据保护**：用户和服务身份、SSO、RBAC、ABAC、租户与对象级隔离、委托身份、写权限及职责分离。核对检索索引、缓存、导出、推断属性、上下文和遥测的权限传播。验证敏感数据分类、脱敏、驻留、保留、密钥及审计访问。 [Foundry 对象权限](https://www.palantir.com/docs/foundry/object-permissioning/overview) · [Open Policy Agent](https://www.openpolicyagent.org/docs/)
- **AI 风险与法规映射**：识别间接提示注入、数据外泄、过度代理和供应链风险，在工具与执行服务设置确定性边界。按业务用途及司法辖区判断中国个人信息保护和面向公众的生成式 AI 服务要求、欧盟 AI Act 分类，以及本地或行业规定。 [OWASP GenAI 风险](https://genai.owasp.org/llm-top-10/) · [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) · [中国个人信息保护法](http://www.npc.gov.cn/npc/c2/c30834/202108/t20210820_313088.html) · [生成式人工智能服务管理暂行办法](https://www.gov.cn/zhengce/zhengceku/202307/content_6891752.htm) · [欧盟 AI Act](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)
- **实施与验收** ／ 提交威胁模型、数据流图、权限矩阵和审计样本。用预置测试样本验证跨租户读取、角色撤销、越权写回、低权限缓存和附件内间接指令均由相应控制层正确处置。

### 12 · 交付工程、部署、恢复与运营

- **发布设计**：公有云、专有云或本地环境的选择，网络区域、私有连接、模型路由与供应商弹性。分开管理应用、提示、模型、本体、策略和数据管线版本，通过契约测试与 CI/CD 协调发布。环境隔离、灰度、影子、特性开关、按风险逐步开通写权限。 [Google SRE 灰度发布](https://sre.google/workbook/canarying-releases/)
- **运行设计**：设定数据与应用 SLO、容量、预算、故障与重放策略。规划模型不可用、数据迟到、错写或队列堆积时的分级响应、停止写入、人工兜底、来源重建和对账恢复。 [OpenTelemetry GenAI 语义约定](https://github.com/open-telemetry/semantic-conventions-genai) · [Temporal](https://github.com/temporalio/temporal)
- **实施与验收** ／ 按运行手册定位事故、关闭写动作、切换人工、恢复并对账。提交告警、值班交接、恢复时间与数据恢复点目标、依赖清单和一次演练记录。

### 13 · 客户采用、移交与规模化

- **知识点**：提前引入现场负责人、业务专家、数据所有者、安全负责人和客户接管团队。把 AI 嵌入用户已有工位，观察任务完成与工作负担。建立反馈收集、异常复盘、业务收益回访和需求取舍机制。
- **扩展设计**：组织域内本体维护、跨域标准、版本兼容和架构评审。识别公共连接器、评估集、审批模板与数据适配器，明确客户特有的指标、策略和流程。用独立业务域复用一次来检验可移植性。
- **实施与验收** ／ 客户团队独立接入一种新例外、调整低风险规则、发起发布并处理告警。提交运维手册、所有权矩阵、接管计划、采用与收益仪表板以及扩展决策。

### 14 · 真实案例分析

案例清单以公开的原流程、实施切口、数据、角色和结果证据为依据，给出可迁移的第一步。 [案例目录](cases/README.md)

### 15 · 端到端参考实现与上线验收

使用供应链订单例外参考实现验证业务、架构和生产控制。引入一次异常或配置变更，检验问题诊断、错误恢复及交接流程。 [本地参考实现](labs/supply-chain/README.md)

### 16 · 展望与持续跟踪

- **已见产品进展**：业务语义逐步进入分析、检索与 AI 工具。比较 Fabric Ontology 预览与 Palantir 运营本体公开文档，按生产成熟度核查治理、权限、动作及版本的覆盖。 [Fabric Ontology](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview) · [Foundry Ontology](https://www.palantir.com/docs/foundry/ontology/overview)
- **观察假设**：关注 MCP 和 A2A 在身份、可审计委派和互操作上的实践，观察流程挖掘、时序与数字孪生如何推动按事件触发的应用，以及模型辅助本体映射后人审与评估的分工。将“上下文图记录历史决策”作为待验证方向，比较组织事件、政策版本、审批证据与数据保留的代价。比较 Apache Ossie 孵化项目中的指标与本体交换结构，跟踪动作契约能否跨平台迁移、OpenTelemetry GenAI 约定的稳定度与落地覆盖。 [Context Graphs 产业观点](https://foundationcapital.com/ideas/context-graphs-ais-trillion-dollar-opportunity) · [Apache Ossie](https://github.com/apache/ossie) · [OCEL 2.0](https://www.ocel-standard.org/) · [MCP](https://github.com/modelcontextprotocol/modelcontextprotocol) · [A2A](https://a2a-protocol.org/latest/specification/) · [OpenTelemetry GenAI](https://github.com/open-telemetry/semantic-conventions-genai)
- **工程决策** ／ 企业何时应拆分本体域、如何迁移平台、是否值得提高动作自动化等级。分别以迁移演练结果、领域所有权及可审计的生产效果作为判断依据。

## 三、真实案例与迁移方案

本节的实施与结果来自客户、合作伙伴或供应商公开材料。迁移方案结合公开材料给出可复用的设计示例。对百分比逐案标明统计主体、指标和适用范围，必要时列出尚待取得的归因证据。

| 案例 | 公开实施与证据 | 可迁移的实施方案 |
| --- | --- | --- |
| Airbus Skywise · 航空数据与维护 | Airbus 与 Palantir 的项目从生产协同扩展到跨组织航空数据平台。Airbus 的发布资料把预测性维护列为应用场景。 [Airbus 发布资料](https://www.airbus.com/en/newsroom/press-releases/2017-06-airbus-launches-skywise-aviations-open-data-platform) · [Palantir 案例](https://www.palantir.com/impact/airbus/) | 建模飞机、部件、事件与工单，演练从告警到人工确认。设定告警提前量、漏报与误报指标，并讨论连通不同航空公司的权限。 |
| Tampa General Hospital · 医院运营本体 | Palantir 描述其将护士排班、患者流量和手术日程接入 Foundry Ontology。院方披露麻醉后护理单元（PACU）滞留减少 28%，原文以 holds 表述。 [院方成果披露](https://www.tgh.org/news/tgh-press-releases/2025/december/tampa-general-hospital-and-palantir-technologies-honored-with-inno-award-for-partnership) · [Palantir 案例](https://www.palantir.com/impact/tampa-general-hospital/) | 画出患者流转、床位和排班的对象模型，明确数据刷新频率与确认角色。检查分母、观察期、床位供给变化和其他潜在归因。 |
| Cleveland Clinic · 医院资源协调 | Palantir 的 Hospital 360 案例描述床位需求和排班的可视化、对病区需求的预测，以及护士经理跨病区协调。 [Palantir 案例](https://www.palantir.com/impact/cleveland-clinic/) | 用“床位、技能、班次”建模资源约束，设计超阈值转交、岗位资质复核和人工覆盖。比较与 Tampa General 的流程差异。 |
| Morgan Stanley · 金融知识助手与会议纪要 | OpenAI 披露，Assistant 在该案例中已被超过 98% 的财务顾问团队使用。Debrief 在客户同意下对会议录音生成纪要及后续草稿，顾问复核后定稿。公开材料详述专家评分和回归评估。 [Morgan Stanley 公告](https://www.morganstanley.com/press-releases/ai-at-morgan-stanley-debrief-launch) · [OpenAI 案例](https://openai.com/index/morgan-stanley/) | 用客户同意与文档权限设计数据路径，编制含引用问答和纪要黄金集，确定 CRM 写入与对外发送各自的授权。 |
| Indeed · 招聘推荐解释 | Indeed 保留其匹配流程，使用 GPT 增强推荐理由。OpenAI 披露，经过标注、评估和调优后，较小模型在效果相近时减少 60% 的词元用量。案例还描述分阶段 A/B 实验。 [OpenAI 案例](https://openai.com/index/indeed/) | 把“推荐是否匹配”与“解释是否忠实”设为独立指标，设计上线试验、人工抽检和跨人群质量分层。 |
| Intercom Fin · 客服 Agent | Anthropic 案例描述 Fin 使用企业知识与行为设置，在复杂询问时支持人工接手，并与生产基线对比。供应商披露开箱平均解决率 51%，个别结果最高 86%。 [Anthropic 案例](https://claude.com/customers/intercom) | 定义解决、重开、人工转接和满意度口径。设计“查政策、执行低风险动作、复杂工单转接”三类路径及回归样本。 |
| Thrive Holdings · 税务流程 | 公开工程材料记录字段、证据、人工纠正与评估循环。 [案例](cases/thrive-tax-ai.md) | 迁移时保留关联证据、同类回归与专业审核。 |

迁移到现有平台时，核对数据权威性、执行权限和可审计的最终业务状态，并记录适用范围。

## 四、参考实现与验收标准

### 供应链订单例外处理

参考实现采用合成数据和模拟 ERP。场景为订单可能延迟，计划员须根据库存、补货在途、供应商和客户承诺判断是否创建补货申请。模型可辅助提出建议，由计划员起草、独立审批人批准。参考实现用确定性规则验证库存、权限和状态，预算和在途补货可按项目需要接入。Foundry 路径和开放技术栈路径使用同一任务数据与验收标准。

| 节点 | 实施任务 | 检查点 |
| --- | --- | --- |
| 1. 业务基线 | 跟班观察，选一个可试点的订单例外，记录平均处理时间、逾期率、错处理率和人工升级量 | 明确业务负责人、基线窗口、分母与风险预算 |
| 2. 对象与数据 | 本地从合成订单及库存事件构建对象与申请。在真实项目中评估供应商、运单和物流事件映射 | 源字段可追溯，单位和历史状态可验证，过期库存触发降级 |
| 3. 只读纵切 | 从工作台展示受权限约束的订单、相关证据与异常摘要，允许用户回看记录 | 同一订单面对不同租户或角色时只返回授权视图 |
| 4. 试点写回 | 生成补货草稿，记录审批，校验最新状态和参数，向模拟 ERP 提交并回收回执 | 重复提交只有一次业务副作用。审批过期和库存更新可在本地验证，动态权限撤销须在真实身份系统验证 |
| 5. 故障与评估 | 本地验证数据时效、重复事件、派发中断和回执丢失。候选模型、黄金集和影子回放按目标环境验收 | 可准确阻止危险写入，人工流程可继续，恢复后账实与审计一致 |
| 6. 业务验收与交接 | 演示可操作系统，向客户团队交接仪表板、权限、值班、成本和运行手册 | 客户方独立完成一次故障处置和一次受控配置发布 |

### 项目上线验收

| 评审维度 | 评审证据 |
| --- | --- |
| 业务问题与可验证收益 | 用户任务、人工基线、收益和风险指标 |
| 本体和数据设计 | 能力问题、对象模型、权威数据源、时间语义与质量 |
| 纵切和执行可靠性 | 有证据的建议、有效审批、幂等写回、失败恢复 |
| 安全、评估与生产运营 | 负例、评估记录、告警、停止和恢复演练 |
| 采用、接管与迭代 | 现场反馈、接管证明、后续扩展与成本 |

上线须通过对象访问隔离、关键动作权限、外部对账和停止写入四项检查。验收时回放一条审计链，由接管团队独立完成人工处置。具体阈值由客户按业务风险和基线签核。

## 五、可选行业扩展

| 方向 | 领域语义与约束 | 应用方向 |
| --- | --- | --- |
| 制造与设备运营 | 设备、工位、工单、批次与质量事件，时序、停机和人工确认 | 预测维护到派工，将告警、停机窗口和工单放入同一审计链 |
| 供应链与追溯 | 产品、地点、所有者、状态和流转事件，核对内外部标识 | 从一次批次追溯任务延伸到隔离与召回审批 |
| 医疗运营 | 资源与流程对象，同意、机构访问和人员资质，FHIR 交换接口 | 设计病区资源协调任务，明确人工决策和跨机构数据边界。 [HL7 FHIR](https://hl7.org/fhir/) |
| 金融与保险 | 客户、授权、保单、合同、申请与风险事件，适当性和留痕 | 用预审与资料催收验证解释、拒绝和人工复查 |
| 客服与营销 | 客户、订单、工单、权益、知识和动作限额 | 设计退款或变更的动作白名单、审批与质量指标 |

行业扩展共用一套审阅材料，包括项目章程、能力问题表、本体字典、源到对象映射、动作契约、权限矩阵、评估报告、架构决策记录及上线交接清单。
