# 待核问题

> 本层规则：[spec.md](spec.md)；未写明的条款继承上层。

各条目记录需要核对的论文证据、实现路径或实验条件，以及关闭问题所需的证据。

## 条目

* [方法页的 resource 字段未在真实仓库中核对，文档↔代码核查链路是断的](P-0002-code-mapping-missing.md) - 核对旧文档所引用的 TransferAttack 实现路径。当前映射待验证，会影响实验复现。
* [NI-FGSM 论文的步长和尺度副本范围存在两套写法](P-0003-ni-fgsm-paper-parameters.md) - 对照 ICLR 2020 论文第 3.3、4.1 节与算法 1、2，记录会影响复现的两处参数差异。
* [CWT 的符号 N 兼指块数与变换副本数，表 4 图注与表 A2 的 US-MM 行也互相矛盾](P-0004-cwt-table-conflicts.md) - 对照 CWT 论文 PDF 第 4、7、13 页，记录三处影响读数与复现的问题：符号 N 的两种含义、表 4 把代理写成 classifier、表 A2 一行疑似复制；并记 Mean 列口径未说明。
* [FRO 论文存在两套标题，v1 的文件名与元数据标题仍留在归档件里](P-0005-fro-two-titles.md) - 归档 PDF 的文件名与 /Title 元数据写 v1 标题，正文第 1 页写 v2 标题，图 2 内还残留 7 处 v1 方法名标签。影响标题引用与检索召回。
* [FRO 正文的三处数字与表格不符，另有一处实验缺失无法从 PDF 判定](P-0006-fro-table-text-mismatch.md) - §4.3 的「31 个最佳格」与渲染页数出的 38 格不符、「Swin 只低 0.8%」与表算出的 0.2 不符、表 2 标题的「eight classifiers」与表体 9 列不符。三处都影响引用哪个数。
* [BSR 论文有四处内部不一致，都影响引用哪个名字或哪个数](P-0007-bsr-internal-inconsistencies.md) - §4.1 的模型名与表列不符、Table 4 图注与表体不符、附录与正文的组合方法名不一致、Table 2 与 5–7 图注说七模型而表体六列。四处都可逐处核对，均影响引用。
* [FRO 的表 1 与表 3 对 CWT、SID 两行互斥，且表 3 的 SID 行就是表 1 的 CWT 行](P-0008-fro-cwt-sid-row-conflict.md) - 同为 ResNet-18 代理、N=21，两表在 SIA/DeCoWA/OPS/FRO 四行上逐格相同，但 CWT 行有 8/10 列不同、SID 行有 9/10 列不同，且表 3 的 SID 行逐格等于表 1 的 CWT 行。影响「FRO 比 CWT 高多少」这个卖点的分母。
