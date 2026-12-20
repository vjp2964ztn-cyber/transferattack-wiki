---
type: Gradient-based
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-20T10:19:53+00:00'
paper_title: 'Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets'
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2002.05990v1
  title: 'Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets'
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
1 INTRODUCTION
In deep neural networks (DNNs), a skip connection builds a short-cut from a shallow layer to a deep
layer by connecting the input of a convolutional block (also known as the residual module) directly
to its output. While different layers of a neural network learn different “levels” of features, skip
connections can help preserve low-level features and avoid performance degradation when adding
more layers. This has been shown to be crucial for building very deep and powerful DNNs such as
ResNet (He et al., 2016a;b), WideResNet (Zagoruyko & Komodakis, 2016), DenseNet (Huang et al.,
2017) and ResNeXt (Xie et al., 2017). In the meantime, despite their superior performance, DNNs
have been found extremely vulnerable to adversarial examples (or attacks), which are input exam-
ples slightly perturbed with an intention to fool the network to make a wrong prediction (Szegedy
et al., 2013; Goodfellow et al., 2014; Ma et al., 2018; Bai et al., 2019; Wang et al., 2019). Adver-
sarial examples often appear imperceptible to human observers, and are transferable across different
models (Liu et al., 2017). This has raised security concerns on the deployment of DNNs in security
critical scenarios, such as face recognition (Sharif et al., 2016), autonomous driving (Evtimov et al.,
2018), video analysis (Jiang et al., 2019) and medical diagnosis (Ma et al., 2019).
Adversarial examples can be crafted following either a white-box setting (the adversary has full
access to the target model) or a black-box setting (the adversary has no information of the target
model). White-box methods such as Fast Gradient Sign Method (FGSM) (Goodfellow et al., 2014),
Basic Iterative Method (BIM) (Kurakin et al., 2016), Projected Gradient Decent (PGD) (Madry et al.,
2018) and Carlini and Wagner (CW) (Carlini & Wagner, 2017) often suffer from low transferability
†Correspondence to: Yisen Wang (eewangyisen@gmail.com)
1
arXiv:2002.05990v1  [cs.LG]  14 Feb 2020
Published as a conference paper at ICLR 2020
Figure 1: Left: Illustration of the last 3 skip connections (green lines) and residual modules (black
boxes) of a ImageNet-trained ResNet-18. Right: The success rate (in the form of “white-box/black-
box”) of adversarial attacks crafted using gradients ﬂowing through either a skip connection (going
upwards) or a residual module (going leftwards) at each junction point (circle). Three example
backpropagation paths are highlighted in different colors, with the green path skipping over the last
two residual modules having the best attack success rate while the red path through all 3 residual
modules having the worst attack success rate. The attacks are crafted by BIM on 5000 ImageNet
validation images under maximum L∞ perturbation ϵ = 16 (pixel values are in [0, 255]). The
black-box success rate is tested against a VGG19 target model.
in a black-box setting, thus posing only limited threats to DNN models which are usually kept secret
in practice (Dong et al., 2018; Xie et al., 2019). Several techniques have been proposed to improve
the transferability of black-box attacks crafted on a surrogate model, such as momentum boosting
(Dong et al., 2018), diverse input (Xie et al., 2019) and translation invariance (Dong et al., 2019).
Although these techniques are effective, they (as well as white-box methods) all treat the entire
network (either the target model or the surrogate model) as a single component while ignore its
inner architectural characteristics. The question of whether or not the DNN architecture itself can
expose more transferability of adversarial attacks is an unexplored problem.
In this paper, we identify one such weakness about the skip connections used by many state-of-the-
art DNNs. We ﬁrst conduct a toy experiment with the BIM attack and ResNet-18 on the ImageNet
validation dataset (Deng et al., 2009) to investigate how skip connections affect the adversarial
strength of attacks crafted on the network. At each of the last 3 skip connections and residual
modules of ResNet-18, we illustrate the success rate of attacks crafted using gradients backpropagate
through either the skip connection or the residual module in Figure 1. As can be observed, the
success rate drops more drastically whenever using gradients from a residual module instead of
the skip connection. This implies that gradients from the skip connections are more vulnerable
(high success rate). In addition, we surprisingly ﬁnd that skip connections expose more transferable
information. For example, the black-box success rate was even improved from 52.52% to 62.10%
when the attack skips the last two residual modules (following the path in green color).
Motivated by the above observations, in this paper, we propose the Skip Gradient Method (SGM)
to generate adversarial examples using gradients more from the skip connections rather than the
residual modules. In particular, SGM utilizes a decay factor to reduce gradients from the residual
modules. We ﬁnd that this simple adjustment on the gradient ﬂow can generate highly transferable
adversarial examples, and the more skip connections in a network, the more transferable are the
crafted attacks. This is in sharp contrast to the design principles (e.g., “going deeper” with skip
connections) underpinning many modern DNNs. In particular, our main contributions are:
• We identify one surprising property of skip connections in ResNet-like neural networks, i.e., they
allow an easy generation of highly transferable adversarial examples.
• We propose the Skip Gradient Method (SGM) to craft adversarial examples using gradients more
from the skip connections. Using a single decay factor on gradients, SGM is an appealingly simple
and generic technique that can be used by any existing gradient-based attack methods.
• We provide comprehensive transfer attack experiments, from different source models against 10
state-of-the-art DNNs, showing that SGM can greatly improve the transferability of crafted adver-
sarial examples. When combined with existing transfer techniques, SGM improves the state-of-
the-art transferability benchmarks by a large margin.
2
Published as a conference paper at ICLR 2020
```

## 原文图表

![fig1-gradient-decomposition.png · PDF 第 2 页](assets/fig1-gradient-decomposition.png)
![page-02-image-01.png · PDF 第 2 页](assets/page-02-image-01.png)

<!-- pdf-extraction:end -->
