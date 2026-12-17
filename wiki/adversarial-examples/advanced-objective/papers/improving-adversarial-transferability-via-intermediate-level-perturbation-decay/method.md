---
type: Advanced objective
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving Adversarial Transferability via Intermediate-level Perturbation Decay
section: method
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2304.13410v3
  title: Improving Adversarial Transferability via Intermediate-level Perturbation Decay
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
3 Perturbation Decay in the Feature Space
We revisit some existing attacks that operate on intermediate-level representations and identify their
possible limitations in Section 3.1 and propose a novel method to improve them in Section 3.2.
3.1 Revisiting Intermediate-level Attacks
As transfer-based attacks, intermediate-level attacks are performed with at least a substitute model.
Given a model input x, the output of an α-layer substitute model can be simplified as f (x) =
W T α ϕα−1(W T α−1 . . . ϕ1(W T 1 x)), where, for i ∈ {1, . . . , α}, ϕi is an activation function, and Wi ∈
Rni−1 ×ni parameterizes a layer in the model. Assume that the input is of n dimensions and there
are c classes for prediction, then we have n0 = n, and nα = c. Existing intermediate-level attacks
decompose the model into a β-layer feature extractor h and an (α − β)-layer classifier g, i.e., we can
formulate the model as f (x) = g(h(x)) for any x. A motivation of intermediate-level attacks is that
different models might share the same low-level representations in h and it suffices to operate on the
output layer of h [20, 26].
2
A typical work of intermediate-level attack is ILA [20]. It attempts to regulate the intermediate-level
perturbation (i.e., discrepancy between the intermediate-level representation of adversarial examples
and that of benign examples) to show a large norm and to be close to a directional guide. The
directional guide in ILA is chosen as the discrepancy from benign representations that could be
reached in the output space of h and leads to maximum prediction loss of f , given the perturbation
budget. Since white-box attacks all devote to achieving maximal prediction loss, ILA can be
performed with simply a u-step baseline attack (e.g., I-FGSM) and the intermediate-level perturbation
achieved by the baseline attack as the directional guide.
Let x + ∆xj be the adversarial input achieved at the j-th step of the baseline attack, we denote
z(j) h := h(x + ∆xj ) as the intermediate-level representation of x + ∆xj . Further, denote by v the
directional guide, then we can formulate it as v = (z(u) h − z(0) h ).
ILA maximizes the scalar projection, which is
max
∥∆x∥p ≤ϵ
vT (h(x + ∆x) − h(x)), (2)
where 1/∥v∥2 is omitted as it does not affect the optimal solution. With such a learning objective, the
norm of the vector projection is maximized if v and h(x + ∆x) − h(x) form an acute angle. Since
the direction of intermediate-level perturbation is not restricted to be in exactly the same direction
as that of the directional guide, the obtained intermediate-level perturbation often deviates from the
directional guide in practice. Yet, the adversarial perturbations are generally not robust enough [1],
and such directional deviations normally leads to decrease in the prediction loss of the substitute
model, even with large perturbation magnitude in the middle layer.
(a) Substitute model
 (b) Victim model
