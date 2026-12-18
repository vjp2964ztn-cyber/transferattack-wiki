---
type: Gradient-based
title: Appendix
description: Appendix 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-18T10:34:35+00:00'
paper_title: Improving Integrated Gradient-based Transferable Adversarial Examples by Refining the Integration
  Path
section: appendix
resource: paper.pdf#page=10
sources:
- id: pdf
  resource: paper.pdf#page=10
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2412.18844v1
  title: Improving Integrated Gradient-based Transferable Adversarial Examples by Refining the Integration
    Path
related:
- reference.md
---

# Appendix

[查看原始 PDF](paper.pdf#page=10)

<!-- pdf-extraction:start -->

## 原文

```text
Appendix
Proof of Proposition 1
This section will prove that the non-monotonic path will de-
grade the attack performance. To make it more intuitive, we
use BIM as the attack and consider the scenario before over-
fitting occurs during the iterative process
P roof. Considering a surrogate model f , an interpolation
coefficient α, an adversarial example xt at the t-th iteration
and a baseline b, according to the Definition 1, a nonmono-
tonic path is charactirized by
sign( ∂f (xt + α · (xt − b)) ∂xt ) ̸= sign((xt − b) · ∂f (xt + α · (xt − b)) ∂xt ),
(8)
where the gradient and the product of the gradient and the
path (element-wise multiplication) have inconsistent ele-
ment symbols.
Assuming a special case when an image with only one
pixel, the update direction of the adversarial example at t-
th iteration is sign((xt − b) · ∂f (xt +α·(xt −b)) ∂xt ). Since the
sign of gradient sign( ∂f (xt +α·(xt −b)) ∂xt ) represents the di-
rection of larger loss, the update direction sign((xt − b) ·
∂f (xt +α·(xt −b))
∂xt ), with completely opposite sign, will lead to the lower loss and thus degrade the attack performance.
In the normal case, although not all the sign of elements
are opposite, those opposite parts will also prevent the in-
crease of loss, with the extent depending on the number of
opposing elements.
Comparison with PAM and NAA
It is important to note that PAM (Zhang et al. 2023) is not
an IG-based attack, as the value of its ”path” does not con-
tribute to the numerical computation of the gradient during
the iterative process. While for NAA (Zhang et al. 2022), the
main difference lies in how IG is applied: NAA uses IG to
compute feature weights, while our method integrates IG di-
rectly into the iterative process. Additionally, NAA requires
selecting specific feature layers, with its original implemen-
tation focused only on Inception and ResNet architectures.
In contrast, our method is model-agnostic and applicable to
various CNNs and ViTs.
Attack CNNs ViTs AT NRP
PAM 76.5 36.8 46.7 56.6
NAA 73.2 39.5 46.1 41.4
MuMoDIG 92.5 62.3 51.9 60.7
Table 7: Comparison with PAM and NAA. The surrogate
model used for all experiments is RN-18, ensuring a fair
comparison across methods.
We provide a detailed comparison between our method,
MuMoDIG, and other concept-related approaches, includ-
ing PAM and NAA. The results, as shown in Table 7, clearly
demonstrate the superiority of our method across different
model architectures and defense mechanisms. Specifically,
MuMoDIG achieves significantly higher success rates on
both CNNs and ViTs compared to PAM and NAA. For in-
stance, MuMoDIG outperforms PAM on CNNs by a mar-
gin of 16.0% and on ViTs by 25.5%. Similarly, against ad-
versarial training (AT) and neural representation purifiers
(NRP), MuMoDIG consistently demonstrates stronger per-
formance, surpassing PAM by 5.2% and 4.1%, respectively.
These findings highlight the robustness and effectiveness
of MuMoDIG, making it a superior choice for crafting trans-
ferable adversarial examples in diverse scenarios.
```

<!-- pdf-extraction:end -->
