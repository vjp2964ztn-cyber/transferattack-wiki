---
type: Gradient-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-09T13:09:46+00:00'
paper_title: Improving Adversarial Transferability with Local Perturbation Augmentation
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2. Related Work
2.1. Gradient-based Attack
The transfer phenomenon of adversarial examples was first
confirmed by FGSM [14], which utilizes a single-step per-
turbation along the direction that maximizes the loss func-
tion. Its iterative version, I-FGSM [19], significantly en-
hances white-box attack capability. However, by greedily
iterating toward the direction that maximizes the loss func-
tion, it falls into the local optimum of the surrogate model,
resulting in lower transferability. Subsequent work revealed
the similarity between model training and optimizing adver-
sarial examples. MI-FGSM [7] introduced momentum from
model training to stabilize the perturbation update direction,
and momentum has since become a fundamental compo-
nent of a series of existing methods. NI-FGSM [22] further
improves the transferability of adversarial examples by in-
corporating Nesterov’s accelerated gradient. VMI-FGSM
[39] reduces gradient variance, while GRA [52] utilizes the
gradients of neighboring sample points to correct the cur-
rent update direction and employs a decay indicator to re-
duce step size, further stabilizing the update direction. PGN
[13] seeks flatter local optima, effectively enhancing trans-
ferability. ANDA [10] leverages the asymptotic normality
property of stochastic gradient ascent to characterize pertur-
bations sampled from a learned distribution. MIG [26] uses
integrated gradients to steer the generation of adversarial
perturbations. MuMoDIG [30] improves on MIG by refin-
ing the integration path through multiplicity, monotonicity,
and diversity, significantly boosting adversarial transferabil-
ity.
2.2. Input Transformation-based Attack
Similar to data augmentation in model training, transform-
ing inputs during adversarial optimization has proven to
be an effective strategy. In the process of generating ad-
versarial examples, DIM [46] utilizes random resizing and
padding on the input to obtain gradients for the update. TIM
[8] leverages CNNs’ translation invariance by convolving
image gradients with predefined kernels to simulate trans-
lated gradients. SIM [22] computes the average of gradients
obtained by scaling the input image to multiple different
scales. Differing from spatial domain transformations, SSA
[25] transforms images in the frequency domain. Admix
[40] blends the original input with randomly sampled im-
ages to generate adversarial examples. SIA [41] enhances
adversarial transferability by dividing an image into local
20640
blocks and applying random transformations to each block
independently.
2.3. Others
Model-related methods enhance adversarial transferability
by altering network architecture or computation. LinBP
[15] improves transferability by omitting ReLU layers dur-
ing backpropagation to increase CNNs’ linearity, while
BPA [45] modifies backward computations to address gra-
dient truncation. SGM [43] emphasizes gradients from skip
connections. For ensemble attacks, Ghost [20] uses ghost
networks and longitudinal ensembles for gradient diversity
with low overhead, and SVRE [48] reduces gradient vari-
ance for better ensemble direction. Methods like ATA [44],
FIA [42], and MFAA [51] redesign loss functions based on
intermediate model layers.
```

<!-- pdf-extraction:end -->
