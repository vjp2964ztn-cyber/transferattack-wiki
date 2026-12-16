---
type: Input transformation-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Boosting Adversarial Transferability with Learnable Patch-wise Masks
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2306.15931v2
  title: Boosting Adversarial Transferability with Learnable Patch-wise Masks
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
A. Transfer-based Adversarial Attacks
Existing transfer-based adversarial attacks can be divided
into three classes, i.e. gradient optimization attacks [2], [13],
[26], [35], [45], [46], [48], input transformation attacks [3],
[18], [27], [31], [34], and feature-level object-aware attacks
[28], [37], [47].
The advanced gradient calculation methods can stabilize
the update directions and escape from poor local maxima
during the iterations, resulting in more transferable adversarial
examples [2]. Lin et al. [13] introduce the Nesterov accelerated
gradient into iterative attacks to effectively look ahead and
improve the transferability of adversarial examples. Wang et
al. [26] further consider the gradient variance of the previous
iteration to tune the current gradient to stabilize the update
direction and avoid overfitting.
Input transformation attacks adapt various input transfor-
mations to create diverse input patterns to avoid overfitting
and improve adversarial transferability [3], [34]. Admix [27]
calculates the gradient on the input image admixed with
a small portion of each image to craft more transferable
adversarial images. Wu et al. [31] claim that these prior data
IEEE TRANSACTIONS ON MULTIMEDIA 3
Fig. 2. Pipeline of existing transfer-based attack and the proposed attack. The existing attack is illustrated above the dotted line, and the proposed learning-
based attack is below the dotted line. In the learning phase, we utilize the differential evolution algorithm to learn a patch-wise mask for the specific image,
which can drop out the patches related to model-specific regions and improve adversarial transferability. We feed the image into target models in the testing
phase to conduct transfer-based attacks. ⊙ is the element-wise product.
augmentation methods employ fixed transformations, which
lead to inferior results. They propose exploiting an adversarial
transformation network to automatically model various trans-
formations. From another perspective, Long et al. [18] propose
a spectrum transformation based on a discrete cosine transform
to diversify images and improve adversarial transferability.
Feature-level object-aware attacks mitigate overfitting to the
source model by measuring and highlighting the important
features, which can be achieved by maximizing the distance
between the adversarial image and the benign image on the
feature map. Wang et al. [28] perform attacks in the interme-
diate layers by suppressing positive features and promoting
negative features directly to enhance transferability. Zhang et
al. [37] propose a neuron attribution-based attack to conduct
attacks with more accurate neuron importance estimations.
Existing attacks boost the transferability by searching for
the model-generic discriminative regions via various strategies.
However, we aim to prune the model-specific regions, which
have a different mechanism to boost transferability. In the
experiments, we enhance the attack transferability of state-
of-the-art methods to verify the effectiveness of our method.
B. Defense against Adversarial Attacks
To defend against adversarial examples, several methods
have been proposed, including adversarial training [5], [44]
and preprocessing [12], [33]. Adversarial training injects ad-
versarial examples into the training process. The adversarial
training models can resist the perturbations in the gradient
direction of the loss function, but the accuracy on benign
samples will decrease. Preprocessing methods purify the ad-
versarial examples by removing or destroying adversarial per-
turbations but reducing the accuracy of benign images. These
defenses include the high-level representation denoiser (HGD)
[12], random resizing and padding (R&P) [32], randomization
smoothing (RS) [9], feature distillation (FD) [16], feature
squeezing method: bit reduction (BIT) [36] and a neural
representation purifier (NRP) [19].
We employ some representative state-of-the-art defense
methods in the experiments to test the performance of our
method and evaluate its effectiveness against defenses.
```

<!-- pdf-extraction:end -->
