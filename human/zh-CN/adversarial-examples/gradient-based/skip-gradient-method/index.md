# 跳连很重要：用 ResNet 生成的对抗样本的可迁移性

*Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets*

作者为 Dongxian Wu、Yisen Wang、Shu-Tao Xia、James Bailey、Xingjun Ma（清华大学、上海交通大学、鹏城实验室、墨尔本大学）。原文作为会议论文（spotlight）发表于 ICLR 2020，来源为 arXiv:2002.05990v1（2020 年 2 月 14 日），全文 15 页（正文 1–10 页，参考文献 11–13 页，附录 13–15 页）。方法名为 SGM（Skip Gradient Method，跳梯度方法）。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号；公式采用 LaTeX 重写，参考文献保留英文书目信息。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/gradient-based/papers/skip-gradient-method/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [1. 引言](introduction.md) | 1 |
| [2. 相关工作](related-work.md) | 3 |
| [3. 提出的跳梯度攻击](method.md) | 4 |
| [4. 与现有迁移攻击的比较](experiment.md) | 5 |
| [5. 结论](conclusion.md) | 10 |
| [致谢](acknowledge.md) | 10 |
| [参考文献](reference.md) | 11 |
| [附录](appendix.md) | 13 |

> 译注：原文 ε=16、α=2 以像素值 0–255 为单位（即 16/255、2/255），译文保留原写法。表 1–11 数值照原文誊录。原文图 1–4 已裁切归档到 `assets/`，嵌入位图按页保留，译本以相对链接复用。原文正文与表格的个别数字有出入（如 §3.3 写 35.48%→65.38%，Table 1 实为 36.01%→65.48%），译文照录并在对应处加译注，不代为更正。
