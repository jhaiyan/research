# 标准、平台与交付动态的查询基线

资料核对日为 2026 年 12 月 3 日。项目应按实际选用的组件锁定版本、租户、地区和权限。状态来自引用中的发布机构或协议维护者。

| 层面 | 核查结论 | 采用前的验证 |
| --- | --- | --- |
| RDF | RDF 1.2 Concepts，2026-11-16 Candidate Recommendation Draft | 参考实现使用 RDF 1.1 兼容语法。新术语、解析、存储和导出需验证。 [W3C RDF 1.2](https://www.w3.org/TR/rdf12-concepts/) |
| SHACL | SHACL 1.2 Core，2026-11-26 Working Draft | 以现有 SHACL 规范及验证器版本作为基线。 [W3C SHACL 1.2](https://www.w3.org/TR/shacl12-core/) |
| SPARQL | SPARQL 1.2 Query，2026-12-01 Working Draft | 用相同查询、权限与数据集做向后兼容验证。 [W3C SPARQL 1.2](https://www.w3.org/TR/sparql12-query/) |
| MCP | 官方仓库提供 2026-07-28 标签 | 单独检查协议协商、传输、调用方身份与权限。 [MCP 官方标签](https://github.com/modelcontextprotocol/modelcontextprotocol/tags) |
| A2A | 规范页面列出的协议版本为 1.0.0。相对 0.3.0 有多态字段变化 | 互通双方各跑 Agent Card、权限、超时与结果查询。 [A2A 规范](https://a2a-protocol.org/latest/specification/) |
| OpenTelemetry | GenAI 语义约定项目发布 v0.1.0 | 每项字段状态、输入输出采集和隐私保留逐项核查。 [官方版本](https://github.com/open-telemetry/semantic-conventions-genai/releases/tag/v0.1.0) |
| Palantir | 2026 年 11 月公告有 Ontology SQL 及 Workflow Lineage 的评估相关进展 | 以租户开放状态和配置验证，覆盖权限、动作与审计。 [Foundry 公告](https://www.palantir.com/docs/foundry/announcements/2026-11/) |
| Microsoft Fabric | Ontology 页面仍标 Preview | 试验语义、绑定和权限，核对地区与许可，按外部动作终态验证。 [Microsoft Learn](https://learn.microsoft.com/en-us/fabric/iq/ontology/overview) |
| FDE 组织 | OpenAI DeployCo 正文日期 2026-05-11，FDE 现场回顾 2026-10-22 | 以正文日期核对，记录宣布、试点、上线和实测的区别。 [DeployCo](https://openai.com/index/openai-launches-the-deployment-company/) · [OpenAI FDE 实践](https://openai.com/index/forward-deployed-engineering-means/) |

项目复核应记录链接、版本、能力声明、实际配置、正负例和复核者。变更跨越权限、数据或协议兼容边界，应在上线前重跑对应验收。欧盟 AI Act 的适用义务与时间应按角色、场景及正式法条核定。中国面向公众的服务及内容标识要求按监管文件判断适用范围。 [欧盟 AI Act 政策页](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) · [生成式 AI 服务暂行办法](https://www.gov.cn/zhengce/zhengceku/202307/content_6891752.htm) · [生成合成内容标识办法](https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm)
