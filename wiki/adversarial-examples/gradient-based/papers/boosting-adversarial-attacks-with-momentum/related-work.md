---
type: Gradient-based
title: Related Work
description: 原文第 2 节 Backgrounds 回顾单步和迭代方法，以及对抗训练和集成对抗训练。
status: draft
coverage: partial
tags:
- paper
paper_title: Boosting Adversarial Attacks with Momentum
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1710.06081v3
  title: Boosting Adversarial Attacks with Momentum
related:
- introduction.md
- method.md
- reference.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2. Backgrounds
In this section, we provide the background knowledge
as well as review the related works about adversarial attack
and defense methods. Given a classiﬁer f (x) : x ∈X →
y ∈ Y that outputs a label y as the prediction for an in-
put x, the goal of adversarial attacks is to seek an example
x∗ in the vicinity of x but is misclassiﬁed by the classiﬁer.
Speciﬁcally, there are two classes of adversarial examples—
non-targeted and targeted ones. For a correctly classiﬁed
input x with ground-truth label y such that f (x) = y, a
non-targeted adversarial example x∗ is crafted by adding
small noise to x without changing the label, but misleads
the classiﬁer as f (x∗) ⁄= y; and a targeted adversarial ex-
ample aims to fool the classiﬁer by outputting a speciﬁc la-
bel as f (x∗) = y∗, where y∗ is the target label speciﬁed by
the adversary, and y∗ ⁄= y. In most cases, the Lp norm of
the adversarial noise is required to be less than an allowed
value ϵ as ‖x∗− x‖p ≤ϵ, where p could be 0, 1, 2,∞.
2.1. Attack methods
Existing approaches for generating adversarial examples
can be categorized into three groups. We introduce their
non-targeted version of attacks here, and the targeted ver-
sion can be simply derived.
One-step gradient-based approaches, such as the fast
gradient sign method (FGSM) [5], ﬁnd an adversarial exam-
ple x∗ by maximizing the loss function J(x∗,y), where J
is often the cross-entropy loss. FGSM generates adversarial
examples to meet the L∞ norm bound ‖x∗− x‖∞≤ϵ as
x∗ = x + ϵ· sign(∇xJ(x,y)), (1)
where ∇xJ(x,y) is the gradient of the loss function w.r.t.
x. The fast gradient method (FGM) is a generalization of
FGSM to meet the L2 norm bound ‖x∗− x‖2 ≤ϵ as
x∗ = x + ϵ· ∇xJ(x,y) ‖∇xJ(x,y)‖2 . (2)
2
Iterative methods [9] iteratively apply fast gradient
multiple times with a small step size α. The iterative version
of FGSM (I-FGSM) can be expressed as:
x∗ 0 = x, x∗ t+1 = x∗ t + α· sign(∇xJ(x∗ t,y)). (3)
To make the generated adversarial examples satisfy the L∞
(or L2) bound, one can clip x∗ t into the ϵ vicinity of x or
simply set α = ϵ/T with T being the number of iterations.
It has been shown that iterative methods are stronger white-
box adversaries than one-step methods at the cost of worse
transferability [10, 24].
Optimization-based methods [23] directly optimize the
distance between the real and adversarial examples sub-
ject to the misclassiﬁcation of adversarial examples. Box-
constrained L-BFGS can be used to solve such a problem.
A more sophisticated way [1] is solving:
arg min
x∗
λ·‖x∗− x‖p −J(x∗,y). (4)
Since it directly optimizes the distance between an adver-
sarial example and the corresponding real example, there
is no guarantee that the L∞ (L2) distance is less than the
required value. Optimization-based methods also lack the
efﬁcacy in black-box attacks just like iterative methods.
2.2. Defense methods
Among many attempts [13, 3, 15, 10, 24, 17, 11], adver-
sarial training is the most extensively investigated way to
increase the robustness of DNNs [5, 10, 24]. By injecting
adversarial examples into the training procedure, the adver-
sarially trained models learn to resist the perturbations in
the gradient direction of the loss function. However, they do
not confer robustness to black-box attacks due to the cou-
pling of the generation of adversarial examples and the pa-
rameters being trained. Ensemble adversarial training [24]
augments the training data with the adversarial samples pro-
duced not only from the model being trained, but also from
other hold-out models. Therefore, the ensemble adversari-
ally trained models are robust against one-step attacks and
black-box attacks.
```

<!-- pdf-extraction:end -->
