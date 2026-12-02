---
type: Gradient-based
title: Conclusion
description: 定位 §5 Discussion 和 §6 Conclusion，并保留旧阅读判断。
status: draft
coverage: partial
tags:
- paper
paper_title: Boosting Adversarial Attacks with Momentum
section: conclusion
resource: paper.pdf#page=8
sources:
- id: pdf
  resource: paper.pdf#page=8
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1710.06081v3
  title: Boosting Adversarial Attacks with Momentum
related:
- acknowledge.md
- reference.md
- abstract.md
- experiment.md
- ../../../research/notes/dim-confound.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=8)

§5 用训练与泛化的类比解释迁移。§6 概括了动量迭代、模型集成与留出模型评估的发现。作者报告的结果对应本文模型、数据与实验设置，见 [Experiment](experiment.md)。

## 旧阅读笔记中的判断

以下是原示例页的阅读判断，待用原文和独立证据核对。

- **说服我的**：把"迁移率下降"归因到梯度抖动，再用动量去治，这个因果链是干净的，而且消融对（I-FGSM vs MI-FGSM）只差一个变量。
- **没说服我的**：μ=1.0 意味着历史梯度完全不衰减。这在 T=10 时没问题，但论文没有解释 T 更大时为什么不会因惯性过强而失效。直觉上应该存在一个随 T 变化的最优 μ。
- **如果这个方法被高估**：最可能的原因是早期实验里 I-FGSM 的基线参数没调好，导致增益被放大。这需要在本仓库统一参数下重测才能排除。