Figure 1: How the prediction loss of (a) the substi-
tute model and (b) the victim model vary with the
scalar projection onto v and the direction deviation
from v (i.e., the cosine similarity between v and
h(x + ∆x) − h(x)). The purple box represents
the results achieved by ILA.
A quick experiment was conducted to examine
the impact of such directional deviations. The
experiment was conducted on CIFAR-10 [24]
using a VGG-19 [36] as the substitute model
and another VGG-19 with the same h as the vic-
tim model, just to simplify the analyses. The
directional guide v of ILA was obtained by 10-
steps I-FGSM following prior work [26, 16, 27].
We evaluated the cross-entropy prediction loss
of the models with various intermediate-level
perturbations to demonstrate how the attack per-
formance can be affected by the scalar projec-
tion (onto v) and the directional deviation (from
v). Somewhat unsurprisingly, as depicted in Fig-
ure 1, when fixing the direction of intermediate-
level perturbations, the perturbations with larger
magnitude leads to more significant attack per-
formance on both the substitute model and the victim model. More enticingly, with intermediate-level
perturbations showing similar scalar projection, those deviating more from the directional guide
leads to lower prediction loss on the victim model and hence worse black-box attack performance.
As illustrated in the figure, the ILA perturbation only slightly deviates from the directional guide v
(with a cosine similarity of roughly 0.90), yet its attack performance is already inferior to that of the
intermediate-level perturbations along the direction of v with even smaller magnitude. Follow-up
work of ILA, e.g., [26, 16], mostly focuses on developing more powerful directional guides, yet the
deviation remains and the same problem persists.
3.2 Our Solution
Given Figure 1, one may consider that a straightforward improvement of the intermediate-level
attacks is to instead maximize the magnitude of (intermediate-level) perturbation only along the
direction of v. Nevertheless, most existing intermediate-level attacks consists of two separate stages
which sequentially seeks v and maximizes perturbation magnitude, and they fail to take into account
whether there exists a larger intermediate-level perturbation along the direction of v, given the
perturbation budget in the input space of f .
3
In this context, we aim to develop a novel method that seeks intermediate-level perturbations to be
in an adversarial direction and to possess larger norms (or say larger magnitudes) compared to a
directional guide in the same direction simultaneously. As with previous methods, we consider a
direction to be adversarial if a guide along this direction achieves large prediction loss by itself when
being fed to the substitute classifier g. The intermediate-level perturbation with a relatively larger
magnitude can simply be obtained by amplifying the directional guide by γ× in the middle layer.
However, such an intermediate-level perturbation may not be reachable with a limited perturbation
budget, i.e., ∥∆x∥p ≤ ϵ, in the input space.
In light of all these considerations, we turn to the “dual” optimization problem and opt to maximize the
prediction loss of g with a γ× “decayed” intermediate-level perturbation (i.e., (h(x+∆x)−h(x))/γ
which is regarded as the directional guide v). That is,
max
∥∆x∥p ≤ϵ
L(g(h(x) + 1 γ (h(x + ∆x) − h(x))), y) = max ∥∆x∥p ≤ϵ L(g( 1 γ h(x + ∆x) + (1 − 1 γ )h(x)), y).
(3)
Since the method seems decays the intermediate-level perturbation from the benign features, we call
it intermediate-level perturbation decay (ILPD). Apparently, setting γ = 1 means attack without
the perturbation modification and it makes the method equivalent to the baseline multi-step attack.
While, enforcing γ > 1 leads to decayed perturbation as desired. The operation of h(x + ∆x)/γ +
(γ − 1)h(x)/γ) resembles the mixup augmentation [51], except there is no randomness for γ and γ
is suggested to be relatively large to encourage larger perturbation magnitude and larger loss.
Figure 2: Comparing the achieved attack perfor-
mance and the intermediate-level perturbation mag-
nitude of ILA and our ILPD. Darker colors of the
solid dots indicate larger values of γ. Best viewed in
color.
Figure 2 demonstrates the performance of our
ILPD, together with that of ILA. Solid dots
●, ●, . . . , ● represent achievable performance
of our ILPD with 1/γ ∈ {1.0, 0.9, . . . , 0.1},
while the blue cross mark ✖ represents the per-
formance of ILA in the figure. From the verti-
cal axis, it can be seen that the ILPD adversar-
ial examples are capable of tricking the victim
model into showing significantly larger pre-
diction loss (4.08->4.54), despite possessing
lower perturbation magnitude in the feature
space, comparing with ILA examples. Given
γ in the concerned range, ILPD-obtained per-
turbation directions are very effective in the
sense of being adversarial. See the shaded area
which illustrates how the attack performance
varies with the perturbation magnitude along
with these directions in the middle layer.
It is worth noting that we normally suggest a relatively large γ with γ ≥ 2 (i.e., 1/γ ≤ 0.5). The
formulation of ILPD leads to a γ× larger perturbation magnitude anyway, than that of (h(x + ∆x) −
h(x))/γ which is regarded as the directional guide v. However, given g being non-linear in practice,
a γ× amplified intermediate-level perturbation does not truly lead to γ× larger prediction loss of g.
In particular, the obtained loss is more difficult to be guaranteed especially when γ is extremely large,
e.g., γ ≫ 10 or, equivalently, 1/γ ≪ 0.1. Therefore, we simply apply with 0.1 ≤ 1/γ ≤ 0.5 in our
main experiments in Section 5. Comprehensive ablation studies are deferred to Section 5.4.
4 Analysis from the Gradient Alignment Perspective
Recall that the diversity in input gradients across models is the main obstacle to adversarial transfer-
ability, thus, in this section, we analyze ILPD from the perspective of gradient alignment between the
substitute and victim models, in order to shed more light on its effectiveness.
4.1 Impacting Factors of Gradient Alignment
Aiming at compromising an unknown victim model ft, a baseline transfer-based attack (e.g., I-FGSM)
can generate adversarial example on a white-box substitute model f . In fact, if ∇xLf (x + ∆xj , y) ≈
4
(a) Similarity of input gradients
 (b) Success rate
Figure 3: How (a) the cosine similarity of input gradients and (b) success rate vary with I-FGSM
iterations, using tens pairs of substitute and victim models. The shaded areas indicate the standard
deviation of the pairs. Best viewed in color.
∇xLft (x + ∆xj , y), then the obtained adversarial examples will be as powerful on the victim model.
Yet, the input gradients are often not well-aligned, and, as depicted in Figure 3(a), after some initial
iterations, the input gradient of Lf (x + ∆xj , y) and that of Lft (x + ∆xj , y) may be increasingly
different as j increases, which is probably a major obstacle to the adversarial transferability of
multi-step attacks.
Let us delve deep into this. For simplicity of notations, the activation functions ϕi is restricted to
ReLU. Then, the input gradient ∇xLf (x + ∆xj , y) can be written as the product of three terms:
∇xLf (x + ∆xj , y) = ∇xh(x + ∆xj )∇z(j) h L(g(z(j) h ), y)
= ∇xh(x + ∆xj )

