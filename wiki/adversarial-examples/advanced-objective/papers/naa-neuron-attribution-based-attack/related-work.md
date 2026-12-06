---
type: Advanced objective
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving Adversarial Transferability via Neuron Attribution-based Attacks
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
2.1. Adversarial Attacks
Adversarial attacks generally have two categories:
white-box attack and black-box attack. Attackers can ac-
cess the information of victim models like model structure
and parameters under the white-box setting, while the at-
tackers fail to fetch the information of the victim models
in the black-box setting. Many methods adopt the gradient
information of the victim model to launch adversarial at-
tacks under the white-box setting, like Fast Gradient Sign
Method (FGSM) [10], Iterative Fast Gradient Sign Method
(I-FGSM) [17], Project Gradient Descent (PGD) [21], and
Carlini and Wagner Attack (C&W) [3]. However, white box
attacks are unrealistic in real applications because the model
structure and parameters are hidden from the users.
Therefore, black-box adversarial attacks are of more sig-
nificance. In this paper, we mainly focus on the transfer-
based adversarial attack. Transferability is a phenomenon
in which adversarial examples crafted by the source model
have the ability to mislead other models. Therefore, we uti-
lize the transferability of adversarial examples to launch the
black-box adversarial attack. Many works are proposed to
improve the transferability of adversarial examples by ad-
vanced gradient, like Momentum Iterative Method (MIM)
[6] and Nesterov Iterative Method (NIM) [19]. In addi-
tion to the modification of the gradient, input transformation
methods adopt the image transformation methods on the
input image to generate more transferable adversarial ex-
amples, like Diverse Input Method (DIM) [38], Patch-wise
Iterative Method (PIM) [9], Translation Invariant Method
(TIM) [7], and Scale Invariant Method (SIM). Input trans-
formation methods can be composed with any other adver-
sarial attack methods to further improve the transferability
of adversarial examples.
In addition to crafting adversarial examples on the out-
put layer, some works pay attention to the internal layers.
Transferable Adversarial Perturbations (TAP) [39] observes
that maximizing the distance between the adversarial ex-
ample and benign image on the feature map enhances the
14994
transferability of adversarial examples. NRDM [22] fol-
lows the same idea and generates high-strength adversar-
ial examples that are transferable across different network
architectures and different vision tasks (image segmenta-
tion, classification and object detection). Intermediate Level
Attack (ILA) [13] fine-tunes existing adversarial examples
by increasing the perturbation on a target layer from the
source model to further enhance the transferability. Fea-
ture Disruptive Attack (FDA) [8] introduces a new attack
method motivated by corrupting features at the target layer.
Although FDA differentiates the polarity of neuron impor-
tance by mean activation values, previous methods treat all
neurons as important neurons. Feature Importance-aware
Attack (FIA) [33] measures the neuron importance by the
multiplication of activation and the back-propagated on the
target layer. However, the back-propagated gradient on the
original input suffers from the problem of saturation [5],
which fail to measure the real importance. Though pre-
vious methods generate transferable adversarial examples,
their inappropriate measurement can not represent the real
effect of each neuron to the output. Our approach utilizes
neuron attribution as the measurement to reflect the real in-
fluence on the output. We thus deploy the neuron attribution
to craft adversarial examples. We suppress the weighted
sum of neuron attributions to destroy the positive features
and promote the negative features at the same time. Uti-
lizing the neuron attribution paves an explainable and more
transferable way to do feature-level adversarial attacks.
2.2. Adversarial Defenses
Adversarial defenses are of great importance to allevi-
ate the threats of adversarial attacks. Adversarial defenses
generally have two categories: adversarial training and de-
noising. Adversarial training is a simple but effective way
to defend the adversarial attacks [17,31] because DNNs are
data-driven. Consequently, retraining the models by adding
the adversarial examples into the training data improves the
model robustness dramatically [10]. Additionally, ensemble
adversarial training injects the adversarial examples trans-
ferred from several models to defend transfer-based attacks
[17]. While, denoising filters out the adversarial perturba-
tions by pre-processing mechanisms before feeding the data
into the models. The models can correctly classify the rec-
tified input images without the loss of performance. The
state-of-the-art defense methods include utilizing a high-
level representation guided denoiser [18], random resiz-
ing and padding [37], JPEG based defensive compression
framework [20], compression module [15], and randomized
smoothing [4]. In this paper, we exploit these state-of-the-
art defenses to validate the superior of our attack against
advanced defended models.
```

<!-- pdf-extraction:end -->
