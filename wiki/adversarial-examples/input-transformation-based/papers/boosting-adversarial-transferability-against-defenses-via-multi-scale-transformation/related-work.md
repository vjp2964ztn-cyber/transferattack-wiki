---
type: Input transformation-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-11T06:59:13+00:00'
paper_title: Boosting Adversarial Transferability Against Defenses via Multi-Scale Transformation
section: related-work
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
2 Related Work
According to the level of knowledge about the model, existing attack algorithms can be
classified into two main categories, i.e., white-box and black-box. In white-box attacks,
all the information about the target model can be accessed, including the architecture
and weights. However, in the real world, it is generally difficult for the adversary to
obtain all this information, making black-box attacks more practical. The exploitation
of the transferability of adversarial examples is a common method in black-box attacks.
In this paper, we mainly focus on black-box attacks against defense models using the
transferability of adversarial examples, which can further validate the robustness of the
defense approach.
Recently, many methods have been proposed to enhance the transferability of ad-
versarial examples. Among these, advanced gradient calculations focus on improving
optimization algorithms (i.e., by introducing the advanced gradient terms) to prevent
adversarial examples from falling into poor local maxima. For example, MI-FGSM [14]
introduces the momentum term, and NI-FGSM [13] employs Nesterov’s accelerated
gradient term. In addition, some input transformation techniques have been proposed
to avoid the generated adversarial examples overfitting the model. Diverse Input
Method (DIM) [11] randomly resizes and pads the input image with a fixed probability.
Translation-Invariant Method (TIM) [12] transforms an image into a set of images for
gradient computation, approximated by convolving the gradient with a Gaussian kernel.
Scale-Invariant Method (SIM) [13] computes the gradient of multiple scaled images.
Admix [8] mixes a small set of images from other categories into the input example to
form a set of mixed images. BSR [9] divides the input image into blocks, randomly
shuffles, and rotates them to construct a series of augmented examples.
4  Z. Guo, C. Wan, Y. Zheng, H. Kuang, X. Lu
```

<!-- pdf-extraction:end -->
