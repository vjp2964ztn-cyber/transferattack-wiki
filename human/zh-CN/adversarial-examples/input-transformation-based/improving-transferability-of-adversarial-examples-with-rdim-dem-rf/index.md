# 通过重缩放多样性输入、多样性集成与区域拟合提升对抗样本的迁移性

*Improving the Transferability of Adversarial Examples with Resized-Diverse-Inputs, Diversity-Ensemble and Region Fitting*

作者为 Junhua Zou、Zhisong Pan、Junyang Qiu、Xin Liu、Ting Rui、Wei Li（陆军工程大学，中国；江南计算技术研究所，中国）。归档 PDF 标注 arXiv:2112.06011v1 [cs.CV]（2021 年 12 月 11 日），ECCV 2020 录用，共 16 页，正文 5 节加参考文献。方法由三部分组成：重缩放多样性输入（RDIM）、多样性集成（DEM）与区域拟合（RF），三者与 TIM、MI-FGSM 组合成 RF-DE-TIM。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献编号；参考文献保留作者与原始书目信息。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [1. 引言](introduction.md) | 1 |
| [2. 相关工作](related-work.md) | 4 |
| [3. 方法](method.md) | 5 |
| [4. 实验](experiment.md) | 9 |
| [5. 结论](conclusion.md) | 14 |
| [参考文献](reference.md) | 15 |

> 译注：原 PDF 为双栏排版，Table 2–5 在机器抽取的英文原文块中行序错乱（双栏按行拼接）；译文表格按 PDF 第 12–14 页的实际排布重排，数字以 PDF 为准。论文正文漏报的两项超参（单尺度 RDIM 的多样性尺度 S1、DEM 的融合权重 ω_k）在译文中不补，仅在相应位置保留原文说法。
>
> 代码与数据：论文声明代码见 https://github.com/278287847/DEM 。
