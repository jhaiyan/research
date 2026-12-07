# 证据索引与使用口径

正文的链接放在相关主张、措施或案例旁。下表用于核对方法和证据的对应关系。标准定义取自发布机构。产品能力以厂商文档为依据，部署效果以客户或合作方披露为依据。项目样例是合成设计，结果通过公开在仓库中的数据与脚本复现。引用和项目推导分别说明适用范围。

## 各主题的依据

| 主题 | 可核查的依据 | 使用边界 |
| --- | --- | --- |
| FDE 职责与交付机制 | [OpenAI FDE 团队实践](https://openai.com/index/forward-deployed-engineering-means/) · [Palantir 职位说明](https://jobs.lever.co/palantir/dab396d4-2f14-4796-aac0-0d82883dccf0) | 厂商各自实践。项目关口与职责矩阵是本手册的工程归纳 |
| 本体定义与企业建模 | [Gruber 原论文](https://tomgruber.org/writing/ontolingua-kaj-1993/) · [Enterprise Ontology](https://www.aiai.ed.ac.uk/project/enterprise/enterprise/ontology.html) · [Stanford 建模手册](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf) | 理论和建模方法。运营语义按产品文档和项目契约验证 |
| 语义标准及知识图谱 | [OWL 2 Primer](https://www.w3.org/TR/owl2-primer/) · [SHACL](https://www.w3.org/TR/shacl/) · [SPARQL](https://www.w3.org/TR/sparql11-query/) · [知识图谱综述](https://arxiv.org/abs/2003.02320) | 形式语义、约束及查询例子在图示例中验证 |
| 业务价值与评估 | [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) · [Generative AI at Work](https://www.nber.org/papers/w31161) · [Agent Evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | 研究结果限其场景，示例数字注明合成或计算来源 |
| 数据、身份与来源 | [PROV-O](https://www.w3.org/TR/prov-o/) · [OpenLineage](https://openlineage.io/docs/) · [Google Zanzibar](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/) | 源事件处理与数据契约做法以合成代码和业务样例演示 |
| 检索、工具与执行 | [GraphRAG 论文](https://arxiv.org/abs/2404.16130) · [Anthropic 工作流与 Agent](https://www.anthropic.com/research/building-effective-agents) · [AWS Transactional Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) | 检索和模型机制来自公开资料。幂等、重试及补偿须验证目标系统能力 |
| 安全、上线与运行 | [NIST GenAI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) · [OWASP GenAI](https://genai.owasp.org/llm-top-10/) · [Google SRE](https://sre.google/workbook/canarying-releases/) · [OpenTelemetry GenAI](https://github.com/open-telemetry/semantic-conventions-genai) | 风险、灰度、遥测做法按项目合规要求和试点风险确定 |
| 平台能力和发展 | [Foundry Ontology](https://www.palantir.com/docs/foundry/ontology/overview) · [Palantir 2026 年 11 月公告](https://www.palantir.com/docs/foundry/announcements/2026-11/) · [Fabric Ontology](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview) · [Apache Ossie](https://github.com/apache/ossie) | 产品状态依公开文档，许可及可用性需在目标环境核实 |

## 关键统计的回查入口

| 统计 | 原披露口径 | 查证方式 |
| --- | --- | --- |
| Tampa General 患者安置时间下降 83%，PACU holds 减少 28% | 院方披露合作项目指标，后者原文用 holds | [院方成果披露](https://www.tgh.org/news/tgh-press-releases/2025/december/tampa-general-hospital-and-palantir-technologies-honored-with-inno-award-for-partnership) |
| Morgan Stanley 98% 顾问团队采用 | 归属 Assistant 的采用情况。Debrief 另有部署描述 | [客户公告](https://www.morganstanley.com/press-releases/ai-at-morgan-stanley-debrief-launch) |
| Indeed 词元用量减少 60% | 厂商披露，较小模型相对于其原评估路径 | [Indeed 合作案例](https://openai.com/index/indeed/) |
| Intercom Fin 开箱平均 51%，最高 86% | 厂商描述的解决率，适用范围不同 | [Intercom 合作案例](https://claude.com/customers/intercom) |
| Tax AI 处理 7000 份申报，吞吐约增 50% | 合作方披露，参与试点的事务所 | [联合工程文章](https://openai.com/index/building-self-improving-tax-agents-with-codex/) · [FDE 回顾](https://openai.com/index/forward-deployed-engineering-means/) |
| 本地订单的 12 件和 10 件缺口 | 分别由合成种子数据中的需求减可用量 | [本地种子数据](../labs/supply-chain/schema.sql) · [SPARQL 校验](../labs/semantic-web/verify.py) |
| 46.7 小时的示例容量估算 | 自定义示例，400 件乘中位时间差 7 分钟再除以 60 | [估算与限制](../chapters/02-discovery-and-value.md#计算试点价值并解释与基线的差异) |

公开案例的迁移设计、阈值和估算由本手册按原证据推导，可在项目假设与技术路线中独立复核。实际收益应使用客户现场数据、制定的分层与对照方法和已签署的指标定义。
