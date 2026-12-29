---
type: Gradient-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Staircase Sign Method for Boosting Adversarial Attacks
section: method
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2104.09722v2
  title: Staircase Sign Method for Boosting Adversarial Attacks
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
3.1. Problem Formulation
Before introducing our algorithm in detail, we ﬁrst de-
scribe the background knowledge of generating adversarial
examples. Given a DNN network f (x) : x∈X −→ y ∈
Y, it takes an input x (e.g., a clean image) to return its true
label y. For targeted attacks1, it requires us to ﬁnd a rela-
tively small perturbation δ to satisfy f (x∗) = y∗, where
x∗ = x + δ is the generated adversarial example and y∗ is
the preset target label.
To make the resultant adversarial examples are percep-
tually indistinguishable from the clean ones, the adversary
usually sets a small perturbation upper bound ϵ, and lets
‖δ‖∞ ≤ ϵ. By minimizing the loss function J (x∗,y∗),
e.g., cross entropy loss, the constrained optimization prob-
lem can be denoted as:
arg min
x∗ ∈X
J (x∗,y∗), s.t. ‖x∗ −x‖∞≤ϵ. (1)
For targeted attacks (e.g., take basic I-FGSM as an ex-
amples) the resultant adversarial example at iteration t + 1
can be formally written as:
x∗ t+1 = clipx,ϵ{x∗ t −α· sign ( ∇x∗ t J (x∗ t ,y∗) ) }, (2)
where clipx,ϵ (·) keeps the adversarial example x∗ within
the ϵ-ball of x, and α is the step size.
3.2. Rethinking the Sign Method
Recently, FGSM-based algorithms plays a key role in
the ﬁeld of transferability. Particularly, these attacks are
all based on SM to generate adversarial examples. In ad-
dition to the linear hypothesis [12], the motivation of SM
is to modify more information for each pixel than directly
adding the gradient, especially for single-step attacks. Be-
sides, manipulating the gradients by SM for iterative attacks
can quickly reach the boundary of 𝓁∞-ball with only a few
iterations [5, 6].
However, the transferability of adversarial examples is
mainly based on the phenomenon that decision boundaries
of different models are similar. Since targeted attacks need
to guide the adversarial examples into a speciﬁc territory
1Non-targeted attacks are discussed in Appendix Sec.3
3
of the target class, directly applying SM inevitably dis-
cards signiﬁcant information of the gradient of the substi-
tute model. As the example shown in Figure 2, the direction
derived from the SM signiﬁcantly deviates from the gradi-
ent of the victim model. Consequently, the resultant pertur-
bation deviates from the target territory, thus decreases the
transferability.
3.3. Staircase Sign Method
Motivated by the limitation of SM, we propose a novel
Staircase Sign Method (S2M) to alleviate this problem.
Figure 2 depicts the difference between sign function and
our proposed staircase sign function. Since our method
merely manipulates the gradient at each iteration, it can be
generally integrated into the family of FGSM algorithms.
For simplicity purpose, we only take our variant I-FGS2M
(summarized in Algorithm 1) as an example to show the
integration process.
Technically, our method can be mainly divided into four
steps. Firstly, as with the other methods, e.g., [6, 10, 44, 45,
49], we need to compute the gradient Gt at t-iteration of
the substitute model with respect to the input (in line 5):
Gt = ∇x∗ t J (x∗ t ,y∗) (3)
Secondly, we calculate the p−th percentile gp of |Gt| (in
line 7) according to the number of staircase K, where
p ranges from 100/K to 100 with the percentile interval
τ = 100/K. Thirdly, we assign the staircase weights Wt
according to gp t by Eq. (4) (in line 8):
Wt =



