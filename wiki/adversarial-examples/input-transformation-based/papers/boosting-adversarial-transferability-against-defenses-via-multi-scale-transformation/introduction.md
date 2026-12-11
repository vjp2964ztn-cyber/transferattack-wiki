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
  at: '2026-12-11T06:59:13+00:00'
paper_title: Boosting Adversarial Transferability Against Defenses via Multi-Scale Transformation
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
Deep neural networks (DNNs) have achieved remarkable success across a wide range
of applications, such as image classification [1], autonomous driving [2], and face recog-
nition [3]. However, despite their impressive performance, DNNs are vulnerable to ad-
versarial examples, which are crafted by adding small perturbations to the original im-
age and can mislead the model into making incorrect predictions [4,5]. Moreover, the
adversarial examples generally exhibit transferability, meaning that adversarial exam-
ples generated on one model can effectively mislead another model, even if the latter
has a different architecture or parameters (i.e., black-box attacks). This property makes
transfer-based attacks particularly applicable to real-world models, and the study of
transferability has attracted significant attention.
To enhance the transferability of adversarial examples, various techniques have been
proposed, including advanced gradient computations [6], ensemble-model attacks [7],
input transformations [8,9], and model-specific methods [10]. Among them, input
transformation has emerged as a popular strategy, which aims to prevent adversarial
examples from overfitting to the white-box model. A series of transformation strategies
have been proposed, e.g., the Diverse Input Method (DIM) [11], Translation-Invariant
2  Z. Guo, C. Wan, Y. Zheng, H. Kuang, X. Lu
Method (TIM) [12], Scale-Invariant Method (SIM) [13], Admix [8], and BSR [9].
These methods transform the input image to obtain the augmented example and then
feed it into the model for gradient computation, which is used to determine the adver-
sarial perturbations.
Most of the existing input transformations are mainly focused on single-scale images
and have not yet taken multi-scale features (i.e., different resolutions of the same im-
age) into account. This limitation prompts us to consider whether the transferability can
be further enhanced by introducing a multi-scale processing mechanism of the human
visual system. When humans observe a complex scene, the visual system processes and
integrates information across various scales, combining both global structures and fine-
grained details for recognition. This multi-scale processing ability allows humans to
accurately recognize complex environments.
In this paper, we explore the multi-scale based adversarial attack and propose a new
approach called Segmented Gaussian Pyramid (SGP). To illustrate our method, Fig. 1
provides an example of the three-layer SGP. The initial input, depicted in Fig. 1(a), is
first convolved with a Gaussian kernel and then subjected to three distinct sampling
schemes, i.e., row&column, row-only, and column-only, to yield the three different
versions in the second layer (shown Fig. 1(b)–Fig. 1(d)). Subsequently, the image gen-
erated through row&column sampling (i.e., Fig. 1(b)) is transferred to the third layer
and undergoes the same convolution and sampling operations as before. The resulting
outputs are illustrated in Fig. 1(e)–Fig. 1(g). As observed, the three-layer SGP yields
seven multi-scale examples, i.e., one original and six augmented versions. After obtain-
ing these multi-scale examples, we calculate the gradient of the loss function with re-
spect to each scale and average the results to determine the adversarial perturbations.
Our approach leverages multi-scale examples to comprehensively capture both global
and local features of the input image, which can enhance the effectiveness of adversar-
ial attacks.
The main contributions can be summarized as follows:
• In this paper, we explore the multi-scale based adversarial attack and propose a new
Segmented Gaussian Pyramid (SGP) attack method.
• Extensive experiments demonstrate that our approach achieves higher attack success
rates in black-box defense models, and the generated adversarial examples exhibit
excellent transferability.
• The proposed SGP can be viewed as an input transformation with high extensibility
that seamlessly integrates into most existing adversarial attacks. For instance, intro-
ducing our method into BSR [9] improves the average attack success rate by 33.7%
across seven black-box defense models.
Boosting Adversarial Transferability Against Defenses via Multi-Scale Transformation 3

Fig. 1. The flowchart of our proposed method, wherein * symbolizes the convolution operation.
```

<!-- pdf-extraction:end -->
