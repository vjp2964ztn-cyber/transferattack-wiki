---
type: Advanced objective
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T07:37:12+00:00'
paper_title: Feature Importance-aware Attack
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
p = ∞ in this work. Many methods have been proposed
to solve the above optimization problem, e.g., Fast Gra-
dient Sign Method (FGSM) [10], Basic Iterative Method
(BIM) [18], Momentum Iterative Method (MIM) [5], etc.
However, optimizing Eq. 1 requires explicit access to the
parameters of fθ , while this is impractical in black-box at-
tacking. Therefore, a feasible solution is to optimize on an
analogous model fϕ (i.e., the source model) with accessible
parameters ϕ, thus generating highly transferable adversar-
ial examples to attack the target model fθ .
Original Images Raw Features Raw Gradients Aggregate GradientsAggregate Features
Figure 3. Visualization of feature maps and corresponding gradi-
ents at the layer Conv3 3 of VGG16. Raw features and gradients
are obtained from the original images, and aggregate features and
gradients are obtained from multiple transforms (i.e., random pixel
dropping) of the original images.
4. Feature Importance-aware Attack
Empirical studies from most DNN-based classifiers, e.g.,
Inception [29] and ResNet [11], have shown that deep mod-
els tend to extract semantic features, which are object-aware
discriminative and thus effectively boost classification ac-
curacy. Intuitively, disrupting those object-aware features
that dominate the decision of all models could benefit the
transferability of adversarial examples. However, different
networks also extract exclusive features to better fit them-
selves to the data domain, which results in model-specific
feature representation. Without awareness of such charac-
teristics, existing adversarial attacks tend to craft adversar-
ial examples by indiscriminately distorting features against
a source model, thus trapped into model-specific local opti-
mum and significantly degrading the transferability. There-
fore, avoiding such local optimum is a key to transferability.
More specifically, the generation of adversarial examples
needs to be guided by model-agnostic critical features from
the source model, which is referred to as feature impor-
tance. Fig. 2 overviews the proposed feature importance-
aware transferable attack (FIA), where aggregate gradient
(detailed in Section 4.1) can effectively avoid local opti-
mum and represent transferable feature importance. Then,
7641
...
Gradient
Backpropagation
pd
Randomly Mask Element-wise Add
...
...
...
...
...
Masked Image Gradient
Original Image
...
grad_1
grad_2
grad_3
grad_n
img_1
img_2
img_3
img_n
Aggregate Gradient
0.6 -0.3 0.5 0.4
0.4 -0.3 0.8 0.3
0.3 -0.2 0.7 0.6
0.1 0.5 0.2 -0.4
0.3 -0.2 0.3 0.4
-0.1 -0.3 0.3 0.2
0.4 -0.4 0.6 0.5
0.2 0.4 0.1 0.2
0.1 0.3 0.5 0.4
0.4 -0.3 0.7 0.6
0.2 -0.2 -0.2 0.3
0.1 0.2 0.4 0.5
0.2 0.1 -0.2 -0.3
0.6 -0.3 0.7 0.1
0.2 -0.5 0.5 0.4
0.3 0.4 -0.2 0.3
0.1 0.3 0.2 0.4
0.1 -0.4 0.6 0.3
-0.1 0.3 0.5 0.4
0.3 0.2 0.4 -0.2
pd
pd
pd
pd
Figure 4. Illustration of the aggregate gradient. The gradients are
obtained from multiple random masked images, and the final ag-
gregate gradient (i.e., feature importance) is represented by aver-
aging these gradients.
aggregate gradient serves as weights in the optimization to
distort important features (discussed in Section 4.2), i.e., re-
ducing features with positive weights and increasing those
corresponding to negatives.
4.1. Feature Importance by Aggregate Gradient
For simplicity, let f denote the source model, and the
feature maps from the k-th layer are expressed as fk(x).
Since feature importance is proportional to how the features
contribute to the final decision, an intuitive strategy is to
obtain the gradient w.r.t. fk(x) as written in the following.
∆x k = ∂l (x, t) ∂fk(x) , (2)
where l(·, ·) denotes the logit output with respect to the true
label t. However, the raw gradient ∆x k would carry model-
specific information. As shown in Fig. 3, the raw gradi-
ent maps and raw feature maps are both visually noisy, i.e.,
pulses and large gradient on non-object regions, which may
be caused by the model-specific solution space.
To suppress model-specific information, we propose the
aggregate gradient, which aggregates gradients from ran-
domly transformed x as shown in Fig. 4. The transforma-
tion is supposed to distort image details but preserve the
spatial structure and general texture. Since semantically
object-aware/important features/gradients are robust to such
transformation but model-specific ones are vulnerable to the
transforms, those robust/transferable features/gradients will
be highlighted after aggregation, while the others would be
neutralized. In this paper, we adopt random pixel dropping
(i.e., randomly mask) with the probability pd. Therefore,
the aggregate gradient can be expressed in the following.
¯∆x k = 1 C
N∑
n=1
∆
x⊙M n pd
k , Mpd ∼ Bernoulli(1 − pd), (3)
where the Mpd is a binary matrix with the same size as x,
and ⊙ denotes the element-wise product. The normalizer
C is obtained by ℓ2-norm on the corresponding summa-
tion term. The ensemble number N indicates the number
Algorithm 1: Feature Importance-aware Attack
Input: The original clean image x, classification
model f , intermediate layer k, drop
probability pd and ensemble number N in
aggregate gradient, max perturbation ϵ, and
the number of iteration T .
Output: The adversarial image xadv .
Initialize:∆ = 0, g0 = 0, µ = 1, α = ϵ/T
Obtain aggregate gradient:
for n = 0 to N - 1 do
∆ = ∆ + ∆
x⊙M n pd
k
∆ = ∆ ∥∆∥2
Construct optimization objective:
L(xadv ) = ∑ ( ∆ ⊙ fk(xadv ) )
Update xadv by momentum iterative method:
for t =0 to T - 1 do
gt+1 = µ · gt + ∇xL
(
xadv t ) ‖‖∇xL ( xadv t )‖‖ 1
xadv t+1 = Clipx,ϵ { xadv t − α · sign (gt+1) }
return xadv T
of random masks applied to the input x. Fig. 4 illustrates
the process of gradient aggregation. The aggregate gradient
¯∆x k highlights the regions of robust and critical object-aware
features that can guide the adversarial example towards the
more transferable direction. Fig.3 visualizes the aggregate
gradient, which is cleaner and focuses more on the objects
as compared to the raw gradient, providing better feature
importance in the transferable perspective.
4.2. Attack Algorithm
Utilizing the aforementioned feature importance (i.e.,
aggregate gradient ¯∆x k ), we design the loss function Eq. 4 to
guide the generation of adversarial example xadv by explic-
itly suppress important features. For simplicity, we denote
¯∆x k as ∆ in the rest of this paper.
L(xadv ) = ∑ ( ∆ ⊙ fk(xadv ) ) . (4)
Intuitively, the important features will yield relatively
higher intensity in ∆, which indicates the efforts of cor-
recting the features to approach the true label, and the sign
of ∆ provides the correcting direction. The objective of
generating transferable adversarial examples is to decrease
important features with positive ∆ and increase those cor-
responding to negative ∆. Therefore, it is straightforward
to achieve this goal by minimizing Eq. 4. Finally, substi-
tute the Eq. 4 into Eq. 1, we get the proposed objective for
7642
Table 1. Success rate of different attacks against normally trained models. The first column shows source models, and the first row lists
target models. FIA is our method and FIA+PIDIM is the combination of FIA and PIDIM. “*” indicates white-box attack since the target
model is the source model, and the best results are highlighted in bold.
Attack Inc-v3 Inc-v4 IncRes-v2 Res-50 Res-152 Vgg-16 Vgg-19
MIM 100.0%* 41.6% 38.8% 33.1% 29.7% 38.6% 38.3%
DIM 99.6%* 64.6% 59.6% 40.7% 36.3% 47.6% 46.4%
PIM 97.9%* 55.8% 51.5% 53.3% 46.3% 61.6% 60.5%
PIDIM 98.1%* 70.5% 66.4% 61.8% 56.3% 57.7% 56.0%
NRDM 98.2%* 68.1% 59.9% 47.5% 37.1% 49.9% 50.5%
FDA 98.7%* 71.9% 66.3% 48.4% 37.1% 51.9% 53.0%
FIA 98.3%* 83.5% 80.6% 70.4% 64.9% 71.4% 73.3%
Inc-v3
FIA+PIDIM 98.8%* 87.8% 85.7% 79.7% 74.4% 82.4% 84.1%
MIM 60.2% 52.5% 99.3%* 40.1% 36.1% 46.9% 43.8%
DIM 75.2% 71.3% 97.1%* 50.9% 43.7% 51.5% 51.4%
PIM 66.8% 62.9% 99.6%* 56.2% 50.8% 64.4% 63.5%
PIDIM 80.5% 78.0% 98.5%* 56.6% 50.1% 62.5% 62.6%
NRDM 65.0% 55.5% 75.3%* 53.0% 44.0% 49.4% 49.1%
FDA 64.3% 53.7% 76.0%* 50.2% 41.0% 53.5% 53.9%
FIA 81.1% 77.5% 89.2%* 71.8% 68.9% 71.4% 71.4%
IncRes-v2
FIA+PIDIM 84.2% 79.7% 91.6%* 79.0% 78.4% 80.6% 79.9%
MIM 57.2% 48.2% 45.7% 90.6% 99.8%* 72.8% 72.9%
DIM 80.3% 72.2% 72.6% 95.0% 99.9%* 88.4% 88.0%
PIM 66.0% 56.4% 51.1% 92.3% 100.0%* 83.2% 82.5%
PIDIM 82.2% 76.6% 77.0% 96.7% 99.8%* 91.2% 89.9%
NRDM 64.5% 59.1% 51.2% 87.7% 95.4%* 79.3% 79.3%
FDA 60.7% 52.3% 48.0% 85.0% 95.3%* 75.0% 75.0%
FIA 85.3% 81.1% 77.8% 96.8% 99.5%* 91.5% 91.5%
Res-152
FIA+PIDIM 90.3% 85.9% 85.6% 98.2% 99.5%* 95.8% 95.7%
MIM 80.3% 81.1% 74.6% 89.3% 84.4% 100.0%* 96.5%
DIM 87.2% 87.0% 80.9% 92.0% 87.8% 99.8%* 98.9%
PIM 84.1% 82.0% 75.6% 91.1% 85.9% 100.0%* 98.9%
PIDIM 89.1% 89.5% 84.7% 93.8% 90.8% 99.9%* 98.8%
NRDM 73.6% 72.8% 57.1% 77.5% 73.0% 93.2%* 91.1%
FDA 76.1% 76.7% 64.0% 81.7% 78.7% 95.7%* 95.7%
FIA 95.7% 95.6% 92.3% 97.3% 95.3% 99.8%* 99.6%
Vgg-16
FIA+PIDIM 97.6% 97.5% 93.8% 98.2% 96.4% 99.8%* 99.8%
feature importance-aware transferable adversarial attack.
arg min
xadv
L
(
xadv ) , s.t. ‖‖x − xadv ‖‖ ∞ ≤ ϵ. (5)
There are many existing gradient-based attack methods
aiming to solve the above objective function Eq. 5, e.g.,
BIM [18], MIM [5], etc. Given the superior performance
of MIM, we adopt this method to solve Eq. 5, and the de-
tails are shown in Algorithm 1.
4.3. Drawback of Related Attacks
It is worth to further emphasize the advantage of feature
importance awareness over related feature-based attacks,
i.e., NRDM [24] and FDA [7]. For better illustration, their
loss functions are written in Eq. 6 and 7, respectively
LN RDM =
‖‖fk(xadv ) − fk(x) ‖‖ 2 , (6)
where ℓ2-norm is adopted to simply measure the feature dis-
tortion, which indiscriminately disturbs the features.
LF DA = log(D(fk(xadv ) | fk(x) < Ck(h, w)))
− log(D(fk(xadv ) | fk(x) > Ck(h, w))) (7)
where D(·) is the ℓ2-norm, and Ck(h, w) represents the
mean activation values across channels.
From the objective functions, NRDM simply optimizes
the feature distortion between original images and adver-
```

## 原文图表

![page-04-image-01.png · PDF 第 4 页](assets/page-04-image-01.png)
![page-04-image-02.png · PDF 第 4 页](assets/page-04-image-02.png)
![page-04-image-03.png · PDF 第 4 页](assets/page-04-image-03.png)
![page-04-image-04.png · PDF 第 4 页](assets/page-04-image-04.png)
![page-04-image-05.png · PDF 第 4 页](assets/page-04-image-05.png)

<!-- pdf-extraction:end -->
