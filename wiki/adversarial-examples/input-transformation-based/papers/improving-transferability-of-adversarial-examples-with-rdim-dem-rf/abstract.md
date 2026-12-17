---
type: Input transformation-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving the Transferability of Adversarial Examples with Resized-Diverse-Inputs, Diversity-Ensemble
  and Region Fitting
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2112.06011v1
  title: Improving the Transferability of Adversarial Examples with Resized-Diverse-Inputs, Diversity-Ensemble
    and Region Fitting
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract. We introduce a three stage pipeline: resized-diverse-inputs
(RDIM), diversity-ensemble (DEM) and region ﬁtting, that work to-
gether to generate transferable adversarial examples. We ﬁrst explore the
internal relationship between existing attacks, and propose RDIM that is
capable of exploiting this relationship. Then we propose DEM, the multi-
scale version of RDIM, to generate multi-scale gradients. After the ﬁrst
two steps we transform value ﬁtting into region ﬁtting across iterations.
RDIM and region ﬁtting do not require extra running time and these
three steps can be well integrated into other attacks. Our best attack fools
six black-box defenses with a 93% success rate on average, which is higher
than the state-of-the-art gradient-based attacks. Besides, we rethink ex-
isting attacks rather than simply stacking new methods on the old ones
to get better performance. It is expected that our ﬁndings will serve
as the beginning of exploring the internal relationship between attack
methods. Codes are available at https://github.com/278287847/DEM.
Keywords: Adversarial examples, the internal relationship, region ﬁt-
ting, resized-diverse-inputs, diversity-ensemble
```

<!-- pdf-extraction:end -->
