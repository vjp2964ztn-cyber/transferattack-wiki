---
type: Gradient-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Strong Transferable Adversarial Attacks via Ensembled Asymptotically Normal Distribution
  Learning
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://openaccess.thecvf.com/content/CVPR2024/html/Fang_Strong_Transferable_Adversarial_Attacks_via_Ensembled_Asymptotically_Normal_Distribution_Learning_CVPR_2024_paper.html
  title: Strong Transferable Adversarial Attacks via Ensembled Asymptotically Normal Distribution Learning
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
Strong adversarial examples are crucial for evaluating
and enhancing the robustness of deep neural networks.
However, the performance of popular attacks is usually sen-
sitive, for instance, to minor image transformations, stem-
ming from limited information — typically only one input
example, a handful of white-box source models, and un-
defined defense strategies. Hence, the crafted adversarial
examples are prone to overfit the source model, which ham-
pers their transferability to unknown architectures. In this
paper, we propose an approach named Multiple Asymp-
totically Normal Distribution Attacks (MultiANDA) which
explicitly characterize adversarial perturbations from a
learned distribution. Specifically, we approximate the pos-
terior distribution over the perturbations by taking advan-
tage of the asymptotic normality property of stochastic gra-
dient ascent (SGA), then employ the deep ensemble strategy
as an effective proxy for Bayesian marginalization in this
process, aiming to estimate a mixture of Gaussians that fa-
cilitates a more thorough exploration of the potential opti-
mization space. The approximated posterior essentially de-
scribes the stationary distribution of SGA iterations, which
captures the geometric information around the local opti-
mum. Thus, MultiANDA allows drawing an unlimited num-
ber of adversarial perturbations for each input and reli-
ably maintains the transferability. Our proposed method
outperforms ten state-of-the-art black-box attacks on deep
learning models with or without defenses through extensive
experiments on seven normally trained and seven defense
models.
```

<!-- pdf-extraction:end -->
