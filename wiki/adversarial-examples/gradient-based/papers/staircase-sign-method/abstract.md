---
type: Gradient-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Staircase Sign Method for Boosting Adversarial Attacks
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2104.09722v2
  title: Staircase Sign Method for Boosting Adversarial Attacks
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
Crafting adversarial examples for the transfer-based at-
tack is challenging and remains a research hot spot. Cur-
rently, such attack methods are based on the hypothesis
that the substitute model and the victim model learn simi-
lar decision boundaries, and they conventionally apply Sign
Method (SM) to manipulate the gradient as the resultant
perturbation. Although SM is efﬁcient, it only extracts the
sign of gradient units but ignores their value difference,
which inevitably leads to a deviation. Therefore, we propose
a novel Staircase Sign Method (S2M) to alleviate this is-
sue, thus boosting attacks. Technically, our method heuris-
tically divides the gradient sign into several segments ac-
cording to the values of the gradient units, and then assigns
each segment with a staircase weight for better crafting ad-
versarial perturbation. As a result, our adversarial exam-
ples perform better in both white-box and black-box man-
ner without being more visible. Since S2M just manipulates
the resultant gradient, our method can be generally inte-
grated into the family of FGSM algorithms, and the compu-
tational overhead is negligible. Extensive experiments on
the ImageNet dataset demonstrate the effectiveness of our
proposed methods, which signiﬁcantly improve the trans-
ferability (i.e., on average, 5.1% for normally trained mod-
els and 12.8% for adversarially trained defenses). Our
code is available at https://github.com/qilong-
zhang/Staircase-sign-method.
```

<!-- pdf-extraction:end -->
