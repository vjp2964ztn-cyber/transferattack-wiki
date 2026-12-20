# 基于积分梯度的可迁移对抗攻击

*Transferable Adversarial Attack based on Integrated Gradients*

作者为 Yi Huang、Adams Wai-Kin Kong（南洋理工大学计算机科学与工程学院）。原文作为会议论文发表于 ICLR 2022，来源为 arXiv:2205.13152v1（2022 年 5 月 26 日），全文 26 页（正文 1–10 页，附录 14–26 页，参考文献 10–13 页）。方法名为 TAIG（Transferable Attack based on Integrated Gradients），含 TAIG-S（直线路径）与 TAIG-R（随机分段线性路径）两版。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号；公式采用 LaTeX 重写，参考文献保留英文书目信息。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [1. 引言](introduction.md) | 1 |
| [2. 相关工作](related-work.md) | 2 |
| [3. 预备知识与 TAIG](method.md) | 3 |
| [4. 实验结果](experiment.md) | 6 |
| [5. 结论](conclusion.md) | 9 |
| [致谢与伦理声明](acknowledge.md) | 10 |
| [参考文献](reference.md) | 10 |
| [附录](appendix.md) | 14 |

> 译注：原文 ε=0.03/0.05/0.1 为归一化尺度、未标「/255」，译文保留原写法；附录另报 4/255、8/255、16/255 是另一口径。表 1–4 与附录表 5–19 数值照原文誊录。原文图 1–3 已裁切归档到 `assets/`，嵌入位图按页保留，译本以相对链接复用。
