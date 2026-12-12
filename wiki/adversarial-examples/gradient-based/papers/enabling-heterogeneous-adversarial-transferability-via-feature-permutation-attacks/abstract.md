---
type: Gradient-based
title: Abstract
description: 摘要提出 FPA：在 CNN 的卷积层前插一个零参数零 FLOP 的虚拟层，把选中特征图的空间位置整幅重排，用置换策略 R（随机）与 N（邻域）模拟长程依赖；声称在 14 个目标上取得 CNN 7.68、ViT 14.57、MLP 14.48 的最大绝对增益。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-12T13:35:52+00:00'
paper_title: Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks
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
Abstract. Adversarial attacks in black-box settings are highly practical, with
transfer-based attacks being the most effective at generating adversarial exam-
ples (AEs) that transfer from surrogate models to unseen target models. How-
ever, their performance significantly degrades when transferring across heteroge-
neous architectures—such as CNNs, MLPs, and Vision Transformers (ViTs)—
duetofundamentalarchitecturaldifferences.Toaddressthis,wepropose Feature
Permutation Attack (FPA), a zero-FLOP, parameter-free method that enhances
adversarial transferability across diverse architectures. FPA introduces a novel
feature permutation (FP) operation, which rearranges pixel values in selected
feature maps to simulate long-range dependencies, effectively making CNNs be-
have more like ViTs and MLPs. This enhances feature diversity and improves
transferability both across heterogeneous architectures and within homogeneous
CNNs. Extensive evaluations on 14 state-of-the-art architectures show that FPA
achieves maximum absolute gains in attack success rates of 7.68% on CNNs,
14.57% on ViTs, and 14.48% on MLPs, outperforming existing black-box at-
tacks. Additionally, FPA is highly generalizable and can seamlessly integrate
with other transfer-based attacks to further boost their performance. Our find-
ings establish FPA as a robust, efficient, and computationally lightweight strat-
egy for enhancing adversarial transferability across heterogeneous architectures.
Keywords: Adversarial Machine Learning · Adversarial Examples · Black-Box Attacks ·
Heterogeneous Adversarial Transferability
```

<!-- pdf-extraction:end -->
