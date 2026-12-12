---
type: Gradient-based
title: Method
description: 定义 FP 层（式 3–5，只对 k ≤ γC 的通道施加置换矩阵 π，零参数零 FLOP、可微），给出两种策略 FPA-R（随机置换）与 FPA-N（邻域交换）及 Fig 2、Fig 3 的示意，再以感受野、特征空间变换、隐式集成三条理由论证有效性。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-12T13:35:52+00:00'
paper_title: Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks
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
3 Method
Given a classifier f (x) : x ∈ X → y ∈ Y that outputs a predicted label y for an input x,
we aim to craft an adversarial example x∗ that is visually indistinguishable from x but
will be misclassified by the classifier, i.e., f (x∗) ̸= y. This objective can be formulated
as an optimization problem:
arg max
x∗ ℓ (x∗, y) , s.t. ∥x∗ − x∥p ≤ ϵ, (1)
where the loss function ℓ(·, ·) is often the cross-entropy loss, and the lp-norm measures
the discrepancy between x and x∗. We consider p = ∞ in this work as is common
4 T. Wu and T. Luo
in the literature. I-FGSM is a widely used approach to solve Eq. 1 by adding a small
perturbation iteratively with step size α in the gradient direction:
x∗ t+1 = x∗ t + α · sign ( ∇x∗ t ℓ (x∗ t , y; θ) ) . (2)
However, in the black-box setting, the gradient of a loss function w.r.t input x is not
accessible.Therefore,thecommonapproachistoleverageanwhite-boxsurrogatemodel
to generate AEs that can transfer effectively, i.e., successfully attack as many unseen
black-box target models as possible.
3.1 Feature Permutation Attack (FPA)
AswehypothesizethattheinherentlimitationsofCNNsincapturinglong-rangedepen-
dencies are a primary barrier to heterogeneous adversarial transferability, our proposed
Feature Permutation Attack (FPA) introduces long-range feature dependencies via a
virtual layer with zero FLOP and zero parameters. This virtual layer can be inserted
in any surrogate CNN model before or after any convolutional layer. To formally define
the feature permutation (FP) operation, we first express the convolution operation as:
Y (m, n, t) =
∑
k
∑
i
∑
j
X(m + i, n + j, k) · F (i, j, k, t) (3)
where X(m, n, k) is the input feature map at spatial location (m, n) for input channel
k, Y (m, n, t) is the output feature map at spatial location (m, n) for output channel t,
and F (·) is the filter. For FPA, we insert a FP layer before layer l in a surrogate model,
which reorganizes pixel positions in feature maps with a probability p and a channel
ratio γ. The FP operation P(·) can be represented as:
Y (m, n, t) =
∑
k
∑
i
∑
j
P(X(m + i, n + j, k)) · F (i, j, k, t) (4)
where
P(X(m + i, n + j, k)) =
{
πX(m + i, n + j, k), if k ≤ γC
X(m + i, n + j, k), otherwise. (5)
Here, π is a permutation matrix determined by our permutation strategy (discussed
shortly), C is the total number of channels, and γ ∈ [0, 1] is a hyper-parameter that con-
trols the proportion of channels to permute. Notably, this permutation operation relies
solely on memory operations, which eliminates the need for parameters or floating-point
operations (FLOPs), allowing for efficient data rearrangement without the computa-
tional overhead as of traditional techniques. Furthermore, our FP layer is differentiable,
whichallowsforsmoothintegrationintoPyTorch’sautomaticdifferentiationframework
for gradient computation. Therefore, FPA can function as a flexible plug-and-play com-
ponent for any CNN-based surrogate model.
The permutation strategy π is a critical aspect of our method. We propose two
permutation strategies in this paper: FPA-R and FPA-N, described below.
Transferring Adversarial Attacks Across Heterogeneous Architectures using FPA 5
(a) Random Permutation: Pixels within the
feature map are rearranged randomly, fa-
cilitating global feature interaction and en-
hancing long-range dependencies.
(b) Neighborhood Permutation: Eachpixelis
exchanged with one of its four neighboring
pixels, preserving the local spatial relation-
ships and contextual integrity.
Fig.2: Illustration of the two proposed FP strategies: (a) FPA-R enables feature interactions
in broader ranges, while (b) FPA-N maintains spatial coherence through local exchanges.
Random Permutation. FPA-R employs random permutation, where pixel posi-
tions within each feature map are shuffled randomly during each iteration. This ap-
proach treats each pixel independently, introducing a high degree of randomness and
unpredictability to the permutation process.
Neighborhood Permutation. FPA-N utilizes neighborhood permutation, where
each pixel exchanges its value with one of its four randomly chosen neighboring pixels.
This strategy accounts for the spatial relationships of local pixels, resulting in fewer
variations compared to FPA-R while preserving the global context of the feature maps.
Original
 FP-R
 FP-N
Fig.3: Feature maps after applying the two FP
strategies with probability p.
Fig. 2 depicts how FPA-R and FPA-
N operate on feature maps, and Fig. 3
illustrates the distinct visual patterns
resulting from these two strategies ap-
plied before the second convolution layer
of ResNet-50. On the other hand, it
is important to note that both FPA-
R and FPA-N facilitate the establish-
ment of long-range feature connections,
enabling the CNN surrogate model to
behave more like ViTs and MLPs. This
alignment enhances adversarial transfer-
ability, addressing the challenge posed
by architectural differences.
3.2 Analysis of Why FPA Works
While our study primarily employs CNN-based surrogate models, FPA is architecture-
agnostic and can be seamlessly applied to other architectures as well. In this section,
we analyze and explain why FPA would achieve the following desired properties, which
will then be evidenced in our experiments.
1) Why Better Transferability to Other CNN-Based Target Models?
We attribute FPA’s enhanced effectiveness in transferring AEs across different
CNN-based models to three reasons:
(a) Expanded Receptive Fields: FPA enables neurons in early layers to access
information beyond their original receptive fields, allowing AEs generated via FPA to
6 T. Wu and T. Luo
leverage global features. While different CNN models may extract slightly varying local
features (e.g., texture, color), they often rely on similar global features (e.g., shape)
for classification and other tasks. Thus, FPA enhances the transferability of adversarial
perturbations.
(b) Feature Space Transformation: Unlike prior methods that focus on input
transformations (e.g., resizing, scaling) [36,6], FPA adopts transformations directly in
the feature space, similar to [13,2]. This paradigm shift offers several advantages. For
comparison, see SIM [14], which enhances transferability by averaging gradients across
m scaled copies of the input:
¯gt+1 = 1 m
m−1∑
i=0
∇x∗ t
(
ℓ
(
x∗ t /2i, y; θ )) .
This input transformation increases computation by a factor of m. In contrast, FPA
operates on the compressed or downsampled feature maps, allowing for more sophisti-
cated variations without additional computation overhead.
(c) Implicit Ensemble Effect: FPA mimics the principle of model ensembling by
dynamically altering the (instantiated) convolutional kernels at each iteration through
featurepermutation.ThistransformsthesurrogatemodelintoaversatileAEgenerator,
exposing the AEs to a broader spectrum of models. Consequently, this reduces over-
fitting to specific patterns in the surrogate model and promotes better transferability
across diverse target models.
2) Why Better Transferability to ViT and MLP-Based Target Models?
FPA enhances adversarial transferability to ViT and MLP-based models by intro-
ducing long-range feature dependencies, a core characteristic of these architectures.
Through feature permutation, FPA modifies the internal feature representations of
CNN-based surrogate models, aligning them more closely with the global context and
interaction patterns of ViT and MLP-based models.
More specifically, the creation of long-range connections enables features across
different layers to interact more effectively, fostering deeper alignment between the
surrogate and target models. This alignment bridges the architectural gap, allowing
AEs crafted on CNNs to transfer more successfully to ViTs and MLPs, which inherently
rely on global dependencies for classification and other tasks.
```

## 原文图表

![page-05-image-01.png · PDF 第 5 页](assets/page-05-image-01.png)
![page-05-image-02.png · PDF 第 5 页](assets/page-05-image-02.png)
![page-05-image-03.png · PDF 第 5 页](assets/page-05-image-03.png)
![page-05-image-04.png · PDF 第 5 页](assets/page-05-image-04.png)
![page-05-image-05.png · PDF 第 5 页](assets/page-05-image-05.png)
![page-05-image-06.png · PDF 第 5 页](assets/page-05-image-06.png)
![page-05-image-07.png · PDF 第 5 页](assets/page-05-image-07.png)
![page-05-image-08.png · PDF 第 5 页](assets/page-05-image-08.png)

<!-- pdf-extraction:end -->
