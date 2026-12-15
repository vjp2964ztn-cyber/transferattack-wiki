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
  at: '2026-12-07T07:44:22+00:00'
paper_title: Frequency Domain Model Augmentation for Adversarial Attack
section: related-work
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
2 Related Works
2.1 Adversarial Attacks
Since Szegedy et al. [39] discover the existence of adversarial examples, vari-
ous attack algorithms [12,18,3,28,32,27,59,30,6,20,58,50,56,57,24] have been pro-
posed to investigate the vulnerability of DNNs. Among all attack branches,
FGSM-based black-box attacks [12,18,4,53,10,11,49,9] which resort to the trans-
ferability of adversarial examples are one of the most efficient families. Therefore,
in this paper, we mainly focus on this family to boost adversarial attacks.
To enhance the transferability of adversarial examples, it is crucial to avoid
getting trapped in a poor local optimum of the substitute model. Towards this
end, Dong et al. [4] adopt the momentum term at each iteration of I-FGSM [18]
to stabilize update direction. Lin et al. [22] further adapt Nesterov accelerated
gradient [31] into the iterative attacks with the aim of effectively looking ahead.
Gao et al. [10] propose patch-wise perturbations to better cover the discrimi-
nate region of images. In addition to considering better optimization algorithms,
4 Y.Long et al.
model augmentation [22] is also an effective strategy. Xie et al. [53] introduce a
random transformation to the input, thus improving the transferability. Dong
et al. [5] shift the input to create a series of translated images and approxi-
mately estimate the overall gradient to mitigate the problem of over-reliance
on the substitute model. Lin et al. [22] leverage the scale-invariant property of
DNNs and thus average the gradients with respect to different scaled images
to update adversarial examples. Zou et al. [60] modify DI-FGSM [53] to pro-
mote TI-FGSM [5] by generating multi-scale gradients. Wang et al. [45] consider
the gradient variance along momentum optimization path to avoid overfitting.
Wang et al. [47] average the gradients with respect to feature maps to disrupt
important object-aware features. Wang et al. [46] average the gradients of a set
of admixed images, which are the input image admixed with a small portion
of other images while maintaining the label of the input image. Wu et al. [50]
utilizes an adversarial transformation network to find a better transformation
for adversarial attacks in the spatial domain.
2.2 Frequency-based Analysis and Attacks
Several works [54,44,36,6,48] have analyzed DNNs from a frequency domain per-
spective. Wang et al. [44] notice DNNs’ ability in capturing high-frequency com-
ponents of an image which are almost imperceptible to humans. Dong et al. [54]
find that naturally trained models are highly sensitive to additive perturbations
in high frequencies, and both Gaussian data augmentation and adversarial train-
ing can significantly improve robustness against high-frequency noises.
In addition, there also exists several adversarial attacks based on frequency
domain. Guo et al. [13] propose a LF attack that only leverages the low-frequency
components of an image, which shows that low-frequency components also play
a significant role in model prediction as high-frequency components. Sharma et
al. [36] demonstrate that defense models based on adversarial training are less
sensitive to high-frequency perturbations but still vulnerable to low-frequency
perturbations. Duan et al. [6] propose the AdvDrop attack which generates ad-
versarial examples by dropping existing details of clean images in frequency
domain. Unlike these works that perturb a subset of frequency components, our
method aims to narrow the gap between models by frequency-based analysis.
2.3 Adversarial Defenses
To mitigate the threat of adversarial examples, numerous adversarial defense
techniques have been proposed in recent years. One popular and promising way
is adversarial training [12,25] which leverages adversarial examples to augment
the training data during the training phase. Tram`er et al. [42] introduce ensemble
adversarial training, which decouples the generation of adversarial examples from
the model being trained, to yield models with stronger robustness to black-box
attacks. Xie et al. [52] inject blocks that can denoise the intermediate features
into the network, and then end-to-end train it on adversarial examples to learn
to reduce perturbations in feature maps.
Frequency Domain Model Augmentation for Adversarial Attack 5
Although adversarial training is the most effective strategy to improve the
robustness of the model at present, it inevitably suffers from time-consuming
training costs and is expensive to be applied to large-scale datasets and complex
DNNs. To avoid this issue, many works try to cure the infection of adversarial
perturbations before feeding to DNNs. Guo et al. [14] utilize multiple input
transformations (e.g., JPEG compression [7], total variance minimization [33]
and image quilting [8]) to recover from the adversarial perturbations. Liao et
al. [21] propose high-level representation guided denoiser (HGD) to suppress the
influence of adversarial perturbation. Xie et al. [51] mitigate adversarial effects
through random resizing and padding (R&P). Cohen et al. [17] leverage the
classifier with Gaussian data augmentation to create a provably robust classifier.
In addition, researchers also try to combine the benefits of adversarial train-
ing and input pre-processing methods to further improve the robustness of
DNNs. NeurIPS-r3 solution [41] propose a two-step procedure which first pro-
cess images with a series of transformations (e.g., rotation, zoom and sheer) and
then pass the outputs through an ensemble of adversarially trained models to
obtain the overall prediction. Naseer et al. [29] design a Neural Representation
Purifier (NRP) model that learns to clean adversarial perturbed images based
on the automatically derived supervision.
```

<!-- pdf-extraction:end -->
