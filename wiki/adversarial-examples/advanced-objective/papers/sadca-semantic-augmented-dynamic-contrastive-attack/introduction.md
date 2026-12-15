---
type: Advanced objective
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Towards Highly Transferable Vision-Language Attack via Semantic-Augmented Dynamic Contrastive
  Interaction
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2603.04839
  title: Towards Highly Transferable Vision-Language Attack via Semantic-Augmented Dynamic Contrastive
    Interaction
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
Vision-language pre-training (VLP) models learn cross-
modal semantic correlations through joint training on large-
scale image-text pairs, providing superior feature represen-
*Corresponding Author
Text
Image
Adversarial example
Positive example
Semantic-Augmented
example
Negative example
Green
Red
Blue
(a) SGA (b) SA-AET (c) SADCA
(d) Adversarial transferability
Interaction
Loop
Generation
Figure 1. A comparison of our SADCA and existing frameworks.
(a) and (b) illustrate the core concepts of SGA [18] and SA-
AET [7], respectively, where only one or two static interactions
are performed between the visual and textual modalities, with the
interactions being limited solely to positive pairs. (c) illustrates the
core idea of the proposed SADCA, which continuously disrupts
cross-modal interactions through dynamic contrastive interactions
with both positive and negative pairs. Additionally, it leverages a
semantic augmentation strategy to enrich the data samples, thereby
diversifying the semantic information. The arrow represents the
interaction between the visual and textual modalities. The dot-
ted lines represent the generation of adversarial examples from the
original examples. (d) demonstrates the effectiveness of the input
transformation [30] in enhancing the adversarial attack transfer-
ability. Furthermore, we observe that using large number of iter-
ations (LI) to attack the image modality can further improve the
attack performance.
tations and significantly enhancing performance across var-
ious tasks, such as image-text retrieval (ITR) [6, 8], image
captioning (IC) [5, 39], and visual grounding (VG) [31, 41].
However, their robustness and reliability are of increasing
concern, as numerous studies have demonstrated that VLP
models are highly susceptible to adversarial attacks [9, 17,
arXiv:2603.04839v3  [cs.CV]  23 Mar 2026
21, 35, 40, 43]. Investigating the generation of adversar-
ial examples to attack VLP models is instrumental to the
design of more robust VLP architectures, thus ensuring a
secure deployment of foundational models.
Previous studies have primarily focused on generating
adversarial examples for VLP models in white-box set-
tings [40], where the attacker has access to internal model
information such as parameters. However, in real-world
scenarios, obtaining such detailed information is often in-
feasible, which limits the practicality of white-box attacks.
This limitation has motivated increasing attention toward
transfer-based attacks, which craft adversarial examples us-
ing known surrogate models and then transfer them to attack
unseen black-box targets [32]. Several approaches have
achieved certain success in improving the adversarial trans-
ferability to VLP models, such as SGA [18], DRA [2], and
SA-AET [7]. Nevertheless, these approaches rely on static
cross-modal interactions, generating adversarial examples
solely from the original image-text pair, where the interac-
tion between modalities occurs only once or twice. Such a
design causes the generated adversarial examples to deviate
from the semantic center along a fixed direction, lacking
the ability to explore diverse directions within the seman-
tic space. As a result, these methods struggle to disrupt
the visual-textual alignment, which limits their generaliza-
tion, as well as the cross-model transferability of the gener-
ated adversarial examples. Moreover, existing attacks typi-
cally involve only positive image-text pairs, neglecting the
role of negative samples in shaping the semantic decision
boundary. This one-sided optimization produces only a re-
pulsive force that pushes examples away from their original
semantic cluster but does not provide the complementary
attractive force needed to pull them across semantic bound-
aries. Consequently, the adversarial examples remain inad-
equately separated from benign samples in the embedding
space, thereby weakening their transferability. The reliance
on static cross-modal interactions, coupled with the neglect
of negative samples, significantly limits the transferability
of existing vision-language adversarial attacks, as shown in
Figure 1(a), (b), and (d).
Additionally, much like the efforts to enhance the gener-
alization ability of deep neural networks (DNNs), increas-
ing data diversity plays a crucial role in improving adversar-
ial transferability [45]. Input transformations, as an effec-
tive strategy for enhancing data diversity, have been exten-
sively studied and proven to improve the transferability of
adversarial examples in traditional attack settings [27, 30]
significantly. However, existing vision-language attacks
largely overlook the importance of input transformations,
often considering only limited scale-invariance within the
image modality [18]. This lack of comprehensive data aug-
mentation results in insufficient input diversity, thereby hin-
dering the ability to achieve strong adversarial transferabil-
ity.
In this paper, to achieve highly transferable vision-
language attacks, we propose a novel Semantic-Augmented
Dynamic Contrastive Attack (SADCA) to improve the
transferability of adversarial examples. Specifically, as il-
lustrated in Figure 1(c), SADCA introduces a dynamic
contrastive interaction mechanism that iteratively disrupts
cross-modal semantic consistency by alternately updating
adversarial images and texts. Simultaneously, it incorpo-
rates a contrastive learning strategy that maximizes similar-
ity with negative samples while minimizing the alignment
with positive samples. This effectively breaks the semantic
matching relationships between images and texts, enhanc-
ing the capability of adversarial examples to be semanti-
cally misleading and improving their transferability. In ad-
dition, as shown in Figure 1(d), we empirically investigate
the effectiveness of integrating existing input transforma-
tion strategies into vision-language attacks, and, in addition,
propose a semantic augmentation module. This module per-
forms local semantic enhancement on images and mixed se-
mantic augmentation on texts to broaden the set of seman-
tic views encountered during optimization. The resulting
diversity yields richer semantic gradients and reduces over-
fitting to a single view, which together improve the gen-
eralization and cross-model transferability of the generated
adversarial examples. Extensive experiments on multiple
datasets and VLP models show that SADCA consistently
outperforms state-of-the-art (SOTA) methods in adversar-
ial transferability. Our contributions can be summarized as
follows:
• We propose SADCA, a novel highly transferable vision-
language attack method that iteratively disrupt image–text
semantic consistency and amplify cross-modal misalign-
ment by dynamic contrastive interaction.
• SADCA further introduces a semantic augmentation
module to diversify the semantic information of adversar-
ial examples, obtaining richer semantic gradients to fur-
ther enhance adversarial transferability.
• Experimental results show that SADCA consistently out-
performs SOTA approaches in cross-model and cross-task
adversarial transferability.
```

## 原文图表

![fig1-overview.png · PDF 第 1 页](assets/fig1-overview.png)

<!-- pdf-extraction:end -->
