# FDE 与企业本体（Ontology）工程实践

本资料面向负责企业 AI 交付的前线部署工程师（Forward Deployed Engineer，FDE）及其协作团队，涵盖现场发现、运营本体建模、AI 工作流、受控写回、上线和接管。供应链订单例外作为贯穿示例，展示怎样把业务规则、操作权限和外部回执落实到可运行系统。

本地参考实现使用 PostgreSQL、Python/FastAPI、Docker Compose 和合成数据，默认无须模型密钥。Palantir Foundry + AIP 指南使用同一业务场景和验收口径，便于比较两个实现的能力与边界。

初次接触这些概念时，可先走完一笔订单并认识各层术语。 [第一次接手企业 AI 交付](reference/getting-started.md)

## 项目实施路径

![FDE 交付链与责任交接](figures/delivery.svg)

<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="205" viewBox="0 0 1000 205" role="img" aria-label="FDE 交付链与责任交接"><title>FDE 交付链与责任交接</title><rect x="1" y="1" width="998" height="203" rx="14" fill="#f8fafc" stroke="#bfcedd"/><g font-family="PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif"><text x="28" y="49" fill="#163351" font-size="25" font-weight="700">FDE 交付链与责任交接</text><rect x="28.0" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="41.0" y="111" fill="#154653" font-size="20" font-weight="700">现场发现</text><text x="41.0" y="139" fill="#31536c" font-size="15">回放实际任务</text><path d="M200.8,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="221.8" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="234.8" y="111" fill="#154653" font-size="20" font-weight="700">语义建模</text><text x="234.8" y="139" fill="#31536c" font-size="15">定义对象与证据</text><path d="M394.6,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="415.6" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="428.6" y="111" fill="#154653" font-size="20" font-weight="700">纵切实现</text><text x="428.6" y="139" fill="#31536c" font-size="15">查询和审批写回</text><path d="M588.4,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="609.4" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="622.4" y="111" fill="#154653" font-size="20" font-weight="700">上线验证</text><text x="622.4" y="139" fill="#31536c" font-size="15">压测与故障演练</text><path d="M782.2,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="803.2" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="816.2" y="111" fill="#154653" font-size="20" font-weight="700">客户接管</text><text x="816.2" y="139" fill="#31536c" font-size="15">独立处置和发布</text></g></svg>

| 阶段 | 技术参考 | 主要交付物与验证 |
| --- | --- | --- |
| 现场发现 | [01 FDE 与企业本体](chapters/01-fde-and-ontology.md)、[02 现场发现与价值](chapters/02-discovery-and-value.md) | 跟岗记录、项目章程、人工流程基线 |
| 本体与数据 | [03 运营本体建模](chapters/03-ontology-modeling.md)、[04 数据与身份](chapters/04-data-and-identity.md) | 对象模型、字段映射、跨租户和迟到数据验证 |
| 工作流与写回 | [05 AI 工作流](chapters/05-ai-workflow.md)、[06 审批与写回](chapters/06-actions-and-writeback.md) | 可审查建议、草稿、人工批准记录、ERP 回执 |
| 评估与治理 | [07 评估与治理](chapters/07-evaluation-and-governance.md) | 黄金集、权限负例、故障验证和发布准入条件 |
| 部署与接管 | [08 部署与接管](chapters/08-rollout-and-handover.md) | 停止写入、回执对账、告警和现场接管演练 |
| 平台选型与扩展 | [09 平台与展望](chapters/09-platforms-and-outlook.md)、[真实案例](cases/README.md) | 跨平台验证、案例迁移分析和选型记录 |

## 知识大纲与资料索引

下表将知识大纲的 16 个模块对应到工程指南、案例和参考实现。 [知识大纲](outline.md)

