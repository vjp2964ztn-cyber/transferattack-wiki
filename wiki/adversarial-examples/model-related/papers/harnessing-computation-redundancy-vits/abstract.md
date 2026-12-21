---
type: Model-related
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2504.10804v3
  title: Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
Vision Transformers (ViTs) have demonstrated impressive performance across
a range of applications, including many safety-critical tasks. Many previous
studies have observed that adversarial examples crafted on ViTs exhibit higher
transferability than those crafted on CNNs, indicating that ViTs contain structural
characteristics favorable for transferable attacks. In this work, we take a further step
to deeply investigate the role of computational redundancy brought by its unique
characteristics in ViTs and its impact on adversarial transferability. Specifically, we
identify two forms of redundancy, including the data-level and model-level, that can
be harnessed to amplify attack effectiveness. Building on this insight, we design
a suite of techniques, including attention sparsity manipulation, attention head
permutation, clean token regularization, ghost MoE diversification, and learning to
robustify before the attack. A dynamic online learning strategy is also proposed to
fully leverage these operations to enhance the adversarial transferability. Extensive
experiments on the ImageNet-1k dataset validate the effectiveness of our approach,
showing that our methods significantly outperform existing baselines in both
transferability and generality across diverse model architectures, including different
variants of ViTs and mainstream Vision Large Language Models (VLLMs).
```

<!-- pdf-extraction:end -->
