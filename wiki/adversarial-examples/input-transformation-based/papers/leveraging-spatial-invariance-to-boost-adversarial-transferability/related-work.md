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
  at: '2026-12-03T11:56:33+00:00'
paper_title: Leveraging Spatial Invariance to Boost Adversarial Transferability
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://openaccess.thecvf.com/content/ICCV2025/papers/Zhou_Leveraging_Spatial_Invariance_to_Boost_Adversarial_Transferability_ICCV_2025_paper.pdf
  title: Leveraging Spatial Invariance to Boost Adversarial Transferability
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
Since the discovery of adversarial examples by Szegedy et
al. [26], many studies [2, 6, 33] have been proposed, con-
tinuously highlighting the vulnerability of DNNs. Among
them, adversarial attacks based on Fast Gradient Sign
Method (FGSM) [9] have proven to be one of the most ef-
fective approaches. FGSM is a simple and fast white-box
attack method. Subsequently, Kurakin et al. introduce an
iterative version, I-FGSM [13], which improves the effec-
tiveness of adversarial examples in white-box attacks.
Gradient-based attack methods improve the transferabil-
ity of adversarial examples by operating on gradients. Dong
et al. [6] incorporate the concept of momentum from op-
timization algorithms into I-FGSM, proposing MI-FGSM,
successfully improve the transferability. Lin et al. [17] pro-
pose the use of Nesterov accelerated gradient to maintain
the gradient direction. Wang et al. [34] introduce variance
tuning, which adjusts the current gradient by considering
the gradient variance from previous iterations.
In addition to gradient-based methods, input
transformation-based attacks [19, 33, 35, 36, 43] can
also significantly enhance the transferability of adversarial
examples. Diverse Input Method (DIM) [40] randomly
pads the image before calculating gradients through the
model. Translation Invariant Method (TIM) [7] leverages
translation invariance by approximating the gradient of
the shifted image using pre-defined convolutional kernels.
Spectrum Simulation Attack (SSA) [19] applies Gaus-
sian noise in the spatial domain and random masks in
the frequency domain. Structure Invariant Attack (SIA)
[36] applies random augmentations to each image block,
creating more diverse images without compromising their
content. Block Shuffle and Rotation (BSR) [33] disrupts
the attention heatmap of the model through image block
shuffle and rotation, reducing variance in attention across
different models.
2.2. Adversarial Defenses
To address the threat posed by adversarial attacks, many de-
fense methods have been introduced to reduce model vul-
nerabilities to adversarial examples. Liao et al. [16] intro-
duce a High-level representation Guided Denoiser (HGD),
an adversarial purifier based on the U-Net architecture. Xie
et al. [39] employ random resizing and padding to coun-
teract the effects of adversarial examples. Guo et al. [10]
utilize multiple input image transformations, such as JPEG
compression, to counter adversarial examples. Nie et al.
[22] utilize a diffusion architecture model to remove adver-
sarial perturbations. Naseer et al. [21] use a self-supervised
mechanism to train a Neural Representation Purifier (NRP)
to reduce the impact of adversarial perturbations. Cohen et
1424
al. [5] propose that Randomized Smoothing (RS) enables
the training of a robust ImageNet classifier with a strong
robustness guarantee. In addition to pre-processing inputs,
enhancing model robustness is another effective strategy to
combat adversarial examples. One of the most effective
methods is adversarial training, which involves using ad-
versarial examples during the training process. Goodfellow
et al. [9] incorporate adversarial examples into the training
of classification models on MNIST. Tram`er et al. [29] intro-
duce ensemble adversarial training, using adversarial exam-
ples generated on several models, showing great robustness
against adversarial attack. Wong et al. [38] explore an effi-
cient approach to adversarial training by using a weaker and
cheaper adversary at a significantly reduced cost.
```

<!-- pdf-extraction:end -->
