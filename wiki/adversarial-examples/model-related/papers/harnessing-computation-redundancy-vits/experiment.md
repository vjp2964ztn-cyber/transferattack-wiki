---
type: Model-related
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability
section: experiment
resource: paper.pdf#page=8
sources:
- id: pdf
  resource: paper.pdf#page=8
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2504.10804v3
  title: Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=8)

<!-- pdf-extraction:start -->

## 原文

```text
Table 2: Our method achieves state-of-the-art performance in attacking diverse models using ViT
variants (ViT-B/16, PiT-B, Swin-T) as surrogates. ViT-specific attacks such as TGR, GNS, and FPR
are excluded for Swin-T due to unavailable implementations.
Surrogate Method RN-50 VGG-16 MN-V2 Inc-v3 ViT-B/16 PiT-B Vis-S Swin-T Avg.
ViT-B/16
MI- 39.4 58.4 57.9 42.2 97.4 40.4 42.0 55.0 54.1
NI- 40.3 59.2 58.3 44.2 96.8 41.1 44.3 57.4 55.2
EMI- 57.7 69.7 69.2 60.8 99.3 60.8 65.5 75.4 69.8
VMI- 50.3 63.6 63.2 52.7 98.3 55.7 57.4 68.1 63.7
PGN 68.9 75.7 76.3 72.4 97.6 75.6 75.5 80.0 77.8
DTA 43.5 65.5 64.1 48.0 99.9 46.3 49.4 62.1 59.8
TGR 53.4 72.5 72.4 55.5 97.7 59.2 61.8 74.5 68.4
GNS 47.5 68.2 68.2 49.6 91.5 50.1 54.8 65.4 61.9
FPR 52.3 66.6 68.4 52.4 97.5 56.2 60.7 71.0 65.6
Ours 77.7 90.6 91.1 79.9 99.7 78.9 83.5 93.5 86.9
PiT-B
MI- 39.4 58.9 56.0 38.7 26.6 95.4 44.6 48.0 44.6
NI- 39.7 60.4 58.4 37.3 26.0 94.2 45.8 49.4 45.3
EMI- 58.2 71.6 72.2 57.4 46.0 98.7 66.1 69.6 63.0
VMI- 54.2 66.7 66.9 55.1 47.2 95.6 61.5 63.2 59.2
PGN 71.4 77.5 78.4 73.0 69.4 93.9 77.1 79.0 75.1
DTA 48.6 67.8 67.5 46.4 34.7 99.9 54.9 58.4 54.0
TGR 59.6 78.2 78.8 57.6 49.5 98.2 68.7 71.6 70.3
GNS 58.9 78.8 77.8 58.8 46.1 98.6 68.9 71.3 69.9
FPR 58.3 77.5 75.1 67.8 46.1 96.4 64.4 68.6 69.3
Ours 86.0 91.7 93.6 81.0 74.1 99.7 91.7 93.4 87.4
Swin-T
MI- 28.8 48.1 52.8 28.8 21.3 27.0 34.1 95.7 42.1
NI- 30.5 49.5 53.9 28.6 19.8 28.0 34.8 96.4 42.7
EMI- 42.2 62.4 67.8 42.3 32.4 42.9 52.2 99.7 55.2
VMI- 49.9 61.3 68.1 48.8 46.3 54.1 60.2 97.7 60.8
PGN 78.5 86.8 87.8 81.8 77.7 83.4 86.9 99.3 85.3
DTA 31.7 53.0 57.8 29.7 20.6 27.4 35.1 99.5 44.3
Ours 85.2 90.1 91.5 89.6 85.4 88.3 92.4 98.2 88.9
5 Experiments
In our experiment, we fully evaluate the performance of our proposed attacks on different ViTs,
including the vanilla ViT, Swin, and PiT. We selected various advanced adversarial attack methods
as the baseline to compare, including MI- [Dong et al., 2018], NI- [Lin et al., 2020], EMI- [Wang
and He, 2021], VMI-FGSM [Wang et al., 2021b], PGN [Ge et al., 2023], DTA [Yang et al., 2023],
TGR [Zhang et al., 2023], GNS [Zhu et al., 2024b], and FPR [Ren et al., 2025b]. For our method,
we integrate the learning strategy introduced in section 4 into the MI-FGSM. Following the settings
in previous work [Dong et al., 2018, Zhou et al., 2018, Chen et al., 2023], on the ImageNet-1K
dataset, we generate 1, 000 adversarial examples by attacking the surrogate model, and evaluate the
adversarial transferability by attacking other models.
ViT as the surrogate model, attack others. As shown in table 2, our proposed method significantly
outperforms all baseline attack methods across all target models, demonstrating superior adversarial
transferability. Specifically, our attack achieves an average fooling rate of 86.9%, substantially
surpassing the second-best performing method, PGN, which yields an average fooling rate of 77.8%.
This highlights the effectiveness of our approach in generating transferable adversarial examples that
generalize well across both convolutional and transformer-based architectures.
Notably, the improvement is consistent across a diverse set of models, including both traditional CNNs,
e.g., ResNet-50, VGG-16, MobileNetV2, and recent ViT-based architectures e.g., ViT-B/16, PiT-B,
Swin-T, and Visformer-S. For instance, on ResNet-50 and VGG-16, our method achieves a fooling
rate of 77.7% and 90.6%, respectively, indicating a remarkable gain of over 8 percentage points
compared to PGN. Moreover, the attack remains highly effective on vision transformers, achieving
near-perfect success rates, e.g., 99.7% on ViT-B/16 and 93.5% on Swin-T, further emphasizing its
robustness in the black-box transfer setting.
PiT as the surrogate model, attack others. We also evaluate the performance of our proposed attack
when using PiT-B as the surrogate model. PiT differs from standard ViT by introducing pooling
layers between stages, which reduces computational cost while maintaining competitive performance.
Unlike in ViT, where robust tokens are appended to the end of the input sequence, tokens in PiT
are arranged in a 2D square matrix. To simplify implementation and preserve the original spatial
alignment of the token matrix at its top-left corner, we pad robust tokens only along the right and
bottom edges of the matrix. These tokens are then optimized via gradient ascent, following our
test-time objective defined in eq. (8).
8
As shown in table 2, our method again achieves state-of-the-art results across all target models. Com-
pared with PGN, which already performs competitively, our method achieves a further improvement
of over 12 percentage points in average fooling rate (87.4% vs. 75.1%). This margin is even more
pronounced on lightweight convolutional networks, such as MobileNetV2 (93.6% v.s. 78.4%) and
VGG-16 (91.7% v.s. 77.5%), demonstrating the effectiveness of our optimization approach under
constrained surrogate architectures. The performance on transformer-based targets remains high as
well, with 99.7% on PiT-B and 93.4% on Swin-T, indicating that the learned perturbations are not
only strong but also generalizable across different transformer designs.
Swin as the Surrogate Model, Attacking Others. Unlike ViT and PiT, the Swin Transformer
does not rely on a dedicated classification token. Instead, it generates predictions by aggregating
outputs from all tokens in the final transformer stage. Moreover, the fixed input resolution and
architectural constraints of Swin Transformer present challenges for integrating a flexible number
of robust tokens at the beginning of the input. To overcome this, we adopt a modified strategy by
inserting the randomly initialized token embeddings directly into the attention layer and optimizing
them via gradient ascent following our test-time objective in eq. (8).
As shown in table 2, our method achieves an average fooling rate of 88.9%, outperforming all
baselines, including PGN (85.3%). It shows strong effectiveness across both convolutional and
transformer-based targets, achieving 85.2% on ResNet-50, 90.1% on VGG-16, 85.4% on ViT-
B/16, and 98.2% on Swin-T itself. These results underscore the generalizability of our attack
strategy, even when launched from a structurally distinct and token-aggregative architecture like Swin.
LLaVA Qwen InternVL DeepSeek Average
50
60
70
80
90
100Attack Success Rate (%)
Ours
PGN
FPR
TGR
GNS
MI-FGSM
NI-FGSM
EMI-FGSM
VMI-FGSM
DTA
Figure 6: Attack Success Rate on LLaVA-v1.5-7B, Qwen
2.5-VL-7B-Instruct, InternVL 2.5-8B and DeepSeek-VL-7B-
Chat. The adversarial examples are generated on ViT-B/16.
Attack Vision-Language Large
Models(VLLMs). As VLLMs are
increasingly adopted in real-world
applications, ensuring their robustness
is of critical importance. In this work,
we evaluate the effectiveness of our
proposed adversarial attack method
on several widely-used open-source
VLLMs, i.e., LLaVA [Liu et al.,
2023], Qwen [Bai et al., 2025],
InternVL [Chen et al., 2024b] and
DeepSeek [Lu et al., 2024]. Specif-
ically, we employ the ViT model
as the surrogate model to generate
adversarial examples. These examples, along with a set of 1, 000 candidate label names, are then
input to the VLLMs, which are prompted to select the most appropriate label.
As shown in fig. 6, our method consistently outperforms all baseline approaches, with average
improvements of 2.2% against the runner-up method PGN. Notably, on Qwen and InternVL—the
two most robust VLLMs in the evaluation—our method surpasses the second-best method by 5.5%
and 2.6%, respectively. These results highlight that our method consistently generates adversarial
examples with high transferability across different VLLMs.
```

## 原文图表

![fig6-vllm-attack-success-rate.png · PDF 第 9 页](assets/fig6-vllm-attack-success-rate.png)

<!-- pdf-extraction:end -->
