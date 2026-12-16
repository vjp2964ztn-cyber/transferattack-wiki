---
type: Input transformation-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Transferable Adversarial Examples with Bayesian Approach
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2208.06538v2
  title: Transferable Adversarial Examples with Bayesian Approach
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2 Background & Related Work
2.1 Adversarial Attack
Adversarial attacks impose human-imperceptible adversarial per-
turbation into natural samples to fool the target model and can be
roughly categorized into two types: white-box attacks and black-
box attacks. White-box attacks assume that the attackers have full
knowledge of the architecture and parameters of the target model; in
contrast, attackers are not allowed to access the internal information
about the target model in the black-box scenario.
White-box Attacks. White-box attacks [12, 15, 22] typically in-
fuse inputs with the sign of the input gradient to generate adversarial
examples. One of the most prominent techniques among white-box
attacks is the Fast Gradient Sign Method (FGSM) [12], which crafts
adversarial examples through a single-step adjustment aligned with
the gradient of the input’s loss function. Let 𝑥 denote the input im-
age and 𝑦 its ground-truth label. Given the target model T and loss
function L(·,·), FGSM crafts an adversarial example 𝑥adv for 𝑥 as
follows:
𝑥𝑎𝑑𝑣 = 𝑥+𝛼· sign(∇𝑥L(T(𝑥),𝑦)), (1)
where 𝛼 is the step size (typically set to 𝛼 = 1 255 ) and sign(·) is
element-wise sign operation. FGSM just needs a single forward and
backward propagation and thus is computationally efficient. Building
on FGSM, basic iterative method (BIM) [15] refines the adversar-
ial example generation process by applying the FGSM technique
iteratively with small step sizes. BIM is formulated as follows:
𝑥𝑡+1 = Π𝑥,𝜖{𝑥𝑡 +𝛼· sign(∇𝑥𝑡 L(T(𝑥𝑡),𝑦))},
𝑡 = 0,···,𝑇 − 1, 𝑥0 = 𝑥, 𝑥adv = 𝑥𝑇, (2)
where 𝑥𝑡 is the adversarial example obtained after the 𝑡-th iteration,
𝜖 is the perturbation magnitude, and Π𝑥+𝜖 projects inputs back into a
permissible range centered around 𝑥 with radius 𝜖. Projected gradient
descent (PGD) [22] is like an extension of BIM but with a random
start, i.e., 𝑥0 ∼U(𝑥 −𝜖,𝑥 +𝜖) where U(𝑎,𝑏) denotes a uniform
distribution between 𝑎 and 𝑏. The randomness helps in avoiding poor
initial points that could lead to less effective adversarial examples.
Although these attacks are designed in the white-box scenario, they
commonly serve as a backend component for transfer-based attacks.
Black-box Attacks. In the black-box scenario, attackers employ
two primary strategies: query-based attacks [25] and transfer-based
attacks [6, 7, 21, 30]. We here mainly review transfer-based attacks,
as this paper focuses on exploring the transferability of adversarial
examples. Transfer-based attacks commonly train a proxy model M
and then produce adversarial examples with the proxy model using
Transferable Adversarial Examples with Bayesian Approach Conference acronym ’XX, June 03–05, 2018, Woodstock, NY
white-box attacks like BIM against the target model. However, ad-
versarial examples produced purely through white-box attacks often
fail to effectively mislead unknown target models [6, 28]. As such,
several methods have been proposed to enable more transferable
adversarial examples.
From the optimization perspective, momentum attack (MI) [6]
incorporates momentum trick into BIM to stabilize the update direc-
tion and escape local optima. Follow-up works have improved MI
by leveraging more advanced optimization methods [19, 29, 37].
From the model perspective, ensemble attack [20] improves trans-
ferability by attacking multiple models at once. Gao et al. [11]
targeted the feature space of the proxy model to create more trans-
ferable adversarial examples. Other research [9, 16] explored which
model architectures can enable better transferability.
From the input perspective, diverse input (DI) [34] resizes and
pads input images before gradient calculation. Scale invariant method
(SIM) [18] leverages the gradient information from images at differ-
ent scales, and Admix [30] introduces a minor fraction of images
from alternative categories into the original input image. Spectrum
simulation attack (SSA) [21] aims to augment the proxy model in
frequency space, which can be approximated by applying a spectrum
transformation in inputs. PAM [36] incorporates multiple augmenta-
tion pathways to diversify input images. BSR [28] randomly shuffles
and rotates the different regions of inputs. TPA [10] penalizes gradi-
ents of generated adversarial examples with random noises.
2.2 Adversarial Defense
The surge in the sophistication of adversarial attacks has driven
progress in the development of countermeasures to these threats.
The most straightforward and effective way is adversarial training
[27, 35], in which adversarial examples are integrated into the train-
ing phase to instruct the model on the correct identification and
management of these inputs. Despite its effectiveness, adversarial
training is accompanied by significant training expenses due to the
costly nature of generating adversarial examples.
As an alternative, input transformation-based defenses [4, 13, 17,
23, 33] present a cost-effective option, which tries to remove adver-
sarial perturbations before feeding them to DNNs. Basic methods in
this category include JPEG compression, total variance minimiza-
tion, and image quilting. More sophisticated methods commonly
utilize DNNs. High-level Representation Guided Denoiser (HGD)
[17] employs a U-Net while Neural Representation Purifier (NRP)
[23] learns to purify adversarial examples in a self-supervised man-
ner.
```

<!-- pdf-extraction:end -->
