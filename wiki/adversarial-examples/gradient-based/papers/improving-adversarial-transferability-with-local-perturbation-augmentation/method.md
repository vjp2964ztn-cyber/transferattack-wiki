---
type: Gradient-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-09T13:09:46+00:00'
paper_title: Improving Adversarial Transferability with Local Perturbation Augmentation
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
3.1. Preliminary
Given a clean image x with dimensions C × H × W and its
ground-truth label y, as well as a model fθ parameterized
by θ. In the white-box setting, adversarial attacks aim to
generate an adversarial example xadv = x + δ such that the
model’s prediction deviates from the true label, i.e., fθ (x +
δ) ̸= y. Meanwhile, to ensure the imperceptibility of the
perturbation, the constraint ∥δ∥∞ ≤ ϵ must be satisfied,
where ϵ represents the perturbation budget. Taking I-FGSM
[19] as an example, this objective is typically achieved by
iterative optimization to maximize the loss function, which
can be formulated as:
δt = δt−1 + α · sign (∇xL(fθ (x + δt−1), y)) (1)
where L(·, ·) denotes the cross-entropy loss, α = ϵ/T is
the step size of each iteration, T is the total number of it-
erations, and δ0 = 0. In contrast, the goal of a transfer-
based attack is to utilize adversarial examples generated on
a surrogate model to mislead one or more unknown target
models. This objective can be expressed as:
arg max
δ
Efθi ∈F [L(fθi (x + δ), y)] (2)
where fθi denotes a target model, and F represents the set
of target models. However, due to the structural and para-
metric differences among models, adversarial examples that
perform well on the surrogate model often fail to achieve
comparable effects on target models. This is because the ad-
versarial perturbation is updated continuously along the di-
rection of the maximum loss, which tends to fall into sharp
(high-curvature) regions of the surrogate model’s loss land-
scape [7, 13]. As a result, the perturbation overfits the sur-
rogate model, thereby degrading the transferability of ad-
versarial examples.
3.2. Local Perturbation Augmentation
Let g(x+δt−1) = ∇xL(fθ (x+δt−1), y). Each perturbation
update can then be written as δt = δt−1 + α · ut−1, where
ut−1 = sign(g(x + δt−1)). Thus, each update step depends
on the gradient of the surrogate model evaluated at x+δt−1.
As the iteration count t increases, the final perturbation can
be expressed as a linear combination of all encountered gra-
dient directions, i.e., δT = ∑T t=1 α · ut−1. Consequently,
iterative updates based on the full perturbation vector tend
to accumulate curvature-related information that is highly
specific to the surrogate model. This model-specific adapta-
tion reduces the transferability of the resulting perturbation
across different models. To mitigate this overfitting effect,
we introduce stochastic masking during perturbation opti-
mization. The random mask constrains each update to rely
on a randomly sampled subspace, regularizing the optimiza-
tion trajectory and encouraging exploration of more diverse
directions in the input space. Therefore, the accumulation
process of the perturbation can be expressed as:
δt = δt−1 +α·ut−1, ut−1 = sign(g(x+δt−1 ⊙Mt−1)) (3)
The binary mask Mt−1 has the same dimensions as δt−1.
Each element is 0 with probability p and 1 otherwise. The
masking ratio p controls the proportion of masked pertur-
bation, thereby adjusting the effective dimensionality of
the optimization subspace. However, gradients computed
within a single subspace capture only limited, local infor-
mation about the loss landscape. To obtain more compre-
hensive and stable gradient estimates, we aggregate infor-
mation from multiple randomly sampled subspaces. As il-
lustrated in Figure 2, the aggregation strategy samples mul-
tiple masks to cover different dimensions, resulting in a
more comprehensive gradient update direction. Accord-
ingly, we employ the averaged gradient over N indepen-
dently sampled subspaces:
¯g = 1 N
N∑
i=1
gi−1(x + δt−1 ⊙ Mi−1) (4)
While stochastic masking encourages exploration in dif-
ferent subspaces, the overall perturbation magnitude is typi-
cally limited. Consequently, the exploration remains within
a small range, making adversarial examples prone to local
optima. Prior studies [12, 50] have shown that moderately
relaxing the step-size constraint can improve the transfer-
ability of adversarial examples. Unlike these methods that
directly enlarge the step size, we enhance the perturbation
by expanding its exploration range to obtain more diverse
gradients, thereby approaching the decision boundary more
effectively. Specifically, we introduce an augmentation co-
efficient β to scale the perturbation and enlarge the search
space. This process is illustrated in Figure 2. Accordingly,
20641
Gradient Direction in the Y-dimension Gradient Direction in the X-dimension Aggregated Gradient DirectionAugmented X-dimensionAugmented Y-dimension Update Direction
x

