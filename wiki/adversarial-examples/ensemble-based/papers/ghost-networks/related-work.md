---
type: Ensemble-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Learning Transferable Adversarial Examples via Ghost Networks
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1812.03413v3
  title: Learning Transferable Adversarial Examples via Ghost Networks
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
Backgrounds
This section introduces two iterative-based methods, Itera-
tive Fast Gradient Sign Method (I-FGSM) (Kurakin, Good-
fellow, and Bengio 2017a) and Momentum I-FGSM (MI-
FGSM) (Dong et al. 2018).
I-FGSM was proposed by Kurakin et al. (Kurakin, Goodfel-
low, and Bengio 2017a), and learns the adversarial example
Iadv by
Iadv 0 = I,
Iadv n+1 = Clipϵ I{Iadv n + αsign ( ∇IL(Iadv n ,ytrue; θ) ) }, (1)
where L is the loss function of a network with parameter θ.
Clipϵ I is the clip function which ensures the generated ad-
versarial example is within the ϵ-ball of the original image I
with ground-truth label ytrue. n is the iteration number and α
is the step size.
MI-FGSM was proposed by Dong et al. (Dong et al. 2018),
and integrates the momentum term into the attack process
to stabilize the update directions and escape from poor lo-
cal maxima. At the n-th iteration, the accumulated gradient
gn+1 is calculated by:
gn+1 = µ·gn + ∇IL(Iadv n ,ytrue; θ) ||∇IL(Iadvn ,ytrue; θ)||1 , (2)
where µ is the decay factor of the momentum term. The sign
of the accumulated gradient gn+1 is then used to generate
the adversarial example, by
Iadv n+1 = Clipϵ I{Iadv n + αsign(gn+1)}. (3)
```

<!-- pdf-extraction:end -->
