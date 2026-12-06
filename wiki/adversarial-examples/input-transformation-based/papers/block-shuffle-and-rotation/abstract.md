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
  at: '2026-12-06T11:15:39+00:00'
paper_title: Boosting Adversarial Transferability by Block Shuffle and Rotation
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
Abstract
Adversarial examples mislead deep neural networks with
imperceptible perturbations and have brought significant
threats to deep learning. An important aspect is their trans-
ferability, which refers to their ability to deceive other mod-
els, thus enabling attacks in the black-box setting. Though
various methods have been proposed to boost transfer-
ability, the performance still falls short compared with
white-box attacks. In this work, we observe that exist-
ing input transformation based attacks, one of the main-
stream transfer-based attacks, result in different attention
heatmaps on various models, which might limit the trans-
ferability. We also find that breaking the intrinsic relation
of the image can disrupt the attention heatmap of the origi-
nal image. Based on this finding, we propose a novel input
transformation based attack called block shuffle and rota-
tion (BSR). Specifically, BSR splits the input image into sev-
eral blocks, then randomly shuffles and rotates these blocks
to construct a set of new images for gradient calculation.
Empirical evaluations on the ImageNet dataset demonstrate
that BSR could achieve significantly better transferability
than the existing input transformation based methods under
single-model and ensemble-model settings. Combining BSR
with the current input transformation method can further
improve the transferability, which significantly outperforms
the state-of-the-art methods. Code is available at https:
//github.com/Trustworthy-AI-Group/BSR.
```

<!-- pdf-extraction:end -->
