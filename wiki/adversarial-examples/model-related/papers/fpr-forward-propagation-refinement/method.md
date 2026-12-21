---
type: Model-related
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving Adversarial Transferability on Vision Transformers via Forward Propagation Refinement
section: method
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2503.15404v1
  title: Improving Adversarial Transferability on Vision Transformers via Forward Propagation Refinement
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
In this section, we propose the Forward Propagation Re-
finement (FPR) to enhance the transferability of adversarial
examples from ViTs, consisting of Attention Map Diversi-
fication (AMD) and Momentum Token Embedding (MTE).
Figure 2 provides an overview of FPR.
3.1. Preliminary
Assume an image x with channel C, height H, width W ,
the true label y, and a surrogate model F , the goal of a
transfer-based attack is to add adversarial perturbation δ to
the input x, creating an adversarial example xa = x + δ,
which is then fed into the target model F t to induce incor-
rect predictions. This process can be formulated as solving
the following problem:
δ′ = arg max
δ
L(F (x + δ), y), s.t. ∥δ∥∞ ≤ ϵ, (1)
0
20
40
60
80
012 3 456 7 8 9 10 11 12
The Number of Dropped Blocks
ASR (%)
DeiT-B ViT-B
Figure 3. Illustration of redundancy in attention maps: Randomly
dropping a small number of blocks leads to improved transferabil-
ity. The results are averaged over 5 repeated runs on 13 target
models, and the dash lines denote the baseline results of the MIM
[4] without dropping.
where L is the loss function and ϵ is the maximum pertur-
bation bound.
Before the image x is fed into ViTs, it is segmented into
N = H·W P 2 patches, with each patch having a height, width,
and channel dimension of P , P , and C, respectively. Then,
these patches are converted into token embeddings, and fed
into a sequence of Transformer blocks. Each Transformer
block includes an Attention block and a MLP block.
The input token embedding of the Attention block is
transformed into Query (Q), Key (K), and Value (V ) com-
ponents. Here, the shapes of Q, K and V are N × D, where
D is the embedding dimension. The Attention block em-
ploys the self-attention mechanism to establish the relation-
ship between Q, K, and V . The attention map A in the
Attention block is computed by:
A = softmax( QK T √
D
), (2)
where the softmax function is employed at each row. The
attention map A is then used to weight the V , and the output
Z is calculated as Z = AV .
The MLP block follows the Attention block and typi-
cally includes the fully connected layer, GELU activation
function, dropout layer, and identity normalization layer to
aggregate information for all token embeddings.
3.2. Attention Map Diversification (AMD)
The previous work [1] has demonstrated the redundancy in
attention blocks of ViTs, showing that dropping a few such
blocks does not significantly degrade classification accu-
racy. Therefore, it is reasonable to posit that such redun-
dancy may also exist in generating adversarial examples,
causing potential overfitting to the surrogate model. To
verify this, we conduct exploratory experiments by drop-
ping certain attention blocks. As can be seen from Figure
3, dropping a small number of blocks indeed leads to im-
proved transferability (while dropping too many may harm
transferability).
To avoid such redundancy, a straightforward idea is to
apply dropout of attention blocks while generating adver-
sarial examples. However, we find that the dropout is too
aggressive and may cause serious information loss, leading
to only a small improvement of transferability (see compar-
ing results in Table 5 of Section 4.3). Therefore, we propose
a more moderate method called Attention Map Diversifica-
tion (AMD), which transforms the original attention map A
by multiplying it with a diversity matrix M . Specifically,
the diversified attention map A′ is obtained by:
A′ = AM D(A) = softmax(A ⊙ M ), (3)
where ⊙ is the element-wise product and softmax function
is applied to each row. The diversity matrix M has the same
shape as A, and every element Mi,j (1 ≤ i, j ≤ N ) con-
forms to the uniform distribution U (1 − d, 1 + d), where d
is a factor that controls the diversity level. Note that AMD
is applied to attention maps at specified Transformer blocks
according to a index set I.
The benefit of AMD on backward propagation. In prin-
ciple, modifying the forward propagation would impact the
subsequent backward propagation. Here, we theoretically
demonstrate that the impact of our AMD on backward prop-
agation can further improve transferability. Specifically, we
find that AMD implicitly induces gradient vanishing at at-
tention map positions during backward propagation, which
aligns with a previous surrogate refinement, PNAPO [38],
that directly truncates the gradients of attention maps dur-
ing backpropagation. The underlying principle of PNAPO
suggests that gradients passing through attention maps carry
overfitting information from surrogate models, and attenu-
ating these gradients can enhance the transferability of ad-
versarial examples. Our findings can be explained as fol-
lows.
When incorporating AMD, we let S = A ⊙ M and the
i-th row vector of diversified attention map A′i as:
A′i = (A′i,1, A′i,2, ..., A′i,N )
= softmax(Ai,1 · Mi,1, Ai,2 · Mi,2, ..., Ai,N · Mi,N )
= softmax(Si,1, Si,2, ..., Si,N )
(4)
and the derivative ∂A′ i,m ∂Si,n (1 ≤ m, n ≤ N ) is expressed by:
∂A′i,m
∂Si,n
=
{ A′i,m · (1 − A′i,m), if m = n
−A′i,m · A′i,n, if m ̸= n (5)
As the diversity factor d becomes large, elements in the
diversity matrix M will fluctuate significantly, causing ex-
treme values in S, and ultimately pushing the elements in
A′ towards 0 or 1 due to the property of softmax function.
From Eq. 5, whether the elements in A′ approach 0 or 1,
the derivative will tend towards 0, resulting in gradient van-
ishing. According to the chain rule of differentiation, the
gradients of the attention maps subjected to our AMD will
experience varying degrees of gradient vanishing.
Compared with PNAPO, which directly discards all gra-
dients flowing through the attention maps, the gradient van-
ishing in our AMD is implicit without directly altering any
aspect of the backward propagation. Furthermore, the gra-
dient vanishing in our AMD method is more fine-grained,
occurring at the row level of the attention map. Each row
experiences varying degrees of vanishing, introducing addi-
tional randomness that helps to further mitigate overfitting
to the surrogate model.
3.3. Momentum Token Embedding (MTE)
It is challenging to ensure convergence to the global op-
timum in the high-dimension space when generating ad-
versarial examples. Typically, adversarial examples con-
verge to a local optimum along an inaccurate path [4].
This causes the internal token embeddings of the surro-
gate model to contain inaccurate information during iter-
ations, thereby weakening the transferability. Therefore,
we borrow the idea of Momentum Distillation (MoD) [13]
from the Vision-and-Language Pre-training (VLP) litera-
ture, where a momentum version of the model through
the moving average of the primary model’s parameters is
maintained to mitigate the noise in the web-sourced train-
ing dataset. Similarly, we maintain the momentum version
of token embedding updates to accumulate historical token
embeddings while generating adversarial examples.
We term this method Momentum Token Embedding
(MTE), and formulate it as follows:
ˆEt = M T E(Et) = η · ˆEt−1 + s · Et, (6)
where t is the iteration index, Et is the output token em-
bedding of any Attention block or MLP block at the t-th
iteration, ˆEt is the corresponding accumulated token em-
bedding at the t-th iteration, η is the attenuation factor, and
s is the scale factor. MTE is applied to all Attention and
MLP blocks. Note that, different from MoD, our MTE does
not require model training and can be seen as constructing
a residual structure for output token embeddings across the
time dimension. Previous work also finds the usefulness of
the residual structure in improving transferability, but dur-
ing backward propagation within each iteration [39].
3.4. Complementary AMD and MTE
The previous subsections examine AMD and MTE from
their respective perspectives. Here, we further discuss why
they can collaboratively enhance transferability.
Algorithm 1 Forward Propagation Refinement (FPR)
Input: A surrogate model F with the cross-entropy loss L,
a clean image x and its true label y. The maximum pertur-
bation bound ϵ, the iteration number T , the decay factor µ,
step size α, index set I, diversity factor d, scale factor s and
attenuation factor η.
Output: The adversarial image xadv = xT .
1: Initialize g0 = 0, E0 = 0, x0 = x.
2: for t = 1 → T do
During the forward propagation:
3: Apply AMD (Eq. (3)) to attention maps in specific
Transformer blocks according to the index set I.
4: Apply MTE (Eq. (6)) to output token embeddings
in all Transformer (Attention and MLP) blocks.
During the backward propagation:
5: Calculate the gradient: ∇xt−1 L(F (xt−1), y)
6: Update momentum gradient:
gt = µ · gt−1 + ∇xt−1 L(F (xt−1), y)‖‖∇xt−1 L(F (xt−1), y) ‖‖ 1
7: Update the adversarial example:
xt = Clipϵ{xt−1 + α · sign(gt)}
8: end for
Specifically, AMD and MTE refine the forward prop-
agation of ViTs from two complementary angles. AMD
falls under the category of “external refinement”, which en-
hances surrogate models by introducing extraneous infor-
mation or perturbing existing embeddings. Techniques such
as attention map dropout also fall into this category. Our
empirical results demonstrate that this type of refinement
is relatively aggressive, making it unsuitable for concurrent
use or for application across all blocks. In contrast, MTE
belongs to the “internal refinement” category, mainly lever-
aging information from the input data itself. Since these
refinements rely on self-related information, they are typi-
cally more moderate and can be applied to all blocks. Both
AMD and MTE help promoting transferability but in dif-
ferent ways, this complementary effect further enhances the
transferability of adversarial examples.
Finally, we provide the pseudocode of FPR (based on
MIM [4]) in Algorithm 1. Specifically, at each of T iter-
ations, we first apply AMD to specific attention maps ac-
cording to the index set I and MTE to the outputs of all
Attention and MLP blocks during the forward propagation
using PyTorch’s Hook function. Then, during the backward
propagation, we compute the gradient of the current adver-
sarial example and use MIM [4] to update it.
Model I d s η
ViT-B 0,1,4,9,11 25 0.8 0.3
CaiT-S 2,14,25 30 0.6 0.2
PiT-T 1,6,11 25 0.7 0.2
DeiT-B 0,1,5,10,11 30 0.7 0.2
Table 1. The optimal parameter settings of our FPR about its index
set (I), diversity factor (d), scale factor (s), and attenuation factor
(η). Detailed ablation studies in Section 4.3 provide the sensitivity
analysis of the attack performance towards the parameter selection
under four cases.
```

<!-- pdf-extraction:end -->
