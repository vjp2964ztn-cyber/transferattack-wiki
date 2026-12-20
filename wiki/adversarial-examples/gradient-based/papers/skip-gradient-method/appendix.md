---
type: Gradient-based
title: Appendix
description: Appendix 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-20T10:19:53+00:00'
paper_title: 'Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets'
section: appendix
resource: paper.pdf#page=13
sources:
- id: pdf
  resource: paper.pdf#page=13
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2002.05990v1
  title: 'Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets'
related:
- reference.md
---

# Appendix

[查看原始 PDF](paper.pdf#page=13)

<!-- pdf-extraction:start -->

## 原文

```text
A VISUALIZATION OF ADVERSARIAL EXAMPLES CRAFTED BY SGM
In this section, we visualize 6 clean images and their corresponding adversarial examples crafted
using our SGM on either a ResNet-152 or a DenseNet201 in Figure 5. These visualization results
show that the generated adversarial perturbations are human imperceptible.
Figure 5: Visualization of 6 clean images and their corresponding adversarial examples. The clean
images are shown in the top row, adversarial images crafted on ResNet-152 are shown in the middle
row, while those crafted on DenseNet-201 are shown in the bottom row. All adversarial images are
crafted using our proposed SGM (10-step) under maximum perturbation ϵ = 16.
B COMPARISON WITH PREVIOUSLY PUBLISHED RESULTS
In this section, we compare the experimental settings in previous and our works, and discuss some
small discrepancies of the baseline performance reported in ours and previous works.
Table 8 and 9 summarizes these differences for single-source and ensemble-based attack respec-
tively. Out of all these works (Dong et al., 2018; 2019; Xie et al., 2019), results reported in (Xie
et al., 2019) are more complete. Our reported success rate of baseline attacks (e.g. MI and DI)
matches that reported in (Xie et al., 2019), sometimes even higher. The slight discrepancy is caused
by the difference in experimental settings. Table 10 summarizes the different source models used
by baseline attacks, and Table 11 summarizes the difference in dataset, number of test images, input
image size, maximum L∞ perturbation ϵ, number of attack steps N and attack step size α. Com-
pared to 299 × 299 image size, here we use a more standard image size 224 × 224 on ImageNet.
The use of smaller input size may reduce the effectiveness of existing attacks (Simon-Gabriel et al.,
2019).
In another work by Liu et al. (2017), 81% success rate was reported for optimization-based attack
crafted on ResNet-152 against target VGG16, which is higher than our 65.52% from ResNet-152 to
VGG19. This is because they did not restrict the maximum perturbation ϵ. The root mean square
deviation (RMSD) of their attacks is 22.83,which indicates that many pixels are perturbed more
than 16 pixel values. In our experiments, the RMSD is 6.29 for PGD, 7.71 for SGM, and 12.55 for
MI. This appears to be another reason for the performance discrepancy. Note that the advantage of
bounded small perturbation is increasing imperceptibility to human observers (see Figure 5).
13
Published as a conference paper at ICLR 2020
Table 8: Previously reported attack success rates (%) of baseline single-source attacks against 6
target models. “-” means no results were reported.
Reference Attack IncV3 IncV4 IncRes IncV3ens3 IncV3ens4 IncResens3
Dong et al. (2018)
FGSM 35.0 28.2 27.5 14.6 13.2 7.5
BIM 26.7 22.7 21.2 9.3 8.9 6.2
MI 53.6 48.9 44.7 22.1 21.7 12.9
Dong et al. (2019)
FGSM - - - 20.2 17.7 9.9
MI - - - 25.1 23.7 13.3
DI - - - 40.5 36.0 24.1
Xie et al. (2019)
FGSM 34.4 28.50 27.1 12.4 11.0 6.0
PGD 20.8 17.2 14.9 5.4 4.6 2.8
MI 50.1 44.1 42.2 18.2 15.2 9.0
DI 53.8 49.0 44.8 13.0 11.1 6.9
Ours
FGSM 26.56 21.03 19.10 - - -
PGD 26.56 21.03 19.10 12.47 10.72 6.97
MI 50.22 43.32 41.71 24.20 22.04 16.10
DI 53.95 47.16 43.47 34.84 29.23 21.64
Table 9: Previously reported attack success rates (%) of ensemble-based baseline attacks against 6
target models. “-” means no results were reported.
Reference Attack IncV3 IncV4 IncRes IncV3ens3 IncV3ens4 IncResens3
Dong et al. (2018)
FGSM 45.7 39.9 38.8 15.4 15.0 6.4
BIM 72.1 61.0 54.4 18.6 18.7 9.9
MI 87.9 81.2 76.5 37.6 40.3 23.3
Dong et al. (2019)
FGSM - - - 27.5 23.7 13.4
MI - - - 50.5 48.3 32.8
DI - - - 66.0 63.3 45.9
TI+DI - - - 84.8 82.7 78.0
Xie et al. (2019)
PGD 43.7 36.4 33.3 12.9 15.1 8.8
MI 69.9 67.9 64.1 36.3 35.0 30.4
DI 71.4 65.9 64.6 22.8 26.1 15.8
DI+MI 80.7 80.6 80.7 44.6 44.5 39.4
Ours
PGD 65.95 59.30 53.91 37.63 32.69 23.49
MI 83.25 79.25 76.53 54.68 50.24 39.27
DI 87.53 85.04 81.11 65.29 57.48 46.41
DI+SGM 93.08 89.56 88.27 80.14 76.52 66.40
TI+SGM - - - 87.65 85.11 77.75
Table 10: Source models used by existing single-source and ensemble-based black-box attacks.
“Hold-out” refers to the hold-out target model from the group, with all remaining models are used
as source models. Group 1 consists of ResNet-v2-152, IncV3, IncV4 and IncRes, while group 2
consists of ResNet-v2-152, IncV3, IncV4, IncRes, IncV3ens3, IncV3ens4 and IncResens3.
Reference Single-source attack Ensemble-based attack
Dong et al. (2018) ResNet-v2-152 hold-out from group 1 or group 2
Dong et al. (2019) ResNet-v2-152 hold-out from group 1
Xie et al. (2019) ResNet-v2-152 hold-out from group 2
Ours RN152 RN34 + RN152 + DN201
For proper implementation, we use open-source codes and pretrained models for our experiments,
e.g., AdverTorch (Ding et al., 2019) for FGSM, PGD and MI, and source/target models from two
GitHub repositories†‡§ for all models. We reproduced DI and TI in PyTorch.
†https://github.com/Cadene/pretrained-models.pytorch
‡https://github.com/tensorflow/models/tree/master/research/slim
§https://github.com/tensorflow/models/tree/master/research/adv_
imagenet_models
14
Published as a conference paper at ICLR 2020
Table 11: Difference in experimental settings of our work compared to previous works.“NeurIPS
2017” indicates the dataset used for NeurIPS 2017 adversarial competition. ϵ: maximum per-pixel
perturbation; N: number of attack steps; α: attack step size.
Reference Dataset Number Input size ϵ N α
Dong et al. (2018) ImageNet 1000 299 × 299 16 10 1.6
Dong et al. (2019) NeurIPS 2017 1000 299 × 299 16 10 1.6
Xie et al. (2019) ImageNet 5000 299 × 299 15 19 1.0
Ours ImageNet 5000 224 × 224 16 10 / 20 2.0
C TRANSFERABILITY OF DECAY PARAMETER γ
In this section, we study the “transferability” of decay parameter γ across different target models.
RN152 and DN201 are used as the source model, and the target model are varying to observe trends.
As indicated in Figure 6, all black-box target models share the same best selection of γ, which
makes γ selection quite simple. Even if the true target model is unknown, the adversary can tune the
gamma for a resnet-like neural network through another model and obtain the best selection as well.
1.0 0.9 0.8 0.7 0.6 0.5 0.4 0.3 0.2 0.1
Parameter γ for SGM
0
10
20
30
40
50
60
70
80
90
100Attack success rate (%)
Source model: RN152
VGG19
RN152
DN201
SE154
IncV3
IncV4
IncRes
1.0 0.9 0.8 0.7 0.6 0.5 0.4 0.3 0.2 0.1
Parameter γ for SGM
0
10
20
30
40
50
60
70
80
90
100Attack success rate (%)
Source model: DN201
VGG19
RN152
DN201
SE154
IncV3
IncV4
IncRes
Figure 6: “Transferability” of decay parameter: the success rates of black-box attacks crafted by
10-step SGM with varying decay parameter γ ∈ [0.1, 1.0]. The curves represent results against
different target models respectively.
15
```

<!-- pdf-extraction:end -->
