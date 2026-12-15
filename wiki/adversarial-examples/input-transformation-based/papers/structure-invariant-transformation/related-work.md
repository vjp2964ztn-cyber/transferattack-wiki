---
type: Input transformation-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-07T07:22:45+00:00'
paper_title: Structure Invariant Transformation for better Adversarial Transferability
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
Adversarial examples [47] have brought an impressive
threat to the DNN-enabled applications, such as computer
vision [15, 58, 3], natural language processing [1, 52, 69],
speech recognition [5, 70], etc. To identify the vulnerabil-
ity of DNNs, various attack methods have been proposed
recently, such as gradient-based attacks [15, 38, 26, 37],
score-based attacks [24, 49, 17, 29, 2], decision-based at-
tacks [4, 6, 27, 57] and transfer-based attacks [33, 10, 64,
32, 55]. Among these, transfer-based attacks do not access
any information of the target model, making it applicable to
attack any model in the physical world. In this work, we
focus on generating more transferable adversarial examples
and briefly introduce the existing transfer-based attacks, the
corresponding defense methods, and data augmentations.
2.1. Adversarial Attack
As the first gradient-based attack, Fast Gradient Sign
Method (FGSM) [15] adds the perturbation in the gradi-
ent direction to the benign sample, leading to high attack
efficiency but limited performance. Later, I-FGSM [26]
extends FGSM into an iterative version, which achieves
much better white-box attack performance but poor trans-
ferability. Given the high efficiency and effectiveness of
I-FGSM, numerous transfer-based attacks are proposed to
boost transferability based on I-FGSM to attack the deep
model in the black-box setting.
Momentum-based methods. MI-FGSM [10] intro-
duces momentum into I-FGSM to stabilize the optimiza-
tion direction and escape local maxima. NI-FGSM [32]
adopts Nesterov Accelerated Gradient to accumulate the
momentum, which achieves better transferability. Vari-
ance tuning [53] adopts the gradient variance of the previ-
ous iteration to tune the current gradient in MI-FGSM and
NI-FGSM, significantly improving transferability. EMI-
FGSM [56] enhances the momentum by accumulating sev-
eral samples’ gradients in the previous gradient’s direction
to further stabilize the optimization direction.
Input transformation based attacks. DIM [64] is the
first input transformation based attack, which adds padding
to a randomly resized image for fixed size before gradient
calculation. TIM [11] optimizes the perturbation over an
ensemble of translated images, which is further approxi-
mated by convolving the gradient at the untranslated image
with a pre-defined kernel. SIM [32] scales the images with
different scale factors for gradient calculation. DEM [81]
averages the gradient on several diverse transformed images
similar to DIM with various resizing factors. Admix [55]
calculates the gradient on the input image admixed with a
small portion of each add-in image from other categories
while using the original label of the input. Wu et al. [62]
train an adversarial transformation network to destroy the
adversarial perturbation and require the synthesized adver-
sarial examples resistant to such transformations. SSA [36]
adds Gaussian noise and randomly masks the image in the
frequency domain to transform the input image.
Ensemble attacks. Liu et al. [33] first found that the ad-
versarial examples generated on multiple models denoted as
ensemble attack, are more transferable. Recently, Xiong et
al. [66] reduce the gradient variance between various mod-
els to boost the ensemble attack.
Advanced objective functions. The above attacks often
take the cross-entropy loss as the objective function. Re-
searchers also find that some regularizers are beneficial to
boost transferability. For instance, Zhou et al. [80] addi-
tionally maximize the difference of the intermediate feature
maps between the benign sample and adversarial example.
Wu et al. [61] adopt a regularizer about the distance of the
attention maps between these samples.
4608
Model-specific approaches. Some works utilize the
surrogate model’s architecture to improve transferability.
Li et al. [28] densely add dropout [46] after each layer
to create several ghost networks for better transferability.
SGM [60] adopts more gradient from the skip connec-
tion in ResNets [20] to boost adversarial transferability.
LinBP [19] replaces the zeros with ones in the derivative of
ReLU to make the model more linear, leading to improved
transferability.
2.2. Adversarial Defense
Numerous adversarial defenses have been proposed to
mitigate the threat of adversarial attacks. Adversarial train-
ing [15, 48], which adopts the adversarial examples during
the training process, has been shown as one of the most ef-
fective methods [3] but taking huge computation cost. Re-
cently, Wong et al. [59] find that single-step adversarial ex-
amples can bring satisfiable robustness, making it possible
to be applied on large-scale datasets (e.g., ImageNet [25]).
Pre-processing the input samples before the model is shown
to be another effective way. Liao et al. [30] design a high-
level representation guided denoiser (HGD) to eliminate the
adversarial perturbation. Xie et al. [63] find that random
resizing and padding on the input image can mitigate the
adversarial threat. Naseer et al. [39] train a neural represen-
tation purifier (NRP) by a self-supervised adversarial train-
ing mechanism to purify the input sample, which exhibits
superior effectiveness against transfer-based adversarial ex-
amples. On the other hand, certified defense methods aim to
provide provable defense in a given radius [16, 74, 8]. For
instance, randomized smoothing (RS) trains a robust Ima-
geNet classifier with a tight robustness guarantee [8].
2.3. Data Augmentations
Data augmentations often transform (e.g., flipping, rota-
tion, cropping, etc.) the image during the training process
for better generalization. Mixup [75] interpolates two im-
ages and their labels to generate virtual samples for train-
ing, which also inspires Admix to enhance transferability.
Cutmix [73] pastes an image patch to the original patch
and mixes the labels accordingly. AutoAugment [9] auto-
matically searches for improved data augmentation policies
(operations and parameters) on the dataset for better gener-
alization, which has been widely adopted in deep learning.
Unlike these data augmentation strategies, we aim to con-
struct a set of diverse images by transforming the image
block using various transformations, which can be used for
gradient calculation to achieve better transferability.
```

<!-- pdf-extraction:end -->