| 大纲模块 | 资料位置 |
| --- | --- |
| 01 · FDE 的起源、行业演变与职责 | [第 01 章 · FDE 与企业本体](chapters/01-fde-and-ontology.md) |
| 02 · 本体的知识根基与产业演变 | [第 01 章 · FDE 与企业本体](chapters/01-fde-and-ontology.md)、[第 09 章 · 平台与展望](chapters/09-platforms-and-outlook.md) |
| 03 · 现场发现、用例优先级与价值验证 | [第 02 章 · 现场发现与价值](chapters/02-discovery-and-value.md) |
| 04 · 从业务决策反推最小可用本体 | [第 03 章 · 运营本体建模](chapters/03-ontology-modeling.md) |
| 05 · 数据集成、语义映射与本体演进 | [第 04 章 · 数据与身份](chapters/04-data-and-identity.md) |
| 06 · 动作契约、人机协作与可靠写回 | [第 06 章 · 审批与写回](chapters/06-actions-and-writeback.md) |
| 07 · Palantir Foundry、Ontology、AIP 与 Apollo | [Foundry 实施指南](labs/foundry/README.md)、[第 09 章 · 平台与展望](chapters/09-platforms-and-outlook.md) |
| 08 · 企业 AI 应用、Agent 与上下文工程 | [第 05 章 · AI 工作流](chapters/05-ai-workflow.md) |
| 09 · 产业路线、开放参考架构与选型 | [第 09 章 · 平台与展望](chapters/09-platforms-and-outlook.md) |
| 10 · 评估、可观测性与业务价值 | [第 07 章 · 评估与治理](chapters/07-evaluation-and-governance.md)、[第 08 章 · 部署与接管](chapters/08-rollout-and-handover.md) |
| 11 · 企业安全、权限及合规 | [第 07 章 · 评估与治理](chapters/07-evaluation-and-governance.md) |
| 12 · 交付工程、部署、恢复与运营 | [第 08 章 · 部署与接管](chapters/08-rollout-and-handover.md) |
| 13 · 客户采用、移交与规模化 | [第 08 章 · 部署与接管](chapters/08-rollout-and-handover.md) |
| 14 · 真实案例分析 | [真实案例目录](cases/README.md) |
| 15 · 端到端参考实现与上线验收 | [供应链参考实现](labs/supply-chain/README.md)、[项目上线验收](outline.md#项目上线验收) |
| 16 · 展望与持续跟踪 | [第 09 章 · 平台与展望](chapters/09-platforms-and-outlook.md) |

## 从原理到可复现实现

按项目实施路径阅读正文，同时对照订单证据、已填写的交付物和可观察终态。资料涵盖形式本体、企业运营本体和受控 AI 工作流三者的接口。

- [供应链项目档案](reference/supply-chain-project.md)给出已填写的章程、对象与数据契约、动作审批、评估和接管记录。
- [形式本体与图查询](reference/semantic-web.md)用同一批订单验证 RDF 类型、SPARQL 路径和 SHACL 数据约束。
- [企业 AI 生产架构](reference/production-architecture.md)说明身份授权、检索、执行事务及多域扩展的边界。
- [常见工程决策](reference/design-reviews.md)覆盖平台边界、撤权、未知执行、模型发布和跨客户复用。
- [跨域本体设计](reference/ontology-at-scale.md)追踪语义冲突、标识、时态和兼容迁移。
- [客服费用争议项目](reference/controlled-service-project.md)提供陌生领域的合成项目、关键决策和验收记录。
- [版本核查基线](reference/current-status.md)记录截至 2026 年 12 月 3 日的规范及厂商状态。
- [证据索引](reference/sources.md)提供方法来源、证据口径和关键案例统计的回查入口。

## 配套资料

- [政策证据示例](labs/policy-evidence/README.md)可独立运行，验证租户、角色、政策版本及引用支持。
- [本地参考实现](labs/supply-chain/README.md) 提供启动、逐步操作、验收脚本和交接演练。
- [Foundry 实施指南](labs/foundry/README.md) 提供同场景的对象、权限、操作、AIP 和评估配置步骤。
- [真实案例和现场研究](cases/README.md) 覆盖航空、医院运营、金融、招聘、客服和税务，逐案注明公开实施证据和可迁移的设计示例。
- [项目交付模板](templates/README.md) 可用于客户项目，包括项目章程、本体、数据契约、动作和发布。
- [完整知识大纲](outline.md) 保留 16 个模块的覆盖清单、上线验收及行业应用方向。

上线前须验证端到端工作流的访问隔离、审批和写入授权、外部对账及停止写入能力。由接管团队按运行手册独立执行一次故障处置。

评审发现、来源取舍与修订位置见合并记录。图示采用单行内嵌 SVG，并有同名矢量文件供导入演示文档。 [独立评审合并记录](reviews/README.md)
