---
type: Gradient-based
title: Experiment
description: ImageNet 5000 张、ε=8/255、T=50、ResNet-50 单代理，对 7 CNN + 4 ViT + 3 MLP 与 8 个基线比 ASR；Table 1 的 FPA-N 全列最高但 Average 列 10 行全部算错，Table 2 做三种组合，Table 3 报墙钟时间，Fig 4 扫 γ、p 与插入位置。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-12T13:35:52+00:00'
paper_title: Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks
section: experiment
resource: paper.pdf#page=6
sources:
- id: pdf
  resource: paper.pdf#page=6
  title: 原始 PDF
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=6)

<!-- pdf-extraction:start -->

## 原文

```text
4 Experiments
4.1 Experimental Setup
Dataset. We conduct untargeted black-box attacks on classifiers trained on ImageNet,
following practices in adversarial attack research [9]. A subset of 5,000 correctly classi-
fied test images from the ImageNet validation set is randomly selected for evaluation.
Models Under Attack. To evaluate the effectiveness of FPA, we target a diverse
set of architectures, including 7 CNNs, 4 ViTs, and 3 MLPs. ResNet-50 serves as the
surrogate model, while the target models include:
• CNNs: VGG-19 [22], ResNet-152 [10], Inception v3 [23], DenseNet121 [11], Mo-
bileNet v2 [21], WRN [37], PNASNet [15].
Transferring Adversarial Attacks Across Heterogeneous Architectures using FPA 7
Method VGG-19 ResNet-152 Inception-V3 DenseNet121 MobileNet-V2 WRN PNASNet
I-FGSM 43.26% 23.65% 21.54% 49.35% 38.21% 45.32% 18.91%
MI-FGSM 52.89% 31.56% 32.16% 58.62% 50.35% 54.69% 29.32%
DIM 67.85% 41.25% 38.95% 70.26% 65.26% 68.42% 35.46%
TIM 46.78% 29.14% 27.83% 51.35% 48.31% 49.63% 25.34%
SIM 52.82% 35.68% 33.68% 58.96% 54.16% 58.47% 29.65%
Admix 66.95% 43.62% 39.46% 68.47% 59.21% 65.61% 30.49%
SGM 63.46% 46.52% 39.26% 71.26% 57.26% 64.18% 31.25%
LinBP 66.31% 50.18% 37.89% 69.43% 63.48% 68.14% 32.06%
FPA-R (ours) 56.83% 43.04% 35.62% 66.59% 58.72% 60.84% 28.89%
FPA-N (ours) 70.25% 52.38% 42.85% 75.43% 69.48% 72.34% 39.74%
ViT-B DeiT-B Swin-B BEiT-B Mixer-B Res-MLP gMLP Average
4.38% 4.03% 4.96% 3.78% 8.76% 7.94% 7.12% 18.99%
6.82% 5.86% 7.88% 6.76% 11.58% 10.92% 11.26% 27.83%
10.49% 10.35% 11.06% 12.10% 15.68% 15.34% 14.82% 36.94%
5.23% 5.65% 6.04% 4.97% 9.68% 10.03% 8.95% 26.08%
9.35% 10.23% 10.56% 11.05% 11.65% 12.14% 10.98% 31.79%
8.79% 9.62% 10.26% 11.67% 13.60% 13.43% 13.09% 34.63%
11.24% 10.42% 10.96% 11.53% 14.82% 15.48% 15.67% 36.66%
12.06% 10.36% 11.23% 10.85% 14.62% 14.85% 15.21% 37.53%
16.39% 14.85% 15.68% 17.32% 18.46% 19.15% 19.52% 37.70%
25.38% 24.64% 25.80% 26.19% 30.16% 31.43% 30.82% 45.59%
Table 1: Comparing attack success rates of SOTA transfer-based untargeted attacks on Ima-
geNet. ResNet-50 is the surrogate model. I-FGSM is the backend attack method, under the
ℓ∞ constraint (ϵ = 8/255).
• ViTs: ViT-B [7], DeiT-B [27], Swin-B [17], BEiT-B [1].
• MLPs: Mixer-B [25], Res-MLP [26], gMLP [16].
We follow each model’s official pre-processing pipelines for evaluation.
Implementation details. All experiments are conducted using untargeted ℓ∞
norm attacks in a black-box setting, with I-FGSM as the base algorithm. Each attack
runs for 50 iterations with a perturbation size of ϵ = 8/255 and a step size of 2/255,
clipping AEs to the valid range [0, 1]. FPA parameters are as follows:
• FPA-R: γ = 0.3, p = 0.2 (6% of channels permuted on average), FP layer inserted
after the fifth convolutional block.
• FPA-N: γ = 0.6, p = 0.5, FP layer inserted after the second convolutional block.
Results are averaged over 5 independent runs, with all experiments performed on an
NVIDIA V100 GPU.
4.2 Experimental Results
Comparison with State-of-the-Art (SOTA). We compare FPA against 8 SOTA
baseline attacks across 14 ImageNet classification models in terms of attack success
rate (ASR), as summarized in Table 1. The baselines include a gradient stabilization
8 T. Wu and T. Luo
Method VGG-19 ResNet-152 Inception-V3 DenseNet121 MobileNet-V2 WRN PNASNet
MI-FGSM 52.89% 31.56% 32.16% 58.62% 50.35% 54.69% 29.32%
MI-FGSM + FPA-R 66.32% 49.13% 45.12% 71.56% 65.14% 69.10% 42.95%
MI-FGSM + FPA-N 75.46% 57.64% 38.95% 80.05% 73.94% 78.86% 49.14%
DIM 67.85% 41.25% 38.95% 70.26% 65.26% 68.42% 35.46%
DIM + FPA-R 75.61% 49.12% 46.35% 76.12% 74.31% 77.03% 45.61%
DIM + FPA-N 80.05% 54.10% 50.23% 79.96% 77.56% 82.04% 49.34%
Admix 66.95% 43.62% 39.46% 68.47% 59.21% 65.61% 30.49%
Admix + FPA-R 74.35% 48.13% 45.19% 75.49% 68.95% 76.01% 38.49%
Admix + FPA-N 79.64% 50.09% 51.29% 80.13% 76.95% 81.32% 44.68%
ViT-B DeiT-B Swin-B BEiT-B Mixer-B Res-MLP gMLP Average
6.82% 5.86% 7.88% 6.76% 11.58% 10.92% 11.26% 27.83%
18.26% 18.03% 17.95% 17.52% 21.06% 22.16% 22.53% 39.06%
27.95% 28.49% 28.65% 29.33% 34.02% 34.57% 33.13% 47.87%
10.49% 10.35% 11.06% 12.10% 15.68% 15.34% 14.82% 36.94%
21.30% 19.16% 18.94% 23.15% 24.96% 23.84% 25.61% 42.94%
29.65% 31.49% 33.16% 32.09% 36.16% 36.98% 35.88% 50.62%
8.79% 9.62% 10.26% 11.67% 13.60% 13.43% 13.09% 34.63%
17.53% 19.23% 20.15% 22.36% 25.16% 25.01% 24.69% 41.48%
27.32% 28.96% 30.40% 33.46% 32.68% 32.92% 34.05% 53.24%
Table 2: Combining FPA with MI-FGSM, DIM, and Admix, evaluated on ImageNet. ResNet-
50 is the surrogate model. I-FGSM is the backend attack method, under the ℓ∞ constraint
(ϵ = 8/255).
method (MI-FGSM [5]), four input-transformation-based attacks (DIM [36], TIM [6],
SIM [14], and Admix [28]), and two model-specific attacks (SGM [31] and LinBP [9]).
The results demonstrate that FPA-N significantly outperforms all other methods in
every scenario. On average, FPA-N achieves an ASR of 45.59%, exceeding the second-
best method (LinBP) by +8.06%. Even FPA-R, which trails FPA-N, surpasses all ex-
isting SOTA methods in overall performance (see the last column of Table 1). Notably,
for CNN-based target models, FPA-N outperforms LinBP on PNASNet by +7.68%.
Its advantage becomes even more pronounced against ViT and MLP target models,
with improvements of +14.57% on Swin-B and +14.48% on Res-MLP compared to the
second-best method.
Integration with Other Transfer-Based Attacks. FPA serves as a plug-and-
play technique to enhance existing transfer-based attacks without modifying their core
mechanisms. To test this, we integrate FPA with MI-FGSM [5], DIM [36], and Admix
[28]. Results in Table 2 reveal substantial improvements in adversarial transferability,
with ASR increases of up to +20.04% (averaged across all 14 target models) when FPA-
N is added to MI-FGSM. For instance, when attacking DeiT-B, integrating FPA-N with
MI-FGSM achieves a remarkable absolute gain of +22.63%. These results validate FPA-
N as a powerful augmenting tool for boosting the performance of existing black-box
attack strategies.
4.3 Ablation studies
We conducted extensive ablation studies to analyze the impact of key hyperparameters
in our FPA approach, focusing on their contributions to adversarial transferability.
Transferring Adversarial Attacks Across Heterogeneous Architectures using FPA 9
0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9
Ratio of channels γ
10
20
30
40
50Average Success Rate(%)
I-FGSM
I-FGSM+FPA-R
I-FGSM+FPA-N
MI-FGSM
MI-FGSM+FPA-R
MI-FGSM+FPA-N
0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9
Permutation probability p
10
20
30
40
50Average Success Rate(%)
I-FGSM
I-FGSM+FPA-R
I-FGSM+FPA-N
MI-FGSM
MI-FGSM+FPA-R
MI-FGSM+FPA-N
conv_1 conv_2 conv_3 conv_4 conv_5
Position of PF layer
10
20
30
40
50Average Success Rate(%)
I-FGSM
I-FGSM+FPA-R
I-FGSM+FPA-N
MI-FGSM
MI-FGSM+FPA-R
MI-FGSM+FPA-N
Fig.4: Ablation study on key hyper-parameters of FPA-R and FPA-N: (left) ratio of permuted
channels γ, (center) probability of permutation p, and (right) position of the inserted FPA
layer l.
The results are summarized in Fig. 4, with AEs generated using a ResNet-50 surrogate
model, and attack success rates averaged across 14 target models.
Ratio of Permuted Channels (γ) The parameter γ determines the proportion of
feature maps subjected to the FP operation in a given layer. A higher γ introduces
greater diversity but risks disrupting critical feature structures. As shown in Fig. 4
(left), FPA-N consistently achieves robust performance across all settings, while FPA-
R performs well only when a small ratio of channels is permuted. This indicates that
random permutation could disrupt feature structures, reducing effectiveness, whereas
neighborhood permutation preserves the feature map’s integrity.
Probability of Permutation (p) The parameter p controls the likelihood that a
feature map undergoes the FP operation during each iteration. This stochastic pro-
cess introduces variability into AE generation, enhancing transferability. As observed
in Fig. 4 (center), FPA-N demonstrates consistent performance improvements across
scenarios, while FPA-R benefits from permuting a limited number of channels, ensuring
that the core feature structure remains intact.
Position of the FP Layer The location of the FP layer within the network archi-
tecture significantly affects performance. Fig. 4 (right) shows that FPA-R performs
better when applied to higher layers, where smaller feature map sizes allow random
rearrangement to preserve global feature structures. In contrast, FPA-N achieves stable
improvements across different positions due to its ability to maintain local contextual
relationships.
Key Insights: Our ablation studies show that FPA-N is not sensitive to hyperpa-
rameter variations, such as the ratio of permuted channels γ and the probability of
permutation p, making it robust and easier to tune. The results also demonstrate that
neighborhood permutation consistently outperforms random permutation, as the for-
mer better captures and preserves local contextual information. These findings under-
score the importance of carefully designing feature permutation strategies to optimize
adversarial transferability.
4.4 Wall Clock Runtime
Finally, we also evaluated the computational efficiency of our proposed permutation op-
eration, which is executed solely through memory operations without requiring matrix
computations, additional parameters, or FLOPs. This design makes FPA efficient.
10 T. Wu and T. Luo
Methods I-FGSM MI-FGSM DIM TIM SIM Admix SGM FPA-R FPA-N
Time (mins) 4.2 4.9 5.9 6.7 21.6 15.3 4.5 4.2 4.3
Table 3: Comparing wall clock runtime for FPA and baseline attacks on ImageNet.
To validate this, we recorded the wall clock runtime, with results presented in Ta-
ble 3. The experiments, conducted on ImageNet (5,000 images) using ResNet-50 as the
surrogate model on an NVIDIA RTX 3080 GPU, confirm that our methods introduce
minimal overhead. This demonstrates the practicality of FPA in real-world scenarios,
offering significant improvements in adversarial transferability without compromising
efficiency.
```

<!-- pdf-extraction:end -->
