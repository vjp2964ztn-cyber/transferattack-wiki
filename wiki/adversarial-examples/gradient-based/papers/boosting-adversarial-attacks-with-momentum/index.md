# Boosting Adversarial Attacks with Momentum

> 本层规则：[spec.md](spec.md)；未写明的条款继承上层。

CVPR 2018。给迭代攻击加动量项与 L1 归一化梯度，在 ε=16/255、T=10 下把四个代理模型的黑盒成功率均值抬到 I-FGSM 的 2.15–2.36 倍，白盒仍近 100%；集成后打 Inc-v3_ens4 达 40.3%。是全库「MI-FGSM 设定」的出处。

论文类型为 `Gradient-based`。章节条目标明 PDF 起始页，图表附件可单独查看。

## 目录

* [原文图表与附件](assets/index.md) - 单独查看论文图表与补充文件。

## 速览

* [论文速览](digest.md) - 先读这一页：主张、设定、关键数字、局限与待核。

## 原文

* [原始 PDF](paper.pdf) - 归档全文与原始图表。
* [PDF 提取清单](extraction.json) - 逐节页行范围和图表来源。
* [原文来源](<https://arxiv.org/abs/1710.06081v3>) - 核对公开版本和书目信息。

## 章节

* [Abstract](abstract.md) - PDF 第 1 页起。
* [Introduction](introduction.md) - PDF 第 1 页起。说明白盒效果与迁移性的取舍、无法查询目标模型时的研究问题，并展示原文 Figure 1。
* [Related Work](related-work.md) - PDF 第 2 页起。原文第 2 节 Backgrounds 回顾单步和迭代方法，以及对抗训练和集成对抗训练。
* [Method](method.md) - PDF 第 3 页起。读原文第 3 节的 MI-FGSM、集成与扩展，式 \(5\)–\(6\) 是与迭代基线比较的主要位置。
* [Experiment](experiment.md) - PDF 第 5 页起。查阅数据与模型设置、单模型基线和集成对照，并定位 Table 1–3 和竞赛结果。
* [Acknowledge](acknowledge.md) - PDF 第 8 页起。查阅作者致谢和资助来源，项目编号可在原文对应段落核对。
* [Conclusion](conclusion.md) - PDF 第 8 页起。查阅讨论和结论中的迁移解释、集成评估与留出模型表现，同时区分保留的阅读判断。
* [Reference](reference.md) - PDF 第 9 页起。从原文参考文献回查 FGSM、物理环境对抗样本和迁移性研究的条目编号。
* [Appendix](appendix.md) - PDF 第 10 页起。从 Tables 4–7 查阅 L2 约束和有目标设定下的补充评估。
