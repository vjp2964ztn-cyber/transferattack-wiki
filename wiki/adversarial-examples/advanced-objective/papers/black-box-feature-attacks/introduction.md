---
type: Advanced objective
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T07:02:45+00:00'
paper_title: Improving the transferability of adversarial examples through black-box feature attacks
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://doi.org/10.1016/j.neucom.2024.127863
  title: Improving the transferability of adversarial examples through black-box feature attacks
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
1. Introduction
The excellent performance of Deep Neural Networks (DNNs) has
led to their application in various fields. For example, in object de-
tection [1,2], self-driving cars [3], semantic segmenta [4,5], image
classification [6,7], and other fields [8,9]. Along with this comes the
security issue of DNNs. Studies have shown that DNNs are susceptible to
some imperceptible perturbations [10,11]. Adversarial examples such
as misleading models are heavily studied. In recent years, generating
adversarial examples has become a hot topic.
Images that have been added with carefully crafted perturbations
by the attacker are adversarial examples, and these imperceptible
perturbations can easily mislead the attacked model [10]. The study
of adversarial samples can improve the robustness of models. The
adversarial attacks can be categorized into white-box and black-box
attacks depending on whether the information of the attacked model
is known or not. In the white-box attack, the attacker can generate
∗ Corresponding author.
E-mail address: wjwei_2004@163.com (J. Wang).
adversarial examples based on the parameter settings of the attacked
model and the model architecture. There are many excellent white-
box attacks. Such as the gradient-based Fast Gradient Notation Method
(FGSM) and the improved Iterative Fast Gradient Notation Method (I-
FGSM) [12,13], PGD and C&W attacks [14,15]. However white-box
attacks have limitations, and in real-world situations the attacker may
not know information about the target model.
A black box attack is an attack where information about the tar-
get model is unknown and is more in line with real-world situa-
tions. Currently, black-box attacks are categorized into decision-based
attacks [16–20], transfer-based attacks [21–29], and score-based at-
tacks [30–32]. However, decision-based and score-based attacks are
unrealistic because reality does not allow for a large number of queries.
As a result, researchers turn to efficient transfer-based attacks. Transfer-
based attacks are based on the transferability of adversarial examples
between different model structures [33].
https://doi.org/10.1016/j.neucom.2024.127863
Received 10 June 2023; Received in revised form 13 January 2024; Accepted 13 May 2024
Neurocomputing 595 (2024) 127863
2
M. Wang et al.
Transfer-based attacks are of three main types, classified as momen-
tum optimization attacks, input transformation attacks, and feature-
level attacks. The main methods of optimization-based attacks are
MI-FGSM by momentum method to escape poor local extremes, NI-
FGSM by accelerated momentum [26], and VMI-FGSM by variance
tuning [27]. Input transformation attacks make the attack general-
izable by transforming an input transformation on the image. Input
transformation attacks can be combined with other attacks to improve
the transferability of the attack, such as DIM, PIM, TIM, Admix, and
SSA [24,34–37]. Feature-level attacks improve attack transferability by
attacking source model intermediate layer features, such as FIA based
on feature importance-aware and NAA based on neuron attribution, and
SFVA estimates feature importance by Combined Feature Enhancement
Transformation (CFET) [28,29,38]. Feature-level attacks show strong
performance advantages in migration attacks. In feature-level attacks,
the measurement of feature layer weights influences the performance of
the attack directly. However, existing transfer-based attacks are limited
by the features focused on the source model. This creates a bottleneck
in improving the transferability of adversarial examples.
In order to solve this problem, we categorize the features of an im-
age into white-box features and black-box features through the source
model. As the model of the black-box attack is unknown, the black-box
feature definition can only be based on the white-box features. Black-
box features are more generalizable than white-box features relative
to unknown models. White-box features are source model-sensitive
features and black-box features are source model-insensitive features
(outside of white-box features). In other words, white-box features are
only specific to the source model, while black-box features are more
generalized for unknown models. Therefore, the attack on features
dominated by black-box features can have higher transferability. In
this case, we propose a black-box feature-driven attack method. Specif-
ically, we first add a perturbation to the image through the gradient
of the white-box, which is used to destroy the white-box features of
the image. For convenience, the image obtained in the previous step
is noted as the fitted image. The degree of fit is related to the degree
to which the white-box features of the image are destroyed. The more
the white-box features of the fitted image are corrupted, the higher
the degree of fit and the higher the weight of the black-box features.
We input the fitted image into the model and extract the intermediate
layer feature map. We find the gradient of the intermediate feature map
and the direction of the intermediate layer feature map that makes the
loss increase, and we make this gradient the fitted gradient. To take
into account some white-box features, we find the fitting gradient for
the fitted images with different fitting degrees. Based on the obtained
gradient as the weight of the feature map with the feature map to
construct our loss function, we find the gradient to guide the attack on
the original image to better destroy the semantic features of the image
and improve the transferability. From the demonstration in Fig. 1, our
proposed attack method is better able to disrupt the properties of the
target model concerns compared to the state-of-the-art methods.
The main contributions can be summarized as follows:
1. We propose to categorize the features of an image into white-
box and black-box features based on the source model. In feature-level
attacks, we find that attacking image source model insensitive features
(black-box features) better improves transferability.
2. We propose a black-box feature-driven attack method. The trans-
ferability of the adversarial examples is effectively improved. The
white-box features are destroyed by adding perturbations to the image,
which enhances the weights of the black-box features and obtains
feature layer weights with stronger generalization. By constructing the
loss through these feature layer weights, the black-box features of the
image can be attacked more precisely.
3. Experimental results show that our proposed method BFA out-
performs the state-of-the-art methods in terms of generated adversarial
example transferability in all cases.
```

<!-- pdf-extraction:end -->
