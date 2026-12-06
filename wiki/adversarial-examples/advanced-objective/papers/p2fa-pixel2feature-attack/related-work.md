---
type: Advanced objective
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Pixel2Feature Attack (P2FA): Rethinking the Perturbed Space to Enhance Adversarial Transferability'
section: related-work
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
2. Related Work
Since Szegedy et al. (2013) discovered the adversarial ex-
ample, numerous adversarial attack algorithms have been
proposed to demonstrate the vulnerability of neural net-
works. In this paper, we focus on transfer-based attacks,
which initially target a local white-box surrogate model and
then apply the resulting adversarial examples to attack an
unknown target model. The paper further examines two
primary categories of transfer-based attacks: feature-level
attacks and input transformations.
2.1. Feature-level Attack
Feature-level attacks primarily target the internal feature
maps of the model. A common approach in feature-level
attacks is to expand the gap in these feature maps during the
generation of adversarial examples.
Feature Importance-aware Attack (FIA) (Wang et al.,
2021) . FIA obtains feature importance by introducing
an aggregated gradient, which is computed by applying
random pixel dropping to the original image. The feature
importance directs the adversarial examples to disrupt the
key features, thereby enhancing their transferability. We
denote the feature map of the k-th layer of surrogate model
f as fk(·) , and the feature importance as ∆k. The objective
function of FIA is presented in Eq. (1):
arg min
xadv
∑
(∆k ⊙ fk(xadv )), (1)
where ⊙ represents the Hadamard product operation and
xadv denotes the generated adversarial example.
Random Patch Attack (RPA) (Zhang et al., 2022b). RPA
improves upon FIA by introducing the patch-wise random
transformation to the original image, altering model-specific
features to obtain a more accurate measure of feature impor-
tance.The objective function of RPA is presented in Eq. (1).
The difference from FIA’s objective function lies in their
distinct ∆k.
Neuron Attribution-based Attack (NAA) (Zhang et al.,
2022a). NAA proposes a neuron attribution-based attack
that attributes model’s output exclusively to each neuron in
the intermediate layer. The objective functions of NAA are
presented in Eqs. (2) and (3):
Ak = (fk(xadv ) − fk(x′)) ⊙ IA, (2)
arg min
xadv
∑
A(j) k ≥0
hp(A(j) k ) − γ ∑
A(j) k <0
hn(−A(j) k ), (3)
where x′ represents the baseline image, ⊙ represents the
Hadamard product operation, IA represents the the integra-
tion of the gradient along a straight line from the features of
the baseline image to the features of the input, Ak represents
the attribution of all neurons in the k-th layer of the model,
and the parameter γ is used to balance the positive and neg-
ative attributions, A(j) k denotes the j-th dimension of the
attribution Ak, while hp(·) and hn(·) are the transformation
functions applied to the positive and negative attributions,
respectively. In practical, γ is set to 1, and both hp(·) and
hn(·) are set to linear functions.
Double Adversarial Neuron Attribution Attack
(DANAA) (Jin et al., 2023). DANAA improves upon NAA
by attributing the model’s output to an intermediate layer
using adversarial nonlinear paths, thereby providing a more
accurate measure of the weights of individual neurons. The
objective function of DANAA is presented in Eq. (4):
∑
(fk(xadv ) − fk(x′)) ⊙ γk, (4)
where xadv denotes the generated adversarial example, x′
represents the baseline image, γk represents the the integra-
tion of the gradient along a non-linear path from the features
of the baseline image to the features of the input.
Salient Feature Variance Attack (SFVA) (Ren et al., 2023).
SFVA applies CFET (patch level mask, random noise, scale
transformation) to a clean copy of the image to estimate the
feature weight of the k-th layer. This is used to compute the
positive and negative salient variances, P Vk and N Vk. The
objective function of SFVA is presented in Eq. (5):
arg max
xadv
λ1 · τP (P Vk) + τN (N Vk), (5)
where τP (·) and τN (·) are transformation functions, and λ1
is the variance factor. In practical, λ1 is set to 1, and τP (·)
and τN (·) are set to identity functions.
Black-box Feature-driven Attack (BFA) (Wang et al.,
2024b). BFA divides image features into white-box fea-
tures and black-box features, obtains the fitted image by
disrupting the white-box features, and computes the fitted
gradient for the images with different fitting degrees. Finally,
the objective function is constructed based on the obtained
fitted gradient and feature map. The objective function of
BFA is presented in Eqs. (6) and (7):
F = fk(xadv ) ⊙ I + I 2, (6)
arg max
xadv
∑
F ≥0
F − ω ·
∑
F <0
−F , (7)
where xadv denotes the generated adversarial example, ⊙
represents the Hadamard product operation, I represents the
fitted gradient and ω is the weight assigned to the control
positive and negative factors.
3
Pixel2Feature Attack (P2FA): Rethinking the Perturbed Space to Enhance Adversarial Transferability
Table 1. The attack success rates of the adversarial examples generated by FIA and its corresponding feature inversion attack (i.e.,FIA*)
against the other models, using Inception-v3 as a surrogate model.
Inception-v3 Inception-v4 Inception-ResNet-V2 ResNet-50 ResNet-152 Vgg-16 Vgg-19
FIA 98.8 86.2 78.7 82.0 75.4 85.1 83.7
FIA* 99.3 87.2 79.4 82.9 75.8 85.8 84.5
Figure 2. Schematic representation of the perturbations in pixel space and feature space for the existing feature-level attacks (top)
and the proposed P2FA (bottom). The objective function of existing feature-level attacks is to maximize the inner product of feature
importance W and feature maps fk (xadv t ), then generate adversarial examples by adding adversarial perturbation in the pixel space
through backpropagation. P2FA directly adds adversarial perturbation to the feature maps in the feature space and generates adversarial
examples through feature inversion.
2.2. Input Transformation
Input transformation improves the transferability of adver-
sarial examples by data augmentation. Specifically,
Diverse Input Method (DIM) (Xie et al., 2019). DIM ap-
plies image transformations (random resizing and padding)
in each iteration to improve the transferability of the adver-
sarial examples.
Translation-Invariant Method (TIM) (Dong et al., 2019).
TIM improves the transferability of the adversarial exam-
ples by optimizing the perturbation across a set of translated
images. This approach reduces the sensitivity of the gener-
ated adversarial examples to the discriminative regions of
the attacked white-box model.
Patch-wise Iterative Method (PIM) (Gao et al., 2020).
PIM introduces an amplification factor and a projection ker-
nel into the step size during each iteration. This modification
enables the generated adversarial noise to exhibit aggrega-
tion characteristics and cover diverse discriminative regions
across different DNNs, thereby enhancing the transferability
of adversarial examples.
```

<!-- pdf-extraction:end -->
