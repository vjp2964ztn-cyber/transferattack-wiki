---
type: Ensemble-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2111.10752v2
  title: Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2. Related Works
Let x and y be a benign image and the corresponding
true label, respectively. Let J(x, y) be the loss function of
the classifier and Bϵ(x) = {x′ : ∥x − x′∥p ≤ ϵ} be the
Lp-norm ball centered at x with radius ϵ. The goal of non-
targeted adversarial attacks is to search for an adversarial
example xadv ∈ Bϵ(x) that maximizes the loss J(xadv , y).
To align with previous works, we focus on L∞-norm non-
targeted adversarial attacks.
2.1. Adversarial Attacks
Existing adversarial attack methods can be categorized
into three groups, namely gradient optimization attacks [3,
7,13,16,31], input transformation attacks [3,16,32,35], and
model ensemble attacks [3, 17].
Gradient optimization attacks. The most typical ad-
versarial attack based on gradient is the Fast Gradient Sign
Method (FGSM) [7], which uses the gradient direction of
the loss function with respect to the input image to generate
a fixed amount of perturbation. Kurakin et al. [13] propose
the Basic Iterative Method (BIM) to run multiple iterations
of FGSM with a small perturbation. Madry et al. [19] pro-
pose a noisy version of BIM, named the Projected Gradient
Descent (PGD). Although PGD exhibits good attack per-
formance in the white-box setting [1], it overfits the target
model easily and yields weak transferability in the black-
box setting. In order to improve the transferability of ad-
versarial attacks, Dong et al. [3] propose to boost the ad-
versarial attack with momentum. More recently, Lin et al.
[16] introduce Nesterov accelerated gradient method into
the gradient-based attack to look ahead effectively to avoid
overfitting. Wang et al. [31] reduce the variance of the gra-
dient at each iteration to stabilize the update direction.
Input transformation attacks. Another line of attacks
focuses on adopting various input transformations to further
improve the transferability of adversarial examples. Xie
et al. [35] propose the Diverse Input Method (DIM) [35],
which utilizes random resizing and padding to create di-
verse input patterns to generate adversarial examples. Dong
et al. [4] propose the Translation-Invariant Method (TIM),
which optimizes the perturbation over a set of translated im-
ages. Lin et al. [16] discover the scale-invariant property
of deep learning models and propose the Scale-Invariant
Method (SIM), which optimizes the adversarial perturba-
tions over the scale copies of the input images. Wang et
al. [32] propose the Admix, that calculates the gradient on
the input image admixed with a small portion of each add-in
image to craft more transferable adversaries.
Model ensemble attacks. Liu et al. [17] find that attack-
ing multiple models simultaneously can also improve the
attack transferability. They fuse the predictions of multiple
models to get the loss of ensemble predictions and adopt
existing adversarial attacks (e.g. FGSM and PGD) to gen-
erate adversarial examples using the loss. Dong et al. [3]
propose two variants of the model ensemble attack, namely
fusing the logits and fusing the losses, respectively. Com-
pared with various explorations on gradient optimization or
input transformation, the model ensemble attacks are far
less investigated, and existing methods only simply fuse the
output predictions, logits, or losses.
2.2. Adversarial Defenses
As the counterpart of adversarial attacks, various defense
methods have also been proposed, including adversarial
training based defenses [6,19,24,25,28,30,34,37] and input
transformation based defenses [8, 10, 11, 15, 18, 21, 33, 36].
Adversarial training based defenses. Adversarial
training is considered one of the most efficacious defense
approaches which augments the training data by generating
adversarial examples during the training process. Tram`er et
al. [30] propose ensemble adversarial training, which aug-
ments the training data with perturbations transferred from
other models. Madry et al. [19] propose PGD-Adversarial
Training (PGD-AT), which augments the training data with
adversarial examples crafted by PGD attack. Xie et al. [34]
develop new network architectures that increase adversar-
ial robustness by performing feature denoising.Adversarial
training, while promising, is computationally expensive and
hard to scale to large-scale datasets [14].
Input transformation based defenses. This line of de-
fenses aims to diminish the adversarial perturbations from
the input data. Guo et al. [8] and Xie et al. [33] conduct
transformations on images to remove the adversarial per-
turbations. Liao et al. [15] use high-level representation
guided denoiser (HGD) to purify the adversarial images.
Xu et al. [36] propose two feature squeezing methods, i.e.
bit reduction (Bit-R) and spatial smoothing to detect adver-
sarial examples. Liu et al. [18] propose the feature distilla-
tion (FD), which adopts a JPEG-based defensive compres-
sion framework to diminish the adversarial perturbations.
Jia et al. [11] utilizes an end-to-end image compression
model named ComDefend to defend against adversarial ex-
amples. Jia et al. [10] leverage the randomized smoothing
(RS) to train a certifiably robust ImageNet classifier. Naseer
et al. [21] develop a neural representation purifier (NRP)
model, which learns to purify the adversarially perturbed
images through automatically derived supervision.
```

<!-- pdf-extraction:end -->
