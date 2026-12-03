---
type: Advanced objective
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Disrupting Semantic and Abstract Features for Better Adversarial Transferability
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
RPA, NAA, and our SAFER.
1 INTRODUCTION
Deep neural networks (DNNs) have achieved great performance in
various computer vision tasks, such as image classification [15, 31,
33], objective detection [10, 14, 29], and autonomous driving [52,
53, 59]. However, recent works have shown that DNNs are vulner-
able to adversarial examples [11, 34], in which applying human-
imperceptible perturbations on clean input can cause misclassifica-
tion. Furthermore, adversarial examples exhibit a compelling prop-
erty known as transferability [5, 22], whereby adversarial inputs
crafted for a surrogate model are also capable of misleading other,
independently trained victim models. This phenomenon signifi-
cantly heightens the practicality of adversarial attacks in real-world
settings, as it enables adversaries to compromise target models with-
out requiring explicit knowledge of their internal architecture or
parameters, thereby posing substantial security threats.
Though several existing attack methods [19, 27] have shown
impressive attack performance in the white-box setting, their ef-
fectiveness notably diminishes in the black-box scenarios, partic-
ularly against models equipped with advanced defenses [20, 37].
Recently, numerous methods have been proposed to improve ad-
versarial transferability, such as introducing momentum into gra-
dient iterations [5, 9, 22, 44, 46], adopting various input transfor-
mations [43, 45, 48, 56], and integrating multiple models for at-
tacks [1, 23]. However, there is still a distinct gap between the
performance of white-box and transfer-based black-box attacks.
Besides, there has been an increasing interest in feature-level
attacks [49, 62, 63]. These methods perturb the intermediate-level
features based on the feature importance weight matrix to disrupt
crucial object-aware features that predominantly influence model
decisions for more transferable adversarial examples. The feature
importance weight matrix is an aggregated gradient, which is ob-
tained by calculating the average gradient w.r.t. the intermediate-
level features of transformed images. We notice that transforma-
tions in those methods primarily modify the semantic information
in the image space by masking or scaling to obtain the weight matrix.
arXiv:2507.16052v1  [cs.CV]  21 Jul 2025
MM ’25, October 27–31, 2025, Dublin, Ireland Luo et al.
From the frequency-domain perspective, most of the critical seman-
tic information is located in the low-frequency domain [12, 40]. On
the other hand, several studies [41, 50, 58] find that CNNs tend to fo-
cus more on high-frequency components, which pertain to abstract
information such as image textures and edges. Such inconsistency
among the attackers and models might limit the adversarial transfer-
ability, which inspires us to explore jointly disrupting the semantic
and abstract features to further boost adversarial transferability.
Based on the above analysis, we hypothesize and empirically sub-
stantiate that manipulating high-frequency information to generate
the weight matrix is also beneficial for improving transferability.
Based on this finding, we propose a balanced attack called Seman-
tic and Abstract FEatures disRuption (SAFER). Specifically, SAFER
transforms the images into the frequency domain to conduct Self-
Mix process, where the frequency spectrum is mixed in a certain
ratio with its randomly center-rotated one. Since the low-frequency
components occupy less portion in the frequency domain, this may
result in suboptimal perturbation of semantic features. To mitigate
this, SAFER randomly mixes the image blocks from other categories
to the original image prior to the Self-Mix process, thereby further
distorting the original semantic content. These dual transforma-
tions aim to strike a balance in emphasizing both semantic and
abstract features when identifying crucial features. Subsequently,
the weight matrix is calculated using the transformed images to
establish a new objective function to highlight the crucial features
for attacks to achieve better transferability. As in Fig. 1, compared
with existing feature-level attacks, SAFER breaks the semantic fea-
tures locally and abstract features uniformly yet unnoticeably. This
helps identify more significant features for boosting adversarial
transferability. Our contributions are summarized as follows:
• We postulate and empirically validate that disrupting high-
frequency components is beneficial for enhancing adversar-
ial transferability.
• Based on this finding, we propose SAFER to disrupt both
semantic and abstract features, overcoming the drawbacks
of existing methods and enhancing the transferability of
crafted adversarial examples.
• Extensive experiments on the ImageNet dataset demonstrate
that SAFER can enhance transferability against both nor-
mally trained, adversarially trained, and defense models. Our
approach outperforms the baseline methods, highlighting
```

<!-- pdf-extraction:end -->
