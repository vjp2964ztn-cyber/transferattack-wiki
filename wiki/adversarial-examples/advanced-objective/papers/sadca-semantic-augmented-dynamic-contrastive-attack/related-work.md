---
type: Advanced objective
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Towards Highly Transferable Vision-Language Attack via Semantic-Augmented Dynamic Contrastive
  Interaction
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2603.04839
  title: Towards Highly Transferable Vision-Language Attack via Semantic-Augmented Dynamic Contrastive
    Interaction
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
2.1. Vision-Language Pre-training Models
Vision-Language Pretraining (VLP) models are a class of
multimodal learning frameworks designed to jointly model
visual and textual modalities [1, 11, 24, 25, 28]. Their
primary objective is to perform pretraining on large-scale
image-text pair datasets to learn generalizable cross-modal
representations, which can be effectively transferred to a
variety of downstream tasks. Based on their architectural
design, VLP models can be broadly classified into fusion-
based and alignment-based models. Fusion-based models
(e.g., ALBEF [10], TCL [37]) typically use separate uni-
modal encoders to independently extract textual token em-
beddings and visual features. These are subsequently fused
by a multimodal encoder to generate unified semantic rep-
resentations. In contrast, alignment-based models (e.g.,
CLIP [22]) adopt two independent unimodal encoders for
images and texts, aligning their embeddings within a shared
semantic space through contrastive learning.
2.2. Transferable Adversarial Attacks
Transferable adversarial attacks [13, 14, 23, 34] aim to gen-
erate adversarial examples on a white-box (source) model
that can successfully mislead an unseen black-box (target)
model. Due to their black-box nature, such attacks are more
applicable in real-world scenarios and are considered more
valuable for research than white-box attacks. Input trans-
formation is a widely adopted technique in image recog-
nition to enhance the transferability of adversarial exam-
ples, with many methods having been proposed, such as
Admix [29], SIA [30], and BSR [27]. Recently, stud-
ies have begun exploring transferable adversarial attacks in
VLP models [3, 4, 26, 32, 42]. SGA [18] improves the
transferability of multimodal adversarial examples by ex-
panding a single image-text pair into a diverse set, thereby
increasing adversarial diversity. DRA [2] exploits the in-
tersection area of adversarial trajectories during optimiza-
tion to enrich adversarial diversity and reduce the risk of
overfitting. Furthermore, SA-AET [7] refines adversarial
trajectories and generates adversarial examples in a con-
trastive space of semantic image-text features. However,
these methods are constrained by static cross-modal interac-
tions and the absence of guidance from negative pairs, mak-
ing it difficult to fully disrupt the cross-modal alignment of
adversarial examples. Additionally, their limited use of in-
put transformations increases the risk of model overfitting
and reduces the transferability of adversarial examples.
```

<!-- pdf-extraction:end -->
