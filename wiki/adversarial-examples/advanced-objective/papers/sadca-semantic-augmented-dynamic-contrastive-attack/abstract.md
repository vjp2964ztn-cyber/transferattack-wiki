---
type: Advanced objective
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Towards Highly Transferable Vision-Language Attack via Semantic-Augmented Dynamic Contrastive
  Interaction
section: abstract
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
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
With the rapid advancement and widespread application of
vision-language pre-training (VLP) models, their vulner-
ability to adversarial attacks has become a critical con-
cern. In general, the adversarial examples can typically
be designed to exhibit transferable power, attacking not
only different models but also across diverse tasks. How-
ever, existing attacks on language-vision models mainly
rely on static cross-modal interactions and focus solely
on disrupting positive image-text pairs, resulting in lim-
ited cross-modal disruption and poor transferability. To
address this issue, we propose a Semantic-Augmented Dy-
namic Contrastive Attack (SADCA) that enhances adver-
sarial transferability through progressive and semantically
guided perturbation. SADCA progressively disrupts cross-
modal alignment through dynamic interactions between ad-
versarial images and texts. This is accomplished by SADCA
establishing a contrastive learning mechanism involving
adversarial, positive and negative samples, to reinforce
the semantic inconsistency of the obtained perturbations.
Moreover, we empirically find that input transformations
commonly used in traditional transfer-based attacks also
benefit VLPs, which motivates a semantic augmentation
module that increases the diversity and generalization of
adversarial examples. Extensive experiments on multiple
datasets and models demonstrate that SADCA significantly
improves adversarial transferability and consistently sur-
passes state-of-the-art methods. The code is released at
https://github.com/LiYuanBoJNU/SADCA.
```

<!-- pdf-extraction:end -->
