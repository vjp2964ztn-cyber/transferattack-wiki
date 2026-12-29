---
type: Ensemble-based
title: Conclusion
description: Conclusion 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability
section: conclusion
resource: paper.pdf#page=8
sources:
- id: pdf
  resource: paper.pdf#page=8
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2111.10752v2
  title: Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability
related:
- acknowledge.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=8)

<!-- pdf-extraction:start -->

## 原文

```text
5. Conclusion
In this work, we propose a novel method called the
stochastic variance reduced ensemble (SVRE) attack to en-
hance the transferability of the crafted adversarial examples.
Different from the existing model ensemble attacks that
simply fuse the outputs of multiple models evenly, the pro-
posed SVRE takes the gradient variance of different models
into account and reduces the variance to stabilize the gradi-
ent update on ensemble attacks. In this way, SVRE can craft
adversarial examples with higher transferability for other
possible models. Extensive experiments demonstrate that
SVRE outperforms the vanilla model ensemble attack in
the black-box setting significantly, at the same time SVRE
keeps roughly the same performance in the white-box set-
ting.
Compared with broad investigations on the gradient op-
timization or input transformation attacks, the ensemble at-
tacks are less explored in previous studies. Our work could
shed light on the great potential of boosting the adversar-
ial transferability through a better design on the ensemble
methods. In future work, we wish our work could inspire
more in-depth works in this direction for ensemble attacks.
```

<!-- pdf-extraction:end -->
