# 05 · 从可信证据到可审查的 AI 建议

## 按任务选架构

先用确定性查询和规则做可量化基线。订单数量、用户身份和库存时间从对象 API 获取。长篇合同、作业指引和非结构化附件经权限筛选后再检索，需要引用具体版本和段落。文字搜索适合编号与术语，向量检索适合概念相近的描述，结构化查询适合约束、状态和时间，图遍历适合显式多跳关系。GraphRAG 可用于跨文档语料的关联与汇总，把查到的证据交给业务判断。跨工具、长度不定的任务可考虑受限 Agent，明确结束条件和人工接管。 [Anthropic 工作流与 Agent](https://www.anthropic.com/research/building-effective-agents) · [Microsoft GraphRAG](https://microsoft.github.io/graphrag/)

## 组装上下文和工具

1. 从身份系统取得用户和租户范围，读对象及关联证据时重做权限过滤。
2. 记录对象 ID、版本、字段的来源和观测时间。把适用政策及批准版本带入同一次请求。
3. 将外部文档视作业务输入。在应用端约束工具选择、参数、目标系统、读写范围、模型预算和调用次数。
4. 约束输出为标签、证据引用与建议。调用方校验结构、业务范围和来源，检索失败或证据过期时转人工。
5. 保留模型、提示、工具及本体版本。单独确定上下文、推断记录和业务审计各自的保留策略。

参考实现中的模型可选用兼容 Chat Completions 的 API。它对服务端已批准传入的合成快照返回分类，服务端计算缺口、重查库存并决定是否可创建草稿。先运行规则版本建立基线，再接入模型对比结果。可扩展带引用的解释和权限过滤的政策检索，并按评估结果决定是否部署。模型输出中的引用须对应实际返回的证据。底层模型故障时，界面提示人工处理并保留原始证据。

工具跨进程开放时可用 MCP 描述能力并维护协议契约，跨 Agent 委派可参考 A2A。执行服务仍负责用户身份、租户范围和动作权限。委派事件需要追踪发起者、代办权限及业务回执。 [MCP](https://github.com/modelcontextprotocol/modelcontextprotocol) · [A2A](https://a2a-protocol.org/latest/specification/)

上述步骤综合了工作流设计、工具授权及模型安全实践。 [Anthropic 工作流与 Agent](https://www.anthropic.com/research/building-effective-agents) · [OWASP GenAI Risks](https://genai.owasp.org/llm-top-10/)

## 交付和验收

在浏览器打开参考实现的 API 界面，比较缺货、足货、过期库存和同号跨租户订单。按有权限、无权限、过期引用、模型输出不合规设计测试。用至少一种异常让系统转人工，说明为何将条件放在读取、建议或执行层。提交输出契约、黄金样本和规则基线报告。 [本地验证步骤](../labs/supply-chain/README.md) · [第 06 章](06-actions-and-writeback.md)

## 把对象查询、证据检索和执行拆成三个边界

![读取权限、可核验证据与执行业务资格](../figures/evidence.svg)

<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="205" viewBox="0 0 1000 205" role="img" aria-label="读取权限、可核验证据与执行业务资格"><title>读取权限、可核验证据与执行业务资格</title><rect x="1" y="1" width="998" height="203" rx="14" fill="#f8fafc" stroke="#bfcedd"/><g font-family="PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif"><text x="28" y="49" fill="#163351" font-size="25" font-weight="700">读取权限、可核验证据与执行业务资格</text><rect x="28.0" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="41.0" y="111" fill="#154653" font-size="20" font-weight="700">可信身份</text><text x="41.0" y="139" fill="#31536c" font-size="15">建立租户和角色</text><path d="M200.8,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="221.8" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="234.8" y="111" fill="#154653" font-size="20" font-weight="700">对象与知识</text><text x="234.8" y="139" fill="#31536c" font-size="15">筛选版本与权限</text><path d="M394.6,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="415.6" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="428.6" y="111" fill="#154653" font-size="20" font-weight="700">模型建议</text><text x="428.6" y="139" fill="#31536c" font-size="15">只使用可见证据</text><path d="M588.4,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="609.4" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="622.4" y="111" fill="#154653" font-size="20" font-weight="700">动作服务</text><text x="622.4" y="139" fill="#31536c" font-size="15">复验当前政策</text><path d="M782.2,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="803.2" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="816.2" y="111" fill="#154653" font-size="20" font-weight="700">审批与回执</text><text x="816.2" y="139" fill="#31536c" font-size="15">记录执行证明</text></g></svg>

一次调用从用户身份开始。应用验证身份，将用户所属租户和当前权限传给对象查询服务。查询服务返回版本化订单和库存。文档检索服务在用户可访问的政策版本中选取片段，明确生效时段和来源。应用将这些证据交给模型生成受限建议。模型返回的对象引用和适用政策由应用再次校验。审批端通过对象版本重查当前事实，执行端再次确认权限。这样的链路允许各组件独立排查，过去的建议也可以按保存的证据回放。

| 任务 | 首选数据读法 | 需要增加的能力 | 失败后的行为 |
| --- | --- | --- | --- |
| 缺口计算 | 对象 API 或事务查询 | 来源映射、版本和单位约束 | 明示缺少字段、暂停草稿创建 |
| 查现行补货条款 | 结构化元数据过滤，再做词法和向量检索 | 审核中、有效和废止版本，段落引用 | 可展示事实，政策判断交人工 |
| 解释类似处置 | 按领域、角色和事件时间检索历史 | 保留证据的去标识化、历史例外匹配 | 无相似证据时不编写先例 |
| 找出影响的仓库和供应商 | 显式图关系或 SQL 路径 | 有界遍历、对象级授权 | 部分结果带范围、责任人和时点 |
| 决定是否执行 | 当前业务对象及批准记录 | 确定性执行契约 | 转人工或等待批准 |

实现检索时先获得授权范围，按租户、文档版本、部门及生效时间过滤。将可见的小结果集交给排序、摘要与缓存。对比文本召回、混合召回和重排时使用相同权限快照、问题集及引用评分。对于“上季度为什么出现这些异常”一类全局问题，GraphRAG 可以汇聚文档与关系。对于“今天有多少可用库存”，读权威业务对象和时效字段更直接。 [GraphRAG 研究](https://arxiv.org/abs/2404.16130) · [Anthropic Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval)

该设计用于划分信任和重放边界。 [企业 AI 生产架构](../reference/production-architecture.md) · [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final)

### 一份可复核的建议契约

下面是可用于应用接口的表达。标识和计划数量均来自服务端对象或规则。模型可提出标签和证据引用。应用端解析结构后，独立核验引用、操作范围和证据的新鲜度。

```json
{
  "order_id": "O-100",
  "order_version": 1,
  "inventory_version": 1,
  "decision": "draft",
  "evidence": [
    {"ref": "erp:north:O-100@1", "field": "needed", "value": 20},
    {"ref": "wms:north:SKU-01:WH-1@1", "field": "available", "value": 8}
  ],
  "quantity_by_rule": 12,
  "requires_approval": true
}
```

将建议生成分成几个独立预算。例如交互时延、工具调用数、最大证据量及总成本。过阈值时展示已验证事实并允许人工继续。模型网关可记录版本、延迟、令牌和错误类别。重试要考虑时间预算和数据版本，有缓存时把模型、租户、权限指纹和事实版本纳入键。记忆区分会话偏好、工作流状态与长期业务记录，分别指定存放位置、读取与删除规则。外部文本包含指令时将其视为不可信文档内容，应用仅根据预设策略开放工具和批准动作。 [Anthropic 工作流与 Agent](https://www.anthropic.com/research/building-effective-agents) · [OWASP GenAI Risks](https://genai.owasp.org/llm-top-10/)

JSON 为本手册构造的契约例子。订单版本及数量按代码中的合成种子数据推导。 [种子数据](../labs/supply-chain/schema.sql)

## 何时从工作流演进为 Agent

固定流程适合已知步骤、分支少、要求可验证的场景。先组合分类、提取、只读查询和人工确认。动态 Agent 适合任务路径无法事前穷举且试错可回退的部分，如调查一笔例外的相关线索。在同样的异常集合上比较完成率、终态正确率、成本、时延和人工核查负担。只有增益超过风险与成本，才逐步授权更长的探索。对跨组织委派，验证调用身份、拥有者及管辖的对象范围。MCP 或 A2A 对接成功之后，动作授权仍应由拥有业务操作的服务单独验证。 [MCP](https://github.com/modelcontextprotocol/modelcontextprotocol) · [A2A](https://a2a-protocol.org/latest/specification/)

## 用同一批样本比较规则、检索和 Agent

冻结每个样本的可信身份、对象快照、政策版本、应见和禁见证据、允许终态及结果。A 走 SQL＋规则，适合可计算任务。B 做结构化过滤与关键词检索，可用于明确政策。C 在相同授权和语料上测试混合检索或重排。D 用有界工具探索，限定只能读取和提出建议，后续操作继续审批。每一条都测证据相关召回、引用支持和终态，另报审核分钟、模型费用及响应时延。随机型运行需重复并报告结果离散。先比较规则，然后只对需要文档或跨系统探索的分层判断增加复杂性的收益。以上是基于公开评测实践的比较方案。 [Anthropic Agent Evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · [τ-bench](https://arxiv.org/abs/2406.12045)

[最小政策证据示例](../labs/policy-evidence/README.md)实现了四类负例。模型样式的回答即使引用了合法且原样返回的条款，数字与条款不一致仍转人工。用同一个样本验证历史政策、凭据权限、事实支持和执行状态。扩展到异步 Agent 时，持久化任务、调用状态、工具参数与结果引用。进程重启按信任边界确认已完成步骤和在途副作用。 [MCP](https://github.com/modelcontextprotocol/modelcontextprotocol) · [本地动作恢复](../labs/supply-chain/README.md)