Wβ+1
α−1∏
i=β+1
Di(z(j) h )Wi+1

∇z(j) g L(z(j) g , y), (4)
following the chain rule, where Di(z(j) h ) provides a binary matrix whose diagonal entry is set to 1 if it corresponds to a nonzero activation within the i-th layer, and it is set to 0 if otherwise. If there exist
max pooling layers, they can be similarly formulated, and the gradient through these layers can also
be given as a binary matrix in {Di}.
The input gradient of a victim model ft (i.e., ∇xLft (x + ∆xj , y)) can be similarly formulated as in
Eq. (4). The diversity between ∇xLf (x + ∆xj , y) and ∇xLft (x + ∆xj , y) probably comes from
some difference in the activation masks in {Di} and/or diversity in the gradients of L w.r.t. the logits
(i.e., ∇zg L(zg , y) where j is dropped for simplicity of notation). Note that the gradients of h are not
concerned as it has been assumed in prior work that different models might share a similar h.
By replacing 1) activation masks in {Di} and/or 2) the gradient of L w.r.t. the logits (i.e., ∇zg L(zg , y))
with those obtained on the victim model, we are capable of analyzing how much impact they actually
make. An experiment is thus conducted, using ten pairs of substitute and victim models with the
VGG-19 architecture. Figure 3 shows that the transferability can be remarkably improved by replacing
any of them. Replacing ∇zg L(zg , y) seems more effective at initial iterations while replacing the
activation masks leads to slightly more improvement at the end. Given the cross-entropy loss which
evaluates the discrepancy between the prediction probabilities and the one-hot ground-truth vector y,
we have ∇zg L(zg , y) = p − y where p = s(zg ) is a vector containing all prediction probabilities
and s is the softmax function. That said, at initial iterations, the difference in p between the models
is a more influential factor, and, at later iterations, the difference in {Di} becomes dominant.
As the adversarial example is optimized on the substitute model, the prediction of a I-FGSM example
is very likely to be less incorrect on the victim model even at the first iteration. Difference in p across
models leads to difference in the input gradient, and it is possible that the difference become more
and more severe, forming a vicious circle in some sense.
4.2 Analysis of ILPD and Some Other Attacks
Recall that the input gradient obtained by ILPD at the j-th iteration is
∇xh(x + ∆xj )∇˜z(j) h L(g(˜z(j) h ), y) (5)
5
(a) Similarity of input gradients
 (b) Success rate
Figure 4: How (a) the cosine similarity of input gradients and (b) success rate change along with
I-FGSM and ILPD iterations, using ten pairs of substitute and victim models. Shaded areas indicate
the standard deviation. Best viewed in color.
in which ˜z(j) h = 1 γ z(j) h + (1 − 1 γ )z(0) h . It can be regarded as replacing ∇z(j) h L(g(z(j) h ), y) in Eq. (4)
with the gradient of L w.r.t. to some less adversarial intermediate-level perturbation ˜z(j) h . Less adversarial intermediate-level perturbations leads to less incorrect predictions, which probably aligns
better with that of the victim model.
Figure 4 shows that ILPD leads to more aligned input gradient across models, especially after the first
20 iterations. The attack success rates are compared in Figure 4(b), and it can be seen that, thanks
to the improved gradient alignment, ILPD is capable of generating more transferable adversarial
examples in comparison to I-FGSM, achieving +4.00% absolute gains at the 100-th iteration. More
detailed analyses show that the ILPD examples lead to activation masks and prediction probabilities
better aligned with those of the victim model.
In addition to our ILPD, some other intermediate-level methods can also be seen as beneficial to
gradient alignment. In particular, for ILA [20], we have
v = z(u) h − z(0) h ≈ ∥z(u) h − z(0) h ∥2
L(g(z(u) h ), y) − L(g(z(0) h ), y) ∇z(0) h L(g(z(0) h ), y), (6)
where the Taylor series is adopted to obtain the approximation. Therefore, optimizing Eq. (2) at
the j-th step of an iterative optimizer can be considered as adopting the gradient w.r.t. z(0) h as a
replacement of the gradient w.r.t. z(j) h . Without injecting noise or augmenting data at each iteration,
ILA++ [26, 16] and NAA [52] can also be approximately regarded as replacing the gradient w.r.t. z(j) h
with the gradient w.r.t. z(0) h .
In addition to these efforts, Guo et al. proposed LinBP [15] which back-propagates linearly in later
layers. It can be regarded as replacing each Di with an identity matrix for computing input gradients.
Though effective, it mainly takes care of {Di} and somehow ignores the difference of ∇zg L(zg , y)
across models.
```

## 原文图表

![page-03-image-01.png · PDF 第 3 页](assets/page-03-image-01.png)
![page-03-image-02.png · PDF 第 3 页](assets/page-03-image-02.png)
![page-04-image-01.png · PDF 第 4 页](assets/page-04-image-01.png)
![page-05-image-01.png · PDF 第 5 页](assets/page-05-image-01.png)
![page-05-image-02.png · PDF 第 5 页](assets/page-05-image-02.png)

<!-- pdf-extraction:end -->
