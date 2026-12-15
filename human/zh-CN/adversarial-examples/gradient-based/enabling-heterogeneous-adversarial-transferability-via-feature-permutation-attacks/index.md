# 用特征置换攻击实现异质架构间的对抗迁移性

*Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks*

作者 Tianrui Wu、Tao Luo，通讯作者为 Tao Luo。原文为 PAKDD 2025 录用版（Advances in Knowledge Discovery and Data Mining），arXiv:2503.20310v1 [cs.CV]，2025 年 3 月 26 日，共 12 页。方法缩写为 **FPA**（Feature Permutation Attack）；两个变体 FPA-R 与 FPA-N 分别指随机置换与邻域置换，超参与插入位置都不同，引用结果时不可互换。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献编号，参考文献保留作者与原始书目信息。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/gradient-based/papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [1 引言](introduction.md) | 1 |
| [2 相关工作](related-work.md) | 3 |
| [3 方法](method.md) | 3 |
| [4 实验](experiment.md) | 6 |
| [5 结论](conclusion.md) | 10 |
| [参考文献](reference.md) | 10 |

## 读图提示

图 1 是 PDF 第 2 页的嵌入位图 `page-02-image-01.png`，三组柱状图的六个数值与表 1 中 DenseNet121、Mixer-B、ViT-B 三列完全一致，它是表 1 的复刻而非独立的动机实验。图 2 的 (a)(b) 分别是第 5 页的 `page-05-image-01.png` 与 `page-05-image-02.png`，两幅共用同一个 4×4 输入网格，只表达置换方式，画的是全部 16 格都参与置换的极端情形（相当于 p=1），不能据图反推默认的 p 与 γ。图 3 是同一页的六张嵌入位图，按 `03/04/05`、`06/07/08` 两行排列，每行依次为 `Original → FP-R → FP-N`；正文说明这组图是在 ResNet-50 第 2 个卷积层前取的，而 FPA-R 的默认位置是第 5 个卷积块后。图 4 的消融曲线在 PDF 第 9 页，只有嵌入文本层的坐标轴刻度，归档未单独切图，读数须回原页。

**译本口径提示**：表 1 与表 2 最后一列 Average 与同一行 14 个数字的算术平均有多处不符，正文引用的 45.59%、37.70%、8.06% 都取自该列。译本照译原文数值，并在实验章加译注说明复算结果。
