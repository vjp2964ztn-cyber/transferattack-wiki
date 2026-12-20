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
  at: '2026-12-20T10:19:53+00:00'
paper_title: 'Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets'
section: method
resource: paper.pdf#page=4
sources:
- id: pdf
  resource: paper.pdf#page=4
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2002.05990v1
  title: 'Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets'
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=4)

<!-- pdf-extraction:start -->

## 原文

```text
3 PROPOSED SKIP GRADIENT ATTACK
In this section, we ﬁrst introduce the gradient decomposition of skip connection and residual module.
Following that, we propose our Skip Gradient Method (SGM), then demonstrate the adversarial
transferability property of skip connection via a case study.
3.1 GRADIENT DECOMPOSITION WITH SKIP CONNECTIONS
In ResNet-like neural networks, a skip connection uses identity mapping to bypass residual layers,
allowing data ﬂow from a shallow layer directly to subsequent deep layers. Thus, we can decompose
the network into a collection of paths of different lengths (Veit et al., 2016). We denote a skip
connection together with its associated residual module as a building block (residual block) of a
network. Considering three successive building blocks (eg. zi+1 = zi + fi+1(zi)) in a residual
network from input z0 to output z3, the output z3 can be expanded as:
z3 = z2 + f3(z2) = [z1 + f2(z1)] + f3(z1 + f2(z1))
= [z0 + f1(z0) + f2(z0 + f1(z0))] + f3
(
(z0 + f1(z0)) + f2(z0 + f1(z0))
)
. (6)
According to the chain rule in calculus, the gradient of a loss function 𝓁 with respect to input z0 can
then be decomposed as,
∂𝓁
∂z0
= ∂𝓁 ∂z3 ∂z3 ∂z2 ∂z2 ∂z1 ∂z1 ∂z0 = ∂𝓁 ∂z3 (1 + ∂f3 ∂z2 )(1 + ∂f2 ∂z1 )(1 + ∂f1 ∂z0 ). (7)
Extending this toy example to a network with L residual blocks, the gradient can be decomposed
from L-th to the (l + 1)-th (0 ≤l<L) residual block as,
∂𝓁
∂x = ∂𝓁 ∂zL
L−1∏
i=l
(∂fi+1
∂zi
+ 1
)∂zl
∂x . (8)
The example illustrated in Figure 1 is a the above decomposition of a ResNet-18 at the last 3 building
blocks (l = L− 3).
3.2 SKIP GRADIENT METHOD (SGM)
In order to use more gradient from the skip connections, here, we introduce a decay parameter
into the decomposed gradient to reduce the gradient from the residual modules. Following the
decomposition in Equation (8), the “skipped” gradient is,
∇x𝓁 = ∂𝓁 ∂zL
L−1∏
i=0
(
γ∂fi+1
∂zi
+ 1
)∂z0
∂x , (9)
where z0 = x is the input of the network, and γ ∈ (0, 1] is the decay parameter. Accordingly, given
a clean example x and a DNN model f, an adversarial example can be crafted iteratively by,
xt+1 adv = Πϵ
(
xt adv + α· sign ( ∂𝓁 ∂zL L−1∏ i=0 (γ∂fi+1 ∂zi + 1)∂z0 ∂x )) . (10)
4
Published as a conference paper at ICLR 2020
Table 1: The success rates (%±std over 5 random runs) of black-box attacks (untargeted) crafted
by PGD and its “skip gradient” (SGM) version, on different source models against a Inception V3
target model. The best results are in bold.
RN18 RN34 RN50 RN101 RN152 DN121 DN169 DN201
PGD 23.23±0.69 24.38±0.41 22.80±0.55 22.98±0.83 26.56±0.75 30.71±0.60 30.90±0.31 36.01±0.59
SGM 28.92±0.45 43.43±0.32 36.71±0.55 38.38±0.53 44.84±0.14 57.38±0.14 60.45±0.42 65.48±0.23
SGM is a generic technique that can be easily implemented on any neural network that has skip
connections. During the backpropagation process, SGM simply multiplies the decay parameter to
the gradient whenever it passes a residual module. Therefore, SGM does not require any computa-
tion overhead, and works efﬁciently even on densely connected networks such as DenseNets. The
reduction of residual gradients is accumulated along the backpropagation path, that is, the residual
gradients at lower layers will be reduced more times than those at higher layers. This is because,
compared to high-level features, low-level features have already been well preserved by skip con-
nections (see feature decompositions in Equation (6)).
3.3 ADVERSARIAL TRANSFERABILITY WITH SKIP CONNECTIONS: A CASE STUDY
To demonstrate the adversarial transferability of skip connections, we conduct a case study on 10-
step PGD, and their corresponding SGM versions, to investigate the success rates of black-box
attacks crafted with or without manipulating the skip connections. The black-box attacks are gen-
erated on 8 different source (surrogate) models ResNet(RN)-18/34/50/101/152 and DenseNet(DN)-
121/169/201, then applied to attack a Inception V3 target model. All models were trained on Ima-
geNet training set. We randomly select 5000 ImageNet validation images that are correctly classiﬁed
by all source models, and craft untargeted attacks under maximum L∞ perturbation ϵ = 16, which
is a typical black-box setting (Dong et al., 2018; Xie et al., 2019; Dong et al., 2019). The step size
of PGD was set to α = 2, and the decay parameter of SGM was set to γ = 0.5.
We run the attack for 5 times with different random seeds, and report the success rates (transferabil-
ity) of different methods in Table 1. As can be seen, when the skip connections are manipulated with
our SGM, the transferability of PGD is greatly improved across all source models. On all source
models except RN18, the improvements are more than 13%. Without SGM, the best transferability
against the Inception-V3 target model is 35.48% which is achieved by PGD on DN201, however,
this is improved further by our proposed SGM to 65.38% ( > 29% gain). This not only highlights
the surprising property of skip connections in terms of the generation of highly transferable attacks,
but also indicates the signiﬁcance of this property, as such a huge boost in transferability only takes
a single decay factor.
The 8 source models can be interpreted as from 3 ResNet families: 1) RN18/34 are ResNets with
normal residual blocks, 2) RN50/101/152 are ResNets with “bottleneck” residual blocks, and 3)
DN121/169/201 are densely connected ResNets. Another important observation is that when there
are more skip connections in a network within the same ResNet family (e.g., RN34 > RN18,
RN152 > RN101 > RN50, and DN201 > DN169 > DN121), or from ResNets to DenseNets (e.g.
DN121/169/201 > RN18/34 and DN121/169/201 > RN50/101/152), the crafted adversarial exam-
ples become more transferable, especially when the skip connections are manipulated by our SGM.
This raises questions about the design principle behind many state-of-the-art DNNs: “going deeper”
with techniques like skip connection and 1 × 1 convolution.
```

<!-- pdf-extraction:end -->
