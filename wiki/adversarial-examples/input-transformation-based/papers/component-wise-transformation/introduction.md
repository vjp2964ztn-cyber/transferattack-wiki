---
type: Input transformation-based
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T06:05:51+00:00'
paper_title: Enhancing Adversarial Transferability via Component-Wise Transformation
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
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
With the rapid development of deep learning, artificial in-
telligence has achieved significant progress in computer vi-
sion, finding widespread applications in tasks such as image
classification [12, 14], object detection [30, 31], and seman-
tic segmentation [23, 32]. However, the adversarial vulner-
ability of deep learning models has gradually surfaced as a
critical issue, limiting their deployment in real-world sce-
narios. Research shows that carefully crafted adversarial
examples—created by adding imperceptible perturbations
to normal input data—can cause deep learning models to
make erroneous predictions [10, 11, 37]. This phenomenon
*This work was done while Hangyu Liu was an intern at Westlake Mi-
lab.
†Corresponding author.
Figure 1. There shows our CWT process for image transforma-
tion. The heatmaps generated on ResNet-18. Our method success-
fully enables a single surrogate model to focus on different regions
of an object.
not only affects model performance on standard test datasets
but poses severe risks in high-stakes applications [6, 36, 53]
such as autonomous driving and medical diagnostics.
In black-box scenarios, attackers lack access to the de-
tails of the target models and can only rely on a lim-
ited number of surrogate models to craft adversarial exam-
ples. Therefore, a critical challenge is transferability, which
refers to the ability of adversarial examples generated on
surrogate models to deceive other target models, even when
the target models have different architectures or are trained
on different datasets [41, 50].
To improve adversarial transferability, researchers have
proposed a variety of methods for generating adversar-
ial examples. Gradient-based methods [4, 8, 10, 17, 20]
leverage the gradient information of models to craft ad-
versarial examples with high computational efficiency and
serve as the foundation for many other approaches. How-
ever, they generally suffer from poor transferability, partic-
ularly across models with different architectures. Model-
related methods [24, 47, 48] exploit internal model features,
such as skip connections or backpropagation, to gener-
ate architecture-specific adversarial examples. While these
methods perform well for specific architectures, they of-
ten overfit and lack generalizability. Ensemble-based [1,
18, 21, 52] and generation-based [33] methods aggregate
the outputs of multiple models or use generative mod-
arXiv:2501.11901v2  [cs.CV]  30 Mar 2025
Figure 2. The heatmaps generated on ResNet-18 of raw image and
its transformed images by DIM, SIM, Adimx, MaskBlock, US-
MM, BSR, and our proposed CWT. Notably, CWT successfully
shifts the surrogate model’s attention toward the central region of
the object.
els like GANs to directly generate adversarial examples.
While these approaches can improve transferability, they
are constrained by high computational costs. In contrast,
input transformation-based methods [20, 50, 50, 54] en-
hance cross-model transferability through enriching adver-
sarial example diversity with operations such as cropping,
scaling, and rotation. These methods are computationally
efficient and do not require access to model parameters,
making them particularly suitable for black-box attack sce-
narios.
However, existing input transformation-based methods
still face critical challenges. As illustrated in Figure 2, some
approaches fail to effectively alter the model’s attention, re-
sulting in an attention distribution that remains consistent
with the original image. In contrast, others misdirect atten-
tion to irrelevant regions of the object, deviating from the
areas of interest in the original image.
To address these issues, we propose a novel method
called Component-Wise Transformation (CWT), which en-
hances the transferability of adversarial examples by en-
couraging models to focus on diverse regions of the object
in the original image. Specifically, CWT applies block-wise
transformations that interpolate and selectively rotate im-
age patches while preserving essential semantic informa-
tion. By introducing these localized transformations, our
method generates adversarial examples with enriched atten-
tion distributions that generalize effectively across different
model architectures.
Our contributions can be summarized as follows:
1. We introduce a novel perspective on addressing the chal-
lenge of untargeted adversarial transferability. Instead of
broadly enriching input images, our approach focuses on
generating transformed images that enable a single sur-
rogate model to attend to different regions of the object
across various transformed images.
2. We propose CWT, an innovative method combining in-
terpolation and selective rotation to enhance adversarial
transferability by diversifying attention distributions.
3. Our method achieves state-of-the-art results on the Im-
ageNet dataset, demonstrating superior attack success
rates and lower standard deviations compared to exist-
ing approaches.
```

<!-- pdf-extraction:end -->
