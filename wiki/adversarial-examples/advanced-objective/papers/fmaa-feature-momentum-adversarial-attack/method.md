---
type: Advanced objective
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Enhancing the Transferability via Feature-Momentum Adversarial Attack
section: method
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2204.10606v1
  title: Enhancing the Transferability via Feature-Momentum Adversarial Attack
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
3 Methodology
In this section, we describe the details of the pro-
posed Feature-Momentum Adversarial Attack (FMAA). Our
method is motivated by that the category-relevant feature is
more general across models and considering the knowledge
over iterations can better guide the disturbance of category-
relevant features.
3.1 Problem Formulation
Denote F : x → y as the mapping function of classiﬁer F,
where x denotes the clean input image, y denotes its corre-
sponding true label and θ is the parameters of the classiﬁer.
Our goal is to seek the adversarial image xadv, which has a
small distortion compared to the clean image x, but can make
the prediction go wrong, i.e., F (xadv; θ) ⁄= y. Denote L as
the original objective function used in training of classiﬁer
(e.g., cross-entropy). Thus the problem of generating adver-
sarial image xadv can be formulated as
arg max
xadv
L(xadv,y; θ), s.t. ||xadv −x||∞ ≤ϵ, (1)
where ϵ is the budget of adversarial perturbations. Note in the
black-box setting, the parameters θ are unknown to attackers,
which obstacles the optimization of the above equation. The
transferable adversarial attack can avoid this problem by dis-
turbing a source model that the parameters can be accessed by
attackers, and then improving the transferability of adversar-
ial perturbations to attack the target model F. Typically, the
generation of transferable adversarial perturbation uses itera-
tive steps to optimize the above equation (e.g., MIM [Dong et
al., 2018], FIA [Wang et al., 2021], etc).
3.2 Feature-Momentum Adversarial Attack
Our method focuses on generating a dynamical guidance map
that leads to disturbing the category-relevant features. Intu-
itively, we can utilize the gradient with respect to the feature
as the guidance map to indicate category-relevant features.
Suppose that we attack the i-th layer of classiﬁer F and de-
note the feature of i-th layer as Fi(x; θ). Thus the gradient
on this feature can be denoted as ∇Fi(x;θ)L(x,y; θ). Simi-
lar to existing methods, our method also follows the iterative
way to generate adversarial perturbations. In this scenario,
a ﬁxed guidance map can not fully represent the category-
relevant feature as the image is changed after each iteration.
Therefore, we propose feature momentum to generate a more
precise guidance map at each iteration.
Deﬁnition 1 Feature Momentum. Given an input image x,
a classiﬁer F with parameters θ and the objective function
L, the feature momentum of i-th layer at t-th iteration can be
deﬁned as
βt+1 = λ·βt + ∇Fi(xt;θ)L(xt,y; θ) ||∇Fi(xt;θ)L(xt,y; θ)||1 . (2)
In this way, the guidance map is updated partially based on
the knowledge at previous iterations, thus it can represent
the category-relevant feature consistently with iteration go-
ing. Since the gradients calculated on one speciﬁc model
can contain the traces speciﬁc to the model itself, we em-
ploy an aggregation strategy [Wang et al., 2021] to reduce
those traces. Speciﬁcally, we utilize random transformation
(e.g., masking) on the input image to create several variants
and then average the gradients over these variants as the ﬁnal
gradients. Thus the gradients at i-th layer can be rewritten as
1
n
∑ ∇Fi(T (x);θ)L(T (x),y; θ), where T (·) denotes the ran-
dom transformation applied on images.
Given the guidance map, we can design objective functions
to disturb features more effectively. The higher value in the
guidance map indicates the spot in the feature is more critical.
Thus spending more effort to disturb these spots can greatly
affect the feature. Then the objective function can be deﬁned
as
J (xadv; x,θ,β) = ∑ β⊙Fi(xadv; θ), (3)
where ⊙ denotes the element-wise multiplication. We utilize
MIM [Dong et al., 2018] to optimize this objective. The al-
gorithm procedure is shown in Alg. 1. The comparison of our
method and existing methods is shown in Fig. 2.
Algorithm 1 Feature Momentum Adversarial Attack
Input: classiﬁer F with parameters θ; input image x; per-
turbation budget ϵ; maximum iteration number T ; feature-
momentum weight λ.
Output: adversarial image xadv.
t = 0,β0 = 0,g0 = 0,xadv 0 = x
while t<T do
// Updating feature momentum for feature disturbance
βt+1 = λ·βt +
∇Fi (xadv t ;θ) L(xadv t ,y;θ)
||∇Fi (xadv t ;θ) L(xadv t ,y;θ)||1
// Updating gradient momentum for objective optimiza-
tion
gt+1 = µ·gt +
∇xadv t J (xadv t ;x,θ,βt+1 )
||∇xadv t J (xadv t ;x,θ,βt+1 )||1
xadv t+1 = Clipϵ{xadv t −α· sign(gt+1)}
t = t + 1
end while
ℒ
𝒥
𝛽𝑡 𝛽𝑡+1
ℒ
𝒥
𝑥𝑡 𝑎𝑑𝑣 𝑥𝑡+1 𝑎𝑑𝑣
ℒ
𝒥
𝛽
ℒ
𝒥
𝑥𝑡 𝑎𝑑𝑣 𝑥𝑡+1 𝑎𝑑𝑣
𝛽
𝑥0 𝑥0
(a) (b)
Figure 2: The comparison of (a) existing methods and (b) our
method. β denotes guidance map. Our method dynamically updates
the guidance map using feature momentum.
```

## 原文图表

![fig2-guidance-map-comparison.png · PDF 第 3 页](assets/fig2-guidance-map-comparison.png)

<!-- pdf-extraction:end -->
