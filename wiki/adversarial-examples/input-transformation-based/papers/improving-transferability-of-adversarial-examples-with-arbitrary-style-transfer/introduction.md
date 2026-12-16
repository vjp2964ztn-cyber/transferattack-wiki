---
type: Input transformation-based
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving the Transferability of Adversarial Examples with Arbitrary Style Transfer
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2308.10601
  title: Improving the Transferability of Adversarial Examples with Arbitrary Style Transfer
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
1 INTRODUCTION
Deep neural networks (DNNs) have achieved great performance in
various computer vision tasks, such as image classification [19, 35],
face recognition [34], and autonomous driving [28, 50]. However,
numerous works have shown that DNNs are vulnerable to adver-
sarial examples [8, 12, 29, 39, 43, 55, 57], in which applying human-
imperceptible perturbations on clean input can result in misclassifi-
cation. Moreover, the adversaries often exhibit transferability across
neural network models, i.e., the adversarial examples generated on
one model might also mislead other models [8, 9, 23, 52]. Such trans-
ferability brings a great threat to crucial security applications since
it is possible for hackers to attack a real-world DNN application
without knowing any information about the target model. Thus,
learning the transferability of adversarial examples can help us
understand the vulnerabilities of neural network applications and
improve their robustness against adversaries in the real world.
Although several attack methods [3, 12, 20] have exhibited great
attack performance in the white-box setting, they have low trans-
ferability when attacking black-box models, especially for some
advanced defense models [27, 40]. To improve the transferability of
the adversarial examples, various approaches have been proposed,
such as introducing momentum into iterative gradient-based at-
tacks for optimization [8, 23, 56], utilizing an ensemble of source
models [25], and input transformations [9, 23, 26, 44, 48, 52]. Among
these strategies, the input transformation-based attack method is
one of the most effective approaches to enhance the transferability
using data transformations, such as randomly resizing and padding,
arXiv:2308.10601v1  [cs.CV]  21 Aug 2023
MM ’23, October 29–November 3, 2023, Ottawa, ON, Canada. Zhijin Ge et al.
Figure 1: Illustration of two transformed images by various
input transformation-based attacks. Our STM generates some
images in different domains by using our style augmentation
module, leading to different styles from clean images but
maintaining the semantic contents compared with existing
transformation-based attacks.
translating, scaling, and mixing up different images. By analysis
these methods, we notice that they mainly adopt the transformed
data in the same source domain for augmentation, which might limit
the adversarial transferability.
Lin et al. [23] treated the process of generating adversarial exam-
ples on the white-box model as a standard neural network training
process, in which the adversarial transferability is equivalent to
the model generalization. As we all know, domain bias [24] decays
the model generalization, i.e., the model trained on a specific data
domain cannot generalize well to other domain datasets. Similarly,
there is domain bias between different models due to various ar-
chitectures and randomness during the training. Recently, several
studies [4, 58] address the domain bias issue by training the models
using data from different domains to reduce the risk of overfit-
ting to the source domain and improve the model generalization
ability. With the analogy between adversarial transferability and
model generalization, it inspires us to utilize the data from different
domains to improve adversarial transferability.
In practice, it is usually expensive to obtain data from different
domains, let alone images from different domains with the same
semantic label. Thanks to the success of DNNs, style transfer has
made great progress, which can alter the distribution of low-level
visual features in an image whilst preserving semantic contents for
humans [11, 17]. Recently, image style transfer acted as an effective
data augmentation technique to boost the generalization across
different domains [17, 59]. This inspires us to transform the data
using a style transfer network and propose a new Style Transfer
Method (STM) to boost adversarial transferability.
Specifically, we introduce a new arbitrary style transfer network
to transfer the style of a clean input image, which introduces data
from different domains for augmentation. Since the stylized images
may mislead the surrogate model, this can result in imprecise gradi-
ents during the iterative optimization process. To address this issue,
we first fine-tune our style transfer network so that the generated
images can be correctly classified by multiple models. We also mix
up the original image with its style-transformed images to further
avoid such imprecise gradients. For a more stable gradient update,
we adopt the average gradient of multiple transformed images with
random noise to update the perturbation. We illustrate some trans-
formed images by various input transformation-based attacks in
Figure 1. As we can see, there is no significant visual difference
between the clean images and transformed images by DIM [52],
TIM [9], SIM [23] and Admix [44]. As S2IM [26] transforms the
image in the frequency domain, it significantly changes the images
and introduces semantic shift. Conversely, STM changes the style
but maintains the semantic content, which changes the low-level
statistical features (e.g., texture, contrast) of the clean image and
makes the transformed image deviate from the source domain. It
significantly enhances the diversity of the input images for gradient
calculation and results in better transferability. We summarize our
contributions as follows:
• We find that existing input transformation-based methods mainly
adopt the transformed data in the same domain, which might
limit the adversarial transferability. To address this limitation,
we propose a novel attack method, which introduces data from
different domains to enhance the adversarial transferability.
• We propose a new input transformation by mixing up the input
images with the transformed image generated by our fine-tuned
style transfer network and adding random noise for diverse im-
ages from various domains.
• Empirical evaluations show that our STM can significantly boost
transferability on either normally or adversarially trained models.
In particular, STM outperforms state-of-the-art methods by a
margin of 7.45% on average for adversarially trained models.
```

<!-- pdf-extraction:end -->
