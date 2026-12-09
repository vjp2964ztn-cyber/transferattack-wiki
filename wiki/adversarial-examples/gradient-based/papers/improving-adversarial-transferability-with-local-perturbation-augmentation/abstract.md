---
type: Gradient-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-09T13:09:46+00:00'
paper_title: Improving Adversarial Transferability with Local Perturbation Augmentation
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
Adversarial examples expose fundamental vulnerabilities
within deep neural networks, and their transferability high-
lights shared weaknesses across diverse models. Existing
mainstream attack methods often rely on iterative processes
with various strategies to improve transferability, but the
limited knowledge of the target model restricts the success
of these approaches. In this paper, we reveal that the it-
erative optimization process tends to over-specialize adver-
sarial perturbations to the local gradient characteristics of
the surrogate model, thereby hindering their transferability
to other models. To address this limitation, we propose a
novel attack method called Local Perturbation Augmenta-
tion Attack (LPAA). The key innovation of our approach lies
in constructing multiple augmented local subspaces during
each iteration, which steers perturbation updates towards a
more generalizable direction, reducing over-reliance on the
surrogate model. Additionally, to improve the initial perfor-
mance and overcome sensitivity to initial perturbation, we
introduce a dedicated perturbation initialization strategy
that ensures the optimization process starts from a direction
with greater transferability. Compared with existing ran-
dom neighborhood sampling strategies, LPAA serves as an
effective approach that leverages the characteristics of per-
turbations to overcome their limitations. Extensive exper-
iments on CNNs and ViTs demonstrate that LPAA consis-
tently generates highly transferable adversarial examples,
significantly surpassing the performance of state-of-the-art
methods.
```

<!-- pdf-extraction:end -->
