# Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks

> 本层规则：[spec.md](spec.md)；未写明的条款继承上层。

ICLR 2020。NI-FGSM 用 Nesterov 前瞻取代普通动量，零额外反传（BP=10）；SIM 用 5 个缩小尺度副本把 BP 抬到 50。两者叠加后 Inc-v3 单代理打 Inc-v3_ens3 从 24.0 到 51.8，7 模型集成下六防御平均 90.3%（其中 RS 只有 71.4）。

论文类型为 `Gradient-based`。章节条目标明 PDF 起始页，图表附件可单独查看。

## 目录

* [原文图表与附件](assets/index.md) - 单独查看论文图表与补充文件。

## 速览

* [论文速览](digest.md) - 先读这一页：主张、设定、关键数字、局限与待核。

## 原文

* [原始 PDF](paper.pdf) - 归档全文与原始图表。
* [PDF 提取清单](extraction.json) - 逐节页行范围和图表来源。
* [原文来源](<https://arxiv.org/abs/1908.06281v5>) - 核对公开版本和书目信息。

## 章节

* [Abstract](abstract.md) - PDF 第 1 页起。
* [Introduction](introduction.md) - PDF 第 1 页起。将迁移性与优化泛化联系起来，列出 NI-FGSM、SIM 及与既有方法组合的贡献。
* [Related Work](related-work.md) - PDF 第 2 页起。原文第 2 节 Preliminaries。查阅无目标 ℓ∞ 约束、MI-FGSM 等攻击基线和两类防御。
* [Method](method.md) - PDF 第 4 页起。比较式（3）与式（6）–（8）的梯度求值位置，查阅式（9）的尺度副本目标和模型增强定义。
* [Experiment](experiment.md) - PDF 第 5 页起。查阅 ImageNet 评估设置、图 1–2 与表 1–4，包括 §4.6 的 NI-FGSM 与 MI-FGSM 迭代对照。
* [Acknowledge](acknowledge.md) - PDF 第 10 页起。定位论文的资助来源和项目编号。
* [Conclusion](conclusion.md) - PDF 第 9 页起。查阅作者对迁移性结果的总结，以及对尺度不变性成因提出的批归一化假设。
* [Reference](reference.md) - PDF 第 10 页起。按作者—年份回查 Nesterov 加速梯度、MI-FGSM、DIM、TIM 和防御基线的文献。
* [Appendix](appendix.md) - PDF 第 12 页起。附录 A 给出算法 2，附录 B 用图 3 展示 12 组正常图像与对应的对抗图像。