1
advx

2
advx
(a)
Retained X Dimension
x

1
advx

2
advx (b)
Retained Y Dimension
x

1
advx

2
advx (c)
Retained X Dimension
Retained Y Dimension
x

1
advx

2
advx (d)
Figure 2. Schematic of Local Perturbation Augmentation. (a) shows the plain update of x1 adv using its own gradient to obtain x2 adv.
(b) and (c) show updates using the augmented subspace gradients formed only along the X-dimension and only along the Y-dimension,
respectively. (d) shows the perturbation update using aggregated gradient information from the augmented subspaces along both the X and
Y dimensions.
Eq. (4) can be rewritten as:
¯g = 1 N
N∑
i=1
gi−1(x + δt−1 ⊙ Mi−1 · β) (5)
and the perturbation update becomes:
δt = δt−1 +α·sign( 1 N
N∑
i=1
gi−1(x+δt−1 ⊙Mi−1 ·β)) (6)
Moreover, as the perturbation accumulates across itera-
tions, the effective exploration range dynamically changes,
further mitigating overfitting in adversarial example gener-
ation. We refer to this approach as the Local Perturbation
Augmentation (LPA) strategy. Experimental results validate
the effectiveness of the proposed strategy.
3.3. Proposed Perturbation Initialization
Building upon the formulation in Eq. (6), when the iteration
step t = 0, the LPA strategy has not yet taken effect since
δ0 = 0. Moreover, because each iteration relies on locally
guided perturbations, the overall performance is highly sen-
sitive to the choice of the initial perturbation. Experimental
results also confirm this observation. Therefore, we propose
a perturbation initialization strategy that provides a more
transferable starting direction.
Recent studies [27, 33] have explored the impact of ini-
tialization perturbation on adversarial attacks. Hybrid Batch
Attack [33] utilizes perturbations from transfer-based at-
tacks as a starting point to support query-based attacks,
while Texture-Adv [27] employs handcrafted efficient ad-
versarial textures as the initialization to enhance trans-
ferability. However, the former is specifically designed
for query-based attacks, and the latter purely leverages
prior knowledge without considering methodological differ-
ences.
Algorithm 1 Local Perturbation Augmentation Attack
Input: A clean image x with ground-truth label y; a
classifier fθ ; the loss function L; adversarial perturbation δ.
Parameter: The number of iterations T ; the step size α;
decay factor µ; the perturbation budget ϵ; the number of
subspaces N; upper bound factor of the projection range η;
augmentation coefficient β; masking ratio p.
Output: An adversarial example xadv .
1: g0 = 0, δ0 = 0, m0 = 0.
2: Calculate the initial perturbation δM :
δM = Π[−η·α, η·α]
(
M(x)
)
3: Calculate the initial perturbation δ0 :
δ0 = Π[−η·α, η·α]
(
I(x + δM )
)
4: for t = 1,2,. . . ,T do
5: g = 0
6: for i = 1,2,. . . ,N do
7: Calculating the gradient in a single subspace:
gi−1 = ∇xL(fθ (x + δt−1 ⊙ Mi−1 · β), y)
8: Calculate average gradient in multiple subspaces:
g = g + gi−1 · 1 N
9: end for
10: if t = 1 then
11: δt−1 = 0
12: end if
13: Update mt by mt = µ · mt−1 + g ∥g∥1
14: Update δt by δt = δt−1 + α · sign(mt)
15: end for
16: xadv = x + δT
17: return xadv
We note that Global Momentum Initialization (GMI)
[38] employs a pre-attack procedure to initialize momen-
tum, effectively stabilizing gradient directions and guiding
momentum-based attacks toward more foresighted direc-
tions. Owing to its foresightedness, the momentum pro-
20642
Sample Point of Sampling Update Direction
x

