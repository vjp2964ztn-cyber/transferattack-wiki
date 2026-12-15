---
type: Gradient-based
title: Introduction
description: 用 Fig 1 展示异质迁移崩塌（ResNet-50 上生成的样本对 DenseNet121 有 58.62%，对 ViT-B 只有 6.82%），把原因假设为 CNN 缺长程依赖，据此提出 FPA，并列出四条贡献。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-12T13:35:52+00:00'
paper_title: Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks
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
1 Introduction
Adversarial examples (AEs) pose significant challenges to machine learning security.
Transfer-based adversarial attacks [4] are particularly impactful, as they enable black-
box attacks [32] by transferring AEs from white-box surrogate models to unseen target
models. However, prior research has focused on transferring within homogeneous ar-
chitectures, such as differeent convolutional neural networks (CNNs), where structural
similarities between surrogate and target models facilitate effective transfers.
In constrast, transferring adversarial attacks across heterogeneous architectures
(e.g., CNNs, ViTs, MLPs) remains largely ineffective, despite being highly desirable
given the growing adoption of non-CNN architectures in computer vision. Indeed, we
observe that the adversarial transferability collapses when shifting between heteroge-
neous models. For instance, as shown in Fig. 1, AEs generated on ResNet-50 maintain
⋆ Corresponding author.
Advances in Knowledge Discovery and Data Mining. Proceedings of PAKDD 2025.
arXiv:2503.20310v1  [cs.CV]  26 Mar 2025
2 T. Wu and T. Luo
a high success rate (58.62%) when transferred to DenseNet121, but the success rate
plummets to 6.82% on ViT-Base [7] and 11.58% on MLP Mixer-Base [25], highlighting
a critical gap in current transfer-based attack methods. Thus, we pose the following
research question: Is it possible to transfer black-box adversarial attacks across hetero-
geneous architectures effectively?
Fig.1: Adversarial transferability collapses across het-
erogeneous architectures. AEs generated on ResNet-50
transfers well to CNNs like DenseNet121 but fail drasti-
cally on ViTs and MLPs (tested with I-FGSM and MI-
FGSM).OurproposedFPA-Nsignificantlyimprovesthis
by increasing success rates by ∼20 percentage points.
To answer this question, we
first analyze the fundamental
differences between CNNs, ViTs,
and MLPs. CNNs extract lo-
cal spatial patterns through con-
volution, leading to relatively
small receptive fields, especially
in early layers. ViTs leverage
self-attention to model relation-
ships between all token pairs,
capturing global dependencies.
MLPs employ fully connected
layers to enable comprehen-
sive information exchange across
neurons of adjacent layers, effec-
tively modeling long-range con-
nections. Thus, we hypothesize
that poor adversarial transferability stems from CNNs’ inadequacy in attending to
larger contexts and long-range dependencies, making their generated AEs ineffective
against architectures that rely on global feature interactions.
Tobridgethisgap,weproposeFeature Permutation Attack(FPA),aparameter-free,
zero-FLOP method that enhances adversarial transferability by reshuffling feature rep-
resentations within CNNs. Specifically, we design a feature permutation operation that
strategically rearranges pixel values in selected feature maps inside surrogate CNNs.
This in effect establishes long-range interactions among input features, making CNNs
behave more like ViTs and MLPs. As a result, AEs would be more “smoothly” trans-
ferred across diverse architectures.
Moreover, FPA is designed to be easily integrated with existing transfer-based at-
tacks without modifying their structures, yet can improve their performance signifi-
cantly. Our contributions are as follows:
– We identify the fundamental reasons behind the failure of heterogeneous adversarial
transferability, and propose Feature Permutation Attack to address this challenge.
– FPA is a simple and efficient method requiring zero additional parameters or
FLOPs, making it highly efficient.
– Extensive evaluations on ImageNet using 14 neural architecture and 8 attack meth-
ods demonstrate that FPA significantly improves attack success rates (by 8-26
percentage points on average) in the heterogeneous setting, and even improves
homogeneous CNN-to-CNN transferability by 2-30 points.
– FPA is highly generalizable, acting as a “plug-and-play” enhancement that inte-
grates with existing transfer-based attacks without requiring modifications to their
core structure.
Transferring Adversarial Attacks Across Heterogeneous Architectures using FPA 3
```

## 原文图表

![page-02-image-01.png · PDF 第 2 页](assets/page-02-image-01.png)

<!-- pdf-extraction:end -->
