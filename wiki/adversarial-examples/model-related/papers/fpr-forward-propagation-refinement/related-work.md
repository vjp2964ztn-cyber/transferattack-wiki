---
type: Model-related
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving Adversarial Transferability on Vision Transformers via Forward Propagation Refinement
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2503.15404v1
  title: Improving Adversarial Transferability on Vision Transformers via Forward Propagation Refinement
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2. Related Work
2.1. Surrogate Refinement Attacks
In this subsection, we specifically delineate attack methods
falling within the surrogate refinement, since it is the main
topic of this work. Skip Gradient Method (SGM) [39] atten-
uates gradients traversing the residual modules to mitigate
overfitting to the surrogate model. Ghost Networks [15] em-
ploys dropout in each block of the surrogate model and per-
turbs the skip connections to create a longitudinal ensem-
ble. Backward Propagation Attack (BPA) [35] demonstrates
that gradients traversing ReLU and max-pooling layers can
carry inaccurate information. To address this, it adopts both
non-monotonic function and softmax with temperature to
recover the true gradients, thereby enhancing transferabil-
ity. The aforementioned methods focus on the backward
propagation of CNNs, while a few approaches also modify
the output features of convolutional layers during forward
propagation. Diversifying the High-level Features (DHF)
[37] modifies the high-level features through random trans-
formations. Clean Feature Mixup (CFM) [2] introduces
competition into the generation of adversarial examples at
the feature level for stronger transferability. Several meth-
ods also retrain the surrogate model to strengthen the trans-
ferability [14, 50], however, this may significantly increase
the attack cost.
The above surrogate refinements are primarily designed
for CNNs; several methods have also been developed for
ViTs. Pay No Attention and Patch Out (PNAPO) [38] com-
prises three modifications to synergistically mitigate over-
fitting to the surrogate model. First, it cuts off gradients
traversing all attention maps. Second, it randomly updates
a specific number of input patches. Finally, it adds an extra
term to the cross-entropy loss function that increases the ad-
versarial noise norm to enhance transferability. Token Gra-
dient Regularization (TGR) [45] posits that extreme values
in gradients are detrimental. Therefore, it removes the ex-
treme gradients of QKV embeddings, attention maps, and
MLP blocks to reduce gradient variance, thereby alleviating
overfitting to the surrogate models. Gradient Normalization
Scaling (GNS) [51] improves TGR by accurately normaliz-
ing and scaling the identified mild gradients, which yields
stronger transferability. Even though the above methods ex-
hibit the ability to craft transferable adversarial examples,
they neglect the broader implications of forward propaga-
tion, which prevents further transferability. In this work,
we focus on refining the ViT surrogate model from the new
perspective of forward propagation and specifically explore
two key components: attention maps and output token em-
beddings.
2.2. Other Transfer-based Attacks
This subsection reviews transfer-based attacks [48] that do
not need to modify the surrogate models. Fast Gradient
Sign Method (FGSM) [6] creates adversarial examples in
a single step by following the gradient sign’s direction. Ba-
sic Iterative Method (BIM) [12] extends FGSM by applying
multiple iterations. Momentum Iterative Method (MIM) [4]
introduces a momentum term for gradients at each itera-
Figure 2. The overview of Forward Propagation Refinement (FPR). Note that Attention Map Diversification (AMD) is applied to specific
attention maps according to the index set, while Momentum Token Embedding (MTE) is applied to all Attention and MLP blocks.
tion for better convergence. Nesterov Fast Gradient Sign
Method (NIM) [17] takes an extra step at the beginning
of each iteration and adopts the example at the farther lo-
cation to compute the gradients for the update. Variance
Tuning Method (VTM) [34] modifies current gradients with
variance at the last iteration. Gradient Relevance Attack
(GRA) [49] utilizes correlation information extracted from
the nearby samples to stabilize the current update direction.
Some input transformations have also been presented to en-
hance transferability. Diversity Input Method (DIM) [40]
combines padding and resizing transformations on the in-
put to reduce overfitting. Scale Invariance Method (SIM)
[17] employs a group of scaled copies to enhance the in-
put. Structure Invariant Attack (SIA) [36] employs differ-
ent transformations from a library to each block of the in-
put to prompt the transferability. Block Shuffle and Rota-
tion (BSR) [32] divides the input image into several blocks,
which are then randomly shuffled and rotated to create a set
of new images for gradient computation.
2.3. Vision Transformers
Transformer [31] is widely used in natural language pro-
cessing and has since gained increasing recognition in com-
puter vision. ViT [5] processes images by dividing them
into patches and embedding these patches as tokens. They
employ a Transformer architecture with multi-head self-
attention mechanisms to effectively capture spatial relation-
ships. DeiT [28] improves ViT through teacher-student
distillation, enabling superior performance with less data.
Swin [18] employs a hierarchical structure with shifted win-
dows to efficiently handle multi-scale attention. PiT [9] uti-
lizes pooling layers to streamline computational processes
and manage data flow. CaiT [29] incorporates LayerScale
to stabilize training as model depth increases and employs
Class-Attention layers to enhance the extraction of classifi-
cation information. Visformer [3] combines convolutional
layers with ViT to effectively integrate spatial features and
attention mechanisms. CoaT [43] merges convolution and
self-attention in a hierarchical architecture to balance fea-
ture extraction and feature interaction.
```

<!-- pdf-extraction:end -->
