---
type: Input transformation-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-05T10:48:33+00:00'
paper_title: Perspective-Invariant Attack with Enhanced Transferability of Adversarial Examples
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
II. RELATED WORK
Although DNNs have made significant progress in tasks such
as image classification, segmentation, and detection, adversarial
attacks [7], [22] have revealed their vulnerability: adding
small perturbations to the input can cause DNNs to make
incorrect predictions. To investigate the vulnerability of DNNs,
researchers have proposed various adversarial attack methods
aimed at generating adversarial examples that can mislead
DNNs in different scenarios, including targeted attacks [23],
[24], generative attacks [25], [26], physical-world attacks [9],
[27], query-based attacks [16], [28], and transfer-based at-
tacks [12], [11]. Among these, transfer-based attacks refer to
scenarios where attackers use adversarial examples generated
from a white-box surrogate model to successfully attack black-
box models, posing serious security threats to DNNs. This
paper focuses on transfer-based attacks [13], [29], [30], [31],
[32], [33], particularly on improving the transferability of
adversarial examples when there are significant differences
in model architectures.
A. Transfer-based Adversarial Attacks
Transfer-based adversarial attacks commonly build upon the
Iterative Fast Gradient Sign Method (I-FGSM) [8], an extension
of the Fast Gradient Sign Method (FGSM) [7]. While I-FGSM
shows strong performance in white-box settings with knowledge
of target models, it performs poorly in black-box scenarios
where target models are unknown. To address this limitation,
the Momentum-based I-FGSM (MI-FGSM) [12] incorporates
momentum terms to stabilize gradient updates. Nevertheless,
a considerable performance gap persists between white-box
and black-box attack scenarios, highlighting the need for more
powerful transfer-based methods.
Input transformation-based attacks are a class of methods
that aim to generate diverse input images to enhance adversarial
transferability. Diverse Input (DI) [11] employs random resizing
and padding operations to generate diverse input images.
Translation-Invariant (TI) [34] focuses on the translation
property of input images and introduces a convolutional kernel
to process gradients. Scale-Invariant (SI) [17] leverages the loss
preservation property of pixel value scaling and utilizes multiple
scaled images for data augmentation. The Admix method [13]
combines small portions of other images to create multiple
transformed images. Spectrum Simulation Attack (SSA) [18]
perturbs the frequency domain of input images using Gaussian
noise and random masking. DeCoWA [35] applies deformation-
constrained warping to generate semantically consistent yet
locally diverse inputs. SIA [19] introduces block-wise shuffling
combined with random input transformations on each block,
while BSR [20] extends the block shuffling concept by
incorporating slight rotations of individual blocks. Recently,
SID [21] exploits the spatial invariance of DNNs through
multi-scale and multi-position input transformations. Beyond
fixed transformation designs, some methods adopt search-based
frameworks to explore optimal transformation strategies within
3
a large transformation space. L2T [36] proposes a learning-
based framework to search for the optimal transformation for
each input image. OPS [37] performs stochastic optimization
over surrogate model neighborhoods induced by input transfor-
mations and perturbations. However, these methods typically
incur significantly higher computational costs than single-
transformation approaches and still rely on a predefined set of
input transformations, making their performance dependent on
the choice of effective base transformations.
In addition to input transformation-based attacks, researchers
have proposed various other transfer-based attacks. Ensemble-
based methods [12], [38] leverage multiple surrogate models
simultaneously to generate more transferable adversarial exam-
ples. Ghost networks [39] simulate various surrogate networks
using perturbed skip connections and dropout layers. Transfer-
able Adversarial Perturbation (TAP) [40] enhances transferabil-
ity by maximizing the feature-space distance between benign
and adversarial examples. Skip Gradient Method (SGM) [29]
analyzes ResNet-based architectures and incorporates more gra-
dients from skip connections. LinBP [30] introduces skipping of
activation layers during the backpropagation process. Feature
Importance Aware (FIA) attack [41] focuses on corrupting
critical features at the feature level, while Neuron Attribution-
based Attack (NAA) [42] proposes a feature-level attack by
utilizing advanced neuron attribution.
B. Defenses against Adversarial Examples
The High-Level Representation Guided Denoiser (HGD) [43]
proposes a denoising network trained to restore clean im-
ages from perturbed ones. Adversarial Training (AT) [10]
enhances the adversarial robustness of DNNs by incorporating
adversarial examples into the training process. Building upon
AT, Ensemble Adversarial Training [44] leverages multiple
surrogate models to achieve better attack performance and
robustness. To address the computational cost of adversarial
training, Fast Adversarial Training [45] demonstrates that
using single-step attacks can provide reasonable robustness
with significantly reduced training time. Random Smoothing
(RS) [46] represents a major advance in certified defenses by
providing provable robustness guarantees against adversarial
perturbations. The Neural Representation Purifier (NRP) [47]
employs self-supervised learning techniques to train a denoising
network that can purify adversarial examples. More recently,
Diffusion-based Purification (DiffPure) [48] leverages pre-
trained diffusion models to effectively remove adversarial
perturbations through the diffusion process.
```

<!-- pdf-extraction:end -->
