---
type: Advanced objective
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving Adversarial Transferability via Intermediate-level Perturbation Decay
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2304.13410v3
  title: Improving Adversarial Transferability via Intermediate-level Perturbation Decay
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
Intermediate-level attacks that attempt to perturb feature representations following
an adversarial direction drastically have shown favorable performance in crafting
transferable adversarial examples. Existing methods in this category are normally
formulated with two separate stages, where a directional guide is required to be
determined at first and the scalar projection of the intermediate-level perturbation
onto the directional guide is enlarged thereafter. The obtained perturbation deviates
from the guide inevitably in the feature space, and it is revealed in this paper that
such a deviation may lead to sub-optimal attack. To address this issue, we develop
a novel intermediate-level method that crafts adversarial examples within a single
stage of optimization. In particular, the proposed method, named intermediate-level
perturbation decay (ILPD), encourages the intermediate-level perturbation to be in
an effective adversarial direction and to possess a great magnitude simultaneously.
In-depth discussion verifies the effectiveness of our method. Experimental results
show that it outperforms state-of-the-arts by large margins in attacking various
victim models on ImageNet (+10.07% on average) and CIFAR-10 (+3.88% on
average). Our code is at https://github.com/qizhangli/ILPD-attack.
```

<!-- pdf-extraction:end -->
