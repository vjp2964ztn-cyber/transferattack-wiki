---
type: Input transformation-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-07T08:07:51+00:00'
paper_title: Evading Defenses to Transferable Adversarial Examples by Translation-Invariant Attacks
section: method
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
3. Methodology
In this section, we provide the detailed description of
our algorithm. Let xreal denote a real example and y de-
note the corresponding ground-truth label. Given a classi-
ﬁer f (x) : X→Y that outputs a label as the prediction for
an input, we want to generate an adversarial example xadv
which is visually indistinguishable from xreal but fools the
classiﬁer, i.e., f (xadv) ⁄= y.1 In most cases, the Lp norm of
the adversarial perturbation is required to be smaller than a
threshold ϵ as ||xadv − xreal||p ≤ ϵ. In this paper, we use
the L∞ norm as the measurement. For adversarial exam-
ple generation, the objective is to maximize the loss func-
tion J(xadv,y) of the classiﬁer, where J is often the cross-
entropy loss. So the constrained optimization problem can
be written as
arg max
xadv
J(xadv,y), s.t. ‖xadv − xreal‖∞≤ϵ. (1)
1This corresponds to untargeted attack. The method in this paper can
be simply extended to targeted attack.
To solve this optimization problem, the gradient of the loss
function with respect to the input needs to be calculated,
termed as white-box attacks. However, in some cases, we
cannot get access to the gradients of the classiﬁer, where we
need to perform attacks in the black-box manner. We resort
to transferable adversarial examples which are generated for
a different white-box classiﬁer but have high transferability
for black-box attacks.
3.1. Gradient-based Adversarial Attack Methods
Several methods have been proposed to solve the opti-
mization problem in Eq. (1). We give a brief introduction
of them in this section.
Fast Gradient Sign Method (FGSM) [10] generates an
adversarial example xadv by linearizing the loss function in
the input space and performing one-step update as
xadv = xreal + ϵ· sign(∇xJ(xreal,y)), (2)
where ∇xJ is the gradient of the loss function with respect
to x. sign(·) is the sign function to make the perturba-
tion meet the L∞ norm bound. FGSM can generate more
transferable adversarial examples but is usually not effec-
tive enough for attacking white-box models [16].
Basic Iterative Method (BIM) [15] extends FGSM by
iteratively applying gradient updates multiple times with a
small step size α, which can be expressed as
xadv t+1 = xadv t + α· sign(∇xJ(xadv t ,y)), (3)
where xadv 0 = xreal. To restrict the generated adversarial
examples within the ϵ-ball of xreal, we can clip xadv t after
each update, or set α = ϵ/T, with T being the number of
iterations. It has been shown that BIM induces much more
powerful white-box attacks than FGSM at the cost of worse
transferability [16, 7].
Momentum Iterative Fast Gradient Sign Method
(MI-FGSM) [7] proposes to improve the transferability of
adversarial examples by integrating a momentum term into
the iterative attack method. The update procedure is
gt+1 = µ· gt + ∇xJ(xadv t ,y) ‖∇xJ(xadv t ,y)‖1 , (4)
xadv t+1 = xadv t + α· sign(gt+1), (5)
where gt gathers the gradient information up to the t-th it-
eration with a decay factor µ.
Diverse Inputs Method [38] applies random transfor-
mations to the inputs and feeds the transformed images into
the classiﬁer for gradient calculation. The transformation
includes random resizing and padding with a given proba-
bility. This method can be combined with the momentum-
based method to further improve the transferability.
3
Carlini & Wagner’s method (C&W) [5] is a powerful
optimization-based method, which solves
arg min
xadv
‖xadv − xreal‖p −c·J(xadv,y), (6)
where the loss function J could be different from the cross-
entropy loss. This method aims to ﬁnd adversarial examples
with minimal size of perturbations, to measure the robust-
ness of different models. It also lacks the effectiveness for
black-box attacks like BIM.
3.2. Translation-Invariant Attack Method
Although many attack methods [7, 38] can generate ad-
versarial examples with very high transferability across nor-
mally trained models, they are less effective to attack de-
fense models in the black-box manner. Some of the de-
fenses [34, 18, 37, 11] are shown to be quite robust against
black-box attacks. So we want to answer that: Are these de-
fenses really free from transferable adversarial examples?
We ﬁnd that the discriminative regions used by the de-
fenses to identify object categories are different from those
used by normally trained models, as shown in Fig. 2. When
generating an adversarial example by the methods intro-
duced in Sec. 3.1, the adversarial example is only optimized
for a single legitimate example. So it may be highly corre-
lated with the discriminative region or gradient of the white-
box model being attacked at the input data point. For other
black-box defense models that have different discriminative
regions or gradients, the adversarial example can hardly re-
main adversarial. Therefore, the defenses are shown to be
robust against transferable adversarial examples.
To generate adversarial examples that are less sensitive
to the discriminative regions of the white-box model, we
propose a translation-invariant attack method. In partic-
ular, rather than optimizing the objective function at a single
point as Eq. (1), the proposed method uses a set of translated
images to optimize an adversarial example as
arg max
xadv
∑
i,j
wijJ(Tij(xadv),y),
s.t. ‖xadv − xreal‖∞≤ϵ,
(7)
where Tij(x) is the translation operation that shifts image
x by i and j pixels along the two-dimensions respectively,
i.e., each pixel (a,b) of the translated image is Tij(x)a,b =
xa−i,b−j, and wij is the weight for the loss J(Tij(xadv),y).
We set i,j ∈{−k,..., 0,...,k} with k being the maximal
number of pixels to shift. With this method, the generated
adversarial examples are less sensitive to the discriminative
regions of the white-box model being attacked, which may
be transferred to another model with a higher success rate.
We choose the translation operation in this paper rather than
other transformations (e.g., rotation, scaling, etc.), because
we can develop an efﬁcient algorithm to calculate the gradi-
ent of the loss function by the assumption of the translation-
invariance [17] in convolutional neural networks.
3.2.1 Gradient Calculation
To solve the optimization problem in Eq. (7), we need to
calculate the gradients for (2k + 1)2 images, which intro-
duces much more computations. Sampling a small number
of translated images for gradient calculation is a feasible
way [2]. But we show that we can calculate the gradient for
only one image under a mild assumption.
Convolutional neural networks are supposed to have the
translation-invariant property [17], that an object in the in-
put can be recognized in spite of its position. In practice,
CNNs are not truly translation-invariant [9, 14]. So we
make an assumption that the translation-invariant property
is nearly held with very small translations (which is empiri-
cally validated in Sec. 4.2). In our problem, we shift the im-
age by no more than 10 pixels along each dimension (i.e.,
k ≤ 10). Therefore, based on this assumption, the trans-
lated image Tij(x) is almost the same as x as inputs to the
models, as well as their gradients
∇xJ(x,y)
⏐⏐
x=Tij ( ˆx) ≈∇xJ(x,y)
⏐⏐
x= ˆx. (8)
We then calculate the gradient of the loss function deﬁned
in Eq. (7) at a point ˆx as
∇x
(∑
i,j
wijJ(Tij(x),y)
)⏐⏐
x= ˆx
=
∑
i,j
wij∇xJ(Tij(x),y)
⏐⏐
x= ˆx
=
∑
i,j
wij
(
∇Tij (x)J(Tij(x),y) · ∂Tij(x) ∂x )⏐⏐⏐ x= ˆx
=
∑
i,j
wijT−i−j
(
∇xJ(x,y)
⏐⏐
x=Tij ( ˆx)
)
≈
∑
i,j
wijT−i−j(∇xJ(x,y)
⏐⏐
x= ˆx).
(9)
Given Eq. (9), we do not need to calculate the gradients for
(2k + 1)2 images. Instead, we only need to get the gradient
at the untranslated image ˆx and then average all the shifted
gradients. This procedure is equivalent to convolving the
gradient with a kernel composed of all the weights wij as
∑
i,j
wijT−i−j(∇xJ(x,y)
⏐⏐
x= ˆx) ⇔ W ∗∇xJ(x,y)
⏐⏐
x= ˆx,
where W is the kernel matrix of size (2k + 1) × (2k + 1),
with Wi,j = w−i−j. We will specify W in the next section.
3.2.2 Kernel Matrix
There are many options to generate the kernel matrix W . A
basic design principle is that the images with bigger shifts
4
should have relatively lower weights to make the adversarial
perturbation fool the model at the untranslated image effec-
tively. In this paper, we consider three different choices:
(1) A uniform kernel that Wi,j = 1/(2k+1)2 ;
(2) A linear kernel that ˜Wi,j = (1 −|i|/k+1) · (1 −|j|/k+1),
and Wi,j = ˜Wi,j/∑ i,j ˜Wi,j ;
(3) A Gaussian kernel that ˜Wi,j = 1 2πσ2 exp(−i2 +j2 2σ2 )
where the standard deviation σ = k/ √ 3 to make the
radius of the kernel be 3σ, and Wi,j = ˜Wi,j/∑ i,j ˜Wi,j .
We will empirically compare the three kernels in Sec. 4.3.
3.2.3 Attack Algorithms
Note that in Sec. 3.2.1, we only illustrate how to calculate
the gradient of the loss function deﬁned in Eq. (7), but do
not specify the update algorithm for generating adversar-
ial examples. This indicates that our method can be inte-
grated into any gradient-based attack method, e.g., FGSM,
BIM, MI-FGSM, etc. For gradient-based attack methods
presented in Sec. 3.1, in each step we calculate the gradient
∇xJ(xadv t ,y) at the current solution xadv t , then convolve
the gradient with the pre-deﬁned kernel W , and ﬁnally ob-
tain the new solution xadv t+1 following the update rule in dif-
ferent attack methods. For example, the combination of
our translation-invariant method and the fast gradient sign
method [10] (TI-FGSM) has the following update rule
xadv = xreal + ϵ· sign(W ∗∇xJ(xreal,y)). (10)
Also, the integration of the translation-invariant method into
the basic iterative method [15] yields the TI-BIM algorithm
xadv t+1 = xadv t + α· sign(W ∗∇xJ(xadv t ,y)). (11)
The translation-invariant method can be similarly integrated
into MI-FGSM [7] and DIM [38] as TI-MI-FGSM and TI-
DIM, respectively.
```

<!-- pdf-extraction:end -->
