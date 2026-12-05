---
type: Input transformation-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-05T10:48:33+00:00'
paper_title: Perspective-Invariant Attack with Enhanced Transferability of Adversarial Examples
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract—Adversarial examples generated on a surrogate
deep neural network (DNN) can often successfully fool other
black-box DNN models. This cross-model transferability poses
serious security threats to DNNs in practical applications. Input
transformation techniques are widely used to enhance adversarial
transferability by increasing the diversity of input images.
However, existing methods primarily rely on local operations with
limited degrees of freedom (DOF), such as block-wise shuffling
and resizing, overlooking global perspective transformations that
naturally arise from viewpoint changes. In this work, we propose
a Perspective-Invariant Attack (PIA), which introduces a multi-
DOF vertex sampling strategy that systematically covers the
perspective transformation hierarchy from 2-DOF translation to
8-DOF projective mapping. By generating geometrically diverse
input variations, PIA effectively reduces overfitting of adversar-
ial perturbations to the surrogate model, thereby improving
adversarial transferability. We further propose PIA-Mix, a
generic extension that maintains a complementary transformation
pool and efficiently combines our perspective transformation
with auxiliary methods for improved transferability. Extensive
experiments involving various DNN architectures, advanced
defense mechanisms, and multimodal large language models
(LLMs) demonstrate that PIA and PIA-Mix outperform state-of-
the-art transfer-based attacks.
Index Terms—Deep neural networks, Adversarial examples,
Transfer-based attacks, Transferability, Input transformation
```

<!-- pdf-extraction:end -->
