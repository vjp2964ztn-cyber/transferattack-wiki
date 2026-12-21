---
type: Gradient-based
title: Introduction
description: 引言：提出迁移性源于初始化扰动、对抗扰动与代理参数的三元耦合，现有方法只孤立优化单一因素；图 1 给出损失景观与分类/分割增益。

status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-21T07:23:46+00:00'
paper_title: Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2608.11815v1
  title: Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
1 Introduction
Adversarial attacks [2,26,34,50,83] craft imperceptible perturbations to mislead
deep neural networks, posing serious threats to real-world vision systems [1,5,24,
64]. Among these, transfer-based adversarial attacks are particularly concerning
as they generate Adversarial Examples (AEs) against surrogate models that can
transfer to unknown victim models without query access [12,72,80]. This black-
box characteristic makes transfer attacks both highly practical and challenging
to defend against [28,35,37,58].
⋆ Corresponding author.
arXiv:2608.11815v1  [cs.LG]  12 Aug 2026
2 Y. Liu et al.
ADE20K Dataset, mIoU Cityscapes Dataset, mIoU↓ ↓
L(u+x⃗ι+y⃗o)
Adversarial Loss Landscape
ImageNet Dataset, Average ASR↑
Clean
Image VTA BMAT
SharperFlatterNo Perturbation
Fig.1: Landscape (Top Left): We visualize the loss L(u + xι + yo) along sign-
gradient direction ι and random direction o, centered at the original image u. Com-
pared with VTA, BMAT reaches a higher loss region with stronger cross-model transfer
behavior. Classification (Bottom Left): BMAT achieves a 26.2% ASR gain on Im-
ageNet [65] across 10 victims with 16 base attackers. Segmentation (Right): BMAT
reduces mIoU by 46.4% on ADE20K [90] and 43.7% on Cityscapes [11].
Prior methods have explored transferability from several perspectives, such
as surrogate structure modifications [32,61,75,79], input transformation tech-
niques [43,53,80], and momentum-based strategies [12,41]. Some ensemble-based
methods [3,37] enhance transferability by leveraging ensemble gradients from
multiple surrogate models. Other studies [54,56,71] also explore transferability
by employing stronger surrogate models, often at the cost of additional training
and task-specific loss designs. Several efforts [15,17] have explored the role of ini-
tialization through customized schemes, typically combining data augmentation
and surrogate ensembles in a hand-crafted manner. However, most approaches
still optimize isolated factors such as perturbation design or surrogate structure,
while treating other variables as fixed or heuristic. This fragmented treatment
fails to capture the interaction dynamics among initialization, perturbation, and
surrogate adaptation, limiting both transferability and optimization efficiency.
We posit that transferability fundamentally arises from the ternary coupling
interaction among: the initialization perturbation (IP), which seeds the
attack trajectory and determines the explored perturbation regions; the ad-
versarial perturbation, which exploits model-specific vulnerabilities; and the
surrogate parameter, which shapes the gradient landscape. When these vari-
ables are tuned independently, the attack dynamics often degenerate into a
standard white-box procedure on the surrogate, overfitting surrogate-specific
artifacts rather than promoting cross-model transfer. Existing methods largely
adopt factor-wise and heuristic designs, resulting in fragmented optimization
dynamics. This decoupled paradigm leads to two key limitations: (i) misaligned
optimization dynamics, where separately tuned variables fail to produce coher-
ent cross-model transfer behavior; and (ii) the absence of a unified optimization
formulation to systematically capture and coordinate these interdependent fac-
tors. These observations prompt a fundamental question: How can we develop
Bilevel-Minimax Adversarial Transfer 3
a unified optimization framework that explicitly models and jointly coordinates
```

## 原文图表

![page-02-image-01.png · PDF 第 2 页](assets/page-02-image-01.png)
![page-02-image-04.png · PDF 第 2 页](assets/page-02-image-04.png)
![page-02-image-05.png · PDF 第 2 页](assets/page-02-image-05.png)

<!-- pdf-extraction:end -->
