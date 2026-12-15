---
type: Advanced objective
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained
  Models'
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2601.21220
  title: 'LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained Models'
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
Related Work
Multi-Modal Adversarial Attacks. With the increasing
popularity of vision-language models such as CLIP [Rad-
ford et al. 2021], BLIP [Li et al. 2022b], researchers have fo-
cused on assessing their robustness by developing adversar-
ial attack strategies. Xu et al. [2018] demonstrated that iter-
ative pixel-level perturbations can effectively deceive visual
question answering models. Expanding on this, Agrawal
et al. [2018], Shah et al. [2019] introduced attacks target-
ing the textual modality of multimodal models. More recent
approaches, such as Co-Attack [Zhang, Yi, and Sang 2022]
and SGA [Lu et al. 2023], explore joint perturbations across
visual and textual modalities.
Universal Adversarial Attacks. Adversarial attack re-
search has primarily focused on instance-specific methods
in both single-modal [Szegedy et al. 2013, Kim and Ghosh
2019] and multi-modal [Xu et al. 2018, Zhang, Yi, and
Sang 2022] settings under white and black-box assump-
tions. In contrast, universal adversarial perturbations (UAPs)
[Moosavi-Dezfooli et al. 2017, Mopuri, Ganeshan, and Babu
2018] offer a more practical, sample-agnostic alternative.
While UAPs have been widely studied in image [Hayes
and Danezis 2018, Khrulkov and Oseledets 2018] and text
[Xue et al. 2024, Wallace et al. 2019] domains, their appli-
cation to vision-language pretrained (VLP) and multimodal
large language models (MLLMs) remains limited. UAP-
VLP [Zhang, Huang, and Bai 2024] and Doubly-UAP [Kim,
Kim, and Kim 2024] target image-only UAPs through sub-
region optimization and attention manipulation. CPGC-UAP
[Fang et al. 2025] extends UAPs to both modalities using
a generator, while DO-UAP [Yang et al. 2024] employs di-
rect optimization for efficiency but is limited to single-image
inputs. Jailbreak-MLLM [Schaeffer et al. 2025] improves
transferability by attacking MLLM ensembles.
Multi-Image Adversarial Attacks. Existing methods take
advantage of MLLM multi-image capability for composite
adversarial attacks. AnyDoor [Lu et al. 2024] shows the
effectiveness of UAPs when attacking randomly selected
frames in a video. Multiple scenario-aware adversarial im-
ages are generated and used as a collaborative adversar-
ial attack in MLAI [Hao et al. 2025]. On the other hand,
Broomfield et al. [2024] splits harmful texts into multi-
ple typographic images to leverage multi-image capabili-
ties of MLLMs. Wang et al. [2025] explores multi-modal
in-context attacks by providing few-shot adversarial images
and texts as context. However, none of these methods con-
sider universal adversarial attack methods on subsets of in-
terleaved images in MLLMs.
```

<!-- pdf-extraction:end -->
