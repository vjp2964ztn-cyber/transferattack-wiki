---
type: Advanced objective
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-23T12:57:19+00:00'
paper_title: Exploring Transferable and Robust Adversarial Perturbation Generation from the Perspective
  of Network Hierarchy
section: related-work
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2108.07033v1
  title: Exploring Transferable and Robust Adversarial Perturbation Generation from the Perspective of
    Network Hierarchy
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
In this section, we give a brief review to the related black-box attack methods. By regarding the
adversarial perturbation generation process as an optimization problem, gradient-based methods
usually leverage the existing optimization algorithms to boost the transferability of adversarial
examples [10, 19, 18, 39, 6, 22, 42].
For the intermediate stage of network, perturbing the intermediate feature space is proposed to
improve the transferability of the black-box methods. Transferable Adversarial Perturbations (TAP)
[49] maximizes the distances between the benign images and their adversarial versions at all the
hidden layers. To search for perturbations with better transferability, Intermediate Level Attack (ILA)
[13] maximizes the scalar projection of the adversarial example onto a guided direction on a speciﬁc
hidden layer. Motivated by ILA [13], [21] takes the advantage of auxiliary examples produced by a
baseline attack and yields adversarial examples with better transferability.
In the input stage of network, input augmentation can be exploited to facilitate both the robustness
and transferability. EOT [2] adopts this principle and generates robust adversarial examples via single-
form afﬁne transformation augmentations. Diverse Input Method (DIM) [47] further demonstrates
the effectiveness of input augmentation by applying random resizing and padding to the inputs with
a ﬁxed probability. Scale-Invariant Method (SIM) [22] enriches the gradient information over an
ensemble of multi-scale copies of input image and generates more transferable adversarial examples.
```

<!-- pdf-extraction:end -->
