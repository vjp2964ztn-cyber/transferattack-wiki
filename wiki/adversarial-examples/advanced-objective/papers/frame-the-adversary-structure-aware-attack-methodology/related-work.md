---
type: Advanced objective
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Frame the adversary: a structure-aware attack methodology'
section: related-work
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2609.31128
  title: 'Frame the adversary: a structure-aware attack methodology'
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
2 Related work
Spatial-based attacks. For a loss function L(·, ·) and input-output data pairs (x, y), a standard
regime for creating adversarial attacks in the pixel space consists of solving
max
δ∈Rn
L(x + δ, y) such that ∥δ∥p ≤ ε. (1)
The popular method of PGD [29] relies on the projection on the ℓp-ball to yield the solution of (1)
after k = 0, . . . , K − 1 iterations, i.e.,
δk+1 = Π∥·∥p (δk + γ · norm(∇δ L(x + δk, y))). (2)
Here, Π∥·∥p (·) is the projection operator on the ℓp-ball, γ > 0 is the step size, and norm(·) pertains to
some form of normalization for the gradients, to ensure that each update moves optimally within the
allowed ℓp-ball. For instance, if p = 2, then norm(∇δ L(x + δk, y)) = ∇δ L(x + δk, y)/∥∇δ L(x +
δk, y)∥2 while for p = ∞, it holds norm(∇δ L(x + δk, y)) = sign(∇δ L(x + δk, y)). This implies
that the gradients are normalized by using the dual norm of ∥ · ∥p. Finally, the adversarial image is
xadv = x + δK , clipped in [0, 1] to fall within a valid image range.
Frequency-based attacks. The PGD framework can be extended to attacks relying on a frequency
representation of x. SotA frequency-based attacks take into account the sensitivity of models
to high/low frequencies, and create PGD-type attacks, which rely on some orthogonal frequency
transform D ∈ Rn×n, e.g., wavelet [18, 26], discrete cosine [36, 40, 44], or Fourier [24, 32, 43].
Then, a frequency-based counterpart of (2) is generally formulated as
δk+1 = Π∥·∥p (δk + γ · norm(gk)), (3)
where
gk = ∇δ L(D−1mask(D(x + δk)), y), (4)
with the resulting adversarial image being xadv = x + δK , clipped in [0, 1], similarly to the spatial
attacks. In (4), mask(·) denotes a mechanism selecting a particular frequency range to which models
are sensitive, to increase the effectiveness of the attack, or make it easily transferable across target
models. This design is motivated by observations that neural networks exhibit spectral biases [17, 33],
making them more vulnerable to perturbations in certain frequency ranges. For instance, mask(·)
can be a random multiplicative or binary mask [40, 43], or some nonlinear transform selecting the
high-/low-frequency components of the input image [15, 36].
3
Despite their empirical success, frequency-based attacks of the form (4) are not accompanied by a
theoretical justification of their design, since the data’s representation w.r.t. D is directly plugged
in to the gradient of the loss. Consequently, the resulting perturbation is not guaranteed to solve a
maximization problem that explicitly incorporates transform-domain structure. Moreover, standard
ℓp-constraints do not reflect the geometry induced by the transform, leading to a mismatch between
the constraint set and the attack construction.
Recent works have taken steps towards addressing these limitations by formulating optimization
problems that include structure in the frequency domain, via task-specific masking strategies. While
effective in specific applications like face forgery [19] or object detection [45], these methods lack
a general framework and do not clearly characterize the constraint sets onto which PGD projects.
As a result, deriving frequency-based attacks as solutions to an appropriately defined optimization
problem, satisfying a structured perturbation constraint, stays largely unexplored.
```

<!-- pdf-extraction:end -->
