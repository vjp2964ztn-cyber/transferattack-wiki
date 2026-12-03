---
type: Input transformation-based
title: Abstract
description: IEEE TIFS 论文。提出 LI-Boost，在优化循环内对扰动的平移邻域取最小值，提升扰动的局部不变性以增强迁移性；作为通用插件可叠加到梯度、输入变换、模型相关、目标函数与集成五类攻击。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-03T12:30:15+00:00'
paper_title: Boosting the Local Invariance for Better Adversarial Transferability
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2503.06140
  title: Boosting the Local Invariance for Better Adversarial Transferability
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract—Transfer-based attacks pose a significant threat to
real-world applications by directly targeting victim models with
adversarial examples generated on surrogate models. While
numerous approaches have been proposed to enhance adversarial
transferability, existing works often overlook the intrinsic rela-
tionship between adversarial perturbations and input images.
In this work, we find that the adversarial perturbations often
exhibit poor translation invariance for a given clean image and
model, which is attributed to local invariance. Through empirical
analysis, we demonstrate a positive correlation between the local
invariance of adversarial perturbations w.r.t. the input image
and their transferability across models. Based on this finding, we
propose a general adversarial transferability boosting technique
called the Local Invariance Boosting approach (LI-Boost). Exten-
sive experiments on the standard ImageNet dataset demonstrate
that LI-Boost significantly enhances five categories of transfer-
based attacks, i.e., gradient-based, input transformation-based,
model-related, advanced objective function, and ensemble at-
tacks. The improvements hold not only on conventional CNNs,
ViTs, and defense mechanisms, but also on real-world commercial
vision API systems and vision-language models. Our approach
provides a promising direction for future research on improving
adversarial transferability across models. Our code is available
at https://github.com/Trustworthy-AI-Group/TransferAttack.
Index Terms—Adversarial examples, adversarial attack, adver-
sarial transferability, cross-architecture attack.
```

<!-- pdf-extraction:end -->
