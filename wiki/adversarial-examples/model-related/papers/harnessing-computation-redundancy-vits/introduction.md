---
type: Model-related
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2504.10804v3
  title: Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability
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
Vision Transformers (ViTs), empowered by self-attention, have achieved state-of-the-art performance
in various domains, including face forgery detection [Zhuang et al., 2022], 3D semantic segmentation
for autonomous driving [Ando et al., 2023], and disease progression monitoring [Mbakwe et al.,
2023], many of which are safety-critical. While deep neural networks (DNNs) are known to be
vulnerable to imperceptible adversarial perturbations [Szegedy et al., 2013], most existing work
focuses on general-purpose attacks and defenses, often tailored to convolutional architectures [Zhu
et al., 2024a, Wang and Farnia, 2023, Wang et al., 2020, 2021a, Carlini and Wagner, 2017]. However,
ViTs differ fundamentally from CNNs in representation and structure [Naseer et al., 2021, Raghu
et al., 2021], leaving a gap in understanding their unique vulnerabilities. Designing attack strategies
that leverage the distinctive properties of ViTs is essential for both exposing their weaknesses and
building more robust models for real-world deployment [Song et al., 2025a].
Although adversarial perturbations can be crafted using a white-box model (i.e., a surrogate model),
numerous studies have demonstrated their threat to black-box models (i.e., victim models) due to a
phenomenon known as adversarial transferability [Zhou et al., 2018, Li et al., 2020]. Compared to
white-box attacks, black-box adversarial attacks, some of which leverage transferability, typically
show lower performance but offer greater practicality in real-world applications [Huang et al., 2024,
Wang et al., 2019]. Recent research has primarily focused on designing more efficient black-box
adversarial attacks, including gradient-based [Dong et al., 2018, Wang et al., 2021b], model-based [Li
et al., 2020, 2023], input transformation-based [Xie et al., 2021, Zhu et al., 2021], among others.
Preprint.
arXiv:2504.10804v3  [cs.CV]  15 Nov 2025
While both CNNs and ViTs can serve as surrogate models, existing studies [Wang et al., 2023a, Zhu
et al., 2024a] have found that adversarial examples crafted on ViTs tend to transfer more effectively,
whereas attacking ViTs using examples crafted on CNNs remains notably challenging. Unlike
CNNs, ViTs incorporate a tokenization mechanism and a sequence of shape-invariant blocks. These
unique characteristics, such as tokens, attention mechanisms, and the chain of blocks, have motivated
numerous studies to design adversarial attacks specifically tailored for ViTs [Zhang et al., 2023, Zhu
et al., 2024b, Ren et al., 2025a]. We argue that the success of these methods is closely related to the
computational redundancy inherent in ViTs.
In this paper, we thoroughly investigate the relationship between computational redundancy and
adversarial transferability. While prior studies have shown that reducing computation in ViTs does
not significantly degrade performance, we instead aim to leverage this redundancy to enhance the
adversarial transferability of crafted perturbations. Based on a detailed analysis of computational
redundancy in ViTs, we propose a collection of efficient techniques that exploit this property to
improve adversarial transferability. An overview of our proposed methods is shown in fig. 1.
Our contributions can be summarized as follows:
1. We analyze the computational redundancy in ViTs and demonstrate how it can be effectively
leveraged to boost adversarial transferability.
2. We propose a suite of effective methods that exploit computational redundancy to enhance trans-
ferability, including amplifying attention sparsity, permuting attention weights, introducing clean
tokens for regularization, diversifying the feed-forward network via ghost MoE, and learning to
robustify before the attack to improve the theoretical bound of adversarial transferability.
3. We propose an online learning strategy that leverages the proposed operations to learn redundan-
tization, thereby boosting adversarial transferability and generalization.
4. We conduct extensive experiments on the ImageNet-1k dataset to validate the effectiveness of
our approach. The results show that our methods outperform existing baselines by a clear margin
across various models, demonstrating both their superiority and generality.
```

<!-- pdf-extraction:end -->
