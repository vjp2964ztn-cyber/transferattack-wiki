---
type: Model-related
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving Adversarial Transferability on Vision Transformers via Forward Propagation Refinement
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2503.15404v1
  title: Improving Adversarial Transferability on Vision Transformers via Forward Propagation Refinement
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
Vision Transformers (ViTs) have been widely applied
in various computer vision and vision-language tasks. To
gain insights into their robustness in practical scenarios,
transferable adversarial examples on ViTs have been ex-
tensively studied. A typical approach to improving adver-
sarial transferability is by refining the surrogate model.
However, existing work on ViTs has restricted their surro-
gate refinement to backward propagation. In this work, we
instead focus on Forward Propagation Refinement (FPR)
and specifically refine two key modules of ViTs: attention
maps and token embeddings. For attention maps, we pro-
pose Attention Map Diversification (AMD), which diversi-
fies certain attention maps and also implicitly imposes ben-
eficial gradient vanishing during backward propagation.
For token embeddings, we propose Momentum Token Em-
bedding (MTE), which accumulates historical token embed-
dings to stabilize the forward updates in both the Atten-
tion and MLP blocks. We conduct extensive experiments
with adversarial examples transferred from ViTs to vari-
ous CNNs and ViTs, demonstrating that our FPR outper-
forms the current best (backward) surrogate refinement by
up to 7.0% on average. We also validate its superiority
against popular defenses and its compatibility with other
transfer methods. Codes and appendix are available at
https://github.com/RYC-98/FPR.
```

<!-- pdf-extraction:end -->
