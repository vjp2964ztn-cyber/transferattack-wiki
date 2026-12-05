---
type: Input transformation-based
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-05T10:48:33+00:00'
paper_title: Perspective-Invariant Attack with Enhanced Transferability of Adversarial Examples
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
I. INTRODUCTION
Deep neural networks (DNNs) [1], [2], [3] have achieved
remarkable success in the past decade and have been widely
deployed in various critical domains, including autonomous
driving [4], biomedical imaging [5], and face recognition [6].
Despite their impressive performance, DNNs have been shown
to be vulnerable to adversarial examples [7], [8], [9], [10],
which are carefully crafted inputs with imperceptible perturba-
tions that mislead model predictions. More concerning is their
cross-model transferability [11], [12], [13], where adversarial
examples crafted on one surrogate model can effectively fool
other unknown target models without access to their parameters
or architectures. This transferability property makes adversarial
examples particularly threatening, as attackers can leverage
surrogate models to launch practical black-box attacks against
deployed DNN systems.
This work was supported in part by HK RGC GRF Grant PolyU 15201323.
Kaisheng Liang, Yiming Cao, and Bin Xiao (corresponding author)
are with the Department of Computing, The Hong Kong Polytechnic
University, Hong Kong. (Email: kaisheng.liang@connect.polyu.hk, yim-
ing.cao@connect.polyu.hk, b.xiao@polyu.edu.hk)
© 2026 IEEE. Personal use of this material is permitted. Permission from
IEEE must be obtained for all other uses, in any current or future media,
including reprinting/republishing this material for advertising or promotional
purposes, creating new collective works, for resale or redistribution to servers
or lists, or reuse of any copyrighted component of this work in other works.
Adversarial attacks are generally divided into white-box and
black-box settings, depending on the attacker’s level of access
to the target model’s information [7], [14], [15], [16], [12], [11],
[13]. In white-box scenarios, the adversary has full knowledge
of the model architecture and parameters. In contrast, black-box
attacks operate without such access, presenting a significantly
harder problem. A widely studied type of black-box attack
is the transfer-based attack [12], [11], [13], which exploits
the transferability of adversarial examples. Adversarial inputs
generated on a white-box surrogate model can often deceive
unknown black-box models. However, a key limitation of this
approach is that adversarial examples tend to overfit to the
surrogate model. As a result, the success rate of such attacks
may degrade significantly when transferred to black-box models
with different structures.
Input transformation-based techniques are widely used in
transfer-based adversarial attacks for improving adversarial
transferability. Representative methods include DI [11], SI [17],
Admix [13], and SSA [18]. Recently, SIA [19], BSR [20],
and SID [21] achieved state-of-the-art results through block-
wise shuffling, rotated block-wise shuffling, and multi-scale
resizing with local image fusion, respectively. These attacks rely
on the idea that applying effective transformations increases
image diversity [19], which helps mitigate overfitting to the
surrogate model and improves transferability. As shown in
Figure 1, existing methods such as SIA and BSR focus on local
block-wise operations, while SID applies multi-scale resizing
with random padding and block-level image fusion. However,
these methods rely on spatial augmentations within the image
plane and do not consider global perspective transformations
that naturally arise from viewpoint changes. We argue that
incorporating the perspective transformation family as a global
geometric augmentation can further improve input diversity
and thus enhance adversarial transferability.
In this work, we propose a Perspective-Invariant Attack (PIA)
to enhance adversarial transferability by making adversarial
examples invariant to perspective transformations. Specifically,
we introduce a multi-DOF vertex sampling strategy that system-
atically covers the perspective transformation hierarchy, from
2-DOF translation to 8-DOF projective mapping. By randomly
sampling transformation modes and corresponding vertex
positions, our method generates geometrically diverse input
variations that go beyond the in-plane spatial augmentations of
existing methods. Furthermore, we propose PIA-Mix, a generic
extension that maintains a complementary transformation pool.
PIA-Mix treats our perspective transformation as the primary
augmentation while incorporating auxiliary input transforma-
tion methods through random sampling, achieving further
arXiv:2608.15115v1  [cs.CV]  15 Aug 2026
2
Original Image
Perspective Change (Ours)
SIA BSR
SID
Fig. 1: Comparison of input transformations in state-of-the-art
attacks, including SIA [19], BSR [20], and SID [21]. SIA
performs block-wise shuffling, BSR combines shuffling with
slight rotations, and SID applies multi-scale resizing with
random padding and local image fusion. These methods rely
on spatial augmentations within the image plane and do not
consider global perspective transformations. In contrast, our
method introduces diverse perspective transformations that
cover the full projective transformation family.
SIA BSR SID PIA
(Ours)
PIA-Mix
(Ours)
35
40
45
50
55
60
65Attack Success Rate (%)
45.6
48.8
58.1
60.0
64.5
Baselines Ours
Target Model: ViT
SIA BSR SID PIA
(Ours)
PIA-Mix
(Ours)
35
40
45
50
55
60
65Attack Success Rate (%)
39.0
40.6
52.8
54.3
58.5
Baselines Ours
Target Model: ConViT
Fig. 2: Average attack success rates (%) of different methods
using ResNet-50 as the surrogate model. Our PIA and PIA-Mix
outperform existing methods.
transferability gains with minimal computational overhead. We
conduct extensive experiments in different scenarios, including
target DNNs with different architectures, combinations with
existing attack techniques, advanced defensive mechanisms,
and multimodal large language models (LLMs). As shown
in Figure 2, PIA and PIA-Mix achieve superior performance
compared to existing methods across all evaluated settings.
In summary, this work makes the following contributions:
• We revisit existing input transformation-based attacks and
identify that recent methods rely on spatial augmentations
within the image plane, overlooking global perspec-
tive transformations that naturally arise from viewpoint
changes.
• We propose Perspective-Invariant Attack (PIA), which
introduces a multi-DOF vertex sampling strategy to
systematically explore the perspective transformation hier-
archy. We further propose PIA-Mix, which combines PIA
with complementary transformations via a configurable
transformation pool for additional performance gains.
• Comprehensive experiments demonstrate that PIA and
PIA-Mix significantly outperform prior methods. Empiri-
cal results also show that our methods can be easily and
effectively integrated with other attack techniques and
frameworks.
```

<!-- pdf-extraction:end -->
