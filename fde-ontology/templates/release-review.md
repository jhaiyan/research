# 模板 · 评估、发布与客户接管

| 评审事项 | 负责方 | 证据和准入结果 |
| --- | --- | --- |
| 数据与本体兼容 | 数据方 | 映射、自洽、历史回放及新鲜度 |
| 模型或规则变更 | 应用方 | 版本、评估集、分层结果和费用 |
| 权限与动作 | 安全和业务方 | 负例、回执、隔离及审计 |
| 发布与监控 | 值班团队 | 灰度范围、告警、停止条件和恢复操作 |
| 业务收益与接管 | 客户代表 | 试点收益、运行手册和演练签收 |

每条测试记录用例 ID、前置数据、角色、版本、预期业务状态、实际状态、回执和跟踪 ID。发布记录列出风险、批准方和复核时间。签收增加客户独立操作记录和未解决问题。

评审维度依据公开的风险、灰度与模型评估方法，由本手册映射到客户接管。 [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/) · [Google SRE 灰度发布](https://sre.google/workbook/canarying-releases/) · [Anthropic Agent Evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
