---
type: Input transformation-based
title: Appendix
description: Appendix 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-03T12:30:15+00:00'
paper_title: Boosting the Local Invariance for Better Adversarial Transferability
section: appendix
resource: paper.pdf#page=16
sources:
- id: pdf
  resource: paper.pdf#page=16
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2503.06140
  title: Boosting the Local Invariance for Better Adversarial Transferability
related:
- reference.md
---

# Appendix

[查看原始 PDF](paper.pdf#page=16)

<!-- pdf-extraction:start -->

## 原文

```text
SUPPLEMENTARY MATERIAL
A. Parameter Settings
TABLE A-1. HYPERPARAMETERS FOR VARIOUS
TRANSFER-BASED ATTACK BASELINES.
Category Method Parameters
Gradient-
based Attacks
MI-FGSM [24]
perturbation budget ϵ = 16/255,
number of iterations T = 10,
step size α = ϵ/T = 1.6/255,
decay factor µ = 1.0
VMI-FGSM [26] number of sampled examples Ns = 20, upper bound of neighborhood ζ = 1.5
PGN [59]
number of sampled examples Ns = 20,
balanced coefficient cb = 0.5,
upper bound of neighborhood
ζ = 3.0 × ϵ
MUMODIG [60]
position factor λp = 0.65,
region number NR = 2,
interpolation point number NT = 1,
number of sampled baselines NB = 1,
number of sampled transformations
NT = 6
Input
Transformation-
based
Attacks
DIM [29] resize rate r = 1.1, diversity probability pdi = 0.5
TIM [104] kernel type: Gaussian, kernel size ks = 15
Admix [30]
number of scaled copies m1 = 5,
number of admixed images m2 = 3,
admix strength η = 0.2
SIA [62] number of blocks s = 3, number of transformed images Nt = 20
BSR [31]
number of blocks s = 3,
number of shuffled images Nu = 20,
range of rotation angles τ = 24◦
SID [63]
number of sampled Ns = 20,
downsampling factors β = 0.1,
number of blocks s = 2,
probability of block fusion
pf usion = 0.5,
linear fusion weight wlinear = 0.5
Model-related
Attacks
SGM [27] residual gradient decay γ = 0.5
Linbp [33] number of iterations T = 300, the first layer to be modified is the first
residual unit in the third meta block.
BPA [34] temperature coefficient ct = 10, the first layer to be modified is the first
residual unit in the third meta block.
VDC [54]
patch size Ps = 16,
scale factor sf = 0.5,
residual gradient decay γ = 0.5
FPR [64]
diversity factor df = 25,
scale factor sf = 0.8,
attenuation factor af = 0.3,
index set of diversified blocks
I = [0, 1, 4, 9, 11]
Advanced
Objective
Functions
ILA [35] coefficient c = 1.0
FIA [28]
drop probability pdr = 0.3,
number of aggregated gradients
Na = 30,
the target layer to attack is the last layer
of the second block.
ILPD [36]
number of iterations T = 100,
noise size σ = 0.05,
coefficient c = 0.1,
step size α = 1/255,
the target layer to attack is the third
building block of the second ResNet meta
layer.
BFA [66]
perturbation mask size smask = 28,
number of fitting iteration steps T = 30,
the target layer to attack is the last layer
of the second block.
In this section, we provide the detailed parameter settings
for the baseline attacks employed in our work. These settings
are consistent with the corresponding papers to ensure fair and
comprehensive evaluations. We delineate the hyperparameters
for each category of baseline methods in Tab. A-1.
All the defense mechanisms are pre-trained on the ImageNet
dataset and evaluated on a single model. AT [76]and HGD [78]
adopt the official models provided in the corresponding papers.
RS [21] utilizes the defense model ResNet-50 with a noise
level of 0.5. For NRP [22] and DiffPure [79], we choose
ResNet-101 as the target classifier. For MIMIR [80], we
choose the most robust ViT-B trained with 2-step APGD [107]
adversarial training for 300 epochs.
B. Extended Evaluations Using Other Surrogate Models
To further validate the effectiveness of LI-Boost, we conduct
experiments w/wo LI-Boost on various surrogate models. The
results of gradient-based attacks are summarized in Tab.A-
2, while the results of input transformation-based attacks are
presented in Tab. A-3. It is important to note that model-
related attacks and advanced objective functions depend on
the specific architectures of deep learning models. Since their
implementation was not provided for a wide range of surrogate
models, we also do not report the results for these cases.
These empirical results consistently demonstrate that in-
corporating LI-Boost yields substantial performance gains
over all baseline attacks, achieving significantly higher attack
success rates across diverse architectures. For instance, when
utilizing Inc-v3 as the surrogate model, the classical PGN
attack achieves an attack success rate of 57.3% against the
Swin model. However, with the integration of LI-Boost, the
performance is significantly elevated to 70.4%, representing
a substantial absolute gain of 13.1%. Similar noteworthy
improvements are also observed in input transformation-based
attacks. For example, when employing DN-121 as the sur-
rogate model to attack ViT, the baseline Admix yields an
attack success rate of 45.2%. Upon integration with LI-Boost,
the performance is remarkably bolstered to 67.0%, achieving
a significant performance leap of 21.8%. These empirical
findings further validate that LI-Boost consistently serves as a
potent enhancer for a wide spectrum of various categories of
attacks, effectively narrowing the gap between the surrogate
model and target model distributions.
C. Sampling Distributions
In this section, we detail the three sampling distributions for
pixel translation employed in our study: uniform, normal, and
logarithmic. For simplicity, we define the random variable for
these distributions as the number of translated pixels. Given
the actual number of translated pixels xp, upperbound k, the
probability mass function are as follows:
Uniform:
Puniform(X = xp; k) =
{
1
k , for xp ∈ {1, 2, . . . , k}
0, otherwise (A-1)
IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY 2
TABLE A-2
TRANSFER ATTACK SUCCESS RATES (%) OF GRADIENT-BASED ATTACKS USING VARIOUS SURROGATE MODELS. THE BEST
RESULTS ARE BOLD, WHILE METHODS INCORPORATING LI-BOOST ARE HIGHLIGHTED IN GRAY .
Attacks Inc-v3 =⇒ MN-v3 =⇒ RN-50 MN-v3 DN-121 FSNet ViT PiT Visformer Swin RN-50 Inc-v3 DN-121 FSNet ViT PiT Visformer Swin
MI-FGSM 34.1 46.7 50.6 25.7 14.2 20.5 26.6 31.8 41.7 50.6 60.0 31.4 17.9 26.6 36.9 42.7
LI-Boost-MI 43.8 56.9 62.6 37.3 20.8 26.4 35.0 40.9 65.6 67.6 80.7 53.3 33.0 46.1 61.1 65.7
VMI-FGSM 50.0 60.3 66.3 41.6 25.5 32.7 39.7 44.8 67.5 73.0 80.7 57.6 37.2 51.6 64.2 69.7
LI-Boost-VMI 52.5 62.0 69.1 44.2 27.0 35.1 42.6 48.0 75.5 79.0 87.2 66.0 44.5 58.6 71.7 77.2
PGN 63.1 75.7 81.2 55.7 55.7 43.7 51.7 57.3 80.3 86.5 92.1 70.9 49.6 64.7 76.4 82.5
LI-Boost-PGN 77.3 83.8 89.7 70.8 47.4 57.4 66.6 70.4 84.9 89.8 94.5 78.9 59.1 71.9 82.0 86.2
MUMODIG 65.1 76.6 81.7 57.0 34.0 42.7 53.9 58.2 83.5 88.7 93.3 75.0 51.8 68.7 81.0 82.7
LI-Boost-MUMODIG 89.4 92.1 96.2 85.0 62.4 73.5 83.4 81.8 90.1 92.0 96.0 84.6 68.9 81.0 88.8 90.2
Attacks DN-121 =⇒ FSNet =⇒ RN-50 Inc-v3 MN-v3 FSNet ViT PiT Visformer Swin RN-50 Inc-v3 MN-v3 DN-121 ViT PiT Visformer Swin
MI-FGSM 67.1 61.5 71.5 49.6 24.3 33.6 47.9 50.2 44.8 42.5 51.6 53.4 20.0 31.8 39.9 47.5
LI-Boost-MI 82.2 74.9 84.8 70.1 35.8 47.1 66.1 66.3 65.4 71.5 71.2 75.4 37.8 54.8 67.2 69.6
VMI-FGSM 84.7 79.7 86.0 72.3 42.7 54.6 69.6 70.5 69.7 62.8 69.3 73.0 44.0 57.6 66.1 70.5
LI-Boost-VMI 90.9 86.5 91.1 80.7 50.1 63.6 78.1 78.6 88.4 80.5 85.8 89.6 65.6 79.1 86.1 88.2
PGN 94.1 93.3 95.2 86.9 60.0 72.4 84.8 85.1 93.7 89.9 92.0 94.5 78.6 88.4 92.1 93.1
LI-Boost-PGN 95.0 94.1 95.2 88.6 64.4 75.5 86.4 86.9 94.6 92.2 93.4 95.6 83.1 90.7 93.4 93.7
MUMODIG 95.2 93.6 95.0 86.7 55.7 69.0 84.5 82.2 88.3 81.5 86.0 89.9 63.2 79.2 85.7 85.8
LI-Boost-MUMODIG 97.2 96.5 97.1 92.8 70.7 80.7 92.0 89.4 92.4 85.9 89.8 93.3 74.4 85.7 90.7 90.8
Attacks ViT =⇒ PiT =⇒ RN-50 Inc-v3 MN-v3 DN-121 FSNet PiT Visformer Swin RN-50 Inc-v3 MN-v3 DN-121 FSNet ViT Visformer Swin
MI-FGSM 43.7 51.3 57.8 57.2 43.4 45.6 49.3 61.5 44.3 48.5 57.0 54.4 41.3 30.6 50.0 53.5
LI-Boost-MI 53.2 57.8 63.2 64.7 53.4 58.1 60.1 68.4 56.8 56.1 67.0 64.5 54.4 45.0 64.6 67.6
VMI-FGSM 55.7 61.8 66.9 66.1 58.3 62.1 64.0 73.3 61.6 62.1 69.9 67.8 61.7 52.3 69.5 72.0
LI-Boost-VMI 61.6 67.8 72.1 71.7 65.6 68.7 69.5 77.5 69.7 70.4 76.6 75.7 70.9 60.4 77.1 78.5
PGN 76.3 78.9 83.7 83.1 78.5 83.4 83.2 87.6 78.9 79.4 83.5 82.7 80.1 76.3 84.5 85.3
LI-Boost-PGN 78.2 80.8 84.6 84.9 80.7 84.7 84.7 88.5 79.5 80.5 83.7 82.9 80.5 77.5 84.6 85.2
MUMODIG 70.9 74.9 78.2 77.1 73.1 77.8 78.1 80.9 76.2 75.7 80.9 79.7 77.8 69.8 82.8 83.7
LI-Boost-MUMODIG 77.7 78.1 82.6 83.0 79.5 83.7 84.0 86.3 81.7 79.9 85.3 84.7 83.0 78.6 88.2 88.2
Attacks Visformer =⇒ Swin =⇒ RN-50 Inc-v3 MN-v3 DN-121 FSNet ViT PiT Swin RN-50 Inc-v3 MN-v3 DN-121 FSNet ViT PiT Visformer
MI-FGSM 52.4 52.5 65.6 63.5 53.6 32.8 52.0 64.0 32.8 36.9 50.0 44.2 33.0 22.2 30.5 38.9
LI-Boost-MI 68.4 64.0 77.7 77.4 71.3 51.1 69.8 78.4 59.0 55.0 73.6 68.7 59.8 44.5 59.2 69.3
VMI-FGSM 73.7 71.0 80.6 80.3 76.7 59.8 76.7 82.8 57.4 58.5 71.6 66.6 69.1 51.0 61.9 68.9
LI-Boost-VMI 77.8 75.3 82.9 82.7 80.1 66.2 80.4 85.5 76.3 76.7 87.8 84.4 81.4 71.3 81.4 87.3
PGN 88.6 87.5 91.5 92.4 90.0 83.3 90.9 92.7 85.5 86.9 93.5 91.3 89.0 85.7 90.0 92.7
LI-Boost-PGN 89.1 88.3 91.3 92.7 89.5 84.3 90.9 92.5 87.4 88.4 93.5 92.6 90.1 87.0 91.3 93.3
MUMODIG 88.8 85.8 91.8 91.8 89.9 76.2 90.5 92.4 80.8 80.3 88.9 86.7 84.0 69.5 84.5 87.9
LI-Boost-MUMODIG 90.9 88.7 92.3 93.3 92.0 82.6 92.8 93.9 87.4 86.0 92.9 91.7 89.9 81.9 90.6 93.2
Normal:
Pnormal(X = xp; k) =



exp(−
x2 p
2σ2 )
Znormal , for xp ∈ {1, 2, . . . , k}
0, otherwise
(A-2)
where µ = 0, σ = 2 and Znormal is the normalization constant,
given by:
Znormal =
k∑
i=1
exp(− i2
2σ2 ) =
k∑
i=1
exp(− i2
8 ) (A-3)
Logarithmic:
Plogarithmic(X = xp; k) =



ln( k+1 xp )
Zlogarithmic , for xp ∈ {1, 2, . . . , k}
0, otherwise
(A-4)
where Zlogarithmic is the normalization constant, defined as:
Zlogarithmic =
k∑
i=1
ln( k + 1 i ) (A-5)
D. Additional Visualizations on Alibaba Commercial Vision
API System and Claude-o
In this section, we present visual examples of adversarial
attacks against the Alibaba Vision API for image classification
and Claude-4o for image captioning task.
Specifically, Fig. A-1 demonstrates the attack effectiveness
of LI-Boost against commercial image classification API
system, e.g., Alibaba. For instance, baseline methods such
as MI-FGSM and BSR, which preserve correct predictions,
while our LI-Boost enhanced methods successfully induce
misclassifications, e.g., a Dragonfly is recognized as a Turtle,
and a Wolf is recognized as a Polar Bear. These examples
confirm that LI-Boost successfully injects adversarial noise
that disrupts the feature comprehension of the victim model,
leading to misclassifications, which reveal significant security
vulnerabilities within these deployed systems.
Furthermore, Fig. A-2 provides a compelling qualitative
demonstration of how LI-Boost transcends simple feature
perturbation to profoundly degrade the high-level semantic
reasoning capabilities of Claude4-o. The adversarial exam-
IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY 3
TABLE A-3
TRANSFER ATTACK SUCCESS RATES (%) OF INPUT TRANSFORMATION-BASED ATTACKS USING VARIOUS SURROGATE
MODELS. THE BEST RESULTS ARE BOLD, WHILE METHODS INCORPORATING LI-BOOST ARE HIGHLIGHTED IN GRAY .
Attacks Inc-v3 =⇒ MN-v3 =⇒ RN50 MN-v3 DN-121 FSNet ViT PiT Visformer Swin RN50 Inc-v3 DN-121 FSNet ViT PiT Visformer Swin
DIM 46.0 58.6 65.0 39.2 22.0 29.3 36.3 41.6 64.7 74.1 81.9 54.4 36.4 50.0 62.0 66.8
LI-Boost-DIM 55.6 67.1 74.1 50.0 29.5 35.6 46.3 51.8 80.2 83.0 91.0 71.4 51.7 63.3 77.2 80.4
Admix 56.3 68.3 75.4 45.5 25.3 33.8 43.6 48.7 70.9 75.8 85.3 58.1 36.5 53.0 66.8 71.9
LI-Boost-Admix 79.8 84.9 91.7 62.7 49.0 52.6 67.0 70.0 85.9 88.6 94.3 76.5 59.1 70.5 83.4 85.2
SIA 77.5 88.0 90.6 66.9 39.3 52.9 66.0 68.7 82.2 82.6 92.6 71.3 46.0 65.5 79.4 83.1
LI-Boost-SIA 91.3 96.4 97.9 85.8 61.7 72.3 84.5 85.9 92.7 90.4 97.4 84.8 63.6 79.4 90.5 91.9
BSR 78.7 88.8 92.3 69.5 43.2 54.9 68.5 70.6 88.7 89.2 96.0 79.5 57.2 76.5 85.7 87.3
LI-Boost-BSR 90.7 96.0 98.3 86.2 61.8 70.1 84.7 85.5 93.8 92.8 98.3 87.1 69.2 81.7 91.6 92.0
SID 85.2 90.4 96.2 79.6 52.5 63.7 76.8 78.0 93.8 94.8 98.6 88.7 71.4 85.3 93.0 94.0
LI-Boost-SID 92.2 95.5 98.5 89.4 63.0 70.5 86.7 85.5 96.6 95.7 99.3 92.9 79.1 88.0 95.5 96.4
Attacks DN-121 =⇒ FSNet =⇒ RN50 Inc-v3 MN-v3 FSNet ViT PiT Visformer Swin RN50 Inc-v3 MN-v3 DN-121 ViT PiT Visformer Swin
DIM 82.5 80.7 84.6 69.0 38.6 49.7 65.5 65.2 44.1 38.5 52.0 53.4 19.5 31.4 39.8 47.1
LI-Boost-DIM 90.9 87.6 92.0 81.4 50.8 60.3 79.0 77.0 71.3 56.9 71.3 75.3 37.8 54.8 67.6 70.1
Admix 91.3 87.5 91.3 77.8 45.2 58.7 75.9 74.5 82.0 72.1 79.6 84.5 52.7 69.0 79.5 81.9
LI-Boost-Admix 95.8 94.7 96.7 88.8 67.0 71.0 87.8 86.3 90.8 82.0 88.9 92.0 69.3 81.0 88.6 89.5
SIA 98.2 93.9 98.5 90.7 58.0 74.8 90.3 87.6 93.9 82.5 92.3 93.5 61.6 83.7 90.5 92.2
LI-Boost-SIA 99.2 97.0 99.3 97.0 71.9 83.5 95.6 93.5 97.9 88.1 97.1 97.6 78.8 92.3 96.4 96.7
BSR 97.4 94.6 97.7 90.1 60.9 75.7 89.5 86.3 95.9 87.1 95.0 96.2 69.1 88.7 93.5 92.7
LI-Boost-BSR 98.5 96.5 98.7 94.2 68.1 78.1 93.5 90.8 98.1 92.1 97.7 98.4 99.6 92.8 96.6 96.4
SID 97.9 97.6 98.4 93.4 70.2 80.2 93.0 91.0 97.0 95.1 96.7 97.5 85.8 94.2 96.5 96.8
LI-Boost-SID 98.5 97.9 99.1 96.2 74.4 80.9 94.7 93.0 98.7 97.0 98.5 98.8 91.3 96.6 98.4 98.2
Attacks ViT =⇒ PiT =⇒ RN50 Inc-v3 MN-v3 DN-121 FSNet PiT Visformer Swin RN50 Inc-v3 MN-v3 DN-121 FSNet ViT Visformer Swin
DIM 55.4 61.9 64.7 65.4 58.6 62.3 62.7 68.3 60.1 63.0 69.5 68.1 62.2 52.6 69.8 71.9
LI-Boost-DIM 64.0 66.7 71.8 72.0 70.8 72.1 72.4 76.2 69.1 68.4 76.2 74.8 73.8 65.2 78.4 79.2
Admix 61.2 66.9 72.2 71.9 63.2 67.5 69.7 80.7 60.4 57.7 69.1 66.8 61.3 45.6 67.9 71.2
LI-Boost-Admix 72.4 73.3 81.4 81.2 73.7 77.5 80.3 85.5 71.6 65.0 78.2 76.0 73.8 61.3 79.1 81.0
SIA 82.3 80.2 88.4 86.7 82.9 88.3 87.7 90.8 87.7 79.2 91.1 89.0 87.6 78.7 93.1 93.7
LI-Boost-SIA 88.8 84.8 92.7 91.7 89.6 93.1 93.3 94.7 92.8 85.6 95.1 93.6 93.5 89.6 97.0 97.0
BSR 85.9 85.1 89.8 89.1 86.6 90.6 89.9 90.4 88.4 84.5 92.4 90.8 89.9 81.2 93.8 94.1
LI-Boost-BSR 89.7 87.4 93.0 92.2 90.5 93.4 93.3 93.1 91.0 86.9 94.1 93.3 92.3 88.1 95.5 95.9
SID 84.8 84.4 88.5 89.0 86.5 89.9 90.0 90.4 92.0 89.9 94.0 93.8 93.4 90.0 96.1 96.2
LI-Boost-SID 90.8 88.6 93.8 93.9 92.3 94.8 94.8 95.0 94.7 92.2 96.3 96.4 96.2 94.7 98.2 98.0
Attacks Visformer =⇒ Swin =⇒ RN50 Inc-v3 MN-v3 DN-121 FSNet ViT PiT Swin RN50 Inc-v3 MN-v3 DN-121 FSNet ViT PiT Visformer
DIM 73.3 71.8 80.9 81.1 75.4 58.9 76.4 80.9 67.2 69.2 79.3 76.1 71.4 56.7 72.7 77.1
LI-Boost-DIM 79.5 76.5 85.1 86.2 84.5 68.6 83.2 86.7 79.4 77.0 87.5 85.2 84.5 70.8 83.8 87.9
Admix 77.4 73.5 84.3 83.2 78.9 58.6 80.3 86.3 47.5 42.3 63.7 57.3 47.7 33.6 45.6 56.5
LI-Boost-Admix 84.4 79.7 89.2 89.1 86.2 72.2 86.9 90.4 72.8 61.8 84.1 80.2 74.3 57.6 74.4 81.9
SIA 92.6 83.5 94.8 94.2 92.9 75.9 93.4 96.0 83.2 73.9 92.7 87.3 84.8 66.5 85.0 90.8
LI-Boost-SIA 95.3 88.2 96.9 96.9 96.8 85.5 96.1 97.9 92.8 84.1 97.6 95.2 95.5 82.6 94.6 96.9
BSR 95.1 90.7 96.5 97.0 95.4 81.1 95.5 96.8 92.4 87.5 96.8 95.2 93.7 77.7 94.9 95.9
LI-Boost-BSR 96.4 92.3 97.5 98.0 96.9 87.4 96.9 97.9 96.1 91.5 98.3 97.6 97.0 87.4 97.5 98.0
SID 95.9 94.1 96.9 97.3 96.3 90.8 97.0 97.5 95.5 93.9 98.5 97.9 96.4 89.2 97.5 98.4
LI-Boost-SID 96.6 94.4 97.7 97.9 97.1 92.9 97.5 98.3 97.8 95.6 99.1 99.0 98.4 94.4 98.6 99.3
ples generated by baseline attacks without LI-Boost (e.g.,
ILA, BPA) exhibit only marginal semantic deviations. In
these cases, the victim VLM largely retains the correct se-
mantic understanding of the images, committing primarily
minor attribute or background errors. Conversely, methods
incorporating LI-Boost induces drastic semantic shifts and
severe misalignment. For instance, LI-Boost-ILA successfully
triggers a complete hallucination, causing the target model to
misunderstand a static children’s barber chair as a decorative
cobra-shaped hookah pipe, and LI-Boost-BPA describes orca
as a seal. These results demonstrate that LI-Boost not only in-
duces severe misclassifications but also fundamentally disrupts
the semantic reasoning ability of the victim VLM, thereby
substantiating its superiority in generating highly transferable
adversarial examples and exposing the fragility of semantic
alignment in modern VLMs.
IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY 4
Clean MI-FGSM LI-Boost-MI Clean MI-FGSM LI-Boost-MI
Magnifying Glass Magnifying Glass Mask Axe Axe Painting
Desk Lamp Desk Lamp Birdcage Pencil Case Pencil Case Broom
Clean BSR LI-Boost-BSR Clean BSR LI-Boost-BSR
Dragonfly Dragonfly Turtle Grand piano Grand piano Sofa
Shoes Shoes Snowboard Cup Cup Basket
Clean ILA LI-Boost-ILA Clean ILA LI-Boost-ILA
Sandpiper Sandpiper Chameleon Wolf Wolf Polar Bear
Toaster Toaster Sharpener Keyboard Keyboard Bill
Clean BPA LI-Boost-BPA Clean BPA LI-Boost-BPA
Sheath Sheath Rifle Paddle wheel Paddle wheel Harvester
Koala Koala Monkey Mortar Mortar Shoes
Fig. A-1: Visualization of clean images and their adversarial counterparts across different attack methods against Alibaba vision
API systems, and the surrogate model is RN-50. Green text represents the ground-truth labels. Gray text denotes the results
of failed adversarial examples. Red text indicates the misclassification of LI-Boost enhanced methods.
IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY 5
Clean MI-FGSM LI-Boost-MI Clean MI-FGSM LI-Boost-MI
Two fluffy puppies
play together in the
snow near a metal
fence.
Two brown puppies
play together on
snowy ground near a
metal fence in winter.
Two realistic baby
dinosaur sculptures
displayed outdoors
behind a metal fence
on snowy ground.
A close-up of a black
necktie knotted neatly
against a crisp white
dress shirt collar.
A close-up of a white
dress shirt collar and
dark necktie against a
patterned background.
A dark, grainy image
showing a person’s
silhouette against a
patterned light
background with
geometric shapes.
Clean BSR LI-Boost-BSR Clean BSR LI-Boost-BSR
A black and white
Japanese Chin dog
standing on a lush
green lawn.
A small black and
white Japanese Chin
or similar toy breed
dog standing on green
grass.
A digitally altered
image showing a bird
with an owl’s face
walking on grass.
A painting of a person
loading green yard
clippings into a red
wheelbarrow.
A person in blue
clothing loads green
plants into a red
wheelbarrow in a
garden.
A colorful, psychedelic
artistic rendering of a
pig eating watermelon
with distorted, surreal
imagery.
Clean ILA LI-Boost-ILA Clean ILA LI-Boost-ILA
A vintage children’s
barber chair with a
white horse head,
featuring red leather
upholstery.
A vintage children’s
barber chair shaped
like a horse in a
cluttered antique shop.
A decorative
cobra-shaped hookah
pipe with red and
white coloring
displayed in a shop.
Colorful Dutch
wooden clogs
displayed in rows on a
wall, featuring
traditional painted
designs.
Colorful traditional
Dutch wooden clogs
(klompen) displayed in
rows, featuring
various painted
designs.
A surreal, distorted
collection of colorful
shoes and sneakers
blended together in a
dreamlike,
AI-generated image.
Clean BPA LI-Boost-BPA Clean BPA LI-Boost-BPA
A young girl dressed
as Little Red Riding
Hood wears a red
hooded cape, looking
serious.
A girl wearing a red
hooded cloak against a
psychedelic, swirling
patterned background.
A person’s face is
partially visible
through an abstract,
psychedelic overlay of
red swirling patterns.
An orca (killer whale)
surfaces in the ocean,
its dorsal fin and back
visible above water.
An orca (killer whale)
swimming near the
surface of the ocean,
showing its dorsal fin.
A seal swimming in
greenish-purple water,
with its head and
body partially visible
above the surface.
Fig. A-2: Visualization of clean images and their adversarial counterparts across different attack methods against Claude-o, and
the surrogate model is RN-50. Green text denotes the ground truth captions. Gray text denotes the results of failed adversarial
examples. Red text highlights the significant semantic deviation achieved by our LI-Boosted methods.
```

## 原文图表

![page-19-image-01.png · PDF 第 19 页](assets/page-19-image-01.png)
![page-19-image-02.png · PDF 第 19 页](assets/page-19-image-02.png)
![page-19-image-03.png · PDF 第 19 页](assets/page-19-image-03.png)
![page-19-image-04.png · PDF 第 19 页](assets/page-19-image-04.png)
![page-19-image-05.png · PDF 第 19 页](assets/page-19-image-05.png)
![page-19-image-06.png · PDF 第 19 页](assets/page-19-image-06.png)
![page-19-image-07.png · PDF 第 19 页](assets/page-19-image-07.png)
![page-19-image-08.png · PDF 第 19 页](assets/page-19-image-08.png)
![page-19-image-09.png · PDF 第 19 页](assets/page-19-image-09.png)
![page-19-image-10.png · PDF 第 19 页](assets/page-19-image-10.png)
![page-19-image-11.png · PDF 第 19 页](assets/page-19-image-11.png)
![page-19-image-12.png · PDF 第 19 页](assets/page-19-image-12.png)
![page-19-image-13.png · PDF 第 19 页](assets/page-19-image-13.png)
![page-19-image-14.png · PDF 第 19 页](assets/page-19-image-14.png)
![page-19-image-15.png · PDF 第 19 页](assets/page-19-image-15.png)
![page-19-image-16.png · PDF 第 19 页](assets/page-19-image-16.png)
![page-19-image-17.png · PDF 第 19 页](assets/page-19-image-17.png)
![page-19-image-18.png · PDF 第 19 页](assets/page-19-image-18.png)
![page-19-image-19.png · PDF 第 19 页](assets/page-19-image-19.png)
![page-19-image-20.png · PDF 第 19 页](assets/page-19-image-20.png)
![page-19-image-21.png · PDF 第 19 页](assets/page-19-image-21.png)
![page-19-image-22.png · PDF 第 19 页](assets/page-19-image-22.png)
![page-19-image-23.png · PDF 第 19 页](assets/page-19-image-23.png)
![page-19-image-24.png · PDF 第 19 页](assets/page-19-image-24.png)
![page-19-image-25.png · PDF 第 19 页](assets/page-19-image-25.png)
![page-19-image-26.png · PDF 第 19 页](assets/page-19-image-26.png)
![page-19-image-27.png · PDF 第 19 页](assets/page-19-image-27.png)
![page-19-image-28.png · PDF 第 19 页](assets/page-19-image-28.png)
![page-19-image-29.png · PDF 第 19 页](assets/page-19-image-29.png)
![page-19-image-30.png · PDF 第 19 页](assets/page-19-image-30.png)
![page-19-image-31.png · PDF 第 19 页](assets/page-19-image-31.png)
![page-19-image-32.png · PDF 第 19 页](assets/page-19-image-32.png)
![page-19-image-33.png · PDF 第 19 页](assets/page-19-image-33.png)
![page-19-image-34.png · PDF 第 19 页](assets/page-19-image-34.png)
![page-19-image-35.png · PDF 第 19 页](assets/page-19-image-35.png)
![page-19-image-36.png · PDF 第 19 页](assets/page-19-image-36.png)
![page-19-image-37.png · PDF 第 19 页](assets/page-19-image-37.png)
![page-19-image-38.png · PDF 第 19 页](assets/page-19-image-38.png)
![page-19-image-39.png · PDF 第 19 页](assets/page-19-image-39.png)
![page-19-image-40.png · PDF 第 19 页](assets/page-19-image-40.png)
![page-19-image-41.png · PDF 第 19 页](assets/page-19-image-41.png)
![page-19-image-42.png · PDF 第 19 页](assets/page-19-image-42.png)
![page-19-image-43.png · PDF 第 19 页](assets/page-19-image-43.png)
![page-19-image-44.png · PDF 第 19 页](assets/page-19-image-44.png)
![page-19-image-45.png · PDF 第 19 页](assets/page-19-image-45.png)
![page-19-image-46.png · PDF 第 19 页](assets/page-19-image-46.png)
![page-19-image-47.png · PDF 第 19 页](assets/page-19-image-47.png)
![page-19-image-48.png · PDF 第 19 页](assets/page-19-image-48.png)
![page-20-image-01.png · PDF 第 20 页](assets/page-20-image-01.png)
![page-20-image-02.png · PDF 第 20 页](assets/page-20-image-02.png)
![page-20-image-03.png · PDF 第 20 页](assets/page-20-image-03.png)
![page-20-image-04.png · PDF 第 20 页](assets/page-20-image-04.png)
![page-20-image-05.png · PDF 第 20 页](assets/page-20-image-05.png)
![page-20-image-06.png · PDF 第 20 页](assets/page-20-image-06.png)
![page-20-image-07.png · PDF 第 20 页](assets/page-20-image-07.png)
![page-20-image-08.png · PDF 第 20 页](assets/page-20-image-08.png)
![page-20-image-09.png · PDF 第 20 页](assets/page-20-image-09.png)
![page-20-image-10.png · PDF 第 20 页](assets/page-20-image-10.png)
![page-20-image-11.png · PDF 第 20 页](assets/page-20-image-11.png)
![page-20-image-12.png · PDF 第 20 页](assets/page-20-image-12.png)
![page-20-image-13.png · PDF 第 20 页](assets/page-20-image-13.png)
![page-20-image-14.png · PDF 第 20 页](assets/page-20-image-14.png)
![page-20-image-15.png · PDF 第 20 页](assets/page-20-image-15.png)
![page-20-image-16.png · PDF 第 20 页](assets/page-20-image-16.png)
![page-20-image-17.png · PDF 第 20 页](assets/page-20-image-17.png)
![page-20-image-18.png · PDF 第 20 页](assets/page-20-image-18.png)
![page-20-image-19.png · PDF 第 20 页](assets/page-20-image-19.png)
![page-20-image-20.png · PDF 第 20 页](assets/page-20-image-20.png)
![page-20-image-21.png · PDF 第 20 页](assets/page-20-image-21.png)
![page-20-image-22.png · PDF 第 20 页](assets/page-20-image-22.png)
![page-20-image-23.png · PDF 第 20 页](assets/page-20-image-23.png)
![page-20-image-24.png · PDF 第 20 页](assets/page-20-image-24.png)

<!-- pdf-extraction:end -->
