---
type: Ensemble-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2111.10752v2
  title: Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
The black-box adversarial attack has attracted impres-
sive attention for its practical use in the field of deep learn-
ing security. Meanwhile, it is very challenging as there is
no access to the network architecture or internal weights
of the target model. Based on the hypothesis that if an ex-
ample remains adversarial for multiple models, then it is
more likely to transfer the attack capability to other mod-
els, the ensemble-based adversarial attack methods are effi-
cient and widely used for black-box attacks. However, ways
of ensemble attack are rather less investigated, and exist-
ing ensemble attacks simply fuse the outputs of all the mod-
els evenly. In this work, we treat the iterative ensemble at-
tack as a stochastic gradient descent optimization process,
in which the variance of the gradients on different models
may lead to poor local optima. To this end, we propose a
novel attack method called the stochastic variance reduced
ensemble (SVRE) attack, which could reduce the gradient
variance of the ensemble models and take full advantage of
the ensemble attack. Empirical results on the standard Ima-
geNet dataset demonstrate that the proposed method could
boost the adversarial transferability and outperforms ex-
isting ensemble attacks significantly. Code is available at
https://github.com/JHL-HUST/SVRE.
```

<!-- pdf-extraction:end -->