1
advx

2
advx
3
advx
(a) LPAA
x

1
advx

2
advx
3
advx (b) Random sampling strategy
Figure 3. Comparison of different sampling strategies for gradient
aggregation. We ignore the differences from the first two perturba-
tion updates. (a) illustrates the characteristics of LPAA as a sam-
pling strategy, while (b) shows the neighborhood random sampling
strategy, where the dashed box represents the boundary of the sam-
pling region.
vided by GMI reveals the vulnerability direction of deep
neural networks. Inspired by this idea but differing from
GMI, which initializes the momentum itself, we convert the
momentum direction obtained by GMI into an initial per-
turbation to support our strategy. We term this as GMIPI.
Specifically, we define it as:
δM = Π[−η·α, η·α](M(x)) (7)
where M(x) represents the momentum direction computed
by GMI, and Π[−η·α, η·α](·) projects it onto the perturbation
domain [−η · α, η · α], and the coefficient η controls the
upper bound of this projection.
However, δM only provides a general direction and can-
not be effectively integrated into our framework. To rectify
this initialization, we further apply the LPA strategy intro-
duced in the previous subsection:
δ0 = Π[−η·α, η·α]
(
I(x + δM )
)
(8)
where I(·) denotes the LPA operation. We refer to
Π[−η·α, η·α]
(
I(x)
)
as LPAPI. The combination of GMIPI
and LPAPI, as defined in Eq. (8), constitutes our overall Per-
turbation Initialization (PI) strategy. Importantly, the ini-
tialized perturbation δ0 serves only as a directional prior for
the first iteration, and subsequent updates proceed indepen-
dently.
Finally, by integrating LPA and PI and further incorpo-
rating a momentum mechanism, we form the complete Lo-
cal Perturbation Augmentation Attack (LPAA) framework.
The full algorithm is summarized in Algorithm 1.
3.4. Compared with Random Neighborhood Sam-
pling
In essence, our strategy can be regarded as a perturbation-
based neighborhood sampling strategy. In previous works
[11, 13, 39, 52], neighborhood sampling is formulated as
x + δt−1 + τ, where τ ∼ U [−γ · ϵ, γ · ϵ] denotes random
noise, and γ controls its amplitude.
Methods such as VMI-FGSM [39] and GRA [52] adopt
this strategy along with an aggregation mechanism, and this
combined approach is further utilized by PGN [13] and
GAA [11] to locate flat local optima. In fact, this combined
strategy inherently aims to achieve high loss values within
the local neighborhood, thereby reflecting the property of a
flat local optimum (see the discussion in Appendix A.).
In contrast, our method introduces additional stochas-
ticity through Mt−1, which controls the size of the sub-
space, and utilizes β to regulate the sampling range. As
illustrated in Figure 3, our approach performs neighborhood
sampling directly on the perturbation itself through the aug-
mented subspace, resulting in a broader sampling range and
more consistent update directions. In comparison, previous
neighborhood sampling strategies conduct sampling around
the iterative point, yielding a much smaller sampling region.
Our empirical results demonstrate that replacing the
neighborhood sampling strategy of existing state-of-the-art
methods with ours leads to a more substantial improvement
in the transferability of adversarial examples, highlighting
the effectiveness of our proposed approach.
```

## 原文图表

![figure2.png · PDF 第 4 页](assets/figure2.png)
![figure3.png · PDF 第 5 页](assets/figure3.png)

<!-- pdf-extraction:end -->
