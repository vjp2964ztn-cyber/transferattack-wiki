# 通过掩码代理模型的不重要参数生成迁移性更好的对抗样本（MUP）

*Generating Adversarial Examples with Better Transferability via Masking Unimportant Parameters of Surrogate Model*

作者 Dingcheng Yang、Wenjian Yu（通讯作者）、Zihao Xiao、Jiaqi Luo，单位为清华大学计算机科学与技术系 / BNRist 与 RealAI。arXiv:2304.06908v1，2023 年 4 月 14 日提交，共 8 页；文内索引词为「对抗攻击、基于迁移的攻击、网络剪枝」。

论文的核心主张是：不新增优化器，而是精修预训练代理模型本身——用基于一阶 Taylor 展开的「参数重要度」逐迭代挑出并掩码最不重要的参数，再用掩码后的代理模型计算输入梯度，从而缓解对代理模型的过拟合。该操作可与 MIM、SIM、TAIG-R 等梯度优化器组合；作者报告在 ImageNet-compatible 数据集上，配合 TAIG-R 时以 Inc-v3、Inc-v4、DN121 为代理模型，平均攻击成功率分别提升 4.9%、4.2%、2.9%，并优于随机注入 dropout 的对比方法 GN。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献编号，参考文献保留作者与原始书目信息。原文表格的加粗与底色在纯文本译本中无法保留，表格数值按原文抄录。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/model-related/papers/mup-masking-unimportant-parameters-of-surrogate-model/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [1 引言](introduction.md) | 1 |
| [2 相关工作](related-work.md) | 2 |
| [3 方法](method.md) | 3 |
| [4 实验结果](experiment.md) | 5 |
| [5 结论](conclusion.md) | 7 |
| [参考文献](reference.md) | 7 |

## 读图与读表提示

- 正文 §4.2 表 I、表 II 的列头写作 `R&P`（即 Resizing and Padding），但作者正文与图 3、图 4 图例里写作 `R&D`；两者指同一列，本文按原文各自保留并加译注。图 3、图 4 图例中的 `Inc-v4ens4` 与表 I、表 II 列头的 `Inc-v3ens4` 亦为同一列，按原文保留。
- 表 I、表 II 的 `Average` 列按作者说明计算：DN121 为 9 个受害模型的均值，Inc-v3 与 Inc-v4 为除自身外的 8 个受害模型的均值；白盒格以「-」表示且不计入均值。
- 原文 §4.1 给出 `ϵ = 16`（未写 `/255`），§4.2 称在 NIPS 2017 竞赛使用的 ImageNet-compatible 数据集上进行，文中未报告方差或多随机种子结果。
