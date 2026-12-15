---
type: Gradient-based
title: Abstract
description: ICLR 2015 论文。把对抗样本的成因归到高维线性而非非线性，由此得到单步的 fast gradient sign method，并用对抗训练把对抗样本上的错误率从 89.4% 压到 17.9%。
status: draft
coverage: partial
tags:
- paper
generated:
  by: deepseek-v4.1-flash/agent
  at: '2026-12-07T13:28:44+00:00'
paper_title: Explaining and Harnessing Adversarial Examples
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
ABSTRACT
Several machine learning models, including neural networks, consistently mis-
classify adversarial examples—inputs formed by applying small but intentionally
worst-case perturbations to examples from the dataset, such that the perturbed in-
put results in the model outputting an incorrect answer with high conﬁdence. Early
attempts at explaining this phenomenon focused on nonlinearity and overﬁtting.
We argue instead that the primary cause of neural networks’ vulnerability to ad-
versarial perturbation is their linear nature. This explanation is supported by new
quantitative results while giving the ﬁrst explanation of the most intriguing fact
about them: their generalization across architectures and training sets. Moreover,
this view yields a simple and fast method of generating adversarial examples. Us-
ing this approach to provide examples for adversarial training, we reduce the test
```

<!-- pdf-extraction:end -->
