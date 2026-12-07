# 形式本体、图查询与运营本体

本例用同一批合成订单对照形式语义、数据约束和运营执行。标准术语来自 W3C。数量、租户和标识取自本仓库参考实现。 [RDF 1.1](https://www.w3.org/TR/rdf11-concepts/) · [OWL 2](https://www.w3.org/TR/owl2-overview/) · [SHACL](https://www.w3.org/TR/shacl/) · [SPARQL 1.1](https://www.w3.org/TR/sparql11-query/) · [订单种子数据](../labs/supply-chain/schema.sql)

## 从概念推导到可查询数据

[本体文件](../labs/semantic-web/ontology.ttl)中的 `ex:PriorityOrderLine rdfs:subClassOf ex:OrderLine` 声明高优先级订单行是订单行。北区实例只显式声明高优先级类型。查询中的 `rdf:type/rdfs:subClassOf*` 从实例沿类型和父类取到订单行，以属性路径表达所需匹配。断言与蕴含的类型可被显式或推理后使用。子集采用 RDF Schema 的类型层级语义，OWL 另可描述等价、互斥等更丰富约束。 [OWL 2 Primer](https://www.w3.org/TR/owl2-primer/) · [SPARQL 属性路径](https://www.w3.org/TR/sparql11-query/#propertypaths)

图存储也可选用属性图。RDF 以三元组和全局标识表达声明，属性图经常将边与节点的属性直接用于遍历。两者均需要可核实的数据来源和业务标识。一个知识图谱可以包含数据事实以及描述这些事实的模式。图查询可由 SQL 视图或对象 API 支持相同的业务意图，按查询形状、互操作、治理与团队成本选择。 [知识图谱综述](https://arxiv.org/abs/2003.02320) · [AWS Neptune](https://docs.aws.amazon.com/neptune/latest/userguide/intro.html)

## 验证公开约束与缺失事实

![形式语义、查询、数据约束与动作控制](../figures/graph.svg)

<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="205" viewBox="0 0 1000 205" role="img" aria-label="形式语义、查询、数据约束与动作控制"><title>形式语义、查询、数据约束与动作控制</title><rect x="1" y="1" width="998" height="203" rx="14" fill="#f8fafc" stroke="#bfcedd"/><g font-family="PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif"><text x="28" y="49" fill="#163351" font-size="25" font-weight="700">形式语义、查询、数据约束与动作控制</text><rect x="28.0" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="41.0" y="111" fill="#154653" font-size="20" font-weight="700">RDF / OWL</text><text x="41.0" y="139" fill="#31536c" font-size="15">事实、类型、公理</text><path d="M249.2,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="270.2" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="283.2" y="111" fill="#154653" font-size="20" font-weight="700">SPARQL</text><text x="283.2" y="139" fill="#31536c" font-size="15">查授权范围内证据</text><path d="M491.5,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="512.5" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="525.5" y="111" fill="#154653" font-size="20" font-weight="700">SHACL</text><text x="525.5" y="139" fill="#31536c" font-size="15">验证图形状</text><path d="M733.8,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="754.8" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="767.8" y="111" fill="#154653" font-size="20" font-weight="700">业务执行</text><text x="767.8" y="139" fill="#31536c" font-size="15">检查审批与回执</text></g></svg>

1. [SHACL 约束](../labs/semantic-web/shapes.ttl)要求订单拥有一个租户、一个正整数需求量和一个库存观测。库存可用量为非负整数。
2. [SPARQL 查询](../labs/semantic-web/shortages.rq)读取指定租户并计算正缺口量。测试脚本由调用方绑定租户。在企业系统中需要可信身份、查询授权和存储隔离，调用方传参属于验证示例。
3. 删除北区订单的库存关系后再执行约束验证。SHACL 报告该事实对当前用途不完整。开放世界的语义模型仍可保留未知事实。

以上示例由本仓库脚本逐项验证。 [验证脚本](../labs/semantic-web/verify.py) · [W3C SHACL](https://www.w3.org/TR/shacl/)

在资料目录执行以下命令。用 Python 3.12 验证。

```bash
python3 -m venv /tmp/fde-semantic-web-venv
/tmp/fde-semantic-web-venv/bin/python -m pip install -r labs/semantic-web/requirements.txt
/tmp/fde-semantic-web-venv/bin/python labs/semantic-web/verify.py
```

预期输出来自脚本断言与合成数据。

```text
north: 12
south: 10
Missing observation: rejected by SHACL
```

## 从约束走到执行

项目上线仍要解决“谁能批准”“批准对哪一版证据有效”“执行后 ERP 是否创建单据”“并发请求如何去重”。将这些条件建成独立动作契约和运行控制。图上的 `ApprovedProposal` 类型可以反映业务状态，写入端持有授权、有效期和执行意图。在本地实现中，SQL 处理租户、状态和事务，ERP 模拟器通过独立连接确认回执。 [本地实现](../labs/supply-chain/README.md) · [AWS Transactional Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) · [Foundry Action Types](https://www.palantir.com/docs/foundry/action-types/overview)

迁移时逐个验证术语、标识、关系、约束、查询、策略和回执。可以复用 RDF 本体及 SHACL 形状作为交换契约，依赖厂商接口的权限和动作应同时保留可验证的业务约定。 [Apache Ossie](https://github.com/apache/ossie) · [供应链项目档案](supply-chain-project.md)
