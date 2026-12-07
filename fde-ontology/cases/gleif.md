# GLEIF · 跨机构法人标识与关系

GLEIF 提供全球法人识别编码（LEI）的可下载 Golden Copy、增量文件与查询 API。数据区分 Level 1 法人参考资料与 Level 2 关系资料。适用公共语义包括标识、登记状态、资料时间及直接和最终会计合并母公司关系，也有关系申报例外。公开服务为跨机构标准化数据交换的真实案例，企业使用时仍需核对领域权威、时间和缺失原因。 [Golden Copy 与增量](https://www.gleif.org/en/lei-data/gleif-golden-copy/download-the-golden-copy) · [GLEIF API](https://www.gleif.org/en/lei-data/gleif-api)

## 消费到生产决策的映射

以合成的进件流程为例，CRM 客户账号关联核验过的法人 ID，支付和结算各自保留系统键，组织关系保留报告机构、生效时点与时效。接入时先读取全量快照及其版本，再消费增量，定期核对数量、记录状态和关系展开。识别信息的缺失和特定关系的报告例外应在数据模型中显式保留。业务规则应区分“实体识别”“会计归并关系”与“最终受益所有人结论”。审阅团队按用途取得相应证据，再批准实际业务请求。 [GLEIF API](https://www.gleif.org/en/lei-data/gleif-api) · [跨域本体设计](../reference/ontology-at-scale.md)
