---
type: Gradient-based
title: Related Work
description: 原文第 2 节 Preliminaries。查阅无目标 ℓ∞ 约束、MI-FGSM 等攻击基线和两类防御。
status: draft
coverage: partial
tags:
- paper
generated:
  by: process:codex
  at: '2026-12-02T14:46:11+00:00'
paper_title: Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1908.06281v5
  title: Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2 PRELIMINARY
2.1 NOTATION
Let x and ytrue be a benign image and the corresponding true label, respectively. Let J(x,ytrue) be
the loss function of the classiﬁer (e.g. the cross-entropy loss). Let xadv be the adversarial example
of the benign image x. The goal of the non-targeted adversaries is to search an adversarial example
xadv to maximize the loss J(xadv,ytrue) in the 𝓁p norm bounded perturbations. To align with
previous works, we focus on p = ∞ in this work to measure the distortion between xadv and x.
That is
‖‖xadv −x ‖‖ ∞≤ϵ, where ϵ is the magnitude of adversarial perturbations.
2.2 ATTACK METHODS
Several attack methods have been proposed to generate adversarial examples. Here we provide a
brief introduction.
Fast Gradient Sign Method (FGSM). FGSM (Goodfellow et al., 2014) generates an adversarial
example xadv by maximizing the loss function J(xadv,ytrue) with one-step update as:
xadv = x + ϵ· sign(∇xJ(x,ytrue)), (1)
where sign(·) function restricts the perturbation in the L∞ norm bound.
Iterative Fast Gradient Sign Method (I-FGSM). Kurakin et al. (2016) extend FGSM to an iterative
version by applying FGSM with a small step size α:
x0 = x, xadv t+1 = Clipϵ x{xadv t + α· sign(∇xJ(xadv t ,ytrue))}, (2)
where Clipϵ x(·) function restricts generated adversarial examples to be within the ϵ-ball of x.
2
Published as a conference paper at ICLR 2020
Projected Gradient Descent (PGD). PGD attack (Madry et al., 2018) is a strong iterative variant
of FGSM. It consists of a random start within the allowed norm ball and then follows by running
several iterations of I-FGSM to generate adversarial examples.
Momentum Iterative Fast Gradient Sign Method (MI-FGSM). Dong et al. (2018) integrate mo-
mentum into the iterative attack and lead to a higher transferability for adversarial examples. Their
update procedure is formalized as follows:
gt+1 = µ·gt + ∇xJ(xadv t ,ytrue)‖‖∇xJ(xadv t ,ytrue) ‖‖ 1 ,
xadv t+1 = Clipϵ x{xadv t + α· sign(gt+1)},
(3)
where gt is the accumulated gradient at iteration t, and µ is the decay factor of gt.
Diverse Input Method (DIM). Xie et al. (2019) optimize the adversarial perturbations over the
diverse transformation of the input image at each iteration. The transformations include the random
resizing and the random padding. DIM can be naturally integrated into other gradient-based attacks
to further improve the transferability of adversarial examples.
Translation-Invariant Method (TIM). Instead of optimizing the adversarial perturbations on a sin-
gle image, Dong et al. (2019) use a set of translated images to optimize the adversarial perturbations.
They further develop an efﬁcient algorithm to calculate the gradients by convolving the gradient at
untranslated images with a kernel matrix. TIM can also be naturally integrated with other gradient-
based attack methods. The combination of TIM and DIM, namely TI-DIM, is the current strongest
black-box attack method.
Carlini & Wagner attack (C&W). C&W attack (Carlini & Wagner, 2017) is an optimization-based
method which directly optimizes the distance between the benign examples and the adversarial
examples by solving:
arg min
xadv
‖‖xadv −x ‖‖ p −c·J(xadv,ytrue). (4)
It is a powerful method to ﬁnd adversarial examples while minimizing perturbations for white-box
attacks, but it lacks the transferability for black-box attacks.
2.3 DEFENSE METHODS
Various defense methods have been proposed to against adversarial examples, which can fall into
the following two categories.
Adversarial Training. One popular and promising defense method is adversarial training (Good-
fellow et al., 2014; Szegedy et al., 2014; Zhai et al., 2019; Song et al., 2020), which augments the
training data by the adversarial examples in the training process. Madry et al. (2018) develop a suc-
cessful adversarial training method, which leverages the projected gradient descent (PGD) attack to
generate adversarial examples. However, this method is difﬁcult to scale to large-scale datasets (Ku-
rakin et al., 2017). Tramr et al. (2018) propose ensemble adversarial training by augmenting the
training data with perturbations transferred from various models , so as to further improve the robust-
ness against the black-box attacks. Currently, adversarial training is still one of the best techniques
to defend against adversarial attacks.
Input Modiﬁcation. The second category of defense methods aims to mitigate the effects of ad-
versarial perturbations by modifying the input data. Guo et al. (2018) discover that there exists a
range of image transformations, which have the potential to remove adversarial perturbations while
preserving the visual information of the images. Xie et al. (2018) mitigate the adversarial effects
through random transformations. Liao et al. (2018) propose high-level representation guided de-
noiser to purify the adversarial examples. Liu et al. (2019) propose a JPEG-based defensive com-
pression framework to rectify adversarial examples without impacting classiﬁcation accuracy on
benign data. Jia et al. (2019) leverage an end-to-end image compression model to defend adversar-
ial examples. Although these defense methods perform well in practice, they can not tell whether
the model is truly robust to adversarial perturbations. Cohen et al. (2019) use randomized smoothing
to obtain an ImageNet classiﬁer with certiﬁed adversarial robustness.
3
Published as a conference paper at ICLR 2020
```

<!-- pdf-extraction:end -->
