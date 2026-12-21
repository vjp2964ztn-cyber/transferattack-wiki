---
type: Model-related
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability
section: method
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2504.10804v3
  title: Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
3 From Computational Redundancy to Strong Adversarial Transferability
3.1 Preliminaries
Vision transformer. Given an input image x ∈ RH×W ×C , the Vision Transformer first splits the
image into a sequence of N patches, each of size P ×P . These patches are then flattened and projected
into a latent embedding space using a learnable linear projection, i.e., zi = E · Flatten(xi), i =
1, . . . , N , where E ∈ R(P 2 ·C)×D is the patch embedding matrix and D is the hidden dimension.
A learnable class token z[CLS] is prepended to the sequence, and positional embeddings pi are
added, i.e., z = [z[CLS], z1 + p1, . . . , zN + pN ]. This token sequence is then passed through L
Transformer encoder layers. Each layer consists of a multi-head self-attention (MHA) mechanism
and a feed-forward network (FFN), both wrapped with residual connections and layer normalization.
The update for the ℓ-th layer can be formulated as:
zℓ = FFN(LN(MHA(LN(zℓ−1))) + zℓ−1) + MHA(LN(zℓ−1)), (1)
where LN(·) denotes layer normalization. MHA and FFN are defined as:
MHA(z) = softmax
( zWQ(zWK )⊤ √dk ) zWV , FFN(z) = GELU(zW1 + b1)W2 + b2, (2)
where we denote WQ, WK , and WV as projection matrices for queries, keys, and values, W1, W2
as the weights of the two-layer feed-forward network, and b1, b2 as the biases. Last, only the z[CLS]
will be used for classification by a linear projection layer.
Adversarial attacks. The iterative generation of adversarial examples can be formulated as:
xadv i+1 = clipϵ ( xadv i + α · sign(δi) ) , (3)
where clipϵ(·) ensures that the perturbation remains within an ℓ∞-norm ball of radius ϵ centered at
the clean input x, and α is the step size. The update δi varies depending on the attack method.
3
3.2 Analysis of computational redundancy in ViTs
Computational redundancy in Vision Transformers (ViTs) exists at two main levels: data-level
redundancy and model-level redundancy.
• Data-level redundancy has been extensively studied, particularly through token pruning techniques.
Due to overlapping visual representations, many tokens carry similar information and can be
selectively pruned at various stages of the ViT’s processing pipeline. This allows for a more
focused use of computation without affecting task performance.
• Model-level redundancy arises from over-parameterization and certain training strategies, such as
neuron dropout in FFN modules and layer dropout across entire transformer blocks. Additionally,
research has shown that not all attention heads in the MHA module contribute equally to perfor-
mance. These findings suggest that parts of the model can be selectively deactivated or repurposed
while maintaining accuracy.
These forms of redundancy present an opportunity to reallocate computational effort toward improving
adversarial transferability, without altering the overall computational workload. We provide a
verification study on these redundancies in section A.
Figure 2: Study on the effectiveness of randomly
dropping attention weights.
To better understand the relationship between
computational redundancy and adversarial trans-
ferability in ViTs, we conduct a series of ex-
periments to validate our hypothesis. We ran-
domly sample 1,000 images from the ImageNet-
1K dataset as our evaluation set. Eight mod-
els are used as both surrogate and victim
models, including (1) four Convolutional Neu-
ral Networks (CNNs): ResNet-50 [He et al.,
2016], VGG-16 [Simonyan and Zisserman,
2015], MobileNetV2 [Sandler et al., 2018],
Inception-v3 [Szegedy et al., 2016] and (2)
four Transformer-based models: ViT [Doso-
vitskiy et al., 2020], PiT [Heo et al., 2021],
Visformer [Liu et al., 2021] and Swin Trans-
former [Liu et al., 2021]. Adversarial examples
are generated using ViT as the surrogate model,
and their transferability is evaluated on the re-
maining models. We benchmark the performance by MI-FGSM, and our proposed strategies are
integrated into MI-FGSM. Following standard settings in prior work, set the maximum perturbation
magnitude to ϵ = 16 255 with the momentum decay factor as 1 and use 10 attack steps for all methods.
3.3 Practical exploitation of redundancy for adversarial transferability
On the role of attention sparsity in adversarial transferability. Prior studies have shown that
Vision Transformers can maintain performance even when a subset of tokens is dropped at various
layers. This implicitly alters the attention patterns and indicates that redundancy exists within
the attention mechanism itself, which can potentially be repurposed for other objectives. These
observations naturally raise the question: can adversarial transferability be improved by actively
manipulating attention sparsity?
To exploit this, different from Ren et al. [2025a] which study the adversarial transferability by
dropping attention blocks, we propose to diversify the attention maps by directly randomly dropping
attention weights with a predefined ratio r. Specifically, we apply a binary mask M to the attention
logits before the softmax operation in eq. (2), formulated as:
MHA(z) = softmax
(( zWQ(zWK )⊤ √dk ) ⊙ M ) zWV , (4)
where M ∈ {0, 1}N ×N is a randomly sampled binary mask with a drop ratio r, and ⊙ denotes
element-wise multiplication.
4
Results. As shown in fig. 2, we vary the sampling ratio r from 0.1 to 0.9 to investigate the
transferability of adversarial samples generated on ViT across various target models. As the sampling
ratio increases up to 0.4, the white-box attack success rate remains consistently high, revealing that
ViTs exhibit a notable degree of redundancy. Beyond this point, however, the white-box attack success
rate begins to decline. In contrast, black-box attack success rates follow a rise-then-fall pattern, with
peak transferability occurring at different sampling ratios depending on the target model. These
results suggest that moderate sparsification allows adversarial attacks to exploit attention redundancy
in ViTs, enhancing perturbation transferability by focusing on fewer but more transferable features.
Figure 3: Study on the effectiveness of shuffling
attention heads.
However, excessive sparsification harms both
white-box and black-box performance, reveal-
ing a trade-off between leveraging redundancy
and preserving representational capacity. These
findings align with those of Ren et al. [2025a],
who drop attention blocks to study similar ef-
fects, whereas our approach directly controls
sparsity at the element-wise level.
Permuting attention heads to capture more
generalizable features. The multi-head atten-
tion mechanism enhances model capacity by
allowing each attention head to focus on differ-
ent subspaces of the input. However, in practice,
many heads exhibit similar attention patterns,
often attending to overlapping regions. This
redundancy suggests the presence of invariant
features that may be beneficial for adversarial
transferability.
To better exploit this invariance, we propose to introduce randomness into the attention mechanism
by permuting the attention weights among different heads. Specifically, during each attack iteration,
we apply a random permutation to the attention heads (the group of QK layers). This encourages
attention heads to explore diverse focus patterns while keeping the value projections unchanged.
Rewriting the multi-head attention module in eq. (2), and incorporating the permutation operation,
we obtain:
MHA(z) = Concat
(
softmax
(
π
( Q1K⊤ 1√dk , Q2K⊤ 2√dk , ..., QH K⊤ H√dk )) [V1, V2, ..., VH ]T ) , (5)
where Qh = zWh Q, Kh = zWh K , and Vh = zWh V denote the query, key, and value projections for
the h-th head, respectively. π(·) represents a random permutation applied to the attention weights of
each head, and is resampled at each iteration to promote diversity in attention patterns.
Results. In our validation experiments, we study two factors, namely inter-layer and intra-layer
randomness. Specifically, each layer has a probability p of being selected for attention head shuffling,
and a ratio r of attention heads are randomly permuted within the selected layers. The results
are shown in fig. 3. On the one hand, we observe that larger values of p and r generally lead to
stronger adversarial transferability, while excessive disorder, such as p = 0.5, r = 1.0, can result in
performance degradation. This experiment also validates our hypothesis that different attention heads
learn similar visually robust regions of interest, which benefits the crafting of highly transferable
adversarial examples. This suggests that adversarial perturbations do not rely on specific heads, but
rather exploit shared information across redundant attention heads to enable transferable attacks.
Introducing clean tokens to regularize adversarial representations. Recall that only the z[CLS]
token is used for classification, while the remaining patch tokens are typically discarded after the final
transformer layer. Prior work [Wang et al., 2023b] on attacking CNNs has shown that incorporating
clean features into the forward pass can act as a strong regularization signal, significantly improving
adversarial transferability. Inspired by this, we propose a strategy tailored to ViTs: at each transformer
block, we append a small number of clean tokens from the benign samples alongside the adversarial
ones. These clean tokens serve as a stabilizing anchor that helps regularize the evolving adversarial
representations throughout the network, encouraging the model to preserve more transferable patterns.
Results. We scale the sampling ratio r from 0.1 to 0.8, and present the results in fig. 4.
5
Figure 4: Study on the effectiveness of clean to-
kens in regularization.
As observed, incorporating clean tokens leads to
a consistent improvement in attack success rate
across most target models, particularly at mod-
erate sampling ratios (e.g., r = 0.3 to 0.5). This
confirms the effectiveness of clean token injec-
tion as a form of regularization that strengthens
adversarial transferability. However, we also
note that excessive inclusion of clean tokens
(e.g., r > 0.4) results in diminishing returns
or slight degradation in performance. This sug-
gests a trade-off between regularization and dis-
tortion of the adversarial signal. Overall, the
results highlight that a small proportion of clean
context is sufficient to guide the adversarial op-
timization towards transferable perturbations.
Diversifying the FFN via a ghost Mixture-
of-Experts. Due to the use of dropout during
training, neurons in the FFNs of exhibit a degree of functional redundancy and robustness, enabling
alternative inference paths without significant performance degradation. To introduce additional
computational redundancy that can be exploited for enhancing adversarial transferability, we propose
a ghost Mixture-of-Experts (MoE) design. In this framework, each expert is instantiated by applying
a distinct dropout mask to the original FFN, effectively creating multiple sparse subnetworks that
share parameters but activate different neuron subsets. The inference process under this ghost MoE
design is defined as:
MoE(z) = 1 q
q∑
e=1
FFNθe (z), q ∼ U (1, E) (6)
where E denotes the maximum number of experts, and θe represents the e-th randomly perturbed
configuration of the original FFN weights induced by a randomly sampled dropout mask. All experts
share the same underlying parameters but differ in their active neurons due to stochastic masking.
Results. We scale the maximum number of experts E from 1 to 5 and vary the neuron drop rate
from 0.1 to 0.5. The results in fig. 5 show that increasing E consistently improves performance, with
the best results achieved at a drop rate of 0.3 for all configurations of the number of experts. Higher
drop rates require more experts to offset the performance loss caused by representation collapse.
Figure 5: Study on the effectiveness of diver-
sifying the FFN.
This highlights the benefit of moderate sparsification
and expert diversity in enhancing adversarial transfer-
ability. However, excessive dropout (e.g., 0.5) leads
to degradation, indicating a trade-off between diver-
sity and feature preservation.
Robustifying the ViT before attacking for better
transferability. As observed by Bose et al. [2020],
given an input x with label y, the transferability of
adversarial examples can be improved by attacking
a robust model f ∈ F . This can be formulated as the
following adversarial game:
min
f ∈F
max
δ
L(f (x + δ), y), (7)
where δ denotes the adversarial perturbation and L
is the classification loss. Motivated by this, a natural
idea is to adversarially train a surrogate ViT model to enhance its robustness (minimizing the inner
loss), and then use it to generate perturbations (maximizing the outer loss) that transfer effectively to
other models. However, adversarially training a full ViT is computationally expensive due to its large
number of parameters.
To address this challenge, we introduce a test-time adversarial training strategy by introducing a small
number of optimizable tokens to robustify the ViT, thereby improving its effectiveness in transferable
attacks with significantly reduced cost.
6
Table 1: Study on the number of robust tokens. The values in the table represent the average attack
success rates of the models.
# Tokens 1 10 20 50 100 200 400
MI-FGSM 54.09
+ Dynamic Robust Tokens 52.89 58.45 60.09 62.68 63.29 66.68 68.33
+ Global Robust Tokens 28.45 21.88 22.09 27.03 50.58 66.40 69.76
Concretely, after obtaining the patch embeddings of the input x, we append Nr robustification tokens
initialized randomly, resulting in the embedding sequence, i.e., z = [z[CLS], z1 + p1, . . . , zN +
pN , z1 r , . . . , zNr r ], where zr = {zi r }Nr i=1 are the trainable robustification tokens. In each iteration, we
first generate an adversarial example of x and update zr through adversarial training. Once trained,
zr is used to enhance the ViT’s robustness, and standard attacks are applied to generate transferable
adversarial perturbations. The overall objective is:
min
zr
max
δ
L(f (x + δ; zr ), y). (8)
However, the above instance-specific online test-time training remains computationally demanding.
To further reduce the overhead, we propose an offline strategy that learns a universal set of robustifi-
cation tokens zr on a small calibration dataset D. This offline-learned zr can then be appended to
any input’s token sequence, providing a generic robustness enhancement without per-instance opti-
mization. By precomputing these tokens, we significantly reduce the cost of generating transferable
adversarial examples while maintaining strong attack performance.
Results. As shown in table 1, we conduct experiments to evaluate the impact of robust tokens on
adversarial transferability. Both dynamic and global robust tokens can enhance the attack success
rates by up to 14%. Specifically, using just 10 dynamic robust tokens already leads to an improvement
of over 4% in attack success rates. As the number of tokens increases, a consistent improvement is
observed, reaching up to 14.24%. In contrast, the offline-learned global robust tokens only begin
to take effect with 200 tokens, but ultimately achieve better performance, surpassing the dynamic
approach by 1.43% with 400 tokens. These results suggest that there exists a trade-off between attack
efficiency, including computational overhead, memory consumption, and adversarial transferability,
which should be carefully considered in real-world applications.
4 Learning to Redundantize for Improved Adversarial Transferability
As aforementioned analysis, the computational redundancy in attention and FFN modules can be
amplified by different operations to boost adversarial transferability. To fully leverage these operations
to enhance the adversarial transferability, we propose to learn to redundantize the ViT on fine-grained
transformer blocks. Specifically, we train a stochastic transformation policy that dynamically selects
operations to diversify intermediate representations, thereby improving transferability.
We randomly initialize a sampling matrix M ∈ RL×O , where L is the number of transformer blocks
and O is the number of possible operations ϕo(·). Each entry Ml,o denotes the probability of selecting
operation ϕo at the l-th block. During each attack iteration, we sample s < O operations per block
based on M and apply the selected operation set {ϕl 1(·), . . . , ϕl s(·)} to the surrogate ViT.
To optimize the distribution M, we treat it as a categorical policy and update it via the REINFORCE
estimator. Our objective is to maximize the expected adversarial loss:
max
M
Eϕ∼M [L(f (x + δ(ϕ)), y)] , (9)
and the gradient for each entry Ml,o is computed as:
∇Ml,o L = −Eϕ∼M
[
L(f (x + δ(ϕ)), y) · ∇Ml,o log P (ϕl = ϕo | Ml) ] . (10)
Since ϕl is drawn from a categorical distribution, we have∇Ml,o log P (ϕl = ϕo) = 1 Ml,o ·1[ϕ l = ϕo].
Through this gradient-based update, the model learns to emphasize transformations that most improve
adversarial transferability in an online and block-specific manner.
7
```

## 原文图表

![page-04-image-01.png · PDF 第 4 页](assets/page-04-image-01.png)
![page-04-image-02.png · PDF 第 4 页](assets/page-04-image-02.png)
![page-05-image-01.png · PDF 第 5 页](assets/page-05-image-01.png)
![page-05-image-02.png · PDF 第 5 页](assets/page-05-image-02.png)
![page-05-image-03.png · PDF 第 5 页](assets/page-05-image-03.png)
![page-06-image-01.png · PDF 第 6 页](assets/page-06-image-01.png)
![page-06-image-02.png · PDF 第 6 页](assets/page-06-image-02.png)
![page-06-image-03.png · PDF 第 6 页](assets/page-06-image-03.png)
![page-06-image-04.png · PDF 第 6 页](assets/page-06-image-04.png)
![page-07-image-01.png · PDF 第 7 页](assets/page-07-image-01.png)

<!-- pdf-extraction:end -->
