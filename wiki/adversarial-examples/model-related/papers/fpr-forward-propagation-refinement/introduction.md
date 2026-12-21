---
type: Model-related
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving Adversarial Transferability on Vision Transformers via Forward Propagation Refinement
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2503.15404v1
  title: Improving Adversarial Transferability on Vision Transformers via Forward Propagation Refinement
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
1. Introduction
Deep neural networks (DNNs) [8, 33, 41] demonstrate re-
markable performance across diverse domains, with Vi-
sion Transformers (ViTs) [5, 9, 28] excelling particularly
in computer visualization. However, ViTs are also shown
to be vulnerable to adversarial examples [20, 21], which are
*Corresponding author
Attention Block MLP Block Loss......Input
BackwardPrevious Methods
Our FPR
Explicitly Refine
Gradients
Attention Block MLP Block Loss......Input
Backward
Implicitly Refine
Gradients
Explicitly Refine Attention Maps and Token Embeddings
Forward
Ignore Forward Propagation
Figure 1. Our Forward Propagation Refinement (FPR) vs. previ-
ous methods which only refine the backward propagation.
optimized by adding subtle perturbations [23, 46] into clean
images [6, 44, 47].
A key property of adversarial examples that causes prac-
tical security concerns is their transferability, i.e., they can
be optimized on a (seen) surrogate model and then directly
transfer their effects to (unseen) target models [4, 40]. Com-
pared to other transfer approaches that focus on loss design,
optimization algorithm or data augmentation [22, 24, 34],
surrogate refinement [15, 35, 39] explores the intrinsic rela-
tionship between the model itself and adversarial transfer-
ability, offering a unique perspective.
However, existing surrogate refinements on ViTs [38,
45] are limited to refining the backward propagation, i.e.,
only modifying the gradient information. To address the
above limitation, in this work, we explore the potential
of Forward Propagation Refinement (FPR), i.e., modify-
ing features during forward propagation. Our FPR not
only provides a new perspective of surrogate refinement
but also potentially benefits the refinement during the sub-
arXiv:2503.15404v1  [cs.CV]  19 Mar 2025
sequent backward propagation (see our discussion in Sec-
tion 3.2). Specifically, FPR comprises two parts that refine
two key components of ViTs respectively: attention maps
and output token embeddings. Figure 1 highlights the dif-
ference between our forward-based method and the previ-
ous backward-based methods.
For attention maps, we identify that certain attention
maps in ViTs are redundant and can deteriorate transferabil-
ity. Rather than simply dropping redundant attention maps,
which recklessly removes all information, we propose At-
tention Map Diversification (AMD), which moderately di-
versifies the attention maps based on random weighting.
The introduced randomness on attention maps acts as a sim-
ulation of unknown models, thereby mitigating the overfit-
ting to the surrogate model. Although AMD only modifies
the forward propagation, we find that it can potentially in-
duce the vanishing of certain gradients flowing through the
attention maps during backward propagation, further allevi-
ating overfitting [38].
For output token embeddings, we posit that adversarial
examples during generation are highly likely to be near the
local optima, resulting in the surrogate model’s embeddings
containing erroneous information. Consequently, inspired
by the momentum distillation technology when training the
vision-language pretraining model [13], we propose Mo-
mentum Token Embedding (MTE), to stabilize the updates
of token embeddings in each iteration by accumulating his-
torical token embedding information.
In sum, we make the following main contributions:
• We explore the refinement of ViT surrogate models from
the perspective of forward propagation, particularly mod-
ifying the attention maps and output token embeddings.
• We propose Attention Map Diversification (AMD) to
moderately avoid attention redundancy, which also in-
duces beneficial gradient vanishing during the subsequent
backward propagation, altogether mitigating the overfit-
ting to the surrogate model.
• We propose Momentum Token Embedding (MTE) to sta-
bilize the updates of token embeddings by accumulating
historical information, during the generation of adversar-
ial examples on ViTs.
• Extensive experiments validate that our Forward Propaga-
tion Refinement (FPR), comprising AMD and MTE, out-
performs the current best (backward) refinement method
by up to an average of 7.0% against 13 ViTs and CNNs
with or without defenses.
```

<!-- pdf-extraction:end -->
