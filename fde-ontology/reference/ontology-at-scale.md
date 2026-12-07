# 跨域本体设计、演进与治理

本章给出从术语冲突、跨源标识到兼容迁移的完整案例。模型、日期和 ID 为合成示例。基本方法取自领域驱动设计、Ontology Development 101、SKOS、SHACL 和 PROV-O。 [DDD Reference](https://www.domainlanguage.com/ddd/reference/) · [Ontology Development 101](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf) · [SKOS](https://www.w3.org/TR/skos-reference/) · [SHACL](https://www.w3.org/TR/shacl/) · [PROV-O](https://www.w3.org/TR/prov-o/)

## 先确定冲突的业务后果

![一个客户名对应三类业务概念](../figures/ontology.svg)

<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="205" viewBox="0 0 1000 205" role="img" aria-label="一个客户名对应三类业务概念"><title>一个客户名对应三类业务概念</title><rect x="1" y="1" width="998" height="203" rx="14" fill="#f8fafc" stroke="#bfcedd"/><g font-family="PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif"><text x="28" y="49" fill="#163351" font-size="25" font-weight="700">一个客户名对应三类业务概念</text><rect x="28.0" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="41.0" y="111" fill="#154653" font-size="20" font-weight="700">CRM 账号</text><text x="41.0" y="139" fill="#31536c" font-size="15">销售与登录范围</text><path d="M249.2,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="270.2" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="283.2" y="111" fill="#154653" font-size="20" font-weight="700">主体关联</text><text x="283.2" y="139" fill="#31536c" font-size="15">角色、有效期、证据</text><path d="M491.5,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="512.5" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="525.5" y="111" fill="#154653" font-size="20" font-weight="700">开票法人</text><text x="525.5" y="139" fill="#31536c" font-size="15">ERP 与核实标识</text><path d="M733.8,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="754.8" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="767.8" y="111" fill="#154653" font-size="20" font-weight="700">授权关系</text><text x="767.8" y="139" fill="#31536c" font-size="15">联系人的访问许可</text></g></svg>

批发商的 CRM 和 ERP 都有“客户”。CRM 的账号代表可登录及被销售跟进的机构，ERP 的开票方绑定纳税标识、账龄、信用政策。客服工单还有“联系人”。“谁能查看余额”与“谁对发票负责”涉及不同身份。如果给三个对象一个共享 ID，企业拆分、授权撤销或开票主体改变时，系统会错误传播权限或债务。

用能力问题逐项分清模型。第一问“联系人能否查看某笔发票”，需要联系人、委托范围、有效期间与发票主体。第二问“哪个法人是合同责任方”，要以合同与开票系统为准。第三问“在集团拆分前，该订单归谁”，要恢复业务有效时间及当时可知时间。三问的执行身份、来源和允许的结果不同。 [DDD Reference](https://www.domainlanguage.com/ddd/reference/) · [Ontology Development 101](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf)

| 名称 | 管辖范围 | 身份依据 | 允许映射的条件 |
| --- | --- | --- | --- |
| CRM Account | 营销和销售 | 来源 CRM 与账号 ID | 可连接一个或多个法人，需记录关联角色 |
| Billing Party | 财务 | ERP 代码与核验的法人标识 | 财务批准且保留生效范围 |
| Contact | 客服与身份 | 账户主体与来源 | 经授权关联账号，权限独立失效 |
| Legal Entity | 共享基础语义 | 本地稳定 ID，可携带经核验的 LEI 或其他编号 | 核对登记组织、状态和标识的适用地区 |
| Authorization Grant | 访问 | 授权记录 ID、批准人、有效时间 | 委托对象、动作、资源范围及撤回版本明确 |

表中为工程设计。LEI 可核对法人标识与报告关系。实际企业的字段及访问策略由其所有者决定。 [GLEIF 数据访问](https://www.gleif.org/en/lei-data/gleif-golden-copy/download-the-golden-copy) · [Google Zanzibar](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/)

## 按用途选映射的语义强度

术语目录可用 SKOS 管理“客户”“客户法人”及各域名称。知识图谱保存关系和来源。本体里的同一性公理会使两个标识的属性结论相互传播。即使两条记录看起来指向同一组织，业务上也可能有不同责任、权限、时态。采用有类型的业务关联，例如 `billingPartyFor`，为关联单独记录有效起止、来源、置信依据与复核状态。在可信企业数据范围内确认为同一实体时，再发布标识映射。 [SKOS](https://www.w3.org/TR/skos-reference/) · [OWL 2 Primer](https://www.w3.org/TR/owl2-primer/) · [PROV-O](https://www.w3.org/TR/prov-o/)

如果 CRM 的 `A-42` 名称与 ERP 的 `P-19` 相同，记录为候选。确认两个 ID 的所在租户和源业务域，再核验可信登记标识与适用时期。如果法人与开票关系核实，新增关联版本。若后续发现错误，关闭旧版本并将旧事实保留在受控审计中。按影响范围重算索引、访问和派生数据。关系变更、缓存刷新和权限撤销均需要可审查结果。 [PROV-O](https://www.w3.org/TR/prov-o/) · [Google Zanzibar](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/)

## 同时管理语义约束、对象形状和业务动作

![同一业务时点可以有两种知识截面](../figures/time.svg)

<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="205" viewBox="0 0 1000 205" role="img" aria-label="同一业务时点可以有两种知识截面"><title>同一业务时点可以有两种知识截面</title><rect x="1" y="1" width="998" height="203" rx="14" fill="#f8fafc" stroke="#bfcedd"/><g font-family="PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif"><text x="28" y="49" fill="#163351" font-size="25" font-weight="700">同一业务时点可以有两种知识截面</text><rect x="28.0" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="41.0" y="111" fill="#154653" font-size="20" font-weight="700">08:55 观测</text><text x="41.0" y="139" fill="#31536c" font-size="15">08:55 记录 8 件</text><path d="M249.2,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="270.2" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="283.2" y="111" fill="#154653" font-size="20" font-weight="700">08:58 观测</text><text x="283.2" y="139" fill="#31536c" font-size="15">09:30 才补录 15 件</text><path d="M491.5,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="512.5" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="525.5" y="111" fill="#154653" font-size="20" font-weight="700">09:05 当时所知</text><text x="525.5" y="139" fill="#31536c" font-size="15">可知截面为 8 件</text><path d="M733.8,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="754.8" y="76" width="217.2" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="767.8" y="111" fill="#154653" font-size="20" font-weight="700">09:30 后追溯</text><text x="767.8" y="139" fill="#31536c" font-size="15">修正截面为 15 件</text></g></svg>

OWL 2 EL、QL、RL 为不同推理场景提供受限表达，分别适合依靠大型类别层级、关系数据查询重写或者规则执行的工程选项。先说明推理对象、数据规模、查询、更新时间、误推理代价和推理完整性要求，再比较实现。SHACL 在指定数据图和指定形状图上验证必填、基数及类型。例如“发票必须有一个开票方”可用 SHACL，批准时的角色、额度和业务状态由执行端校验。R2RML 可将关系数据映射为 RDF 视图。验证时对照样本 SQL 与 SPARQL，确认缺失值、标识、权限及更新时间语义。 [OWL 2 Profiles](https://www.w3.org/TR/owl2-profiles/) · [SHACL](https://www.w3.org/TR/shacl/) · [R2RML](https://www.w3.org/TR/r2rml/)

用词表版本来维护术语，用模式注册表管理类型、形状与兼容。设置域所有者、跨域评审人和消费者。一个改动同时可能触发类型兼容、数据映射、历史重放、索引刷新或运行政策更新。给每次改动建立机器可执行的能力问题及权限负例。已发出的批准记录绑定旧策略版本。政策变更如何处置旧批准由业务所有者签核。 [DDD Reference](https://www.domainlanguage.com/ddd/reference/) · [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/)

## 走完一次兼容迁移

| 阶段 | 从单一客户字段迁移到主体与授权 | 退出证据 |
| --- | --- | --- |
| 度量 | 盘点旧字段被接口、模型、报表、审批及索引消费的范围 | 依赖清单和字段所有者 |
| 扩展 | 增加 `billing_party_id` 与关联授权，保留原接口 | 新旧模型可读，旧角色无新增权限 |
| 回填 | 按有效时间迁移已确认关联，模糊候选交人工 | 失败清单、原始映射、去重、抽检 |
| 双读 | 在相同身份及两条时轴下比较结果 | 差异按合法变化、缺失、越权分组 |
| 切换 | 小比例消费者读新键，确认新授权覆盖后逐步扩大 | 受监控的异常率、故障停止开关 |
| 收缩 | 依赖方完成迁移后移除旧字段，旧批准仍可回放 | 回放通过，客户签核兼容期限终止 |

方案依据渐进发布、历史时态和语义溯源实践。对匿名化后来查询的能力单独记录政策限制。 [Google SRE 灰度](https://sre.google/workbook/canarying-releases/) · [Bitemporal History](https://martinfowler.com/articles/bitemporal-history.html) · [PROV-O](https://www.w3.org/TR/prov-o/)

验收的例子是 `A-42` 在 6 月 3 日收到撤权，数据源于 6 月 5 日补录。查询“6 月 4 日当时知道什么”按当时已记录的授权评估，查询“现在追溯 6 月 4 日”需要纳入迟到撤权记录。运行时访问始终取当前许可，历史取证另受授权和保留政策约束。为每类查询明确记录有效时点和可知时点。供应链例子实现这一思想在库存事件上的最小形式。 [双时态来源](https://martinfowler.com/articles/bitemporal-history.html) · [本地双时点查询](../labs/supply-chain/README.md)
