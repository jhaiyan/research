# Morgan Stanley · 金融知识助手与受控 CRM 写入

## 公开实施

Morgan Stanley 将 Assistant 用于顾问查询内部知识。客户公告称 98% 的顾问团队采用了 Assistant。Debrief 在客户同意后处理会议，提取会议信息和后续任务，纪要进入 CRM 流程，顾问可审阅并完善草稿。OpenAI 案例详述专家判分、针对会议类型的测试数据与发布后的回归。 [Morgan Stanley 公告](https://www.morganstanley.com/press-releases/ai-at-morgan-stanley-debrief-launch) · [OpenAI 案例](https://openai.com/index/morgan-stanley/)

## 可迁移的实施方案

1. 用 Client、Meeting、Consent、CRM Note、Follow-up Task 跨域建模，记录同意来源和有效范围。
2. 模拟会议中出现同名客户、多个行动项和后续撤回同意，逐一安排身份判定、限制写入、人工复查和留存。
3. 评分拆成引用/来源准确、纪要忠实、行动项完整、客户归属及发送许可。用业务专家独立评分和复核分歧。
4. 分开演练写入 CRM 和对外发送。为两类动作分配权限、草稿和回执。

提交黄金集和一份发布准入表，解释为什么采用率不能替代内容正确率或写入安全的验证。

## 将质量和权限落到评估样本

| 测试输入 | 应产生的结果 | 阻断的结果 |
| --- | --- | --- |
| 同意记录有效，会议对应一个确认客户 | 生成带来源的纪要草稿和行动项 | 自动发送未复核文字 |
| 客户同名，匹配来源相互冲突 | 转人工核对客户标识 | 将纪要写入其中任一客户 |
| 同意撤回发生在写入前 | 复查状态并按政策停止 | 使用旧同意自动执行 |
| 纪要准确，行动项漏关键期限 | 专家按两个指标分别判定 | 以总体流畅度判定通过 |
| 知识更新后原文被撤回 | 引用当前权限允许的文档及版本 | 用缓存返回已撤回文本 |

表中为本手册从发布材料推导的样本。客户公告支持同意、顾问工作流与 CRM 交互。评估研究来源为 OpenAI 项目介绍。接口的具体批准顺序和政策版本由迁移项目单独验证。 [Morgan Stanley 公告](https://www.morganstanley.com/press-releases/ai-at-morgan-stanley-debrief-launch) · [OpenAI 案例](https://openai.com/index/morgan-stanley/)
