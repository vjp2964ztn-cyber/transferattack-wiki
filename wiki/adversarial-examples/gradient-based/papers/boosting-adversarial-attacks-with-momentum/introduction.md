---
type: Gradient-based
title: Introduction
description: 说明白盒效果与迁移性的取舍、无法查询目标模型时的研究问题，并展示原文 Figure 1。
status: draft
coverage: partial
tags:
- paper
paper_title: Boosting Adversarial Attacks with Momentum
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1710.06081v3
  title: Boosting Adversarial Attacks with Momentum
related:
- abstract.md
- related-work.md
- method.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

引言从样本迁移到其他模型的现象切入，说明先前单步与迭代方法在白盒效果和迁移性之间的取舍。本文关注评测过程中无法访问目标模型参数或查询结果的设定。作者把迭代中保留历史方向与多模型评估列为主要贡献。

![Figure 1，原始 PDF 第 1 页](assets/fig1.png)
