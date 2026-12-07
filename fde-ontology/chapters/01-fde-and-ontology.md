# 01 · FDE、企业本体与交付体系

## 工程师为何进入客户现场

企业 AI 的交付缺口通常要在真实任务中才能显现。一场供应链演示可以用静态订单和库存解释缺货。正式运行时，计划员还要判断库存是否已预留、哪些仓库可调拨、谁有权发起补货、ERP 何时返回回执。FDE 需要把这些现场事实落实到产品和系统，并用评估证明应用能支持业务工作。OpenAI 的 2026 年 FDE 实践分别记录了税务专家和芯片验证团队如何参与共建、评估及产品反馈。 [OpenAI FDE 实践](https://openai.com/index/forward-deployed-engineering-means/)

| 角色 | 主要责任 | 交付接口 |
| --- | --- | --- |
| 业务负责人和一线人员 | 定义任务收益、业务规则、审批与应急流程 | 验收基线、政策、试运行和接管 |
| FDE | 现场发现、纵切实现、联调、评估、上线和移交 | 每阶段提交可验证产物和决策记录 |
| 数据及源系统负责人 | 确认字段意义、权威来源和合法操作接口 | 签核数据契约，处理数据与外部回执异常 |
| 安全和运营团队 | 认证授权、环境、值班、事故与恢复 | 联合验收负例、告警与停止开关 |
| 平台产品团队 | 维护产品能力和可复用组件 | 接收复现样本、影响和通用需求 |

在嵌入式交付中，工程师通常持续跟班、共同开发。Bootcamp 可在集中时间内验证用例与纵切。实施伙伴适合按行业和地区交付。内部 FDE 则可能同时服务多个业务域。项目启动时按实际合同和组织条件明确部署主体、事故责任、访问审批、客户代码归属及驻场退出条件。招聘页只用于核对各家的岗位定义。 [Palantir Bootcamp](https://www.palantir.com/platforms/aip/bootcamp/) · [OpenAI FDE 职责来源](https://openai.com/careers/forward-deployed-engineer-dublin-dublin-ireland/) · [Anthropic FDE 职责来源](https://job-boards.greenhouse.io/anthropic/jobs/5449229008)

## 从知识表示到运营本体

Gruber 在 1993 年的论文中把本体用于明确表达共享概念化。爱丁堡 Enterprise Ontology 用企业活动、组织与战略等概念支持企业建模。Palantir 把对象、属性、链接及可受控执行的动作和函数连接到组织数据与前线应用，并称之为运营层。统一的业务语义让不同应用使用同一个“订单行”和同一种“补货申请”，一线决策与操作结果也能沿对象追踪。 [Gruber 原论文](https://tomgruber.org/writing/ontolingua-kaj-1993/) · [爱丁堡 Enterprise Ontology](https://www.aiai.ed.ac.uk/project/enterprise/enterprise/ontology.html) · [Foundry Ontology](https://www.palantir.com/docs/foundry/ontology/overview)

| 表达方式 | 可以直接解决的问题 | 订单例子 |
| --- | --- | --- |
| 术语表与 SKOS 分类 | 同义词、上下位词和分类映射 | “缺货”在采购与客服术语表中的映射 |
| 关系模型和领域模型 | 数据完整性、聚合及事务边界 | 复合业务键标识订单行，约束数量为正 |
| 形式本体及知识图谱 | 显式类型关系、可共享语义、查询和推理 | 用 RDF 连接跨组织对象，用 OWL 表达分类，用 SPARQL 查询，用 SHACL 校验图形状 |
| 指标语义层 | 集中计算口径、维度和访问模型 | “逾期订单率”固化分母与期间 |
| 运营本体 | 受治理的对象查询、状态、动作和回执 | 按版本和审批执行补货并回收结果 |
| 流程模型及数字孪生 | 表达事件、流程或随时间变化的设备与系统 | 还原物流事件序列，评估库存状态 |

开放世界语义允许缺失事实处于未知状态。业务交互通常需要显式的通过条件，例如找不到批准记录便阻止写入。把这些条件放进应用契约或 SHACL 校验，并标明它们对应的数据快照。关系数据库也能承载一个跨服务可复用的运营对象模型。需要语义互换、图推理或高频多跳查询时，再评估形式本体和图存储的成本。 [RDF](https://www.w3.org/TR/rdf11-concepts/) · [OWL](https://www.w3.org/TR/owl2-overview/) · [SHACL](https://www.w3.org/TR/shacl/) · [SPARQL](https://www.w3.org/TR/sparql11-query/)

## 用同一业务问题核对三类模型

针对“承诺明日发货，库存短 12 件”设计三份表示。先画订单与库存的关系模型，再定义逾期率的指标口径，最后画出运营对象、批准方和外部回执。逐份说明谁使用、依赖哪份数据、解决哪个决策。用责任矩阵标明发现数据失真和外部写入超时时的处置人，作为现场发现和故障响应的依据。 [项目章程模板](../templates/project-charter.md) · [第 02 章](02-discovery-and-value.md)

三类模型的订单映射是本手册示例，资料分别依据各产品公开语义和正式图标准。 [Foundry Ontology](https://www.palantir.com/docs/foundry/ontology/overview) · [Snowflake Semantic Views](https://docs.snowflake.com/en/user-guide/views-semantic/overview) · [RDF 1.1](https://www.w3.org/TR/rdf11-concepts/)

## FDE 的工作单元是一段可验证的业务流程

在企业内，AI 价值通常取决于能否改变一个已经发生的决定。例如，计划员发现未来两天有缺货风险，必须在采购截止前决定调拨、补货还是改承诺日期。FDE 先把这段流程观察完整，再把其中能稳定表达的部分变成数据、规则和操作。第一次访谈的输出可以很窄，一张历史订单在当时能看到什么，谁能决策，系统接收了什么，最终结果如何。当天就用这一条订单与仓库、销售和采购交叉核对。三方口述有冲突时，以业务记录和实际操作复演确定差异。

一次可复用的交付至少涉及三个层面。业务团队定义风险和成效，FDE 把流程变成可运行系统，平台团队维护可跨客户使用的接口和组件。同一个人可以参与多个层面。责任的检验是能否当场处理变更。假设 ERP 团队宣布字段 `available` 以后扣除预留库存，数据负责人定义新字段语义，FDE 用旧订单回放验证建议量变化，业务负责人决定规则启用日，运行团队监控发布。这比一张只列头衔的 RACI 更能发现权责缺口。

| FDE 现场信号 | 先取得的证据 | 当天能做的设计决定 | 什么时候升级 |
| --- | --- | --- | --- |
| 每位计划员都维护一份表 | 对照表的字段、更新时间、实际使用的公式 | 保留人工修正来源，先把常用字段放入只读视图 | 多个部门对权威字段有不同定义 |
| 原型能回答，工位仍在切页 | 跟踪一次真实任务需要的跳转、复制、等待 | 在现有工位显示证据和草稿链接 | 确认动作缺少系统所有者或审计 |
| 可用性测试很好，现场采用偏低 | 调用、实际任务完成、人工改判和流失时间点 | 优先缩短证据核验时间，用任务分母重新衡量采用 | 收益或风险超出试点承诺 |
| 相邻客户也要求相似功能 | 对比两客户身份、状态、字段和回执 | 抽出版本化动作契约，保持客户规则独立配置 | 拟将本地业务规则放进通用产品 |

职责划分和现场信号表为基于公开 FDE 实践及贯穿示例的工程归纳。 [OpenAI FDE 实践](https://openai.com/index/forward-deployed-engineering-means/) · [合成项目档案](../reference/supply-chain-project.md)

### 驻场节奏与产品反馈

首次交付可采用短周期，以实际证据作为退出标准。发现结束后要有共同确认的现状图、基线、试点边界和拒绝条件。纵切结束后要有真实身份的一次查询和测试 ERP 的一次回执。上线前要有人能停止写入、找回结果、接管工位。把每次试点发现写成“可回放样本 + 当前限制 + 影响 + 通用价值”。例如“两个客户都需在审批后重新验证对象版本”可进入平台路线图，“北区重要客户补货阈值设为 48 件”应归于该客户的政策。

产品交付过程中常遇到快速实现和长期接管的冲突。经业务确认的例外可以做成有负责人和失效日的配置。系统级兼容问题做契约测试和版本演进。只在单客户存在的数据格式做接入适配。入场时把这些决定放进项目记录，并安排客户工程师在上线前亲自发布一个小改动。OpenAI 的公开实践描述了工程师深度嵌入客户现场、为领域团队构建评估，然后把可复用的能力反馈给产品团队。 [OpenAI FDE 实践](https://openai.com/index/forward-deployed-engineering-means/)

## 语义、执行与治理怎样接起来

![从原始记录到可确认的业务操作](../figures/layers.svg)

<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="205" viewBox="0 0 1000 205" role="img" aria-label="从原始记录到可确认的业务操作"><title>从原始记录到可确认的业务操作</title><rect x="1" y="1" width="998" height="203" rx="14" fill="#f8fafc" stroke="#bfcedd"/><g font-family="PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif"><text x="28" y="49" fill="#163351" font-size="25" font-weight="700">从原始记录到可确认的业务操作</text><rect x="28.0" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="41.0" y="111" fill="#154653" font-size="20" font-weight="700">权威数据</text><text x="41.0" y="139" fill="#31536c" font-size="15">ERP / WMS</text><path d="M200.8,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="221.8" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="234.8" y="111" fill="#154653" font-size="20" font-weight="700">对象与关系</text><text x="234.8" y="139" fill="#31536c" font-size="15">订单与库存版本</text><path d="M394.6,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="415.6" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="428.6" y="111" fill="#154653" font-size="20" font-weight="700">业务决策</text><text x="428.6" y="139" fill="#31536c" font-size="15">规则与证据</text><path d="M588.4,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="609.4" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="622.4" y="111" fill="#154653" font-size="20" font-weight="700">授权动作</text><text x="622.4" y="139" fill="#31536c" font-size="15">核验条件后提交</text><path d="M782.2,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="803.2" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="816.2" y="111" fill="#154653" font-size="20" font-weight="700">回执和审计</text><text x="816.2" y="139" fill="#31536c" font-size="15">确认实际终态</text></g></svg>

对同一张订单，**业务事实**是需求 20 件、某次观测可用 8 件。**派生结论**是在该库存口径下短缺 12 件。**业务决定**是某位审批人批准向 ERP 提交 12 件申请。**外部事实**是 ERP 确认创建单据。把四种记录压成一个布尔值 `needs_restock` 会丢失时效、决策和结果。保留它们的类型与来源，回放才有明确答案。

```mermaid
flowchart LR
    ERP[订单系统] --> Facts[有版本的业务事实]
    WMS[仓储系统] --> Facts
    Facts --> Objects[订单行与库存对象]
    Objects --> Decision[规则或模型辅助产生建议]
    Decision --> Human[授权人员批准草稿]
    Human --> Action[动作服务验证当前状态]
    Action --> Receipt[目标系统业务回执]
    Receipt --> Audit[审计与对账]
```

Foundry 文档将对象、属性和链接称为语义元素，把动作、函数和动态安全也纳入运营层。这个思路可用不同基础设施实现。设计时必须标明名字相同、保证不同的能力。“订单拥有一个库存对象”是读取关系，“批准后允许创建申请”是动作授权，“同一操作只产生一张单据”依赖执行端状态和幂等契约。图查询、向量检索或更强模型都只承担这条链中的具体职责。 [Foundry Ontology](https://www.palantir.com/docs/foundry/ontology/overview) · [Foundry Action Types](https://www.palantir.com/docs/foundry/action-types/overview)

### 判断本体投资边界

仅需构建一个周报时，统一指标口径、数据契约和访问范围通常足够。一个客户、多个工位需要根据相同订单状态采取行动时，可把对象查询与动作接口独立出来。几十个组织要交换标识、类型和关系时，再评估 RDF、共享词表与实体映射。已有可靠的领域服务时，可以把现有领域 API 映射为统一的只读和写入契约。每新增一个对象或权限规则，记录谁拥有、谁使用、它解答哪条能力问题、变更成本如何。 [OWL 2](https://www.w3.org/TR/owl2-overview/) · [Snowflake Semantic Views](https://docs.snowflake.com/en/user-guide/views-semantic/overview)

**贯穿示例的已填写项目记录**包括一次试点选择、结构化对象事实和带外部回执的操作，用于对照各章的判断。 [供应链项目档案](../reference/supply-chain-project.md)
