---
type: Advanced objective
title: Abstract
description: ICML 2025。指出既有特征级攻击的多次像素扰动等价于沿特征重要性方向的一次特征扰动，遂把优化变量搬到第 k 层特征图（T=3、λ=10⁵、BFA 重要性），再反演回像素。常规训练黑盒均值 94.0%（BFA 91.6），防御 62.6%（+7.0），ViT 74.9%（+15.7）。
status: draft
coverage: full
tags:
- paper
paper_title: 'Pixel2Feature Attack (P2FA): Rethinking the Perturbed Space to Enhance Adversarial Transferability'
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
Adversarial examples have been shown to de-
ceive Deep Neural Networks (DNNs), raising
widespread concerns about this security threat.
More seriously, as different DNN models share
critical features, feature-level attacks can gener-
ate transferable adversarial examples, thereby de-
ceiving black-box models in real-world scenarios.
Nevertheless, we have theoretically discovered
the principle behind the limited transferability of
existing feature-level attacks: Their attack effec-
tiveness is essentially equivalent to perturbing fea-
tures in one step along the direction of feature
importance in the feature space, despite perform-
ing multiple perturbations in the pixel space. This
finding indicates that existing feature-level attacks
are inefficient in disrupting features through mul-
tiple pixel-space perturbations. To address this
problem, we propose a P2FA that efficiently per-
turbs features multiple times. Specifically, we
directly shift the perturbed space from pixel to
feature space. Then, we perturb the features mul-
tiple times rather than just once in the feature
space with the guidance of feature importance to
enhance the efficiency of disrupting critical shared
features. Finally, we invert the perturbed features
to the pixels to generate more transferable adver-
sarial examples. Numerous experimental results
strongly demonstrate the superior transferability
of P2FA over State-Of-The-Art (SOTA) attacks.
*Equal contribution 1School of Computer Science, Nanjing Uni-
versity of Information Science and Technology, Nanjing, China
2State Key Laboratory of Mathematical Engineering and Ad-
vanced Computing, Zhengzhou, China 3School of Cyber Secu-
rity and Information Law, Chongqing University of Posts and
Telecommunications, Chongqing, China 4School of Cyber Se-
curity, Qilu University of Technology (Shandong Academy of
Sciences), Shandong, China 5College of Cryptology and Cyber
Science, Nankai University, Tianjing, China. Correspondence
to: Jinwei Wang <wjwei 2004@163.com>, Xiangyang Luo <lu-
oxy ieu@sina.com>.
Proceedings of the 42 nd International Conference on Machine
Learning, Vancouver, Canada. PMLR 267, 2025. Copyright 2025
by the author(s).
Figure 1. Comparison of existing feature-level attacks (FIA (Wang
et al., 2021), RPA (Zhang et al., 2022b), NAA (Zhang et al., 2022a),
DANAA (Jin et al., 2023), SFVA (Ren et al., 2023), and BFA
(Wang et al., 2024b)) and our attack. Adversarial examples are
generated on the source model (ResNet-152) (He et al., 2016a)
to attack the target model (ResNet-50) (He et al., 2016a). Our
attack keeps models from capturing important features of the object
and focusing on entirely irrelevant regions instead, while existing
feature-level attacks make models still focus on object-related
areas.
```

<!-- pdf-extraction:end -->
