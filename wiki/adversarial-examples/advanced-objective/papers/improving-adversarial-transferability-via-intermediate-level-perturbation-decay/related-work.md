---
type: Advanced objective
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving Adversarial Transferability via Intermediate-level Perturbation Decay
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2304.13410v3
  title: Improving Adversarial Transferability via Intermediate-level Perturbation Decay
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2 Background and Related Work
Adversarial examples can be generated in white-box and black-box settings.
White-box attacks. In white-box settings, the architecture and parameters of the victim model
are known to the adversary, and the gradient of the victim models can therefore be directly utilized
to generate adversarial examples. Given a victim model f : Rn → Rc which has been trained to
classify any input, a typical way of generating adversarial examples is to maximize the prediction
loss L(f (x + ∆x), y) of f while constraining the ℓp norm of the perturbation ∆x to a benign input
x, i.e., max∥∆x∥p ≤ϵ L(f (x + ∆x), y), where ϵ is the perturbation budget and y is the ground-truth.
FGSM [14] derives a single gradient step to obtain the perturbation ∆x = ϵ · sign(∇xL(f (x), y)) in
an ℓ∞ setting. If not otherwise mentioned, we denote L(f (·), ·) as Lf (·, ·) for simplicity of notation.
For performing stronger attacks, iterative methods have also been proposed, e.g., I-FGSM [25] and
PGD [32] which update the perturbation at the j-th iteration as
∆xj = Clipϵ ∆x(∆xj−1 + η · sign(∇xLf (x + ∆xj−1, y))), (1)
where η is the update step size and the Clipϵ ∆x operation ensures that the norm of perturbation does
not exceed ϵ.
Black-box attacks. Issuing attacks in black-box settings is much more challenging than in white-box
settings due to the lack of information of the victim model. In general, neither the architecture nor
the parameter of the victim model is accessible in the black-box settings, and the attacker can only
obtain the prediction confidence or even only the predicted label, providing any input. Two lines
of methods have been developed for crafting adversarial examples under such circumstances, i.e.,
query-based methods and transfer-based methods. Query-based methods advocate searching along
promising directions [4, 5, 49, 48] or estimating the gradient of victim models via zeroth-order
optimization [6, 22, 23, 41], while transfer-based methods train substitute models to craft adversarial
examples and can be query-free.
Adversarial transferability. As the core of transfer-based attacks, the transferability of adversarial
examples from substitute models to unknown victim models has been studied widely over recent years,
and a variety of methods have been proposed to enhance it. Related to our work, some previous work
also achieves improved transferability by modifying the gradient computation on substitute models.
For instance, Guo et al. [15] advocated removing non-linear activations during back-propagation,
especially in later layers of DNNs. Wu et al. [45] suggested to take gradients more through skip
connections, if exist, on the substitute models. In particular, intermediate-level representations were
taken special care of in some prior arts [20, 26, 16, 43, 52].
```

<!-- pdf-extraction:end -->
