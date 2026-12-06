---
type: Input transformation-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Admix: Enhancing the Transferability of Adversarial Attacks'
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
In this section, we provide a brief overview of the adver-
sarial attack methods and the mixup family.
2.1. Adversarial Attacks and Transferability
According to the threat model, existing attack methods
can be categorized into two settings: a) white-box attack has
full knowledge of the threat model, e.g. (hyper-)parameters,
gradient, architecture, etc. b) black-box attack could only
access to the model outputs or nothing about the threat
model. In this work, we mainly focus on generating highly
transferable adversaries without any knowledge of the tar-
get model, falling into the black-box setting.
Szegedy et al. [31] first point out the existence of adver-
sarial examples for DNNs and propose a box-constrained
L-BFGS method to find adversarial examples. To accelerate
the adversary generation process, Goodfellow et al. [7] pro-
pose fast gradient sign method (FGSM) to generate adver-
sarial examples with one step of gradient update. Kurakin et
al. [11] further extend FGSM to an iterative version denoted
as I-FGSM that exhibits higher attack success rates. Carlini
et al. [2] propose a powerful optimization-based method by
optimizing the distance between an adversary and the corre-
sponding benign example. Though the above attacks have
achieved remarkable attack performance under white-box
setting, they often exhibit weak transferability.
Recently, some works focus on generating more trans-
ferable adversarial examples, which could be roughly
split into four categories, namely ensemble-model attack,
momentum-based attack, input transformation based attack
and model-specific attack. Liu et al. [19] first propose an
ensemble-model attack that attacks multiple models simul-
taneously so as to enhance the transferability. Li et al. [15]
generate adversarial examples on multiple ghost networks
obtained by perturbing the dropout and skip-connection
layer. Some works focus on advanced gradient calculation
that adopts momentum to generate more transferable adver-
saries. Dong et al. [4] integrate momentum into I-FGSM
denoted as MI-FGSM and Lin et al. [18] adopt Nesterov’s
accelerated gradient, to further enhance the transferability.
Several input transformation methods have also been
proposed to promote the transferability. Xie et al. [38] pro-
pose to adopt diverse input pattern by randomly resizing and
padding for gradient calculation. Dong et al. [5] convolve
the gradient with a pre-defined kernel which leads to higher
transferability against models with defense mechanism. Lin
et al. [18] calculate the gradient on a set of scaled images to
enhance the transferability. Zou et al. [10] propose a three-
stage pipeline to generate more transferable adversarial ex-
amples, namely resized-diverse-inputs, diversity-ensemble
and region fitting. Wu et al. [36] find that utilizing more
gradient of skip connections rather than the residual mod-
ules in ResNet [9] could enhance the transferability.
Note that the ensemble-model attack, momentum based
attack, and input transformation based attack could be inte-
grated with each other to achieve higher transferability. The
proposed Admix falls into the input transformation category,
and Admix can be combined with other input transforma-
tions as well as the other two types of attacks to further
boost the transferability.
2.2. The Mixup Family
Zhang et al. [41] first propose a novel method called
mixup to improve the model generalization by interpolat-
ing two randomly sampled examples (x, y) and (x′, y′) with
λ ∈ [0, 1] as follows:
˜x = λ · x + (1 − λ) · x′, ˜y = λ · y + (1 − λ) · y′. (1)
Verma et al. [34] extend mixup to manifold mixup that lever-
ages semantic interpolations as additional training signal,
and obtain neural networks with smoother decision bound-
aries at multiple levels of representation. Yun et al. [40]
further propose cutmix where the patches are cut and pasted
among training images and the ground truth labels are also
mixed proportionally to the area of patches.
As a powerful data augmentation strategy, mixup has also
been used to enhance the robustness of deep models. Lamb
et al. [12] propose interpolated adversarial training (IAT)
that adopts the adversarial examples processed by mixup or
manifold mixup for training. Pang et al. [24] propose mixup
inference (MI) by mixing the input with other random clean
16159
Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
MI-FGSM 100.0 43.6 42.4 35.7 13.1 12.8 6.2
Mixup 71.8 44.2 41.1 39.0 13.5 13.4 7.2
Table 1: Attack success rates (%) of MI-FGSM and mixup transformation. The adversaries are crafted on Inc-v3 model.
sample for inference. Lee et al. [14] propose adversar-
ial vertex mixup (AVM) by mixing the clean example and
adversarial example to enhance the robustness of PGD ad-
versarial training [21]. Laugros et al. [13] combine mixup
and targeted labeling adversarial training (TLAT) that in-
terpolates the target labels of adversarial examples with the
ground-truth labels.
```

<!-- pdf-extraction:end -->
