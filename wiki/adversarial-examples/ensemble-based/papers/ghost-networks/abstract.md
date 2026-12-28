---
type: Ensemble-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Learning Transferable Adversarial Examples via Ghost Networks
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1812.03413v3
  title: Learning Transferable Adversarial Examples via Ghost Networks
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
Recent development of adversarial attacks has proven
that ensemble-based methods outperform traditional, non-
ensemble ones in black-box attack. However, as it is compu-
tationally prohibitive to acquire a family of diverse models,
these methods achieve inferior performance constrained by
the limited number of models to be ensembled.
In this paper, we propose Ghost Networks to improve the
transferability of adversarial examples. The critical principle
of ghost networks is to apply feature-level perturbations to
an existing model to potentially create a huge set of diverse
models. After that, models are subsequently fused by longi-
tudinal ensemble. Extensive experimental results suggest that
the number of networks is essential for improving the trans-
ferability of adversarial examples, but it is less necessary to
independently train different networks and ensemble them in
an intensive aggregation way. Instead, our work can be used
as a computationally cheap and easily applied plug-in to im-
prove adversarial approaches both in single-model and multi-
model attack, compatible with residual and non-residual net-
works. By reproducing the NeurIPS 2017 adversarial compe-
tition, our method outperforms the No.1 attack submission
by a large margin, demonstrating its effectiveness and ef-
ﬁciency. Code is available at https://github.com/LiYingwei/
ghost-network.
```

<!-- pdf-extraction:end -->
