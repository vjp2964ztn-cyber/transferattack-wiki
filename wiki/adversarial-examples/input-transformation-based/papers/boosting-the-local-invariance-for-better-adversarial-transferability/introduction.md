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
  at: '2026-12-03T12:30:15+00:00'
paper_title: Boosting the Local Invariance for Better Adversarial Transferability
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2503.06140
  title: Boosting the Local Invariance for Better Adversarial Transferability
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
I. INTRODUCTION
D
EEP Neural Networks (DNNs) [1]–[3] have achieved
substantial success across various deep learning tasks,
e.g., image recognition [4]–[6], image generation [7], [8], and
large language model [9], [10], etc. However, researchers have
shown that DNNs are vulnerable to adversarial examples [11],
[12], in which small, often imperceptible perturbations can
deceive the model into making incorrect predictions. This vul-
nerability poses a serious risk to real-world DNN-based appli-
cations, particularly in security-sensitive domains such as face
verification [13] and autonomous driving [14]. Consequently,
adversarial attacks [12], [15]–[18] and defenses [19]–[22] have
attracted extensive research interest. One of the intriguing
characteristics of adversarial examples is their transferability
across different models, where adversarial examples generated
on a surrogate model can deceive previously unseen victim
models [23], [24]. Unlike other attacks, transfer-based attacks
do not necessitate access to the information of victim models,
Corresponding Author: Xiaosen Wang.
Bohan Liu is with the School of Computer Science and Technology, Xidian
University, Xi’an 710126, China (e-mail: bhliuricardo@stu.xidian.edu.cn).
Xiaosen Wang is with the School of Computer Science and Technology,
Huazhong University of Science and Technology, Wuhan 430074, China (e-
mail: xswanghuster@gmail.com).
This article has supplementary downloadable material available at
http://ieeexplore.ieee.org, provided by the authors. The material includes
a PDF file containing additional experimental details and results. Contact
xswanghuster@gmail.com for further questions about this work.
Fig. 1: The impact of translation invariance of clean image
and adversarial perturbation. The translated clean image can
be correctly recognized by deep models (either CNNs or ViTs),
whereas the slightly translated adversarial perturbations cannot
consistently fool these models, and our LI-Boost enhanced
perturbation can induce them to make incorrect predictions.
making them a particularly practical and serious threat to real-
world DNN applications. Given these potential risks, extensive
research has been conducted to enhance the transferability of
adversarial attacks [25]–[29].
Existing transfer-based attacks can be broadly categorized
into five types [18]: 1) Gradient-based attacks [24]–[26],
which typically incorporate various momentum techniques
to stabilize the optimization process, thus improving con-
vergence. 2) Input transformation-based attacks [29]–[32],
which apply transformations to the input image to enhance
the diversity of gradients for more effective optimization.
3) Model-related attacks [27], [33], [34], which introduce
model-specific modifications during the forward or backward
propagation stages. 4) Advanced objective functions [28],
[35]–[37], which design novel objective functions using the
mid-layer features. 5) Ensemble attacks [23], [24], [38],
[39], which target multiple models simultaneously to increase
adversarial transferability. Notably, these approaches directly
optimize the perturbation w.r.t. the input image, without ac-
counting for the inherent relationship between the perturbation
and the input itself.
It is widely known that clean images are consistently and ac-
curately classified by various deep learning models and exhibit
arXiv:2503.06140v3  [cs.CV]  8 Oct 2026
IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY 2
robust translation invariance on the same model. As shown
in Fig. 1, however, we find that adversarial perturbations
exhibit significantly weaker translation invariance for the same
clean image and model. This observation is counterintuitive,
given the inherent similarity among the local regions of clean
images. We hypothesize and empirically validate that the
local invariance of adversarial perturbation w.r.t. the clean
image for a given model is positively correlated with its
adversarial transferability across different models. Building on
this insight, we introduce a novel and generalizable framework
to enhance the transferability of various transfer-based attacks.
Our contributions are summarized as follows:
1) We introduce the concept of local invariance for adver-
sarial perturbations and reveal the underlying relation-
ship between local invariance in the surrogate model and
adversarial transferability across different models, pro-
viding new insights to enhance adversarial transferability
across various models.
2) We propose a novel and general boosting approach
called LI-Boost to enhance adversarial transferability.
Specifically, at each iteration, LI-Boost optimizes the
adversarial perturbation using the gradient of adversarial
examples with several translated perturbations to en-
hance the local invariance.
3) Extensive experiments on the ImageNet dataset demon-
strate that LI-Boost can effectively boost various types
of transfer-based attacks on CNNs, ViTs, and defense
mechanisms, as well as applications on commercial
vision API systems, vision-language models, showing
its generality and superiority in various scenarios.
```

<!-- pdf-extraction:end -->
