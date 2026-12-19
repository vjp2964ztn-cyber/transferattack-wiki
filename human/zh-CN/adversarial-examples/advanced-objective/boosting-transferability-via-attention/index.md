# 通过注意力提升对抗样本的迁移性（ATA）

*Boosting the Transferability of Adversarial Samples via Attention*

作者为 Weibin Wu、Yuxin Su（通讯作者）、Xixian Chen、Shenglin Zhao、Irwin King、Michael R. Lyu、Yu-Wing Tai，单位为香港中文大学计算机科学与工程系与腾讯。发表于 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2020，论文页码 1161–1169。本译本依据归档 PDF（共 10 页）生成。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号和参考文献编号。[原始 PDF](../../../../../wiki/adversarial-examples/advanced-objective/papers/boosting-transferability-via-attention/paper.pdf)

方法缩写为 **ATA**（Attention-guided Transfer Attack，注意力引导迁移攻击）。论文中「特征」特指深度网络中间层抽取的隐含表示，不是原始图像像素；这一约定见引言脚注。

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [1. 引言](introduction.md) | 1 |
| [2. 相关工作](related-work.md) | 2 |
| [3. 预备知识](method.md) | 3 |
| [4. 方法](method.md) | 4 |
| [5. 实验](experiment.md) | 5 |
| [6. 结论](conclusion.md) | 8 |
| [致谢](acknowledge.md) | 8 |
| [参考文献](reference.md) | 9 |

> 译注：归档时合法的章节名不含「预备知识」，`3. Preliminaries` 与 `4. Method` 合并收录在[方法](method.md)一页，该页从第 3 页起。

## 读图提示

图 1 的热力图与图 3 的两张猫图在 PDF 中同时以嵌入位图和裁切图两种形式归档，正文引用裁切图；图 2 的流程图同理，其内部的卡通图标另存为位图。图 4 的 λ 曲线只在 PDF 图中，文本层无逐点数值，曲线须回原页查看。
