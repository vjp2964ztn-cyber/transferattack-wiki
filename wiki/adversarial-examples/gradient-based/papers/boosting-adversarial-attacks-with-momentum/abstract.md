---
type: Gradient-based
title: Abstract
description: 作者在迭代式对抗样本方法中引入动量，并用单模型与集成评估研究其对跨模型迁移的影响。
status: draft
coverage: partial
tags:
- paper
paper_title: Boosting Adversarial Attacks with Momentum
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1710.06081v3
  title: Boosting Adversarial Attacks with Momentum
related:
- introduction.md
- /adversarial-examples/thoughts/notes/dim-confound.md
- method.md
- experiment.md
- conclusion.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

作者提出带动量的迭代方法，主张累积历史方向可以稳定更新并改善迁移。摘要还介绍了多模型集成，报告了对抗训练模型上的评估以及 NIPS 2017 竞赛结果。正文的单模型和集成对照见 [Experiment](experiment.md)。
