---
type: Model-related
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2504.10804v3
  title: Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2 Related work
Adversarial Transferability. The vulnerability of deep neural networks (DNNs) [Min et al., 2024,
Song et al., 2025b] to adversarial perturbations, first revealed by Szegedy et al. [2013], has triggered
extensive research on both attack and defense strategies. Adversarial attacks are broadly categorized
based on the attacker’s access to the model into white-box and black-box attacks.
White-box attacks assume full access to the model architecture and gradients. Canonical examples
include FGSM [Goodfellow et al., 2015], DeepFool [Moosavi-Dezfooli et al., 2016], and the Carlini
& Wagner (C&W) attack [Carlini and Wagner, 2017]. In contrast, black-box attacks operate without
such access and include score-based attacks [Andriushchenko et al., 2020, Yatsura et al., 2021],
decision-based attacks [Chen et al., 2020, Li et al., 2022, Wang et al., 2022b], and transfer-based
attacks [Dong et al., 2018, Lin et al., 2020, Wang et al., 2021a]. Transfer-based attacks are particularly
appealing due to their query-free nature and strong cross-model performance. Our work focuses on
enhancing this category. Existing methods to improve adversarial transferability can be grouped into
three categories:
Gradient-based Strategies. These methods refine the optimization path to stabilize and generalize
perturbations. Momentum-based attacks such as MI-FGSM [Dong et al., 2018] and NI-FGSM [Lin
et al., 2020] enhance convergence stability, while PI-FGSM [Gao et al., 2020] and VMI-FGSM [Wang
and He, 2021] introduce spatial and variance smoothing. EMI-FGSM [Wang et al., 2021b] averages
gradients over multiple directions, and GIMI-FGSM [Wang et al., 2022a] initializes momentum from
pre-converged gradients to boost transferability.
Input Transformation Techniques. These approaches modify the input space to produce more
robust adversarial examples. DIM [Xie et al., 2019] applies random resizing and padding, TIM [Dong
et al., 2019] uses gradient smoothing over translated inputs, and SIM [Lin et al., 2020] aggregates
multi-scale gradients. Admix [Wang et al., 2021a] blends samples from different categories, while
SSA [Long et al., 2022] perturbs images in the frequency domain.
2
Figure 1: Overview of the proposed attack strategy integrated into Vision Transformers (ViTs). Our
method adopts a policy gradient-based framework to selectively apply different operations from
an operation pool to each transformer block. These operations include permuting attention heads,
sparsifying them, clean token regularization, and activating auxiliary Ghost MoE branches to exploit
the computational redundancy within ViTs. Robust tokens are learned at test time to further enhance
adversarial transferability.
Model-Centric Approaches. These methods diversify the surrogate model to reduce overfitting of
adversarial perturbations. Liu et al. [2017] demonstrate that ensemble attacks increase transferability.
Ghost networks [Li et al., 2020] simulate model variation using dropout, while stochastic weight
averaging [Xiong et al., 2022] and high-learning-rate snapshots [Gubri et al., 2022] offer temporal
diversity through model evolution.
```

<!-- pdf-extraction:end -->
