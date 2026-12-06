---
type: Advanced objective
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T08:11:05+00:00'
paper_title: Enhancing the Transferability of Adversarial Attacks via Multi-Feature Attention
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
Abstract—Adversarial examples have posed a serious threat
to deep neural networks due to their transferability. Existing
transfer-based attacks tend to improve the transferability of
adversarial examples by destroying intrinsic features. However,
prior work typically employed single-dimensional or additive
importance estimates, which provide inaccurate representations
of features. In this work, we propose the Multi-Feature Attention
Attack (MFAA), which fuses multiple layers of feature represen-
tations to disrupt category-related features and thus improve
the transferability of the adversarial examples. First, MFAA
introduces a layer-aggregation gradient (LAG) to obtain guidance
maps, which reﬂect the importance of features in multiple scales.
Second, it generates ensemble attention (EA), preserving object-
speciﬁc features and oﬀsetting model-speciﬁc features based on
the guidance maps. Third, EA is iteratively disturbed to achieve
high transferability of the adversarial examples. Empirical eval-
uation on the standard ImageNet dataset shows that adversarial
examples crafted by MFAA can eﬀectively attack diﬀerent
networks. Compared to the state-of-the-art transferable attacks,
our attack improves the average attack success rate of the black-
box model with defense from 88.5% to 94.1% on single-model
attacks and from 86.6% to 95.1% on ensemble attacks. Our code
is available at Github: https://github.com/KWPCCC/MFAA.
Index Terms—Adversarial examples, neural networks, com-
puter vision, AI. security.
```

<!-- pdf-extraction:end -->
