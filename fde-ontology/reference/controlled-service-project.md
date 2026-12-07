# 陌生领域项目 · 客服费用争议与受控退款

这是一份合成项目档案。金额、规则、时序、角色和示例结果均为本手册构造。它借鉴了客服工作流研究、状态验证方法以及可靠动作设计。退款政策与合规要求应由经营主体核定。 [Generative AI at Work](https://www.nber.org/papers/w31161) · [τ-bench](https://arxiv.org/abs/2406.12045) · [AWS Transactional Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

## 需求分歧怎样落到试点

客服主管希望少翻政策，财务希望任何资金变更都可追溯，平台负责人担心把付款数据复制到模型。和三方分别回放同一例争议。记录工单来源、用户授权、账单事实、政策版本、人工决定、目标系统收据。先上线客服证据面板和退款草稿。保留独立批准与退款网关严格校验。对外自动说明只引用核实的账单事实、政策和订单状态。大型舆情、欺诈、合规例外或款项链缺失时交给授权人员。这个试点选择来自本项目的错误代价及客户采用风险。 [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/) · [OpenAI FDE 实践](https://openai.com/index/forward-deployed-engineering-means/)

## 对象和政策

![费用争议从证据到受控退款](../figures/refund.svg)

<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="205" viewBox="0 0 1000 205" role="img" aria-label="费用争议从证据到受控退款"><title>费用争议从证据到受控退款</title><rect x="1" y="1" width="998" height="203" rx="14" fill="#f8fafc" stroke="#bfcedd"/><g font-family="PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif"><text x="28" y="49" fill="#163351" font-size="25" font-weight="700">费用争议从证据到受控退款</text><rect x="28.0" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="41.0" y="111" fill="#154653" font-size="20" font-weight="700">Charge</text><text x="41.0" y="139" fill="#31536c" font-size="15">支付事实与币种</text><path d="M200.8,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="221.8" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="234.8" y="111" fill="#154653" font-size="20" font-weight="700">Dispute</text><text x="234.8" y="139" fill="#31536c" font-size="15">工单与当事人</text><path d="M394.6,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="415.6" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="428.6" y="111" fill="#154653" font-size="20" font-weight="700">PolicyVersion</text><text x="428.6" y="139" fill="#31536c" font-size="15">商户和生效时间</text><path d="M588.4,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="609.4" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="622.4" y="111" fill="#154653" font-size="20" font-weight="700">RefundIntent</text><text x="622.4" y="139" fill="#31536c" font-size="15">金额、批准、原键</text><path d="M782.2,125 h15 l-4,-4 m4,4 l-4,4" stroke="#397280" stroke-width="2" fill="none"/><rect x="803.2" y="76" width="168.8" height="96" rx="10" fill="#eef6f7" stroke="#a3c5cb"/><text x="816.2" y="111" fill="#154653" font-size="20" font-weight="700">RefundReceipt</text><text x="816.2" y="139" fill="#31536c" font-size="15">确认结果及到账</text></g></svg>

| 对象 | 权威来源 | 关键关系与约束 |
| --- | --- | --- |
| Account | CRM | 业务账号允许多个会话主体，授权单独建模 |
| Charge | 支付台账 | 商户账户、交易 ID、币种、已捕获金额与状态 |
| Dispute | 工单系统 | 关联 Charge 和报告理由，留存工单归属 |
| PolicyVersion | 审批后的规则库 | 商户、地区、有效时间、资格和人工例外 |
| RefundIntent | 动作服务 | 金额、交易版本、政策、批准人、幂等键 |
| RefundReceipt | 支付网关 | 退款 ID、已接受或完成、到账确认 |

客服阅读工单的权限不推导为退款权限。支付网关只接受经过审批的结构化请求，金额由当前台账和规则计算。模型归纳争议和政策依据。证据按用户角色最小化，禁止将完整支付凭证用于非必要的模型推断。执行前复核已退金额、交易状态、当前政策、批准范围和租户。批准绑定币种、金额与交易版本。 [NIST 零信任](https://csrc.nist.gov/pubs/sp/800/207/final) · [OWASP GenAI Risks](https://genai.owasp.org/llm-top-10/) · [Foundry Action Types](https://www.palantir.com/docs/foundry/action-types/overview)

## 先自己作出三次决定

| 输入 | 需要回答的问题 |
| --- | --- |
| 已扣 100，已退 70，首个请求退款 40 | 允许原申请、调整金额还是转人工？由谁批准？ |
| 已批退款 30，支付网关返回已接收但尚未到账 | 告诉客户什么？下一次重复请求应该返回什么？ |
| 某政策 7 月 1 日生效，7 月 3 日有人录入其日期为 6 月 25 日 | 复盘一份 6 月 28 日决定应取哪些时间并依哪些授权？ |

### 一份可审核的答案

第一案支付上限为 30。若允许部分退款，重新起草 30 并重新批准。如果当前政策不允许部分退款，转人工。核对原币种及最小金额单位。第二案将内部状态置为已接收或待最终确认，客户通知用可证实的语句，重试按原退款操作 ID 查，不生成新操作。第三案将有效时点和系统可知时点分开。复盘原决定时使用当时可知政策，在当前修正视图中另行展示新事实，并解释二者差异。以上判断依据是合成支付政策与公开时态、可靠写入方法。 [Bitemporal History](https://martinfowler.com/articles/bitemporal-history.html) · [AWS Saga Orchestration](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/saga-orchestration.html)

## 上线证据与停止条件

| 范围 | 验收证据 |
| --- | --- |
| 业务 | 解决时长及重开率，按交易类型、争议分类和队列分层 |
| 权限 | 撤回资格、商户隔离、客服只读、批准人和服务账户写权限 |
| 资金 | 并发剩余额度、重复退款与验证回执，人工接收未知结果队列 |
| AI | 已批准文档和账单支持说明，越权内容及外部指令不能触发操作 |
| 接管 | 运营关闭新退款，对账找到账户、交易、审批及回执，财务签确认 |

这些是本示例的验收维度。触发重复副作用、跨账户信息暴露和不可逆错误时立即停止新写入，保留对账与人工队列。试点通过历史回放、只读灰度、队列内受控审批后，才考虑扩大范围。 [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/) · [Google SRE 灰度发布](https://sre.google/workbook/canarying-releases/)
