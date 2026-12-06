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
  at: '2026-12-06T11:15:39+00:00'
paper_title: Boosting Adversarial Transferability by Block Shuffle and Rotation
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
Deep neural networks (DNNs) have established superior
performance in many tasks, such as image classifica-
tion [12, 13], segmentation [21], object detection [26, 27],
face recognition [39], among others. Despite their achieve-
ments, DNNs have been observed to exhibit significant vul-
nerability to adversarial examples [8, 34, 41], which closely
resemble legitimate examples, yet can deliberately mis-
guide deep learning models to produce unreasonable pre-
*Corresponding author. Email: xiaosen@hust.edu.cn
Raw Image
 Shuffled Image
 Reshuffled Image
Figure 1. The attention heatmaps of the raw images, shuffled im-
ages, and reshuffled heatmaps on the shuffled image generated on
Inception-v3 model using Grad-CAM.
dictions. The existence of such vulnerabilities gives rise to
serious concerns, particularly in security-sensitive applica-
tions, such as autonomous driving [5], face verification [30].
Adversarial attacks can generally be categorized into two
types: white-box attacks and black-box attacks. White-box
attacks involve having complete access to the target model’s
architecture and parameters. In contrast, black-box attacks
only have limited information about the target model, which
makes them more applicable for real-world applications.
In the white-box setting, some studies employ the gradi-
ent with respect to the input sample to generate adversarial
examples [8]. Those crafted adversarial examples exhibit
transferability across neural models [25], which is the abil-
ity of adversarial examples generated on one model to de-
ceive not only the victim model but also other models, mak-
ing them suitable for black-box attacks. However, existing
attack methods [14, 22] demonstrate outstanding white-box
attack performance but relatively poorer transferability, lim-
iting their efficacy in attacking real-world applications.
Recently, several approaches have emerged to enhance
adversarial transferability, including incorporating momen-
tum into gradient-based attacks [3, 18], attacking multiple
models simultaneously [19], transforming the image before
gradient calculation [46, 51], leveraging victim model fea-
tures [47], and modifying the forward or backward pro-
cess [45, 48]. Among these, input transformation based
methods, which modify the input image for gradient cal-
culation, have demonstrated significant effectiveness in im-
arXiv:2308.10299v3  [cs.CV]  25 Mar 2024
proving transferability. However, we find that all the ex-
isting input transformation based attacks result in different
attention heatmaps [29] on different models. This discrep-
ancy in attention heatmaps could potentially limit the extent
of adversarial transferability.
The attention heatmaps highlight the crucial regions for
classification. Motivated by this, we aim to maintain con-
sistency in the attention heatmaps of adversarial examples
across different models. Since we only have access to a
single white-box model for the attack, we initially explore
methods to disrupt the attention heatmaps. As shown in
Fig. 1, we can disrupt the intrinsic relation within the im-
age by randomly shuffling the divided blocks of the image,
leading to different attention heatmaps compared with the
raw image. Based on this finding, we propose a novel in-
put transformation based attack, called block shuffle and
rotation (BSR), which optimizes the adversarial perturba-
tion on several transformed images to eliminate the variance
among the attention heatmaps on various models. In partic-
ular, BSR randomly divides the image into several blocks,
which are subsequently shuffled and rotated to create new
images for gradient calculation. To eliminate the variance of
random transformation and stabilize the optimization, BSR
adopts the average gradient on several transformed images.
In summary, we highlight our contributions as follows:
• We show that breaking the intrinsic relation of the image
can disrupt the attention heatmaps of the deep model.
• We propose a new attack called block shuffle and rotation
(BSR), which is the first input transformation based attack
to disrupt attention heatmaps for better transferability.
• Empirical evaluations on the ImageNet dataset demon-
strate BSR achieves much better transferability than the
state-of-the-art input transformation based attacks.
• BSR is compatible with other transfer-based attacks and
can be integrated with each other to boost the adversarial
transferability further.
```

<!-- pdf-extraction:end -->
