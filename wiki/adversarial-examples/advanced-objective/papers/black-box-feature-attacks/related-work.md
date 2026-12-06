---
type: Advanced objective
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T07:02:45+00:00'
paper_title: Improving the transferability of adversarial examples through black-box feature attacks
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://doi.org/10.1016/j.neucom.2024.127863
  title: Improving the transferability of adversarial examples through black-box feature attacks
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2. Related work
2.1. Adversarial attacks
Szegedy et al. proved the existence of adversarial examples [10],
and since then the research on adversarial examples has become a hot
topic. In recent years, various attacks against image classifiers have
been proposed in the research and industrial communities. According
to the attacker’s capabilities, they can be categorized into black-box
and white-box attacks. Black-box attacks, which are more realistic,
are categorized into three main types: decision-based attacks [16–20],
query-based attacks [30–32], and transfer-based attacks.
In transfer-based black-box attack, MI-FGSM improves the trans-
ferability of adversarial examples by momentum [23]. Based on mo-
mentum there is also NI-FGSM which accelerates momentum [26], and
VMI-FGSM based on variance tuning [27]. DI-FGSM improves the trans-
ferability of adversarial examples through the diversity of input trans-
formation [34]. Following this, many efficient input transformation
attacks have been proposed [24,35–37]. This paper focuses on feature-
based transfer attacks. As the earliest feature-based attack NRDM scaled
up the 𝑙2 norm of the feature map of the target layer between the clean
image and the adversarial example [39]. FDA uses feature activation to
guide optimization, suppressing features that support ground truth and
instead should enhance those that do not support ground truth [40].
The FIA further optimizes feature-based transfer attacks by measuring
feature importance through aggregated gradients [28]. NAA measures
feature importance for attacks from the perspective of neuron attri-
bution [29]. SFVA estimates feature importance by Combined Feature
Enhancement Transformation (CFET) [38].
2.2. Adversarial defenses
The topic of adversarial defense is becoming popular with the
explosion of methods for adversarial attacks. The main methods of ad-
versarial defense at present are adversarial training, denoising, and fil-
tering. Adversarial training introduces adversarial examples and trains
them during the training process so that the model can better cope
with adversarial attacks [13,20,41,42]. Filtering and denoising can
reduce the sensitivity of the network to noise and can reduce the
interference of adversarial attacks. The state-of-the-art defense methods
in this direction include utilizing a high-level representation guided
denoiser [43], random resizing and padding [44], and JPEG-based
defensive compression framework [45], In this paper, we focus on using
adversarial training as well as filtered denoising models to verify the
excellent performance of our proposed attacks on advanced defense
models.
```

<!-- pdf-extraction:end -->
