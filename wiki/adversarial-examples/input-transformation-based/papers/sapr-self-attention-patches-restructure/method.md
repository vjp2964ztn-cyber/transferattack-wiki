---
type: Input transformation-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-20T10:33:14+00:00'
paper_title: Improving the Transferability of Adversarial Examples with Restructure Embedded Patches
section: method
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2204.12680v1
  title: Improving the Transferability of Adversarial Examples with Restructure Embedded Patches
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
Given a classiﬁer f (x) : x∈X →y ∈Y , it outputs a label
y as a prediction of the input x. The goal of the adversarial
attack is to ﬁnd an example x∗ near x that mistakes the clas-
siﬁer for f (x∗) ⁄= y. x∗ and x satisfy ‖ x∗−x ‖p< ϵ, for
a small perturbation budget ϵ and a p-norm that is usually set
to an l∞-norm.
ViTs have noticeable structural differences from CNNs.
Speciﬁcally, ViTs take as input a ﬂattened sequence of
patches from an image and use a series of multi-headed
self-attention (MSA) layers to learn the connections between
patches. The self-attention mechanism can obtain the connec-
tions between patches and thus get the information of global
images. In contrast, in CNNs, image information is extracted
by convolutional kernels in the convolutional layer but is lo-
cal to the image. Extending well-established attack methods
to ViTs does not consider the speciﬁcity of its architecture
and self-attention mechanism, resulting in poor performance.
There is a unique structure of multi-headed self-attention
in ViTs. By projecting concatenated outputs from multiple
heads, MSA combines information from different representa-
tion subspaces [Vaswani et al., 2017]. There are three sig-
niﬁcant vectors in the Attention structure: Query (to match
others), Key (to be checked), and V (information to be ex-
tracted) usually expressed as Q, K, V, which are taken from
the output matrix of the learned Linear layer and then mapped
to the relative dimensions.
There are n transformer blocks in the ViTs model, and each
block has an attention layer. Take the lth block as an example.
The lth attention layer accepts the output Ol−1 ∈R(d,N ) of
the embedded patches of the l− 1th block as the input matrix.
Multiply Ol−1 ∈ R(d,N ) with the weights W in the Linear
layer of the attention layer to get the intermediate matrices
Q,K,V ∈ R(d,N ). Transpose K and multiply it with Q to
get attention map A∈R(N,N ), in which each position rep-
resents the connection between two patches. Then take the
attention map by softmax operation to get the attention map
A∗ ∈ R(N,N ), and ﬁnally multiply it with the V matrix to
get the ﬁnal output matrix Ol ∈ R(d,N ). We also consider
the output matrix-vector O as the feature vector in the atten-
tion layer. Thus the feature vector in the lth attention layer in
ViTs can be expressed using the following equations:
Q,K,V = Linear(Ol−1) (1)
Ol = Attention(Q,K,V ) = softmax( Q•KT √dk )V (2)
All the image information is stored in the self-attention
mechanism, and A stores the connections between different
patches. We get different Q, K, V by restructuring the input
matrix Ol−1 with probability P to break the connection be-
tween patches and attack the self-attention mechanism. The
restructured embedded patches allow A to obtain connec-
tions with diverse patches. Diverse A avoids the problem of
overﬁtting in some patches and considers the effect of global
patches on the transferability of adversarial examples. When
adversarial attacks are performed, the restructured embedded
patches cause the self-attention mechanism to focus on the
object. The generated adversarial perturbations focus on the
object and generate adversarial examples with higher trans-
ferability and higher quality. Given a ViT model F , the clean
image xori with the ground-truth label as y. The embed-
ded patches restructuring probability threshold P. We want
to ﬁnd an example xadv near xori mistakes the classiﬁer as
F (xadv) ⁄= y. ViTs model has n attention layers, and we de-
ﬁne the probability p ∼ N (0, 1) in each attention layer. As
Fig.1. For the lth attention layer, pl ∼N (0, 1)will be resam-
pled at each forward propagation. If pl ≤P then random re-
structuring is performed on the embedded patches input of the
Algorithm 1 SAPR attack
Input: Original image x with ground-truth label y, perturba-
tion budget of lp-normd ϵ, step size α.
Parameter: ViTs Classiﬁcation Model F with loss function
J, attack iterations T , Attention layer patches random re-
structuring threshold P, number of Attention layers n. At-
tention layer internal probability p = {p1,p2,p3,··· ,pn}
Output: adversarial example xadv.
1: xadv ←x.
2: while i<T do
3: p←p1−n ∼N (0, 1) // in each attention layer
4: output = F (xadv,P).
5: g←▽δJ(output,y)
6: xadv ←clipx,ϵ(xadv + α·g)
7: end while
8: return xadv
lth attention layer. If pl >P then no operation is done. For a
ViT model, the probability p in all the attention layers inside
it can be regarded as a set, that is p = {p1,p2,p3,··· ,pn}.
Therefore, the feature vector in the lth attention layer in ViTs
can be expressed by the following equations:
Q
′
,K
′
,V
′
= Linear(Restructure(Ol−1,pl))
when pl ≤P do Restructure (3)
Ol = Attention(Q ′ ,K ′ ,V ′ ) = softmax( Q
′
• (K
′
)T
√dk )V
′
(4)
Where Restructure denotes the random restructuring func-
tion. Since the input to ViTs is a ﬂattened patch sequence, it
is only necessary to disrupt the whole patch arrangement and
perform random combinations. Thus the optimization prob-
lem in solving the adversarial example becomes the following
equation:
argmaxJ(F (xori + δ,P),y),s.t‖δ‖∞<ϵ (5)
where J denotes the loss function is often chosen as the
cross-entropy loss, and δ is the perturbation. Our proposed
method can be combined with any gradient transferability
based method, and our attack method is shown in Algorithm
1.
```

<!-- pdf-extraction:end -->
