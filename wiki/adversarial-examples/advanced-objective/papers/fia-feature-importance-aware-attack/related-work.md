---
type: Advanced objective
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T07:37:12+00:00'
paper_title: Feature Importance-aware Attack
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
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
Since Szegedy et al. [30] demonstrated the existence
of adversarial examples, many adversarial attack algo-
rithms [10, 18, 3, 33, 14, 2] have been proposed to dis-
cuss the vulnerability of neural networks. In this work,
we mainly focus on the transfer-based attacks which utilize
the transferability of adversarial examples to perform black-
box attack, i.e., using adversarial examples crafted on one
model to attack other models.
There are many works aiming to improve the transfer-
ability of adversarial examples. Dong et al. [5] adopted
momentum in iterative algorithms to stabilize updates and
avoid poor local optimum, while Lin et al. [20] introduced
Nesterov accelerated gradient to further enhance transfer-
ability. Xie et al. [35] applied image transformation (i.e.,
randomly resizing and padding) to the inputs at each it-
eration to improve transferability. Gao et al. [8] crafted
patch-wise noise instead of pixel-wise noise to enhance the
transferability of adversarial examples. Dong et al. [6] pro-
posed translation-invariant attack by optimizing perturba-
tions over translated images which leads to higher transfer-
ability against defense models.
Instead of disrupting the output layer, several works pro-
posed to attack internal features. Zhou et al. [36] first
demonstrated that maximizing the feature distance between
natural images and their adversarial examples in the in-
termediate layers can boost the transferability. Naseer et
al. [24] also concluded that neural representation distortion
does not suffer from the overfitting problem, and can exhibit
cross-architecture, cross-dataset and cross-task transferabil-
ity. Huang et al. [13] fine-tuned an existing adversarial ex-
ample for greater transferability by increasing its perturba-
7640
...
Optimization
Objective
...
......
Gradient
Backpropagation
Normalization
Feature Maps
Gradients
.
0
...
Activation Value
Negative Feature
Positive Feature
Index
Element-wise
Product
Weighted Feature Maps
0.6 -0.3 0.5 0.4
0.4 -0.3 0.8 0.3
0.3 -0.2 0.7 0.6
0.1 0.5 0.2 -0.4
...
Input Image
Figure 2. Overview of Feature Importance-aware Attack (FIA). Given an input image, feature maps are extracted from an intermediate
layer (red block) of the source classification model. Then, the gradients back propagated from the output to the feature maps are calculated
to serve as the feature importance. After element-wise product between the feature maps and normalized gradients (i.e., feature impor-
tance), the weighted feature maps could be optimized by specifically suppressing positive/important features and promoting negative/trivial
features, achieving higher transferable adversarial examples.
tion on a pre-specified layer from the source model. Gane-
shan et al. [7] proposed a principled manner to inflict severe
damage to feature representation, hence obtaining higher
transferability. Our proposed method also falls into this cat-
egory, and the key difference is that our method considers
the feature importance and disrupts the critical object-aware
features that dominate the decision across different models,
while existing methods distort features indiscriminately.
3. Preliminaries
Assume a classification model fθ : x ↦→ y, where x and
y denotes the clean image and true label, respectively, and θ
indicates the parameters of the model. We aim to generate
an adversarial example xadv = x + ϵ, which is distorted by
carefully designed perturbation ϵ but will mislead the clas-
sifier, i.e., fθ (xadv ) ̸= y. Typically, ℓp-norm is commonly
adopted to regularize the perturbation. Therefore, the gen-
eration of adversarial examples can be formulated as an op-
timization problem as shown in the following.
arg max
xadv
J
(
xadv , y ) , s.t. ‖‖x − xadv ‖‖ p ≤ ϵ, (1)
where the loss function J(·, ·) measures the distance be-
tween true and predicted labels (i.e., cross-entropy), and
```

<!-- pdf-extraction:end -->
