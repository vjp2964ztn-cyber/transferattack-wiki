---
type: Advanced objective
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Pixel2Feature Attack (P2FA): Rethinking the Perturbed Space to Enhance Adversarial Transferability'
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
1. Introduction
DNNs have achieved significant success in various machine
learning tasks (Girshick, 2015; He et al., 2016b; Krizhevsky
et al., 2012). However, DNNs are vulnerable to adversar-
ial examples (Szegedy, 2013), which add elaborate and
imperceptible perturbations to original images to mislead
DNNs. The existence of adversarial examples has raised
concerns about the security of sensitive applications, such
as autonomous driving and face recognition. Research on
adversarial examples not only enhances the understanding
of their underlying principles and the drawbacks of DNNs,
but also contributes to improving the adversarial robustness
of DNNs (Goodfellow et al., 2014), ensuring their stability
and accuracy in diverse application scenarios.
Numerous adversarial attacks (Carlini & Wagner, 2017;
Xiao et al., 2018; Xie et al., 2019) have been proposed to
generate adversarial examples, which are typically catego-
rized into two types based on the attacker’s knowledge of
the target model: white-box attacks and black-box attacks.
White-box attacks imply that the attacker has full access
1
Pixel2Feature Attack (P2FA): Rethinking the Perturbed Space to Enhance Adversarial Transferability
to the knowledge of the target model (e.g., structure and
parameters) to generate adversarial examples via gradient
information. In contrast, in black-box attacks, the attacker
attacks only through the inputs and outputs of the target
model without detailed information about the internal struc-
ture, parameters, training data, and so on, which makes
black-box attacks more challenging and realistic. Therefore,
we focus on black-box attacks in this work.
Based on attack strategies, black-box attacks can be fur-
ther categorized as query-based attacks and transfer-based
attacks. Query-based attacks (Brendel et al., 2017; Ilyas
et al., 2018) approximate the gradient information through
queries or employ intelligent search algorithms to explore
the input space, thereby generating adversarial examples.
However, query-based attacks are impractical in many real-
world scenarios, such as face recognition and autonomous
driving, because a large number of queries are not allowed
in these scenarios. In contrast, transfer-based attacks (Lin
et al., 2019; Dong et al., 2019; Wang & He, 2021) are more
realistic and flexible, as they do not require any knowledge
of the target model. They first attack the local white-box
surrogate model and then transfer the obtained adversar-
ial examples directly to the unknown target model. The
ability of adversarial examples to cross models and retain
effectiveness is known as transferability.
Recently, feature-level attacks (Zhou et al., 2018; Lu et al.,
2020) have explored methods to improve the transferabil-
ity of adversarial examples by targeting intermediate layers
rather than directly perturbing the output layer of the surro-
gate model. Since key features are shared between different
DNN models (Ganeshan et al., 2019; Naseer et al., 2018),
these feature-level attacks enhance transferability by max-
imizing internal feature distortion to generate transferable
adversarial examples.
In feature-level attacks, the evaluation of feature importance
significantly affects the effectiveness of the attacks. FIA
(Wang et al., 2021) uses random pixel dropping transfor-
mation and aggregates the transformed gradient to assess
feature importance, suppressing model-specific features and
highlighting object-related features. RPA (Zhang et al.,
2022b) builds on FIA by recognizing the correlation be-
tween neighboring elements in a natural image. It then ap-
plies a random patch transformation to alter model-specific
features, which improves the identification of key object
features. In addition, NAA (Zhang et al., 2022a) attributes
the model’s output to each intermediate layer neuron and
employs an approximation scheme for neuron attribution,
allowing for an estimate of feature importance with reduced
computational overhead. Based on this approach, DANAA
(Jin et al., 2023) utilizes adversarial nonlinear path selection
to expand the attack points, yielding more accurate fea-
ture importance. SFVA (Ren et al., 2023) estimates feature
importance using Combined Feature Enhancement Trans-
formation (CFET). BFA (Wang et al., 2024b) categorizes
image features into white-box and black-box features, and
assesses feature importance by disrupting the white-box
features.
However, existing feature-level attacks still suffer from in-
efficiency. Specifically, by analyzing the loss functions of
the above feature-level attacks, we mathematically demon-
strate that they actually aim to perturb features along the
direction of feature importance in the feature space. We
experimentally validate this conclusion. Our results shows
that the effect of existing feature-level attacks, which per-
turb multiple times in pixel space, is no different from
perturbing features in one step along the direction of feature
importance in feature space. This inefficient perturbation
in pixel space limits the attacks’ ability to enhance the trans-
ferability.
To address the inefficiency of existing feature-level attacks,
this paper proposes P2FA. Specifically, we shift the perturba-
tion from pixel space to feature space and perturb important
features multiple times along the direction of feature impor-
tance within the feature space. The perturbed features are
then used to generate corresponding adversarial examples
via the feature inversion method. As illustrated in Fig. 1,
compared to existing feature-level attacks, the adversarial
example generated by the proposed P2FA keeps models
from capturing important features of the object and focusing
on entirely irrelevant regions instead. Extensive experi-
ments on the ImageNet-NIPS dataset (Kurakin et al., 2018)
demonstrate that P2FA significantly improve adversarial
transferability.
The main contributions of this paper are summarized below:
• We have theoretically identified the principle underly-
ing feature-level attacks: These feature-level attacks
aim to perturb feature in one step in feature space,
along the direction of feature importance. We verified
the conclusion experimentally. Our findings reveal the
inefficiency of existing feature-level attacks in disrupt-
ing important features, which limits their transferabil-
ity.
• We propose P2FA, a new attack paradigm, to address
the inefficiency issue and enhance adversarial transfer-
ability. P2FA generates transferable adversarial exam-
ples by perturbing important features multiple times
in the feature space and then inverting the perturbed
features back onto the image.
• Extensive experiments have demonstrated that the pro-
posed P2FA outperforms SOTA attacks in terms of
transferability.
2
Pixel2Feature Attack (P2FA): Rethinking the Perturbed Space to Enhance Adversarial Transferability
```

<!-- pdf-extraction:end -->
