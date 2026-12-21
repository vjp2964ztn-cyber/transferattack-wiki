---
type: Gradient-based
title: Experiment
description: 实验：表 1-9，分类 10 受害模型与分割两数据集；主增益、预算对齐、IGA/SWM 消融、单代理零先验与 Fast/Full 开销。增益口径与 SWM 收益结构见速览。

status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-21T07:23:46+00:00'
paper_title: Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks
section: experiment
resource: paper.pdf#page=8
sources:
- id: pdf
  resource: paper.pdf#page=8
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2608.11815v1
  title: Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=8)

<!-- pdf-extraction:start -->

## 原文

```text
4 Experiments
Datasets and Models. Experiments are conducted on ImageNet (classifica-
tion) and Cityscapes and ADE20K (segmentation). For classification, ResNet-50
serves as the surrogate model. The 10 victims include 4 CNNs ([1]-[4]: IncRes-
v2 [68], MobileNet [66], PNASNet [42], and SENet [29]), 3 robust ensembles
([5]-[7]: Inc-v3ens3, Inc-v3ens4, IncRes-v2ens) [70], and 3 Transformers ([8]-[10]:
ViT [14],Visformer [9], and Swin [52]). Inception-v3 [69] is used as the ensem-
ble model for MBA and pseudo-surrogate for BMAT. For segmentation, we use
MMSegmentation [10]. Each dataset includes 10 victims: 8 CNN-based mod-
els (FCN [67], UPerNet [78], PSANet [88], ISANet [31], DLV3-R50/R101 [8],
and PSP-R50/R101 [76]) and 2 Transformer-based models (Segformer [81] and
Setr [89]). GCNet [4] is used analogously for EBAD and BMAT in segmentation.
Baselines and Evaluation Metrics. We report ASR (↑) for image classifi-
cation and mIoU (↓) for semantic segmentation tasks. We consider 12 main-
stream attackers, including standard PGD [36], model-based SGM [77] and
Ghost [39], input-transformation-based SI [41], DI [80] and TI [13], momentum-
based MI [12], VMI [73], GMI [72], and RAP [63], ensemble-based MBA [37], ini-
tializationlearningbasedBETAK[51],andsurrogate-adaptation-basedDRA[91]
and FAUG [71]. For segmentation, we further include momentum-based NI [41],
SegPGD [26], ensemble-based EBAD [3], and CosPGD [1]. These baselines span
diverse categories to ensure comprehensive evaluation of BMAT.
Bilevel-Minimax Adversarial Transfer 9
Table1: ASRresultsofcombining BMATwith9mainstreamattackmethods.Surrogates
[1]-[7] and[8]-[10] denote CNN- and transformer-based victims. Performance gains in
(0, 5] and > 5 are marked with light blue and deep blue , respectively.
Image Classification, ResNet-50 backbone, ImageNet dataset, ASR ↑
Basic
Attacker
CNN CNN Ensemble Transformer
Basic
Attacker
CNN CNN Ensemble Transformer
[1] [2] [3] [4] [5] [6] [7] [8] [9] [10] [1] [2] [3] [4] [5] [6] [7] [8] [9] [10]
PGD
N/A 13.64 36.58 13.28 16.84 10.34 9.38 5.58 4.22 11.04 12.8
SI
N/A 17.08 46.26 17.76 22.84 13.28 11.42 6.84 5.56 15.26 16.32
Ours 20.12 47.52 20.40 24.06 14.04 13.08 7.62 5.76 15.46 16.28 Ours 23.78 55.18 23.92 30.28 16.60 14.02 8.38 6.50 19.10 19.20
SGM 20.06 55.74 21.92 29.94 13.86 12.68 7.62 8.06 21.36 24.18 SGM 27.18 66.34 30.34 38.68 18.16 15.38 9.92 9.92 28.78 30.50
Ours 27.86 63.36 29.50 37.34 18.32 16.18 10.06 9.62 26.00 27.44 Ours 34.02 72.86 36.52 44.20 21.24 18.20 11.48 11.04 32.26 32.72
Ghost 13.92 41.64 14.12 19.16 11.04 10.54 6.18 4.60 12.56 13.86 Ghost 18.82 50.94 19.44 25.50 13.86 12.48 7.34 5.18 16.62 16.54
Ours 21.18 51.94 21.48 26.74 14.86 13.36 8.04 5.82 15.94 17.52 Ours 24.78 59.38 25.20 31.26 17.12 14.04 8.04 6.06 19.34 18.78
MBA 15.34 57.22 14.04 20.40 11.10 10.26 6.26 3.78 12.22 13.28 MBA 20.64 64.18 19.18 25.48 15.88 12.90 8.74 4.14 14.62 14.66
Ours 20.98 64.26 19.90 25.96 15.52 13.30 8.56 4.62 15.20 15.52 Ours 26.82 71.08 24.68 31.44 19.26 15.88 10.44 5.10 17.44 17.40
MI
N/A 22.02 49.70 22.92 30.24 15.88 14.46 8.82 7.54 18.40 18.92
TI
N/A 14.36 38.32 15.94 19.82 10.98 10.48 6.4 5.34 11.22 11.86
Ours 34.78 61.50 34.84 38.66 25.92 22.62 14.72 10.14 23.98 24.34 Ours 19.54 47.96 21.90 25.24 14.90 13.00 8.26 5.86 13.54 13.98
SGM 28.76 66.00 31.64 41.40 19.62 17.44 11.30 11.60 28.38 28.90 SGM 21.96 57.62 26.92 33.92 15.68 14.04 8.94 9.66 22.62 24.24
Ours 38.74 72.96 40.36 47.30 27.44 23.96 16.02 13.14 32.22 32.64 Ours 28.24 64.48 32.56 39.46 19.00 16.76 10.62 10.26 25.32 25.96
Ghost 23.60 56.20 24.70 34.10 17.24 15.24 9.62 7.44 20.30 20.04 Ghost 15.66 43.02 17.02 22.74 12.56 10.96 6.86 4.96 12.68 12.54
Ours 38.72 68.58 38.66 43.82 28.40 24.36 16.14 10.12 26.34 26.44 Ours 19.78 52.18 22.16 27.70 15.02 12.74 7.78 5.64 14.18 13.96
MBA 28.34 76.52 28.98 36.48 21.10 17.62 11.70 6.58 20.82 20.62 MBA 18.48 60.86 19.36 24.06 15.62 13.28 8.68 4.82 12.56 12.84
Ours 39.54 80.66 37.90 43.02 30.74 26.84 17.36 9.18 25.52 24.66 Ours 24.92 67.28 26.94 30.46 19.84 16.66 11.24 5.68 15.76 15.00
VMI
N/A 31.04 60.16 33.62 39.94 23.12 20.88 14.02 10.74 25.62 26.14
DI
N/A 31.0 62.8 36.66 38.66 23.0 20.58 13.5 8.24 21.54 20.78
Ours 44.06 69.46 44.46 47.02 33.28 29.42 20.14 13.08 31.42 31.10 Ours 38.54 70.12 41.84 45.06 26.88 22.82 14.8 9.06 24.84 23.3
SGM 38.36 74.46 42.34 50.34 27.70 24.36 16.16 15.32 36.38 37.12 SGM 42.66 79.8 48.7 52.96 29.9 25.5 17.86 14.22 36.42 36.14
Ours 48.70 78.80 49.88 54.74 36.16 31.08 21.42 16.60 39.56 40.22 Ours 49.74 84.48 55.4 58.6 34.74 28.5 19.98 15.72 38.96 37.96
Ghost 32.50 65.82 35.10 42.54 24.86 21.42 14.56 10.38 26.74 27.02 Ghost 31.5 66.32 34.76 39.5 23.68 20.06 12.68 7.76 20.9 20.62
Ours 47.16 73.72 47.34 50.44 35.86 30.44 20.26 12.86 33.48 33.00 Ours 37.18 71.74 40.36 44.68 25.36 21.44 13.6 7.9 22.96 22.74
MBA 33.50 81.56 34.80 40.70 25.96 22.44 14.74 8.22 24.72 24.98 MBA 23.4 66.86 20.7 28.72 19.4 16.62 10.38 4.28 12.42 11.76
Ours 42.50 82.26 40.84 44.94 33.52 29.12 18.70 10.00 27.10 26.56 Ours 30.8 71.88 26.74 34.2 24.18 20.66 13.36 5.1 15.4 13.82
4.1 Experimental Results
Image Classification. Tab. 1 presents the ASR results by enhancing 9 base
attackers with BMAT, resulting in 24 variants to evaluate its flexibility. As shown,
whether built on CNN or Transformers, or ensemble-based robust models, the
AEs generated with BMAT exhibit consistently stronger generalizability across 10
victims, yielding an average ASR gain of 23.28% across 24 combinations.
Comparison with Initialization and Adaptation Techniques. Vanilla
momentum-based attackers use zero initialization, while GMI adds a global mo-
mentum warm start on a fixed surrogate. As shown in Tab. 2, across all victims,
BMAT consistently yields higher ASR than both the vanilla and GMI variants.
We also compare with surrogate-adaptation attacks, i.e., DRA and FAUG. BMAT
also achieves uniformly better transfer results, demonstrating the effectiveness
of the bilevel-minimax coordination.
Comparison with Bilevel and Minimax-based Attacks. We further
compare BMAT with RAP and BETAK, which are more closely related in formu-
lation. RAP enhances transferability via repeated explicit maximization within
a single-level minimax framework. In contrast, BMAT models the interaction
among initialization, perturbation, and surrogate adaptation in a unified bilevel-
10 Y. Liu et al.
Table 2: Analysis of different initialization types and surrogate adaptation techniques.
ImageNet dataset, ResNet-50 backbone, ASR ↑
Basic
Attacker
CNN CNN Ensemble Transformer
[1] IncRes-V2[2] MobileNet[3] PNASNet[4] SENet[5] Inc-v3ens3 [6] Inc-v3ens4 [7] IncRes-v2ens [8] ViT[9] Visformer[10] Swin
MI
N/A 22.02 49.70 22.92 30.24 15.88 14.46 8.82 7.54 18.40 18.92
GMI 25.70 57.84 26.02 35.92 17.16 15.56 9.76 7.84 21.02 21.86
Ours 35.78 64.38 35.40 42.62 24.84 21.58 14.26 10.38 25.32 25.92
VMI
N/A 31.04 60.16 33.62 39.94 23.12 20.88 14.02 10.74 25.62 26.14
GMI 32.98 64.92 35.10 43.22 23.74 20.92 13.66 10.46 26.80 26.64
Ours 45.36 72.78 45.84 50.74 33.62 28.86 19.86 13.24 32.98 32.30
PGD
DRA 20.34 56.68 17.66 15.54 25.04 26.16 17.60 5.32 9.86 10.48
Ours 21.84 58.38 19.06 16.62 26.14 27.5 18.80 5.62 10.30 10.70
FAUG 21.70 32.34 22.96 21.02 15.42 14.20 10.60 8.24 18.38 19.62
Ours 25.48 37.34 27.52 25.06 19.60 17.74 12.42 9.06 21.12 22.02
Table 3: Comparative results under normalized budgets, i.e., Backward Passes (BP).
The best results are denoted with boldface.
Method CNN CNN Ensemble Transformer Avg. ASR Memory (GB) Runtime (Sec)
PGD (BP=10) 10.93 5.73 7.16 8.24 3.21 2.68
PGD (BP=40) 11.05 5.25 6.70 8.00 3.22 3.15
RAP (BP=40) 7.31 4.67 3.71 5.44 3.75 3.07
RAP (BP=400) 13.74 6.46 7.47 9.68 5.46 6.91
BETAK (BP=40) 17.16 8.07 9.25 12.06 22.69 6.37
Ours (BP=40) 22.52 8.75 11.34 15.03 7.89 4.64
minimax formulation. As shown in Tab. 3, under normalized computational bud-
gets (BP=40), BMAT consistently achieves higher ASR than RAP, and remains
superior even when RAP increases its budget by 10×. Compared with BETAK,
which relies on ensemble-guided initialization updates, BMAT achieves stronger
transferability with substantially lower memory overhead, indicating the benefit
of unified coordination without ensemble dependence.
Semantic Segmentation. In Tab. 4, we present mIoU comparisons based
on 3 surrogate structures. Momentum-based methods notably improve AE trans-
ferability. In comparison, although EBAD incorporates gradients from additional
surrogate models, it struggles to produce perturbations with stronger general-
izability. In contrast, BMAT consistently enhances transferability across diverse
models. Notably, with Segformer as the surrogate, BMAT surpasses other attack-
ers with nearly 2× higher transferability.
Discussion on Transferability. The segmentation results further show
that stronger white-box optimization does not necessarily yield stronger black-
box transfer. Momentum-based attacks already perform well when the surrogate
and victim share similar CNN structures, but their gains are less stable on trans-
former victims. BMAT improves this harder cross-architecture regime by adapting
Bilevel-Minimax Adversarial Transfer 11
Table 4: Comparison with 6 mainstream attacks on segmentation tasks. †, ‡, and ∗
denote the white-box surrogate models used for generating AEs. The best and second-
best results are designated with boldface and underline, respectively.
Semantic Segmentation, Cityscapes dataset, mIoU ↓
Surrogate
Model
Basic
Attacker
CNN Transformer
FCN† UPerNet PSANet ISANet DLV3-R50‡ DLV3-R101 PSP-R50 PSP-R101 Segformer∗ Setr
Clean Data 72.25 77.10 77.63 78.49 79.09 80.20 77.85 78.34 76.54 78.10
FCN†
PGD 1.97† 3.74 3.43 3.31 3.52 8.09 3.61 6.83 33.96 42.09
SegPGD 2.02† 3.60 3.33 3.05 3.09 10.04 3.20 7.98 36.65 44.73
CosPGD 2.63† 5.74 5.10 4.50 4.96 13.42 5.37 10.40 35.30 42.79
NI 1.89† 3.92 3.76 2.77 3.58 7.23 3.28 5.79 29.40 40.43
MI 2.40† 3.57 3.38 3.17 3.55 6.52 3.51 5.39 27.81 38.75
EBAD 2.00† 3.83 3.55 3.34 3.54 8.40 3.81 7.05 33.91 42.10
Ours 1.75† 2.74 2.60 2.42 2.81 5.30 2.62 4.44 26.58 38.35
DLV3-R50‡
PGD 7.55 4.85 2.74 4.78 0.81‡ 15.02 3.04 11.43 41.04 48.37
SegPGD 10.43 6.20 3.74 4.43 1.08‡ 18.02 4.40 14.45 43.57 49.74
CosPGD 10.57 6.34 3.94 5.23 0.64‡ 20.31 4.99 14.75 41.78 48.73
NI 5.88 4.80 5.41 4.34 2.11‡ 9.88 4.14 6.77 33.82 45.19
MI 5.57 4.29 2.95 4.05 0.99‡ 9.55 3.77 6.52 32.99 43.38
EBAD 7.42 4.90 2.62 4.83 0.77‡ 15.45 3.20 11.50 41.16 48.45
Ours 2.60 1.96 2.16 2.31 1.34‡ 4.54 1.86 3.57 28.53 42.61
Segformer∗
PGD 31.43 32.61 33.51 27.22 30.49 35.22 32.47 33.56 1.85∗ 43.16
SegPGD 31.85 32.98 34.47 27.79 31.11 36.09 32.86 34.05 3.20∗ 44.05
CosPGD 30.94 32.26 33.25 26.39 29.79 34.30 32.11 32.84 1.70∗ 43.47
NI 23.68 24.44 27.23 15.67 20.90 26.59 24.01 23.12 2.84∗ 40.43
MI 24.09 24.37 26.93 16.23 21.28 26.21 24.60 23.03 2.09∗ 38.95
EBAD 31.12 32.59 33.63 27.16 30.21 35.19 32.70 33.27 1.89∗ 43.27
Ours 10.48 13.08 14.36 8.63 10.25 14.10 12.78 11.11 2.70∗ 37.52
Wall Traffic LightTraffic SignVegetation Sky Person CarBicyclePoleFenceBuildingSidewalkRoad
PGD
 Ours
MI
NI
CosPGD
Clean Seg SegPGD EBAD
Clean
Clean GT
(a)
(b)
(c)
(d)
Fig.3: Visualization of the attack results generated by 4 victim models on the
Cityscapes dataset, including (a) DLV3-R101, (b) PSP-R101, (c) Segformer, and (d)
Setr. We adopt Segformer as the surrogate model.
the attack trajectory instead of merely strengthening perturbation updates on
a fixed surrogate.
Qualitative Comparison. In Fig. 3, we present the attack results of 4 seg-
mentation models using DLV3-R50 as the surrogate model. As shown, all attack
methods reduce visual quality, while BMAT produces the most degraded segmen-
12 Y. Liu et al.
Table 5: Ablation analysis of IGA and SWM by employing MI as the base attacker.
Semantic Segmentation, Cityscapes dataset, mIoU ↓
Surrogate
Model
Basic
Attacker
CNN Transformer
FCN† UPerNetPSANetISANetDLV3-R50‡ DLV3-R101PSP-R50PSP-R101Segformer Setr
FCN†
MI 2.40† 3.57 3.38 3.17 3.55 6.52 3.51 5.39 27.81 38.75
MI+IGA 1.56† 2.40 2.20 1.98 2.39 4.64 2.32 4.29 27.16 40.07
MI+IGA+SWM 1.75† 2.74 2.60 2.42 2.81 5.30 2.62 4.44 26.58 38.35
DLV3-R50‡
MI 5.57 4.29 2.95 4.05 0.99‡ 9.55 3.77 6.52 32.99 43.38
MI+IGA 1.92 1.56 1.79 1.70 1.20‡ 3.96 1.48 3.11 29.78 44.42
MI+IGA+SWM 2.60 1.96 2.16 2.31 1.34‡ 4.54 1.86 3.57 28.53 42.61
Fixed Pretrained Surrogate
Our BMAT-SWM  Optimized Surrogate
Surrogate, ResNet-50
OursPGDClean
OursPGDClean
Lower
Higher
Image ID: 00043813
5% Loss Descent
SWM
40.24%↑
RelativeGain
Initialized with IP
Feature Similarity Shift on Surrogate (%)
Feature Similarity  Shift  on MobileNet (%)
Similarity Shift Metric:
Fig.4: We visualize the tri-coupled coordination process of BMAT. Left Panel: It
shows that SWM flattens the loss landscape of surrogate within ∼10 steps. Right
Panel:Itdemonstratesthat δ guidesthetrajectorytowardabetterfeature-shiftregion.
tation outputs, rendering CNN-based victims nearly ineffective. Additionally, for
transformer victims, BMAT impairs the segmentation of key objects and regions.
4.2 Mechanism Analysis
Tri-Coupled Coordination Dynamics. We visualize the interaction among
IP (δ), perturbation (ϕ), and surrogate adaptation (ω) in Fig. 4. Left. SWM re-
shapes the surrogate loss landscape within ∼10 steps, yielding ∼5% loss descent
and a smoother optimization region than the fixed pretrained surrogate. Right.
The learned IP evolves from noise (δ1) to structured patterns (δ3), steering the
trajectory toward a higher feature shift, quantified as 1 − cos(fclean, fadv ), where
f (·) denotes the normalized deep feature before the classification head. The in-
duced perturbation initialized with ϕ0 = δ3 produces a larger shift than PGD
and yields a 40.24% relative gain, indicating that transferability stems from co-
ordinated variable evolution rather than isolated perturbation updates.
IGA and SWM Modules. As shown in Tab. 5, IGA mainly strength-
ens within-architecture transfer, consistently improving ASR on CNN victims.
Bilevel-Minimax Adversarial Transfer 13
Table 6: Ablation results of BMAT under the single-surrogate zero-prior setting.
Image Classification, Ablation No additional victim model supervision, ASR ↑
Attacker CNN CNN Ensemble Transformer
[1] [2] [3] [4] [5] [6] [7] [8] [9] [10]
PGD 13.64 36.58 13.28 16.84 10.34 9.38 5.58 4.22 11.04 12.8
Ours (Single-surrogate) 17.10 63.16 17.04 25.98 13.30 11.54 6.48 4.28 14.28 15.68
PGD+MBA 15.34 57.22 14.04 20.40 11.10 10.26 6.26 3.78 12.22 13.28
Ours (Single-surrogate) 26.08 76.20 25.56 36.54 19.30 15.46 9.58 5.02 19.98 19.28
Table 7: Ablation analysis by employing different pseudo-surrogate structures. †, ‡,
and ∗ denote the corresponding pseudo-surrogate.
Semantic Segmentation, Cityscapes dataset, mIoU ↓
Surrogate
Model
Pseudo-surrogate
Model
CNN Transformer
FCN† UPerNet PSANet ISANet DLV3-R101 PSP-R50‡ PSP-R101 Segformer∗ Setr
DLV3-R50
FCN† 2.74† 2.11 2.49 2.60 4.42 1.97 3.49 29.92 45.50
PSP-R50‡ 2.67 1.76 2.33 2.19 2.85 1.77‡ 2.68 31.01 45.37
Segformer∗ 3.51 2.85 2.55 2.50‡ 4.76 2.21 4.09 12.32∗ 41.86
Adding SWM brings complementary gains on transformer victims, confirming
that surrogate adaptation is especially useful for cross-architecture transfer.
Pseudo-surrogateModel.Ourmainexperimentsusetheauxiliary-surrogate
setting, where P is instantiated by Inc-v3. To test the effectiveness of BMAT
without extra victim access or architectural priors, we also instantiate P with
a Bayesian version of the white-box surrogate via weight sampling [37]. In this
single-surrogate, zero-prior setting, BMAT still improves average ASR by 30.17%
and 58.34% over the baselines (Tab. 6), showing that the gain mainly comes from
its internal coordination. Using stronger CNN or transformer pseudo-surrogates
further shifts transferability toward the corresponding victim families (Tab. 7).
This separation clarifies that the auxiliary pseudo-surrogate is not required for
BMAT; it only provides an optional source of surrogate diversity, while the single-
surrogate setting already verifies the bilevel trajectory effect.
Analysis of Attack Iteration Fairness. Tab. 8 reports a detailed ablation
on the number of attack iterations. PGD almost saturates around K = 10, and
increasing K to 20or 40bringsonlymarginalorevendegradedgains.Incontrast,
BMAT with (T, ˜K, K) = (2, 5, 10) and (3, 10, 10) consistently outperforms PGD
even when PGD is allowed to use more iterations; for example, at K = 20
and 40, BMAT improves ASR by +25.87% and +41.45% over PGD on average.
These results suggest that transferability is not improved by stronger surrogate
over-optimization alone. Instead, BMAT improves trajectory-level generalization
by separating the task-specific perturbation ϕ from the task-agnostic seed δ.
Fast and Full BMAT. To clarify the default implementation choice behind
our main results, we compare the fast BMAT variant with a full variant in Tab. 9.
14 Y. Liu et al.
Table 8: Ablation results of the attack iterations on the image classification tasks.
Image Classification, Ablation of Attack Iterations, ASR ↑
Attacker CNN CNN Ensemble Transformer
[1] [2] [3] [4] [5] [6] [7] [8] [9] [10]
PGD ,K = 10 13.64 36.58 13.28 16.84 10.34 9.38 5.58 4.22 11.04 12.80
PGD, K = 20 13.92 38.72 13.48 19.50 10.10 9.54 5.46 4.48 12.56 13.70
Ours, (T, ˜K, K) = (2, 5, 10) 18.62 43.40 18.38 22.04 13.70 13.02 7.78 5.82 13.66 15.10
PGD, K = 40 13.22 38.40 13.56 19.10 9.32 8.68 4.90 4.28 12.18 13.68
Ours, (T, ˜K, K) = (3, 10, 10) 20.26 47.86 20.46 24.72 14.58 13.32 8.02 6.04 15.18 16.00
Table 9: Fast/Full BMAT compared with strong combined baselines on ImageNet. Run-
time and peak memory are measured with batch size 1. “Single-Surrogate” uses the
Bayesian version of the same ResNet-50 surrogate as P; “Auxiliary-Surrogate” uses
Inc-v3 as P; “Full” retains SWM in Phase-II.
Image Classification, ResNet-50 surrogate, ASR ↑
Method CNN CNN Ensemble Transformer Avg. ASR Runtime Peak Memory
DI-MI 55.95 29.57 27.60 39.53 0.347s 399MB
BMAT (Fast, Single-Surrogate) 66.75 37.97 28.13 46.53 1.489s 1201MB
BMAT (Full, Single-Surrogate) 68.63 42.00 30.67 49.25 1.616s 1290MB
BMAT (Auxiliary-Surrogate) 65.73 44.50 32.43 49.37 1.556s 1157MB
DI-MI-MBA 61.48 37.73 26.50 43.86 0.348s 992MB
BMAT (Fast, Single-Surrogate) 65.23 42.13 26.77 46.76 1.509s 1203MB
BMAT (Full, Single-Surrogate) 67.05 44.50 28.57 48.74 1.598s 1295MB
BMAT (Auxiliary-Surrogate) 65.23 46.40 27.83 48.36 1.583s 1153MB
In the fast variant, Phase-I learns the trajectory seed through SWM-based
perturbation-surrogate adaptation, and Phase-II uses standard sign/projection
updates for efficient deployment. This also clarifies that Phase-I is not a plain
warm-up: the SWM inner response directly shapes the IGA-based IP update, so
the learned seed already encodes perturbation-surrogate joint adaptation before
the fast Phase-II attack. The full variant retains SWM in Phase-II, leading to
higher average ASR, especially on ensemble and transformer victims, but with
additional runtime and memory under batch size 1. These results show that
the fast variant offers a practical accuracy-efficiency tradeoff, while the full vari-
ant further validates the benefit of maintaining joint adaptation throughout the
attack trajectory.
4.3 Ablation Study
Hyperparameters. As shown in Fig. 5, using larger T leads to better trans-
ferability particularly from 1 to 3, while the larger T also means more running
cost. Using larger ˜K yields only marginal performance gains. As for τ, relatively
better performance is observed when τ = 0.1 or 0.5.
```

