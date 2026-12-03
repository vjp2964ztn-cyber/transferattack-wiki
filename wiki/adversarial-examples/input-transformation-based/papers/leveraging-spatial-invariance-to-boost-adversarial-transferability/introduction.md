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
  at: '2026-12-03T11:56:33+00:00'
paper_title: Leveraging Spatial Invariance to Boost Adversarial Transferability
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://openaccess.thecvf.com/content/ICCV2025/papers/Zhou_Leveraging_Spatial_Invariance_to_Boost_Adversarial_Transferability_ICCV_2025_paper.pdf
  title: Leveraging Spatial Invariance to Boost Adversarial Transferability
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
With the continuous advancement of Deep Neural Networks
(DNNs) [8, 11, 12, 30], they have been successfully ap-
plied to various fields e.g., image classification [11], se-
mantic segmentation [4, 37], and face recognition [25, 31],
demonstrating remarkable performance. However, the vast
number of parameters within DNNs makes them difficult
to interpret, leading to a black-box nature. Recent studies
* Corresponding author.
(a) Raw image.
 (b) Heatmap of raw image.
(c) Rescaled image.
 (d) Heatmap of rescaled image.
Figure 1. The attention heatmaps of raw image, and rescaled im-
age generated on Inception-v3 model using Grad-CAM.
[9, 26] have shown that adding imperceptible perturbations
to the legitimate input can effectively mislead DNNs. The
emergence of adversarial examples has further heightened
concerns regarding the reliability of DNNs.
Adversarial attacks are typically divided into white-box
[9, 13, 20] and black-box attacks [1, 3]. In white-box at-
tacks, the architecture and parameters of the target model
are accessible. Therefore, attackers can easily launch at-
tacks on the white-box target model. However, the white-
box attack scenario is overly idealized, as the target model
is typically inaccessible. In contrast, black-box attacks are
more realistic, where the attacker has no knowledge of the
target model. Recently, many studies have found that adver-
sarial examples generated through white-box attacks exhibit
transferability [2, 32], allowing them to successfully attack
other models with different architectures and parameters.
It is entirely feasible to use a surrogate model to conduct
This ICCV paper is the Open Access version, provided by the Computer Vision Foundation.
Except for this watermark, it is identical to the accepted version;
the final published version of the proceedings is available on IEEE Xplore.
1423
black-box attacks. Therefore, improving the transferability
of adversarial examples has become an important issue.
Recently, many studies have explored different ap-
proaches to improve the adversarial transferability, includ-
ing input transformation [33, 43, 45], model ensemble
[18, 41], gradient manipulation [6, 17, 32], and improving
adversarial loss function [42]. Among these, input trans-
formation methods have shown great potential. By apply-
ing random transformation to input images before gradi-
ent calculation, this approach captures more diverse gradi-
ents, significantly enhancing the adversarial transferability.
DNNs exhibit spatial invariance [14], consistently achiev-
ing correct classification regardless of changes in object po-
sitions within the image. As illustrated in Figure 1, while
the pre-trained model’s attention heatmap [23] maintains
focus on the correct area, the target model demonstrates ro-
bust recognition capability by accurately identifying objects
even when images are reduced in size and randomly reposi-
tioned. This indicates that there are weights associated with
the relevant category in the different regions. However, we
observe that, when computing adversarial perturbations, ex-
isting methods usually keep the position of correct objects
unchanged and fail to activate the DNNs’ behavioral pat-
terns at multiple positions, leading to a lack of diversity in
the perturbations. We believe this oversight limits the diver-
sity of perturbations, which causes lower adversarial trans-
ferability.
Motivated by the spatial invariance of DNNs, we aim
to activate different behavioral patterns at different spa-
tial positions and scales. Therefore, in this work, we pro-
pose a novel input transformation-based attack, called Spa-
tial Invariance Diversity (SID). Specifically, we use hybrid
spatial-spectral fusion mechanisms within localized recep-
tive fields. The resulting image is then downsampled to
multiple scales, with the resampled images placed in ran-
dom positions via padding to craft transformed images for
gradient calculation. This approach preserves the overall
content of the image while fusing the local image blocks
with the global input image to activate more behavioral pat-
terns. In summary, our contributions are as follows:
• We design a new image transformation method that no
longer focuses on a single position or quantity of image
content. While ensuring the global semantics, spatial-
frequency domain self-enhancement is applied at multi-
ple scales and positions to generate more diverse images.
• We propose SID, which leverages the spatial invariance of
DNNs to achieve improved transferability of adversarial
examples by activating the different behavioral patterns
of DNNs at different spatial scales and positions.
• Experiments conducted on the ImageNet dataset demon-
strate that our SID exhibits superior transferability com-
pared with the state-of-the-art input transformation-based
attacks.
```

<!-- pdf-extraction:end -->
