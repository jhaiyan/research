# 真实案例分析

各案例先依据公开资料说明业务流程及成效的披露方，再给出可迁移的设计示例。设计示例中的对象、异常和动作适用于工程验证。

| 案例 | 实施重点 |
| --- | --- |
| [Airbus Skywise](airbus-skywise.md) | 跨组织数据集成与维护业务 |
| [Tampa General Hospital](tampa-general.md) | 运营本体、流程指标和因果证据 |
| [Cleveland Clinic](cleveland-clinic.md) | 资源协调、容量预测和人工决策 |
| [Morgan Stanley](morgan-stanley.md) | 金融知识助手、专家评估及受控写回 |
| [Indeed](indeed.md) | 推荐解释、系统评估和实验 |
| [Intercom Fin](intercom-fin.md) | 客服 Agent、转人工及解决率 |
| [Thrive Holdings 税务试点](thrive-tax-ai.md) | FDE 驻场共建、可追溯评估和交接 |

复用案例时，梳理现状流程和最小对象与动作模型，明确试点切口、停止条件和指标口径。用公开证据与项目中的异常样本验证方案。

## 按证据和用途选择案例

| 案例 | 可核查到的范围 | 适用的项目问题 |
| --- | --- | --- |
| Airbus、Tampa General、Cleveland Clinic | 客户公告或合作方项目材料，运营数据汇聚、对象或流程机会 | 如何把多个组织或部门的证据送到操作人员 |
| Morgan Stanley、Indeed、Intercom、Thrive Tax AI | 客户或供应商披露 AI 应用、采用、评估或试点结果 | 有限范围的模型部署、人工复核和价值验证 |
| [Brick 楼宇本体](brick-buildings.md) | 开放词表及真实建筑模型 | 如何把异构设备和点位映射为可查询对象 |
| [GLEIF](gleif.md) | 法人标识及关系数据、公开数据发布与 API | 如何处理跨机构标识、时间和关系例外 |
| [英国公共部门 Copilot 实验](public-sector-copilot.md) | 政府客户方研究及跨组织试用范围 | 如何定义采用分母、使用任务与试点证据 |
| [客服现场研究和开发反例](field-evidence.md) | 工作论文分批引入及随机开发任务实验 | 如何选对照、处理分层和避免外推 |

每个案例正文的公开证据决定可引用的事实范围。候选设计在验证现场须重新确认权限、政策、失败和结果。