τ
100 , g0 t ≤|Gi,j t |≤gτ t,
3τ
100 , gτ t <|Gi,j t |≤g2τ t , ...
(2k+1)τ
100 , gp−τ t <|Gi,j t |≤gp t, ...
(2K−1)τ
100 , g100−τ t <|Gi,j t |≤g100 t .
(4)
where k ranges from 0 to K− 1, and also equals to p/τ− 1.
As a result, our Wt is bounded in [1/K, 2 − 1/K] ⊆ [0, 2].
Finally, combined with the sign direction of Gt, we rewrite
Eq. 2 to craft our adversarial examples x∗ t (in lines 11):
x∗ t+1 = clipx,ϵ{x∗ t −α· sign (Gt) ⊙Wt}, (5)
where ⊙ is Hadamard product.
Proposition 1 Assume that Wt is i.i.d. (subject to the
uniform distribution) for all t∈ [0,T − 1] , the adversarial
examples can reach the boundary of ε-ball.
Proof. Due to the fact that ‖·‖∞ = max (abs (·)), here
we only discuss Wi,j t (the element of the i-th row and j-th
column of Wt) which is also i.i.d. Therefore,
‖‖‖‖‖ T−1∑ t=0 α· sign (Gt) ⊙Wt ‖‖‖‖‖ ∞ = ‖‖‖‖‖ T−1∑ t=0 α·Wi,j t ‖‖‖‖‖ ∞
= α·
T−1∑
t=0
Wi,j t .
(6)
Besides,
E(Wi,j t ) =
K−1∑
k=0
1
K · (2k + 1)τ 100
= 1 100K · (τ + 3τ + ... + (2K− 1) τ )
= Kτ 100 = 1
(7)
So we have:
E
(‖‖‖‖‖ T−1∑ t=0 α· sign (Gt) ⊙Wt ‖‖‖‖‖ ∞ ) = α· T−1∑ t=0 E ( Wi,j t )
= α·T
= ε
(8)
In fact, S2M is equivalent to applying adaptive weight for
each pixel in sign noise. With the help of our S2M, the poor
gradient estimation problem caused by SM can be effec-
tively alleviated. As demonstrated in Figure 3, the cosine
similarity between the gradients (a) and the perturbations
manipulated by our proposed S2M (c) is up to 0.84, while
the result of SM is only 0.64. Please note that our S2M does
not aim to make the cosine similarity close to 1.0. This
is because the victim model is only similar to the substi-
tute model, but it cannot be exactly the same. As demon-
strated in Figure 2(c), “overﬁtting” on the substitute model
will also enlarge the gap with the victim model.
The adversarial examples are shown in Figure 1. Com-
pared with I-FGSM which cannot effectively decrease the
conﬁdence of true class, our proposed variant successfully
misleads the model to classify our resultant adversarial ex-
amples as the pre-set target classes.
3.4. Attacking an Ensemble of Models
To craft adversarial examples with high transferability,
attacking an ensemble of models [5,25] is an effective strat-
egy, especially for black-box attacks. It is mainly because
crafting adversarial examples on multiple models has the
potential to capture the global optimal attack region easily.
In this paper, we follow the ensemble strategy of [5], which
fuses the logits (the output before the softmax) of an ensem-
ble of M models:
l (x) =
M∑
m=1
umlm (x) , (9)
4
(a) w/o SM and   M (b) w/ SM (c) w/   M
1.00 0.64 0.84
Figure 3. We visualize the perturbations of an image at the ﬁrst
iteration. All perturbations are normalized to [0, 1]. (a): the
gradient of an ensemble of Inc-v4 [38], IncRes-v2 [38] and Res-
152 [14]; (b)&(c): the results of SM and S2M (K = 64) w.r.t.
(a). The numbers in the lower right corner indicate the average
cosine similarity between (a) and the other two perturbations on
1,000 images. Notably, our S2M not only keeps the perturbation
magnitude but also has higher cosine similarity to (a).
where lm (·) is the logits of m-th model, and um is its en-
semble weight with um>0 and ∑M m=1 um = 1.
Algorithm 1: I-FGS2M
Input : The cross-entropy loss function J of our
substitute model; iterations T ; 𝓁∞
constraint ϵ; a clean image x (Normalized
to [−1, 1]) and its corresponding true label
y; the target label y∗; the number of
staircase K (≥ 2);
Output: The adversarial example x∗;
1: x∗ 0 = x;
2: α = ϵ/T ; τ = 100/K;
3: Initialize staircase weights W to 0, and p to 100/K;
4: for t← 0 to T do
5: Gt = ∇x∗ t J (x∗ t ,y∗);
6: for k← 0 to K do
7: calculate the p-th percentile gp t of |Gt|;
8: Wt =



τ
100 , g0 t ≤|Gi,j t |≤gτ t,
3τ
100 , gτ t <|Gi,j t |≤g2τ t , ...
(2k+1)τ
100 , gp−τ t <|Gi,j t |≤gp t, ...
(2K−1)τ
100 , g100−τ t <|Gi,j t |≤g100 t .
9: p = p + τ
10: end for
11: x∗ t+1 = clipx,ϵ{x∗ t −α· sign (Gt) ⊙Wt};
12: x∗ t+1 = clip ( x∗ t+1,−1, 1 ) ;
13: end for
14: Return x∗ = x∗ T ;
```

<!-- pdf-extraction:end -->
