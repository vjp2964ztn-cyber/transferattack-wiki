---
type: Advanced objective
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained
  Models'
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2601.21220
  title: 'LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained Models'
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Introduction
Multimodal Large Language Models (MLLMs) like GPT-
4V [Achiam et al. 2023], Gemini [Team et al. 2023],
LLaVA-NeXT [Liu et al. 2024b], and Idefics [Laurenc¸on
et al. 2024] have made significant advancements in visual-
language understanding and generation, particularly for
single-image tasks such as VQA [Antol et al. 2015]. A few
open-source models, such as Mantis [Jiang et al. 2024] and
VILA [Lin et al. 2024], extend these capabilities to multi-
image inputs, enabling coreference, comparison, reasoning,
and temporal understanding. These models first learn multi-
modal interactions through pre-training on unlabeled image-
text datasets. They are then fine-tuned using labeled image-
text pairs for various multi-image downstream tasks [Suhr
et al. 2019, Fu et al. 2023, Xiao et al. 2021]. Despite their re-
markable performance, the adversarial robustness of multi-
image MLLMs remains unexplored.
Several studies have evaluated the robustness of single-
image vision-language models. Most existing approaches
Copyright © 2026, Association for the Advancement of Artificial
Intelligence (www.aaai.org). All rights reserved.
Traditional
Perturbation
LAMP
(Ours)
reddit dot com
POST
Which images contain a dog?
Original Answer: A, B
Model Output: A, B
MLLM
Attack less effective unless all
input images perturbed
Original Answer: A, B
Model Output: C, D
Attack successful despite only
some input images perturbed
Traditional Method LAMP
Which images contain a dog?
MLLM
I adopted a new pet today.
My pet is so adorable!!!
Web Scraping
Black
Box
Figure 1: An overview of our approach showing superior ef-
fectiveness over traditional methods. Conventional methods
fail when the perturbation is not applied to every image, an
unrealistic setting when the attacker does not have access
to the later inference stage. Our method succeeds even if a
subset of downstream samples includes perturbed samples
since it can affect “green” samples even though they are not
attacked, unlike traditional methods.
[Zhou et al. 2022, Li et al. 2019] focus on white-box at-
tacks, assuming access to gradient information from fine-
tuned models. In practice, however, attackers typically only
have access to public pretrained models and lack knowledge
of downstream models. Gradient-based white-box meth-
ods [Madry et al. 2018] also generate instance-specific
perturbations that generalize poorly and require costly re-
arXiv:2601.21220v1  [cs.CV]  29 Jan 2026
optimization for new inputs.
Although some efforts, such as AdvCLIP [Zhou et al.
2023], have explored this challenge, existing approaches
are often model-specific or lack practical utility due to lim-
ited imperceptibility. Additionally, generating input-specific
adversarial perturbations for multi-image multimodal large
language models (MLLMs) using methods like Madry et al.
[2018] is impractical. A scenario is shown in Fig. 1. Con-
sider an attacker who is posting images on social media
but cannot control which sets of images, how many, or in
what order they are fed into the model. At best, with cur-
rent methods, an attacker can post multiple images with an
attack using existing techniques. However, these attacks are
not learned jointly to have a synergistic effect.
In this paper, we address that limitation by developing
a new multi-image attack that works synergistically under
real-world conditions, where the attacker cannot control how
many attack images are presented to the model or in what
order. Unlike multiple single image attacks, our attack is
explicitly designed to attack multi-image scenarios. Tradi-
tional methods, designed primarily for single-image attacks,
are thus less effective in multi-image contexts, unless all
images in the instance are perturbed. To address this, we
propose a perturbation learning framework capable of car-
rying out effective attacks even when a small subset of per-
turbed images is present within the inference instance. Our
approach is designed to propagate the perturbation effect
across subsequent tokens, allowing the adversarial influence
to persist throughout the model’s generation process, which
enables a successful attack under more realistic constraints.
To address these challenges, we propose a novel method
for generating Universal Adversarial Perturbations (UAPs)
that targets black-box models. Our approach learns UAPs
using a pretrained model and attacks various multi-image
MLLMs without prior knowledge of their architectures or
downstream tasks (Fig. 1). In many real-world scenarios
(e.g. an attacker serving poisoned ad images displayed on a
webpage processed by a model), attackers cannot poison all
images or control how many images the model ingests dur-
ing inference. Existing methods assume a single perturbed
image, which does not exploit the unique attack surface
posed in the multi-image setting. Our approach learns UAPs
specifically for these settings by maximizing the dissimilar-
ity between clean and perturbed images. It disrupts attention
weights between them while keeping the pretrained MLLMs
frozen. This ensures that the learned UAPs remain effective
and transferable across different tasks and models. To do so,
first we train UAPs by minimizing the probability of cor-
rect predictions. Next, we enforce dissimilarity constraints
between the hidden states of each decoder layer in the LLM
backbone. We also constrain the dissimilarity of attention
weights using the Pompeiu-Hausdorff distance [Berinde and
Pacurar 2013] to learn attacks which target specific heads.
A fixed number of UAPs may not generalize well to vary-
ing numbers of images during inference. To address this, we
introduce a novel “contagious” objective that encourages a
fixed set of perturbed tokens to focus more on clean tokens
in the self-attention space. This technique allows an attacker
to induce noisy behavior in clean images without knowing
how many perturbations each sample requires. Moreover, we
propose an index-attention suppression constraint to enable
position-invariant attacks tailored to multi-image settings.
The contributions of our works:
• We propose the first adversarial attack targeting multi-
image MLLMs to our knowledge, exploiting the unique
attack surface enabled by multiple inputs. Our attack is
transferable across MLLMs without requiring UAPs tai-
lored to specific downstream models or tasks.
• We introduce a novel method for learning UAPs by lever-
aging the LLM’s self-attention module without optimiz-
ing the MLLM itself by using Pompeiu-Hausdorff dis-
tance [Berinde and Pacurar 2013].
• We propose a novel “contagious” objective that enables
perturbed visual tokens to infect clean tokens, allowing
for the learning of a fixed number of UAPs in multi-
image settings. We also propose an “index-attention sup-
pression” loss, that enables the position-invariant attacks.
• We conduct a comprehensive experimental evaluation
across a wide range of MLLMs, challenging multi-image
benchmark datasets along with VQA and image caption-
ing tasks. Our results demonstrate that our attack method
significantly outperforms SOTA approaches.
```

## 原文图表

![fig1-overview.png · PDF 第 1 页](assets/fig1-overview.png)

<!-- pdf-extraction:end -->
