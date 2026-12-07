# Thrive Holdings 税务试点 · 专家纠正进入迭代

## 公开实施

OpenAI 的联合工程文章描述与 Thrive Holdings 及 Crete 会计事务所网络共建税务工作流。系统保留来源字段、证据、下游申报项与专家修正的链路。专家纠正转成评估，工程变更再走定向及回归测试。OpenAI 的 FDE 回顾披露试点处理 7000 份纳税申报、吞吐量提升约 50%。该结果按参与方披露的试点背景和范围使用。 [联合工程文章](https://openai.com/index/building-self-improving-tax-agents-with-codex/) · [OpenAI FDE 实践](https://openai.com/index/forward-deployed-engineering-means/)

## 可迁移的实施方案

1. 用合成文件构建项目、源文档、抽取字段、证据、结果草案和专家修正。把文档字段追溯到页码、版本和派生值。
2. 将专家修正分成一次性例外、规则缺陷或证据缺失。为可复现缺陷增加定向样本及不受该修复影响的对照样本。
3. 提交本轮修复、定向评估与全量回归结果。专家检查审阅队列，确认可自行添加修正和阻止发布。
4. 统计总处理用时、人工核对负担、漏抽以及错误分类。材料仅使用合成数据。

交付一条修正的追溯链和一份由业务负责人签署的生产准入决定。

## 一条专家纠正如何变成可发布变更

先记录源文件、字段证据、选择值、人工更正与下游草稿。把单个纠正按类型加入待评估队列。若属于可复现映射缺陷，从同类表单制作一个正例和一个邻近反例。工程师提出变更，经定向回归与通用回归后由专家审核。上线观察对吞吐、错误率和核查任务积压的影响。发布后保留原证据与版本，以便回放。公开联合工程文章描述了可追溯的字段—证据—修正链和评估驱动的持续改进。 [联合工程文章](https://openai.com/index/building-self-improving-tax-agents-with-codex/)

例如同一个地址可能出现在资产证据和纳税人联系方式中。错误地将它写为资产地址时，专家的纠正样本须保存字段角色、文档出处和为什么当前证据无效。自动修订可以提交候选，但须通过同类与不同类型表单的回归验证。这个地址例子及门槛是本手册的合成设计。试点吞吐约 50% 的披露不能给出所有表单、专业质量或监管审核的一般结论。 [OpenAI FDE 实践](https://openai.com/index/forward-deployed-engineering-means/) · [Anthropic Agent Evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
