---
type: Input transformation-based
title: Conclusion
description: Conclusion 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving the Transferability of Adversarial Examples with Resized-Diverse-Inputs, Diversity-Ensemble
  and Region Fitting
section: conclusion
resource: paper.pdf#page=14
sources:
- id: pdf
  resource: paper.pdf#page=14
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2112.06011v1
  title: Improving the Transferability of Adversarial Examples with Resized-Diverse-Inputs, Diversity-Ensemble
    and Region Fitting
related:
- experiment.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=14)

<!-- pdf-extraction:start -->

## 原文

```text
5 Conclusion
In this paper, we introduce a three stage pipeline: resized-diverse-inputs (RDIM),
diversity-ensemble (DEM) and region ﬁtting, that work together to generate
transferable adversarial examples. We ﬁrst explore the internal relationship be-
tween DIM and TIM, and propose RDIM that is more suitable to characterize
this relationship. Combined with TIM, RDIM can balance the contradiction be-
tween loss of gradient information and stripes demand. Then we propose DEM,
the multi-scale version of RDIM, to generate multi-scale gradients with diﬀer-
ent numbers of vertical and horizontal stripes for TIM. After the ﬁrst two steps
we transform value ﬁtting into region ﬁtting across iterations. RDIM and re-
gion ﬁtting do not require extra running time and these three steps can be well
integrated into other attacks. Our best attack RF-DE-TIM fools six black-box
defenses with a 93% attack success rate on average, which is higher than the
state-of-the-art multi-model attacks. We hope that our ﬁndings about attack
methods will shed light into potential future directions for adversarial attacks.
Improving the Transferability with RDIM, DEM and RF 15
```

<!-- pdf-extraction:end -->
