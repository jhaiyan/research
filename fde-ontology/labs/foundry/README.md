# Palantir Foundry + AIP 实施指南

复用本地参考实现的合成业务样本和验收用例，在获授权的 Foundry 测试租户中实现订单异常处理。先确认租户中的 Ontology Manager、Workshop、Action Types、AIP Logic、AIP Evals、工作区和外部测试端点权限，核对具体控件和产品开放状态。架构评审可据此确认配置依赖和每个环节应产出的验证证据。

| 阶段 | 操作 | 验收证据 |
| --- | --- | --- |
| 数据 | 参考本地 `schema.sql` 的对象字段，在测试项目中创建订单、库存、库存事件、提案和回执数据集。给合成行生成 `tenant + source id` 组成的稳定主键，库存按租户、仓库、SKU 组成键 | 同号订单互不覆盖，晚到库存保留事件历史 |
| 本体 | 在 Ontology Manager 创建 OrderLine、Inventory、InventoryEvent、Proposal、Receipt 对象类型，配置属性和按组合键生成的链接。用 Object Explorer 核对关键关系 | 订单能追溯到观测，补货草稿和 ERP 回执可联查 |
| 权限 | 建测试角色组并配置资源及对象、属性和链接权限。分别以两租户读者、计划员和审批方验证对象浏览与动作资格 | 直接按键与沿链接访问均遵守权限，读者不能创建申请 |
| 工作台 | 用 Workshop 显示订单列表、选中订单快照、风险与证据面板、草稿表和审批按钮。需自定义应用时可用 OSDK 读取并提交同一动作 | 一次完整任务可由业务用户操作，证据和版本可见 |
| AI | 在 AIP Logic 定义输入、对象读取和受限分类输出。为缺失或过期数据返回转人工。AIP Evals 记录缺货、足货、过期及跨租户结果 | 建议包含可检查的证据路径，输出被业务层校验 |
| 动作与回执 | 创建 Draft、Approve 和 Execute／Reconcile 对应的 Action Types 或外部执行流程，分别配置提交条件、对象字段和确定性版本检验。通过受控连接访问 ERP 测试适配器 | 只允许独立审批和授权执行，状态能正确反映回执丢失、重复提交及暂停 |
| 运营 | 观察动作、模型和数据的日志或运行记录，在发布前保存结果与回执。用相同用例演练关闭写入、查询在途执行、对账和人工恢复 | 交付前完成值班接管和事故记录 |

平台的本体对象变更、外部写回和副作用应按各自权限与事务边界测试。外部结果未知时依据操作 ID 查询回执并控制重试。模拟外部连接时可用人工确认推进回执状态，同时留下完整的测试证据。 [Ontology Manager](https://www.palantir.com/docs/foundry/ontology-manager/overview) · [对象权限](https://www.palantir.com/docs/foundry/object-permissioning/overview) · [Workshop](https://www.palantir.com/docs/foundry/workshop/overview) · [OSDK](https://www.palantir.com/docs/foundry/ontology-sdk/overview) · [AIP Evals](https://www.palantir.com/docs/foundry/aip-evals/overview) · [Action Webhooks](https://www.palantir.com/docs/foundry/action-types/webhooks)

使用 [本地参考实现的验收条件](../supply-chain/README.md) 记录对照结果，列明每个控制点的实现位置、平台依赖及仍需的自建能力。

## 从数据集到受控提交

先在隔离项目导入合成数据，将租户纳入稳定主键。库存主键由租户、仓库和 SKU 组成，订单主键由租户与订单行 ID 组成。把外键及空值策略写在源到对象映射。Ontology Manager 配置属性、主键和链接后，以同号北区和南区订单检查直接查找、对象集过滤和沿链接检索。分别保存授权用户与低权限用户的结果。 [Ontology Manager](https://www.palantir.com/docs/foundry/ontology-manager/overview) · [Foundry 对象权限](https://www.palantir.com/docs/foundry/object-permissioning/overview)

为动作选取服务端可验证的参数。创建草稿只接受订单标识和期望版本，数量由规则计算。批准绑定草稿和有效期。执行确认当前批准状态，调用外部执行器，再用外部结果驱动是否标为完成。对接前确认 Webhook 类型、服务账户权限、错误和回执语义。需要持久查询、重试和补偿时，让外部工作流承担执行与对账，并把操作 ID 写回对象。外部模拟端点持有回执时，先运行回执丢失演练，再开放人工批准。 [Action Types](https://www.palantir.com/docs/foundry/action-types/overview) · [Action Webhooks](https://www.palantir.com/docs/foundry/action-types/webhooks)

| 对照观测 | 本地实现 | Foundry 中查证 |
| --- | --- | --- |
| 读层和权限 | SQL 按可信租户读取，测试角色固定 | 对象和属性策略，应用可访问性，沿链接可见范围 |
| 审批与执行 | 草稿状态机、权限、版本和事务 | Action 提交条件、外部执行身份、异常路径 |
| 作业和模型 | 可接兼容 API，故障转人工 | AIP Logic 输入和输出、AIP Evals、上下文和权限 |
| 状态与回执 | 同一操作 ID，应用与 ERP 分开提交 | Ontology 编辑、外部请求、回执匹配、审计 |
| 客户接手 | Docker 本地 API 界面、手动停写和脚本 | 租户变更和发布权限、值班与停写入口 |

表中本地行为以代码实测为准，Foundry 栏是需在目标租户验证的要求。可用租户、权限及加载的组件会影响操作路径。 [本地代码](../supply-chain/app.py) · [Foundry AIP](https://www.palantir.com/docs/foundry/aip/overview) · [AIP Evals](https://www.palantir.com/docs/foundry/aip-evals/overview) · [OSDK](https://www.palantir.com/docs/foundry/ontology-sdk/overview)
