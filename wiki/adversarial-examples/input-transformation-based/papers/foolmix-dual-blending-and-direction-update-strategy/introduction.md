---
type: Input transformation-based
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Foolmix: Strengthen the Transferability of Adversarial Examples by Dual-Blending and Direction
  Update Strategy'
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
Digital Object Identifier 10.1109/TIFS.2024.3393745
I. INTRODUCTION
D
UE to their superior performance in solving tasks like
classification and object recognition, deep neural network
(DNN) models are widely adopted in many fields [1], [2].
However, it has been shown that DNN models are vul-
nerable to adversarial example [3], [4], [5], which raises
concerns about the robustness of the models when they are
used in security-sensitive applications such as face recog-
nition [6] and auto driving [7]. The adversarial examples
can mislead the model and produce incorrect predictions
by adding small perturbations that are imperceptible to
humans. In the past several years, much research attention
has been devoted to generating adversarial examples [8],
as they can not only identify model vulnerabilities but
also help to improve model robustness by using adversarial
training [9].
The adversarial example attacks can be classified into
white-box attacks and black-box attacks according to whether
the internal structure and information of the target model
are known [10]. Adversarial attacks against white-box models
have been well-studied in the past several years, and they have
achieved very high attack success rates (ASRs) [11], [12].
In contrast, although urgently needed in practice, adversarial
attacks against black-box models remain a challenging task
with much lower ASRs than white-box attacks. Many methods
have been proposed to improve the performance of black-
box attacks, e.g., by using input enhancement [12], [13],
[14] or ensembling multiple models [15]. However, such
methods usually suffer from high costs or weak transfer-
ability of the generated adversarial examples, and thus are
not enough to launch efficient attacks on diverse black-box
models.
In this work, we focus on enhancing the transferability
of adversarial examples to improve attack performance on
black-box models. We seek to answer a core question: “What
attributes make an adversarial example highly transferable to
different models?” By gaining a deeper understanding of this
question, we can generate adversarial examples with these key
attributes to enhance their transferability. Some existing works
have already attempted to discuss this issue. Ilyas et al. [16]
indicated that adversarial examples could be attributed to
the presence of ‘non-robust features’ (highly predictive but
human-imperceptible). Building on this, Waseda et al. [17]
proposed a perspective: different models using different
non-robust features of adversarial examples in various ways
1556-6021 © 2024 IEEE. Personal use is permitted, but republication/redistribution requires IEEE permission.
See https://www.ieee.org/publications/rights/index.html for more information.
Authorized licensed use limited to: Chang'an University. Downloaded on December 18,2026 at 09:37:48 UTC from IEEE Xplore.  Restrictions apply.
LI et al.: FOOLMIX: STRENGTHEN THE TRANSFERABILITY OF ADVERSARIAL EXAMPLES 5287
Fig. 1. Prediction of a strongly transferable adversarial example by different
models.
TABLE I
THE top-5 PREDICTIONS OF THE ADVERSARIAL EXAMPLE
IN FIGURE 1 BY DIFFERENT MODELS
may lead to different prediction errors (given the vague
definition of ‘non-robust features,’ in this paper, we prefer
to refer to them as ‘latent features’). While still lacking
a complete answer to this question, we do obtain some
observations that reveal the attributes of highly transferable
adversarial examples. Figure 1 shows a strongly transferable
adversarial example generated from the ResNet-101 (RN101)
[18] model that successfully misleads two other models,
InceptionV3 (Inc-v3) [19] and Vision Transformer (ViT) [20].
We can observe that different models interpret the example
inconsistently: they not only output incorrect labels but also
different incorrect labels. A more in-depth analysis, as shown
in Table I, demonstrates that not only the top-1 prediction is
different for different models, even the top-5 prediction results
are totally different. This phenomenon is universally observed
in strongly transferable adversarial examples and inspired us
to propose the following hypothesis: If an adversarial example
expresses multi-class features in the latent space of a model,
it may mislead different models from different aspects and
thus exhibit strong transferability.
To verify the hypothesis, we propose a method called
Foolmix. It generates adversarial examples that penetrate
multiple other-class regions to gain multiple class features,
thereby enhancing transferability. Foolmix uses a novel
transformation-based dual-blending strategy that blends both
the input and the gradient. For the input, it blends the input
image with a small portion of a set of random pixel-blocks. For
the gradient, it calculates and blends the loss of the blended
image for both the ground-truth label and a set of random
labels. This dual-blending strategy pressures the adversarial
examples to penetrate multiple other-class regions and gain
multi-class features in the latent space, greatly enhancing the
transferability of the generated adversarial examples. However,
the randomized blending process might lead to directional
uncertainty in latent multidimensional space, which might
also pressure the example to approach the boundary of the
original class region, lowering the robustness of the example.
To mitigate this problem, we further propose a direction
updating method. The updated direction is adjusted to make
it easier to go deep into multi-class adversarial regions while
being globally far away from the boundary of the original
class region, which significantly enhances the robustness of
the adversarial examples.
Experiments on standard ImageNet datasets show that the
Foolmix achieves significantly higher black-box ASRs while
maintaining comparable white-box attack performance to
existing state-of-the-art transformation-based methods. It suc-
cessfully attacks five advanced defense methods and three
defense models, achieving the best attack performance on them
and demonstrating our method’s applicability to attack various
defenses. Moreover, Foolmix can be combined with other
transformation-based methods to improve the transferability
```

## 原文图表

![fig1-prediction-different-models.png · PDF 第 2 页](assets/fig1-prediction-different-models.png)

<!-- pdf-extraction:end -->