## 原文图表

![page-11-image-01.png · PDF 第 11 页](assets/page-11-image-01.png)
![page-11-image-02.png · PDF 第 11 页](assets/page-11-image-02.png)
![page-11-image-03.png · PDF 第 11 页](assets/page-11-image-03.png)
![page-11-image-04.png · PDF 第 11 页](assets/page-11-image-04.png)
![page-11-image-05.png · PDF 第 11 页](assets/page-11-image-05.png)
![page-11-image-06.png · PDF 第 11 页](assets/page-11-image-06.png)
![page-11-image-07.png · PDF 第 11 页](assets/page-11-image-07.png)
![page-11-image-08.png · PDF 第 11 页](assets/page-11-image-08.png)
![page-11-image-09.png · PDF 第 11 页](assets/page-11-image-09.png)
![page-11-image-10.png · PDF 第 11 页](assets/page-11-image-10.png)
![page-11-image-11.png · PDF 第 11 页](assets/page-11-image-11.png)
![page-11-image-12.png · PDF 第 11 页](assets/page-11-image-12.png)
![page-11-image-13.png · PDF 第 11 页](assets/page-11-image-13.png)
![page-11-image-14.png · PDF 第 11 页](assets/page-11-image-14.png)
![page-11-image-15.png · PDF 第 11 页](assets/page-11-image-15.png)
![page-11-image-16.png · PDF 第 11 页](assets/page-11-image-16.png)
![page-11-image-17.png · PDF 第 11 页](assets/page-11-image-17.png)
![page-11-image-18.png · PDF 第 11 页](assets/page-11-image-18.png)
![page-11-image-19.png · PDF 第 11 页](assets/page-11-image-19.png)
![page-11-image-20.png · PDF 第 11 页](assets/page-11-image-20.png)
![page-11-image-21.png · PDF 第 11 页](assets/page-11-image-21.png)
![page-11-image-22.png · PDF 第 11 页](assets/page-11-image-22.png)
![page-11-image-23.png · PDF 第 11 页](assets/page-11-image-23.png)
![page-11-image-24.png · PDF 第 11 页](assets/page-11-image-24.png)
![page-11-image-25.png · PDF 第 11 页](assets/page-11-image-25.png)
![page-11-image-26.png · PDF 第 11 页](assets/page-11-image-26.png)
![page-11-image-27.png · PDF 第 11 页](assets/page-11-image-27.png)
![page-11-image-28.png · PDF 第 11 页](assets/page-11-image-28.png)
![page-11-image-29.png · PDF 第 11 页](assets/page-11-image-29.png)
![page-11-image-30.png · PDF 第 11 页](assets/page-11-image-30.png)
![page-12-image-01.png · PDF 第 12 页](assets/page-12-image-01.png)
![page-12-image-03.png · PDF 第 12 页](assets/page-12-image-03.png)
![page-12-image-04.png · PDF 第 12 页](assets/page-12-image-04.png)
![page-12-image-05.png · PDF 第 12 页](assets/page-12-image-05.png)
![page-12-image-06.png · PDF 第 12 页](assets/page-12-image-06.png)
![page-12-image-09.png · PDF 第 12 页](assets/page-12-image-09.png)
![page-12-image-12.png · PDF 第 12 页](assets/page-12-image-12.png)

<!-- pdf-extraction:end -->
