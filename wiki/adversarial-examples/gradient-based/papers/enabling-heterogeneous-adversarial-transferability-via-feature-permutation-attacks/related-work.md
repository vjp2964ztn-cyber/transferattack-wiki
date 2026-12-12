---
type: Gradient-based
title: Related Work
description: 把 CNN 上的迁移攻击分四类（优化、注意力、输入变换、集成），把 ViT 上的迁移攻击单列一节（PNA/PatchOut、SAPR、TGR、ATA、MIG），没有涉及跨架构迁移。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-12T13:35:52+00:00'
paper_title: Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks
section: related-work
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
2 Related Work
2.1 Transfer-based Attacks on CNNs
AEs and their transferability were first identified in CNNs [24]. Since then, various
strategies have been developed to enhance their transferability, which can be catego-
rized into the following. (i) Optimization-based methods focus on identifying gradient
directions that optimize transferability. For instance, the Momentum Iterative Method
(MIM) [4] incorporates a momentum term for stability, while [20,33] targets AEs in re-
gions with uniformly low loss. (ii) Attention-based approaches modify critical features
within attention maps, leveraging similarities across different networks. The Attention-
guided Transfer Attack (ATA) [35] derives attention maps from objective function gra-
dients, seeking AEs that maximize differences between their attention maps and those
of benign samples. Related methods include the Attack on Attention (AoA) [3] and
Activation Attack (AA) [12]. (iii) Input transformation methods smooth gradients by
averaging gradients from multiple nearby data points. Notable examples are the Diverse
Inputs Method (DIM) [36] and Translation-invariant Attack (TIM) [6]. (iv) Ensemble
methods utilize ensembles of surrogate models, operating under the assumption that if
an AE can attack multiple models, it will likely transfer to others as well. Techniques
like [8,34] improve transferability through fine-tuning of pretrained surrogate models.
2.2 Transfer-based Attacks on ViTs
Compared to CNNs, transferring AEs between Vision Transformers (ViTs) has been
less explored. Recent work [19] dissects a ViT into an ensemble of networks to find
multiple discriminative pathways, utilizing class-specific information at each block. [30]
introduces a dual attack framework, PNA and PatchOut, tailored for ViTs that signif-
icantly enhances transferability. [39] presents the Self-Attention Patches Restructure
(SAPR), which restructures embedded patches to create diverse connections and main-
tainregionsofinterest.TheTokenGradientRegularization(TGR)methodproposedby
[38] reduces gradient variance in internal ViT blocks. [29] introduces the Architecture-
oriented Transferable Attacking (ATA) framework, which generates transferable AEs
by activating uncertain attention and perturbing sensitive embeddings. Additionally,
the Momentum Integrated Gradients (MIG) attack [18] demonstrates improved trans-
ferability across different architectures, outperforming existing methods.
```

<!-- pdf-extraction:end -->
