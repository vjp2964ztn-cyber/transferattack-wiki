---
type: Gradient-based
title: Method
description: 读原文第 3 节的 MI-FGSM、集成与扩展，式 (5)–(6) 是与迭代基线比较的主要位置。
status: draft
coverage: partial
tags:
- paper
paper_title: Boosting Adversarial Attacks with Momentum
section: method
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1710.06081v3
  title: Boosting Adversarial Attacks with Momentum
related:
- related-work.md
- experiment.md
- appendix.md
---

# Method

[查看原始 PDF](paper.pdf#page=3)

原文 §3.1 给出 MI-FGSM 与迭代基线的差异，以历史方向和归一化作为核心描述，公式见式 (5)–(6)。§3.2 讨论多模型组合；§3.3 列出其他范数及目标设定下的扩展。

## 旧笔记中的实现待核项

原笔记列出了初始动量、归一化范数和默认衰减的核对项。实现路径和版本仍待核实，见[代码地图](../../../thoughts/codebase-map.md)。
