# 本地参考实现 · 供应链订单例外处理

计划员查询带租户范围的订单和库存，判断是否创建补货申请。审批人核对证据后批准并执行。应用在发送前保存执行意图，以外部回执确认最终结果。值班人员可以停止写入并按操作 ID 对账。

参考实现使用 PostgreSQL、FastAPI 和 Docker Compose。身份是预设测试令牌，数据是合成样本，模拟 ERP 通过独立数据库连接提交到同一实例的专用 Schema。正式集成时使用企业身份和独立 ERP 接口，按双方事务及身份边界重测。Swagger 页面提供可操作的 API。供应商、在途和预算等多方约束属于扩展场景。

## 启动与快速验收

在本目录运行以下命令。安装 Docker Compose v2。验收脚本需要宿主机上的 Python 3。

```bash
docker compose up -d --build --wait
python3 acceptance.py
```

若默认 PyPI 下载超时，可以通过已获准使用的 Python 包镜像构建。下列命令中的地址替换为实际镜像。

```bash
docker compose build --build-arg PIP_INDEX_URL=https://mirror.example/simple api
docker compose up -d --no-build --wait
python3 acceptance.py
```

访问 [Swagger](http://127.0.0.1:8000/docs)，选择 Authorize 输入对应的测试令牌。若 8000 已被占用，启动时设置 `LAB_PORT`，运行验收脚本时用 `LAB_URL` 指定对应地址。脚本首次运行会修改样本。需要重复验证时可为每个环境指定不同 Compose 项目和端口，或确认当前数据可清空后执行 `docker compose down -v` 再启动。

| 令牌 | 用途 |
| --- | --- |
| `north-reader` | 北区只读 |
| `north-planner` | 北区计划员，可读取及创建草稿 |
| `north-approver` | 北区批准与执行 |
| `north-operator` | 录入北区库存观测、查询审计、切换全局写入开关 |
| `south-planner`、`south-approver` | 南区对照身份 |

## 按业务顺序操作

1. **证据读取**。以北区和南区计划员分别请求 `GET /orders/O-100`，二者是不同订单。北区缺 12 件，南区缺 10 件。北区请求南区专有的 O-900 应返回 404。
2. **生成建议**。请求 `GET /orders/O-100/recommendation`。O-400 足货返回 `observe`，O-500 过期返回 `escalate`。默认规则方式，所有量和引用由服务端给出。
3. **起草和批准**。对一个未被脚本使用的 O-600 请求 `GET /orders/O-600`，拷贝返回的两个版本，然后以北区计划员调用 `POST /orders/O-600/proposals`，传入 `{"order_version": 1, "inventory_version": 1}` 或返回的最新版本。取得申请 UUID。用北区审批人调用 `POST /proposals/{id}/approve`。当前试验窗口为 15 分钟。
4. **发送并制造回执丢失**。以审批人执行 `POST /proposals/{id}/execute?lose_receipt=true`。第一次返回 202，状态为 `pending`，模拟 ERP 已提交。再执行相同申请时查询现有回执，最终状态为 `committed`。检查重复请求返回同一个 ERP 回执。
5. **抽查业务证据**。以值班身份调用 `GET /audit`，用申请 UUID 查到草稿、批准、执行意图、结果不明与回执确认。另可在测试数据库核对外部表。
6. **暂停与恢复演练**。以值班身份 `PUT /write-policy` 传入 `{"enabled": false}` 后，已批准且尚未发出的写入应该被阻止。读取、起草及核对已发出的回执仍可使用。核清在途状态、业务批准恢复后再启用。

```bash
docker compose exec -T db psql -U lab -d lab -c   'SELECT operation_id, tenant, order_id, quantity, receipt FROM mock_erp.receipt ORDER BY order_id'
```

若无法确认外部是否已经处理，保留待确认状态并交由源系统负责人核对。模拟 ERP 特有的可恢复条件见末节。

## 审批过期与重新起草

用未处理的订单起草并批准，记下申请 UUID。等待审批窗口结束，或在独立测试数据库中将这条申请的 `expires_at` 改为过去时间。以审批人尝试执行，应收到 409 和 `approval_expired`。核对原申请变成 `stale`，外部系统没有它的回执。若库存仍新鲜且仍有缺口，计划员可对相同快照重新起草，取得新的 UUID，由审批人重新批准。提交两个申请的时间线及外部查询结果。

## 模型接入与扩展场景

在当前终端设置 `MODEL_API_BASE`、`MODEL_NAME`，并按服务要求设置 `MODEL_API_KEY`，然后重新启动 API 服务。端点需兼容 Chat Completions，Base URL 示例为 `https://provider.example/v1`。服务端发送合成订单证据，模型只能返回 `draft` 或 `escalate`。模型不可达或响应无效时转人工。将模型版本与规则版分别跑评估，比较误建议、耗时与成本。默认验收脚本针对纯规则版本。

可按业务需要扩展，例如增加在途补货证据、为现有系统实现审批适配器、加入权限过滤的 SOP 检索，或设计审批到期及无外部回执的人工核查队列。提交版本化代码、评估样本、失败行为以及客户接管步骤。

## 通过条件

- 同号跨租户读取及猜测资源标识的请求受限，计划员无法批准。
- 刷新库存后，旧审批无法触发写入。重复或晚到库存事件不覆盖较新投影。
- 重复及并发请求最终只对应一个外部回执。丢失首次回执后可用同一申请对账。
- 停止写入开关有效，审计能解释每个操作由谁发起及最终结果。
- 接管团队独立完成一次暂停、人工处理、恢复及外部核对。

## 双时点查询和派发恢复

使用 `GET /orders/{order_id}/inventory-as-of`，提供带时区的 `valid_at` 和 `known_at`。查询先按当前租户定位订单，再从对应 SKU 和仓库中选择当时可知、且在业务时点之前的最新观测。它给出库存历史，订单和授权本身仍按当前身份及订单主数据定位。用晚到事件验证相同业务时点在不同可知时间的两种结果。事件接收时间写入 PostgreSQL，对彻底失败回滚的事件不会产生持久记录。 [代码](app.py) · [表定义](schema.sql) · [双时态参考](https://martinfowler.com/articles/bitemporal-history.html)

对已批准操作使用 `pause_before_dispatch=true`，状态保留为待确认。用同一操作 ID 重试时，模拟 ERP 在同一个主库中以操作键串行化读取与写入。已有权威回执则对账。能确认目标记录不存在时，重新检查批准、当前库存和写开关后才发出。第一次回执丢失仍可使用原操作 ID 查回。真实 ERP 的读取一致性、幂等保留期限及在途并发保证必须独立验证。 [自动验收](acceptance.py) · [PostgreSQL Advisory Locks](https://www.postgresql.org/docs/current/explicit-locking.html#ADVISORY-LOCKS) · [AWS Transactional Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

## 覆盖矩阵

| 范围 | 证据及边界 |
| --- | --- |
| 本地自动验证 | 双向样本中的指定租户读限制、固定角色审批限制、重复与迟到库存、双时点库存、并发写回、停写、派发前恢复和回执确认 |
| 本地手动验证 | 可用未被自动脚本使用的 O-600 注入审批过期，核对新草稿及旧操作无外部记录 |
| 单独可运行示例 | 政策按租户、角色和有效日检索，引用与数字验证。 [政策证据](../policy-evidence/README.md) |
| 工程设计与目标环境验证 | 动态撤权、多仓与物流、真实 ERP、可伸缩影子运行、模型效果及 Foundry 租户操作，由实际系统和授权环境验证 |

根据种子数据初始化时刻计算库存时效，旧卷超过 24 小时会触发过期分支。复验时用独立 Compose 项目和端口初始化数据，或在确认本地测试数据可删除后清理旧卷。数据库模式更新也需要新建测试卷。 [表定义](schema.sql) · [自动验收](acceptance.py)
