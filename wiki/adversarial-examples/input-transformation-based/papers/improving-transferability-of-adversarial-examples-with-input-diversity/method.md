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
  at: '2026-12-07T06:46:30+00:00'
paper_title: Improving Transferability of Adversarial Examples with Input Diversity
section: method
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
3. Methodology
Let X denote an image, and ytrue denote the correspond-
ing ground-truth label. We use θ to denote the network pa-
rameters, and L(X,ytrue; θ) to denote the loss. To generate
the adversarial example, the goal is to maximize the loss
L(X + r,ytrue; θ) for the image X, under the constraint that
the generated adversarial example Xadv = X + r should
look visually similar to the original image X and the corre-
sponding predicted label yadv ⁄= ytrue. In this work, we use
l∞-norm to measure the perceptibility of adversarial pertur-
bations, i.e., ||r||∞ ≤ϵ. The loss function is deﬁned as
L(X,ytrue; θ) = −1 ytrue · log (softmax(l(X; θ))) , (1)
where 1 ytrue is the one-hot encoding of the ground-truth
ytrue and l(X; θ) is the logits output. Note that all the
baseline attacks have been implemented in the cleverhans
library [26], which can be used directly for our experiments.
3.1. Family of Fast Gradient Sign Methods
In this section, we give an overview of the family of fast
gradient sign methods.
Fast Gradient Sign Method (FGSM). FGSM [11] is the
ﬁrst member in this attack family, which ﬁnds the adver-
sarial perturbations in the direction of the loss gradient
∇XL(X,ytrue; θ). The update equation is
Xadv = X + ϵ· sign(∇XL(X,ytrue; θ)). (2)
Iterative Fast Gradient Sign Method (I-FGSM). Ku-
rakin et al. [17] extended FGSM to an iterative version,
which can be expressed as
Xadv 0 = X (3)
Xadv n+1 = Clipϵ X { Xadv n + α· sign(∇XL(Xadv n ,ytrue; θ)) } ,
where Clipϵ X indicates the resulting image are clipped
within the ϵ-ball of the original image X, n is the iteration
number and α is the step size.
Momentum Iterative Fast Gradient Sign Method (MI-
FGSM). MI-FGSM [9] proposed to integrate the momen-
tum term into the attack process to stabilize update direc-
tions and escape from poor local maxima. The updating
procedure is similar to I-FGSM, with the replacement of
Eq. (3) by:
gn+1 = µ·gn + ∇XL(Xadv n ,ytrue; θ) ||∇XL(Xadvn ,ytrue; θ)||1
Xadv n+1 = Clipϵ X { Xadv n + α· sign(gn+1) } , (4)
where µ is the decay factor of the momentum term and gn
is the accumulated gradient at iteration n.
3.2. Motivation
Let ˆθ denote the unknown network parameters.
In general, a strong adversarial example should
have high success rates on both white-box mod-
els, i.e., L(Xadv,ytrue; θ) > L(X,ytrue; θ), and black-box
models, i.e., L(Xadv,ytrue; ˆθ) > L(X,ytrue; ˆθ). On one
hand, the traditional single-step attacks, e.g., FGSM, tend
to underﬁt to the speciﬁc network parameters θ due to
inaccurate linear appropriation of the loss L(X,ytrue; θ),
thus cannot reach high success rates on white-box models.
On the other hand, the traditional iterative attacks, e.g., I-
FGSM, greedily perturb the images in the direction of the
sign of the loss gradient ∇XL(X,ytrue; θ) at each iteration,
and thus easily fall into the poor local maxima and overﬁt
to the speciﬁc network parameters θ. These overﬁtted
adversarial examples rarely transfer to black-box models.
In order to generate adversarial examples with strong
transferability, we need to ﬁnd a better way to optimize the
loss L(X,ytrue; θ) to alleviate this overﬁtting phenomenon.
Data augmentation [15, 32, 13] is shown as an effective
way to prevent networks from overﬁtting during the train-
ing process. Meanwhile, [38, 12] showed that adversarial
examples are no longer malicious if simple image trans-
formations are applied, which indicates these transformed
adversarial images can serve as good samples for better op-
timization. Those facts inspire us to apply random and dif-
ferentiable transformations to the inputs for the sake of the
transferability of adversarial examples.
3.3. Diverse Input Patterns
Based on the analysis above, we aim at generating more
transferable adversarial examples via diverse input patterns.
DI2-FGSM. First, we propose the Diverse Inputs Iterative
Fast Gradient Sign Method (DI2-FGSM), which applies im-
age transformations T (·) to the inputs with the probability p
at each iteration of I-FGSM [17] to alleviate the overﬁtting
phenomenon.
In this paper, we consider random resizing, which resizes
the input images to a random size, and random padding,
which pads zeros around the input images in a random man-
ner [38], as the instantiation of the image transformations
T (·)1. The transformation probability p controls the trade-
off between success rates on white-box models and success
rates on black-box models, which can be observed from
Fig. 4. If p = 0, DI2-FGSM degrades to I-FGSM and leads
to overﬁtting. If p = 1, i.e., only transformed inputs are
used for the attack, the generated adversarial examples tend
to have much higher success rates on black-box models but
lower success rates on white-box models, since the original
inputs are not seen by the attackers.
In general, the updating procedure of DI2-FGSM is sim-
ilar to I-FGSM, with the replacement of Eq. (3) by
Xadv n+1 = Clipϵ X{Xadv n + α·sign ( ∇XL(T (Xadv n ; p),ytrue; θ) ) },
(5)
1We have also experimented with other image transformations, e.g.,
rotation or ﬂipping, to create diverse input patterns, and found random re-
sizing & padding yields adversarial examples with the best transferability.
M-DI2-FGSMDI2-FGSM
MI-FGSMI-FGSMFGSM
p=0
μ=0
μ=0
N=1
p=0
Figure 2. Relationships between different attacks. By setting
setting values of the transformation probability p, the decay factor
µ and the total iteration number N, we can relate these different
attacks in the family of Fast Gradient Sign Methods.
where the stochastic transformation function T (Xadv n ; p) is
T (Xadv n ; p) =
{
T (Xadv n ) with probability p
Xadv n with probability 1 −p. (6)
M-DI2-FGSM. Intuitively, momentum and diverse inputs
are two completely different ways to alleviate the overﬁt-
ting phenomenon. We can combine them naturally to form
a much stronger attack, i.e., Momentum Diverse Inputs Iter-
ative Fast Gradient Sign Method (M-DI2-FGSM). The over-
all updating procedure of M-DI2-FGSM is similar to MI-
FGSM, with the only replacement of Eq. (4) by
gn+1 = µ·gn + ∇XL(T (Xadv n ; p),ytrue; θ) ||∇XL(T (Xadvn ; p),ytrue; θ)||1 . (7)
3.4. Relationships between Different Attacks
The attacks mentioned above all belong to the family of
Fast Gradient Sign Methods, and they can be related via dif-
ferent parameter settings as shown in Fig. 2. To summarize,
• If the transformation probability p = 0, M-DI2-FGSM
degrades to MI-FGSM, and DI2-FGSM degrades to I-
FGSM.
• If the decay factor µ = 0, M-DI2-FGSM degrades to
DI2-FGSM, and MI-FGSM degrades to I-FGSM.
• If the total iteration number N = 1, I-FGSM degrades
to FGSM.
3.5. Attacking an Ensemble of Networks
Liu et al. [21] suggested that attacking an ensemble
of multiple networks simultaneously can generate much
stronger adversarial examples. The motivation is that if
an adversarial image remains adversarial for multiple net-
works, then it is more likely to transfer to other networks
as well. Therefore, we can use this strategy to improve the
transferability even further.
We follow the ensemble strategy proposed in [9], which
fuse the logit activations together to attack multiple net-
works simultaneously. Speciﬁcally, to attack an ensemble
of K models, the logits are fused by:
l(X; θ1,...,θK) =
K∑
k=1
wklk(X; θk) (8)
where lk(X; θk) is the logits output of the k-th model with
the parameters θk, wk is the ensemble weight with wk ≥ 0
and
K∑
k=1
wk = 1.
```

<!-- pdf-extraction:end -->
