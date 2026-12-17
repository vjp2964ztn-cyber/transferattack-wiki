# 通过路径增强方法提升对抗样本的迁移性

*Improving the Transferability of Adversarial Samples by Path-Augmented Method*

作者为 Jianping Zhang、Jen-tse Huang、Wenxuan Wang、Yichen Li、Weibin Wu（通讯）、Xiaosen Wang、Yuxin Su、Michael R. Lyu（香港中文大学、中山大学、华为诺亚方舟实验室北京）。归档 PDF 标注 arXiv:2303.15735v1 [cs.CV]（2023 年 3 月 28 日），共 11 页，正文 5 节加参考文献与附录。方法名为 PAM（Path-Augmented Method）：从 27 条纯色基线增强路径中贪心取 top-n，并用轻量语义预测器（SP）输出路径语义比例以截短路径，避免增强出与目标语义不一致的图像；SIM 与 Admix 是它的特例。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献编号；参考文献保留作者与原始书目信息。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/input-transformation-based/papers/path-augmented-method-pam/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [1. 引言](introduction.md) | 1 |
| [2. 相关工作](related-work.md) | 3 |
| [3. 方法](method.md) | 3 |
| [4. 实验](experiment.md) | 6 |
| [5. 结论](conclusion.md) | 8 |
| [致谢](acknowledge.md) | 8 |
| [参考文献](reference.md) | 9 |
| [附录 A：PAM 算法](appendix.md) | 11 |

> 译注：Table 4（语义预测器消融）与 Figure 3（增强图像可视化）在原 PDF 中因双栏排版浮于结论文字之间，机器按页切分落入 [结论](conclusion.md) 章。为便于阅读，译本在[实验](experiment.md)章的消融小节引用图 3 并给出 Table 4 的数字，结论章保留原文顺序。
