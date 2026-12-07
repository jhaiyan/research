# 可复现示例 · 政策检索与引用验证

本例用合成退款政策验证三个边界：应用先按可信身份和业务时点筛证据，然后模型或规则只能从已返回证据提议答案，最后由应用独立核对所引条款是否支持数字。代码用确定性模拟答案复验，无需模型密钥或网络。数据、政策和结论范围仅用于此示例。 [代码与断言](verify.py) · [企业 AI 生产架构](../../reference/production-architecture.md) · [Google Zanzibar](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/)

```bash
python3 fde-ontology/labs/policy-evidence/verify.py
```

| 观察 | 预期结果 | 为什么需要这条检查 |
| --- | --- | --- |
| 6 月 30 日换到 7 月 1 日 | v1 与 v2 分别生效 | 同名政策也要带版本与有效日 |
| 北区客服没有风控角色 | 检索范围只含所在租户的客服政策 | 风控例外不可进入重排、提示或缓存 |
| 引用正确条款却声称金额为 9000 分 | 转人工，结论无支持 | 合法引用仍可能用于支持错误结论 |
| 伪造引用、过期版本或南区条款 | 转人工，引用未在检索证据集 | 引用文本存在不能替代证据集合验证 |

生产接入时，从已认证会话推出租户与角色，使用版本化文档与段落 ID。所有证据经过授权后再进入排序和模型。自然语言条款需要业务专家标注是否蕴含结论，工具调用继续受独立动作授权。这样才能把“找得到文档”“文档支持答案”“业务允许执行”分别验证。 [Anthropic Contextual Retrieval](https://www.anthropic.com/research/contextual-retrieval) · [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/)
