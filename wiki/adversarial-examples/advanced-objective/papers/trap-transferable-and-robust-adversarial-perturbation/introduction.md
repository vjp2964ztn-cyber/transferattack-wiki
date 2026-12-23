---
type: Advanced objective
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-23T12:57:19+00:00'
paper_title: Exploring Transferable and Robust Adversarial Perturbation Generation from the Perspective
  of Network Hierarchy
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2108.07033v1
  title: Exploring Transferable and Robust Adversarial Perturbation Generation from the Perspective of
    Network Hierarchy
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
Deep Neural Networks (DNNs) have achieved remarkable success in various computer visual tasks,
including image classiﬁcation [17, 34, 11], object tracking [12, 16, 20], detection [29, 26], semantic
segmentation [24, 3, 5], etc. Unfortunately, these DNNs are easily to be interfered by some images,
which contain certain artiﬁcial yet inconspicuous perturbations, and yield incorrect outputs. These
deliberately crafted perturbations are named adversarial perturbations [38], which has attracted
signiﬁcant attentions of researchers in the past few years [38, 10, 19, 27, 4, 6, 7, 43]. In general,
the adversarial perturbation generation (i.e., adversarial attack) methods can be classiﬁed into two
categories: white-box attacks and black-box attacks. The white-box attacks usually assume that the
attackers possess access to both the architecture and gradient information of the target model. On
the contrary, the black-box attacks assume that the attackers possess approximately zero knowledge
besides of the ﬁnal predictions. In the black-box scenarios, the adversarial attack methods usually
require the generated perturbations to possess high transferability [23], which is vital to the attack
success rate. Recently, many literatures have been published to focusing on investigating this
intriguing property [27, 6, 49, 13, 47, 14]. Besides, the property of an adversarial example, which
assesses the performance drops against various interferences, is named robustness, which is also a
practical concern in real world systems [2, 9, 40, 30, 35, 1, 8].
In this paper, we explore to generate adversarial perturbations with high transferability and robustness
from the perspective of network hierarchy. Intuitively, a deep network architecture can be hierarchi-
Preprint. Under review.
arXiv:2108.07033v1  [cs.CV]  16 Aug 2021
MI-FGSM
DI-MI-FGSM
TRAP-MI-
FGSM
pop bottle
100.0%
pop bottle
100.0%
pop bottle
99.74%
beer bottle
86.33%
beer bottle
60.88%
beer bottle
58.01%
beer bottle
58.50%
beer bottle
57.52%
beer bottle
74.57%
can opener
50.04%
cassette
83.00%
cassette
65.41%
𝑿𝒂𝒅𝒗 ൯𝑨𝟏 ∗ (𝑿𝒂𝒅𝒗 ൯𝑨𝟐 ∗ (𝑿𝒂𝒅𝒗 ൯𝑨𝟑 ∗ (𝑿𝒂𝒅𝒗
(a) (b)
TRAP-MI-FGSM
MI-FGSM
DI-MI-FGSM
Inc-v4 IncRes-v2
 Res-101
 Res-152𝑿𝒂𝒅𝒗
Figure 1: Demonstration of transferability and robustness of adversarial examples. All the adversarial
examples are crafted on Inception-v3 with ϵ = 16. (a) The comparison of transferability of adversarial
examples. The ground-truth label is highlighted in pink. (b) The comparison of robustness of
adversarial examples. X adv denotes the original adversarial examples and A∗ i (·) denotes different
multi-form transformations. Note that the descriptions under each image indicate its predicted
category by Inception-v3 and corresponding conﬁdence. We highlight the category tags in green if
the attack is successful. If the attack is failed, the category tag is highlighted in red.
cally divided into three major stages, i.e., output stage, intermediate stage and input stage. Most of
the existing adversarial attack methods manipulate in one of these stages, each of which are relatively
orthogonal to the others and can thus play a complementary role to achieve higher transferability and
robustness.
Unfortunately, to our best knowledge, there is no existing approaches which can manipulate in
the output stage and boost the transferability. We believe that this phenomenon is induced by the
over-specialization of the DNN model in the output stage, which is a classic yet typical generalization
problem in machine learning. Therefore, we will not devote our efforts in this stage also, in this paper.
For the intermediate stage, some literatures [33, 31, 49, 15, 13, 21, 45, 14, 25] have explored to perturb
the intermediate features to improve the transferability of adversarial examples. [13] develops a new
paradigm to speciﬁcally optimize the transferability by utilizing the intermediate representation of a
given adversarial example as directional guidance, which provides a reasonable proxy for generating
the transferable perturbations. [13] inspires [21] to further explore linear combinations of auxiliary
results, which are produced in the baseline phase, as the directional guidance for the latter phase.
However, since these directional guidances are ﬁxed once the baseline phase is completed, the positive
effects of these guidances tend to decline as the subsequent optimization steps carry out. Meanwhile,
the transferability, as well as the robustness, of the adversarial examples beneﬁts from creating
diverse inputs at the input stage of network [2, 22, 47, 50, 48]. [2] generates robust adversarial
examples by introducing Expectation Over Transformation (EOT) to the inputs. Unfortunately, [2]
only applies single-form transformations, i.e. only one type of basic transformations at a time, to the
input image, where the complete (multi-form) afﬁne transformation cannot be constructed to improve
the transferability and robustness of the adversarial examples. Note that, the expectation operation
tends to bring larger computational overheads.
To tackle these issues, we propose a transferable and robust adversarial perturbation generation
(TRAP) method from the perspective of network hierarchy. Speciﬁcally, dynamically guided mecha-
nism, which adaptively updates the directional guidance as the optimization progresses, is proposed to
boost the transferability in the intermediate stage. Figure 1(a) gives an example of the transferability
property of our method. In the input stage, we introduce a multi-form afﬁne-transformation, which
contains multiple types of basic transformations, to the adversarial examples to perform combinatorial
augmentations with little computational overheads. Figure 1(b) reveals that our primary intention of
utilizing the multi-form transformation augmentation is to boost the robustness of the perturbations
to the practical variations.
Our contributions are summarized as below:
2
• We propose a transferable and robust adversarial perturbation generation (TRAP) method from
the perspective of network hierarchy to boost the transferability and robustness of the adversarial
examples simultaneously.
• We propose a dynamically guided mechanism in the intermediate stage of network to adaptively
revise the directional guidance, as the perturbation generation process performs.
• We propose an afﬁne-invariant perturbation enhancement mechanism, which improves both the
transferability and robustness of the adversarial perturbations, by augmenting the input images
with multi-form afﬁne transformations, in the input stage.
```

## 原文图表

![fig1-demonstration.png · PDF 第 2 页](assets/fig1-demonstration.png)
![page-02-image-01.png · PDF 第 2 页](assets/page-02-image-01.png)
![page-02-image-02.png · PDF 第 2 页](assets/page-02-image-02.png)
![page-02-image-03.png · PDF 第 2 页](assets/page-02-image-03.png)
![page-02-image-04.png · PDF 第 2 页](assets/page-02-image-04.png)
![page-02-image-05.png · PDF 第 2 页](assets/page-02-image-05.png)
![page-02-image-06.png · PDF 第 2 页](assets/page-02-image-06.png)
![page-02-image-07.png · PDF 第 2 页](assets/page-02-image-07.png)
![page-02-image-08.png · PDF 第 2 页](assets/page-02-image-08.png)
![page-02-image-09.png · PDF 第 2 页](assets/page-02-image-09.png)
![page-02-image-10.png · PDF 第 2 页](assets/page-02-image-10.png)
![page-02-image-11.png · PDF 第 2 页](assets/page-02-image-11.png)
![page-02-image-12.png · PDF 第 2 页](assets/page-02-image-12.png)
![page-02-image-13.png · PDF 第 2 页](assets/page-02-image-13.png)
![page-02-image-14.png · PDF 第 2 页](assets/page-02-image-14.png)
![page-02-image-15.png · PDF 第 2 页](assets/page-02-image-15.png)
![page-02-image-16.png · PDF 第 2 页](assets/page-02-image-16.png)
![page-02-image-17.png · PDF 第 2 页](assets/page-02-image-17.png)
![page-02-image-18.png · PDF 第 2 页](assets/page-02-image-18.png)
![page-02-image-19.png · PDF 第 2 页](assets/page-02-image-19.png)
![page-02-image-20.png · PDF 第 2 页](assets/page-02-image-20.png)
![page-02-image-21.png · PDF 第 2 页](assets/page-02-image-21.png)
![page-02-image-22.png · PDF 第 2 页](assets/page-02-image-22.png)
![page-02-image-23.png · PDF 第 2 页](assets/page-02-image-23.png)
![page-02-image-24.png · PDF 第 2 页](assets/page-02-image-24.png)
![page-02-image-25.png · PDF 第 2 页](assets/page-02-image-25.png)
![page-02-image-26.png · PDF 第 2 页](assets/page-02-image-26.png)
![page-02-image-27.png · PDF 第 2 页](assets/page-02-image-27.png)

<!-- pdf-extraction:end -->
