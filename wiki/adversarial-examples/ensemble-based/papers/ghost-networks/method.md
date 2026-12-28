---
type: Ensemble-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Learning Transferable Adversarial Examples via Ghost Networks
section: method
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1812.03413v3
  title: Learning Transferable Adversarial Examples via Ghost Networks
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
Ghost Networks
The goal of this work is to learn transferable adversarial ex-
amples. Given a clean image I, we want to ﬁnd an adver-
sarial example Iadv = I + r, which is still visually similar
to I after adding adversarial noise ‖r‖∞ < ϵ but fools the
classiﬁer.
Without additional cost, we generate a huge number of
ghost networks from a single trained model for later at-
tack by applying feature-level perturbations to non-residual
and residual based networks in the next two subsections re-
spectively. Then we present an efﬁcient customized fusion
method, longitudinal ensemble, leading to ensemble a huge
amount of ghost networks possible.
Dropout Erosion
Revisit Dropout. Dropout (Srivastava et al. 2014) is one of
the most popular techniques in deep learning. By randomly
dropping out units from the model during training phase,
dropout can prevent deep neural networks from overﬁtting.
Let xl be the activation in the lth layer, at training time, the
output yl after the dropout layer can be mathematically de-
ﬁned as
yl = rl ∗xl,
rl ∼ Bernoulli(p), (4)
where ∗ denotes an element-wise product and Bernoulli(p)
denotes the Bernoulli distribution with the probability p of
elements in rl being 1. At the test time, units in xl are always
present, thus to keep the output yl the same as the expected
output at the training time, yl is set to be pxl.
Perturb Dropout. Dropout provides an efﬁcient way of ap-
proximately combining different neural network architec-
tures and thereby prevents overﬁtting. Inspired by this, we
propose to generate ghost networks by inserting the dropout
layer. To make ghost networks as diverse as possible, we
densely apply dropout to every block throughout the base
network, rather than simply enable default dropout lay-
ers (Carlini and Wagner 2017a). From our preliminary ex-
periments, the latter cannot provide transferability. There-
fore, diversity is not limited to high-level features but ap-
plied to all feature levels.
Let fl be the function between the ith and (i + 1)th
layer, i.e., xl+1 = fl(xl), then the output gl(xl) after ap-
plying dropout erosion is
gl(xl) = fl
(rl ∗xl
1 − Λ
)
,
rl ∼ Bernoulli(1 − Λ),
(5)
where Λ = 1 −p, and p has the same meaning as in Eq. (4),
indicating the probability that xl is preserved. To keep the
expected input of fl(·) consistent after erosion, the activa-
tion of xl should be divided by 1 − Λ.
During the inference, the output feature after (L− 1)-th
dropout layer (L>l) is
xL = gL−1 ◦gL−2 ◦gL−3 ◦···◦gl(xl), (6)
where ◦ denotes composite function, i.e., g ◦ f(x) =
g (f(x)).
By combining Eq. (5) and Eq. (6), we observe that when
Λ = 0 (means p = 1), all elements in rl equal to 1. In
this case, we do not impose any perturbations to the base
network. When Λ gradually increases to 1 (p decreases to
0), the ratio of elements dropped out is Λ. In other words,
(1 − Λ) of elements can be back-propagated. Hence, larger
Λ implies a heavier erosion on the base network. Therefore,
we deﬁne Λ to be the magnitude of erosion.
When perturbing dropout layers, the gradient in back-
propagation can be written as
∂xL
∂xl
=
∏
l≤i<L
( ri
1 − Λ ∗ ∂ ∂xi fi (ri ∗xi 1 − Λ )) . (7)
𝒙𝒍
𝒙𝒍
𝒙𝒍+𝟏
𝑭(𝒙𝒍, 𝑾𝒍) 𝝀𝒍𝒙𝒍
𝒙𝒍
𝒙𝒍+𝟏
𝑭(𝒙𝒍, 𝑾𝒍)
(a) (b)
Figure 2: An illustration of skip connection (a, Eq. (8)) and
skip connection erosion (b, Eq. (9)).
As shown in Eq. (7), deeper networks with larger L are in-
ﬂuenced more easily according to the product rule. We will
experimentally analyze the impact of Λ in the experiments
part.
Generate Ghost Network. The generation of ghost net-
works via perturbing dropout layer proceeds in three steps:
1) randomly sample a parameter set from the Bernoulli dis-
tribution r = {r1,r2...,rl,...,rL}; 2) apply Eq. (5) to the
base network with the parameter set r and get the perturbed
network; 3) repeat step 1) and step 2) to independently sam-
ple r for N times and obtain a pool of ghost networks
M = {M1,M2,...,MN} which can be used for adversar-
ial attacks.
Skip Connection Erosion
Revisit Skip Connection. He et al. (2016a) propose skip
connections in CNNs, which makes it feasible to train very
deep neural networks. The residual block is deﬁned by
xl+1 = h(xl) + F (xl,Wl), (8)
where xl and xl+1 are the input and output to the l-th resid-
ual block with the weights Wl. F (·) denotes the residual
function. As suggested in He et al. (2016b), it is crucial to
uses the identity skip connection, i.e., h(xl) = xl, to fa-
cilitate the residual learning process, otherwise the network
may not converge to a good local minima.
Perturb Skip Connection. Following the principle of skip
connection, we propose to perturb skip connections to gen-
erate ghost networks.
Speciﬁcally, the network weights are ﬁrst learned using
identity skip connections, then switched to the randomized
skip connection (see Fig. 2). To this end, we apply random-
ized modulating scalar λl to the l-th residual block by
xl+1 = λlxl + F (xl,Wl), (9)
where λl is drawn from the uniform distribution U[1 −
Λ, 1 + Λ]. One may have observed several similar formula-
tions on skip connection to improve the classiﬁcation perfor-
mance, e.g., the gated inference in Veit and Belongie (2018)
and lesion study in Veit, Wilber, and Belongie (2016). How-
ever, our work focuses on attacking the model with a ran-
domized perturbation on skip connection, i.e., the model is
not trained via Eq. (9).
MNM2
+
M1 ... MN-1
(a)
...
1st Iter.
MNM2M1 MN-1
2nd Iter. (N-1)-th Iter. N-th Iter.
(b)
Figure 3: The illustration of the standard ensemble (a) and
the proposed longitudinal ensemble (b).
During inference, the output after (L− 1)th layer is
xL = (
L−1∏
i=l
λi)xl +
L−1∑
i=l
(
L−1∏
j=i+1
λj)F (xi,Wi). (10)
The gradient in back-propagation is then written as
∂xL
∂xl
= (
L−1∏
i=l
λi) +
L−1∑
i=l
(
L−1∏
j=i+1
λj)∂F (xi,Wi) ∂xl . (11)
Similar to the analysis of dropout erosion, we conclude from
Eq. (10) and Eq. (11) that a larger Λ will have a greater in-
ﬂuence on the base network and deeper networks are easily
inﬂuenced.
Generate Ghost Network. The generation of ghost net-
works via perturbing skip connections is similar to that via
perturbing the dropout layer. The only difference is we need
to sample a set of modulating scalars λ = {λ1,λ2,...,λL}
from the uniform distribution for each skip connection.
Longitudinal Ensemble
The existing iteration-based ensemble-attack approach (Liu
et al. 2017) require averaging the outputs (e.g., logits, clas-
siﬁcation probabilities, losses) of different networks. How-
ever, such a standard ensemble is too costly and inefﬁcient
for us because we can readily obtain a huge candidate pool
of qualiﬁed neural models by using Ghost Networks.
To remedy this, we propose longitudinal ensemble, a spe-
ciﬁc fusion method for Ghost Networks, which constructs
an implicit ensemble of the ghost networks by randomiz-
ing the perturbations during iterations of adversarial attack
(e.g., I-FGSM (Kurakin, Goodfellow, and Bengio 2017a)
and MI-FGSM (Dong et al. 2018)). Suppose we have a base
model B, which can generate a pool of networks M =
{M1,M2,...,MN}, where N is the model number. The crit-
ical step of longitudinal ensemble is that at the j-th itera-
tion, we attack the ghost network Mj only. In comparison,
for each iteration, standard ensemble methods require fus-
ing gradients of all the models in the model pool M, leading
to high computational cost. We illustrate the difference be-
tween the standard ensemble and the longitudinal ensemble
method in Fig. 3.
The longitudinal ensemble shares the same prior as Liu
et al. (2017) that if an adversarial example is generated by
0 6 12 18 24 30
( 10-3)
0
0.2
0.4
0.6
0.8Top-1 Accuracy
Inc-v3
Inc-v4
(a)
0 6 12 18 24 30
( 10-2)
0
0.2
0.4
0.6
0.8Top-1 Accuracy
Res-50
Res-101
Res-152
IncRes-v2 (b)
Figure 4: The top-1 accuracy of dropout erosion (a) and skip
connection erosion (b) with different magnitude Λ .
Res-50-ARes-50-BRes-50-CRes-50S-ARes-50S-BRes-50S-C
Res-50-A
Res-50-B
Res-50-C
Res-50S-A
Res-50S-B
Res-50S-C
0.0 13.5 12.4 13.3 11.0 8.4
13.5 0.0 9.0 19.1 17.8 16.6
12.4 9.0 0.0 18.6 17.1 15.9
13.3 19.1 18.6 0.0 16.2 14.8
11.0 17.8 17.1 16.2 0.0 11.8
8.4 16.6 15.9 14.8 11.8 0.0
0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5
20.0
JensenShannon Divergence
Figure 5: The illustration of the mean diversity (×10−2)
of any pair of networks over the ILSVRC 2012 validation
set.The higher value indicates larger diversity.
attacking multiple networks, it is more likely to transfer to
other networks. However, longitudinal ensemble method re-
moves duplicated computations by sampling only one model
from the pool rather than using all models in each iteration.
There are three noteworthy comments here. First, ghost
networks are never stored or trained, reducing both addi-
tional time and space cost. Second, it is evident from Fig. 3
that attackers can combine Liu et al. (2017) and longitudi-
nal ensemble of ghost networks. Finally, it is easy to extend
longitudinal ensemble to multi-model attack by treating each
base model as a branch (details are in experimental evalua-
tions).
```

<!-- pdf-extraction:end -->
