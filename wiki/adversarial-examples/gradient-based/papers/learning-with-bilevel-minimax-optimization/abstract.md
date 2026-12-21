---
type: Gradient-based
title: Abstract
description: 摘要：BMAT 把迁移攻击重构成双层极小极大，耦合初始化、代理适配与梯度动态，称跨 30+ 受害模型超过 10+ 基线、mIoU 最多降 2 倍。

status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-21T07:23:46+00:00'
paper_title: Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2608.11815v1
  title: Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract. Transfer-basedadversarialattackscraftadversarialexamples
using surrogate models to mislead black-box victim models. Beyond per-
turbation generation, transferability is fundamentally governed by the
coupling of initialization, surrogate adaptation, and gradient dynam-
ics. We revisit this challenge from a Bilevel-Minimax perspective and
instantiate it in BMAT (Bilevel-Minimax Adversarial Transfer). The
bilevel formulation captures the dependency between initialization and
perturbation, while the inner minimax problem promotes surrogate ro-
bustness for cross-architecture generalization. Algorithmically, we design
an integrated bottom-up solver that combines a Soft Weight Modulator
and an Implicit Gradient Approximator for ternary coupling interaction.
We further provide theoretical insights into the optimization dynamics
of the proposed bilevel-minimax framework. Extensive experiments on
classification and segmentation benchmarks show that BMAT surpasses
10+ strong baselines across 30+ victim models, improving both intra-
and cross-architecture transfer, and yielding up to 2× mIoU reduction.
Code is available at https://github.com/callous-youth/BMAT.
Keywords: Transfer attacks · Bilevel-Minimax Optimization· Classifi-
cation · Semantic Segmentation
```

<!-- pdf-extraction:end -->
