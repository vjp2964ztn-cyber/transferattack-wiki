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
  at: '2026-12-20T10:33:14+00:00'
paper_title: Improving the Transferability of Adversarial Examples with Restructure Embedded Patches
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2204.12680v1
  title: Improving the Transferability of Adversarial Examples with Restructure Embedded Patches
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
Vision transformers (ViTs) have demonstrated im-
pressive performance in various computer vision
tasks. However, the adversarial examples gener-
ated by ViTs are challenging to transfer to other
networks with different structures. Recent attack
methods do not consider the speciﬁcity of ViTs
architecture and self-attention mechanism, which
leads to poor transferability of the generated adver-
sarial samples by ViTs. We attack the unique self-
attention mechanism in ViTs by restructuring the
embedded patches of the input. The restructured
embedded patches enable the self-attention mech-
anism to obtain more diverse patches connections
and help ViTs keep regions of interest on the object.
Therefore, we propose an attack method against
the unique self-attention mechanism in ViTs, called
Self-Attention Patches Restructure (SAPR). Our
method is simple to implement yet efﬁcient and
applicable to any self-attention based network and
gradient transferability-based attack methods. We
evaluate attack transferability on black-box models
with different structures. The result show that our
method generates adversarial examples on white-
box ViTs with higher transferability and higher
image quality. Our research advances the de-
velopment of black-box transfer attacks on ViTs
and demonstrates the feasibility of using white-box
ViTs to attack other black-box models.
```

<!-- pdf-extraction:end -->
