---
type: Gradient-based
title: Appendix
description: Appendix 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Staircase Sign Method for Boosting Adversarial Attacks
section: appendix
resource: paper.pdf#page=12
sources:
- id: pdf
  resource: paper.pdf#page=12
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2104.09722v2
  title: Staircase Sign Method for Boosting Adversarial Attacks
related:
- reference.md
---

# Appendix

[查看原始 PDF](paper.pdf#page=12)

<!-- pdf-extraction:start -->

## 原文

```text
A. Setup
Parameters: For targeted attacks, we adopt the same
parameter setting in our paper. For non-targeted attacks,
here we following the previous works [10, 24]. In our ex-
periments, the maximum perturbation ϵ is set to 16 unless
otherwise stated0. The iteration T of all methods is 10, and
thus the step size α = ϵ/T = 1.6. For MI-FGSM [5], the
decay factor µ = 1.0. For DI-FGSM [49], the transforma-
tion probability p = 0.7. For TI-FGSM [6], the Gaussian
kernel length is 15 × 15. For PI-FGSM [10], the ampliﬁca-
tion factor β = 5, the project factor γ = βα, and the project
kernel length is 3 × 3. For SI-FGSM [24], the number of
scale copies m = 5. For our S2M, the number of stair-
case K is set to 64. Please note that the parameters of each
method are ﬁxed no matter what methods are combined.
B. The Effect of Staircase Number K
Here we show the experimental results of white-box at-
tacks, i.e., Figure 7 for AoE. In this section, we analyze the
effect of the staircase number K for state-of-the-art FGSM-
based attacks. Here we tune K = 2, 4, 8,..., 256. Simi-
lar to the observation in Sec. 4.2, our FGS2M variants can
also improve the success rates by a large margin even when
K = 2 and the success rate continues to increase and then
remain stable after K exceeds 64.
C. Experiments for Non-targeted Attacks
Due to space limitation, we mainly discuss the more
challenging targeted attacks in our paper. Since the poor
gradient estimation problem is caused by SM, crafting ad-
versarial perturbations by our proposed S2M can also boost
non-targeted attacks. In this section, we report our experi-
mental results to demonstrate the effectiveness of our meth-
ods.
Speciﬁcally, we compare six FGSM-based attacks, in-
cluding I-FGSM, MI-FGSM, DI2-FGSM, TI-FGSM, SI-
FGSM and PI-FGSM, with our FGS2M variants. In this
experiment, we study nine models inlcuding Inc-v3, Inc-
v4, IncRes-v2, Res-152, Res-101, Res-50, Inc-v3ens3, Inc-
v3ens4 and IncRes-v2ens. Since non-targeted attacks are
less challenging than targeted attacks, we craft adversarial
examples via one model instead of an ensemble of models.
As demonstrated in Table 6, Table 7, Table 8 and Table 9,
our FGS2M-based attacks consistently outperform FGSM-
based ones in both the white-box and black-box manner.
For the black-box manner, we signiﬁcantly improve the
transferability by 8.2% on average. Remarkably, when ad-
versarial examples are crafted via IncRes-v2 by SI-FGS2M,
we can transfer an extra 19.1% adversarial examples to Inc-
v3ens3. For the white-box manner, our FGS2M variants can
increase the success rate of white-box attacks toward 100%.
As demonstrated in Table 6, I-FGSM only successfully at-
tacks Inc-v3 with a 99.2% success rate. But with the help of
our staircase weights, our I-FGS2M can achieve an success
rate of 100%.
12
1 2 4 8 16 32 64 128 256
Staircase number K
77.5
80.0
82.5
85.0
87.5
90.0
92.5
95.0
97.5Targeted Attack success rate (%)
(a)
DI2-FGS2M
I-FGS2M
MI-FGS2M
TI-FGS2M
Po-FGS2M
PI-FGS2M
1 2 4 8 16 32 64 128 256
Staircase number K
75.0
77.5
80.0
82.5
85.0
87.5
90.0
92.5
95.0Targeted Attack success rate (%)
(b)
M-DI2-FGS2M
T-DI2-FGS2M
T-Po-M-DI2-FGS2M
P-T-DI2-FGS2M
1 2 4 8 16 32 64 128 256
Staircase number K
40
50
60
70
80
90Targeted Attack success rate (%)
(c)
T-Po-M-DI2-FGS2M
T-DI2-FGS2M
P-T-DI2-FGS2M++
T-M-DI2-FGS2M++
Figure 7. The success rates (%) of targeted white-box attack (AoE) for different methods w.r.t. staircase number K (K = 1 denotes SM
and K≥ 2 denotes S2M). For (a) and (b), the adversarial examples are crafted via an ensemble of Inc-v4, IncRes-v2 and Res-152, and
the hold-out model is Inc-v3. For (c), the white-box models are an ensemble of Inc-v3, Inc-v4, IncRes-v2, Res-152, Res-101, Res-50,
Inc-v3ens4 and IncRes-v2ens, and the hold-out model is Inc-v3ens3.
Table 6. The success rates (%) of non-targeted FGSM-based/FGS2M-based attacks w.r.t. adversarial examples crafted via Inc-v3. We
study nine models—Inc-v3, Inc-v4, IncRes-v2, Res-152, Res-101, Res-50, Inc-v3ens3, Inc-v3ens4 and IncRes-v2ens here.
Attacks Inc-v3* Inc-v4 IncRes-v2 Res-152 Res-101 Res-50 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens AVG.
Inc-v3
I 99.2 / 100.0 30.0 / 40.6 21.5 / 34.9 18.9 / 26.6 20.8 / 29.6 23.3 / 32.6 12.1 / 16.0 12.1 / 17.3 4.9 / 8.4 18.0 / 25.8
MI 99.2 / 100.0 55.7 / 57.5 51.2 / 55.1 44.0 / 44.0 44.6 / 46.9 49.9 / 51.8 21.9 / 22.7 20.7 / 23.1 11.0 / 11.6 37.4 / 39.1
DI 99.9 / 100.0 52.5 / 67.0 42.5 / 57.8 32.4 / 42.9 36.0 / 48.4 41.4 / 52.4 13.9 / 22.0 14.6 / 22.7 6.9 / 11.6 30.0 / 40.6
TI 99.1 / 100.0 27.5 / 35.9 14.0 / 24.5 16.3 / 23.0 17.9 / 25.6 22.1 / 28.1 17.8 / 28.0 16.5 / 26.6 10.4 / 16.9 17.8 / 26.1
SI 100.0 / 100.0 53.8 / 69.3 47.2 / 64.9 39.4 / 53.5 45.3 / 58.9 48.7 / 61.3 21.7 / 33.4 22.6 / 37.2 10.8 / 20.1 36.2 / 49.8
PI 100.0 / 100.0 54.5 / 62.9 47.4 / 55.9 39.7 / 47.6 43.0 / 48.7 48.2 / 52.1 26.3 / 31.3 25.4 / 29.0 15.5 / 19.2 37.5 / 43.3
Table 7. The success rates (%) of non-targeted FGSM-based/FGS2M-based attacks w.r.t. adversarial examples crafted via Inc-v4. We
study nine models—Inc-v3, Inc-v4, IncRes-v2, Res-152, Res-101, Res-50, Inc-v3ens3, Inc-v3ens4 and IncRes-v2ens here.
Attacks Inc-v3 Inc-v4* IncRes-v2 Res-152 Res-101 Res-50 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens AVG.
Inc-v4
I 43.2 / 56.9 99.2 / 100.0 26.3 / 39.2 25.2 / 34.6 25.9 / 36.1 30.9 / 39.8 12.0 / 16.9 12.6 / 19.0 6.4 / 10.5 22.8 / 31.6
MI 70.8 / 73.1 99.2 / 100.0 58.1 / 60.4 52.2 / 53.5 53.8 / 54.8 56.6 / 59.1 23.8 / 26.0 23.8 / 25.0 12.7 / 13.9 44.0 / 45.7
DI 64.5 / 75.3 99.1 / 100.0 48.3 / 63.5 38.6 / 48.5 40.0 / 50.4 44.3 / 54.5 16.0 / 21.5 16.3 / 22.9 8.6 / 13.7 34.6 / 43.8
TI 36.8 / 46.6 99.2 / 100.0 16.8 / 27.9 20.8 / 27.9 18.9 / 26.9 22.3 / 31.9 16.2 / 26.8 19.8 / 27.7 11.6 / 17.9 20.4 / 29.2
SI 72.0 / 81.7 100.0 / 100.0 57.0 / 71.7 51.1 / 62.3 52.1 / 64.2 56.7 / 68.6 26.6 / 43.7 28.0 / 45.4 16.9 / 29.8 45.1 / 58.4
PI 68.7 / 74.9 100.0 / 100.0 51.4 / 60.2 45.4 / 53.3 44.5 / 52.8 52.2 / 57.7 28.2 / 35.4 27.8 / 33.6 19.7 / 23.6 42.2 / 48.9
Table 8. The success rates (%) of non-targeted FGSM-based/FGS2M-based attacks w.r.t. adversarial examples crafted via IncRes-v2. We
study nine models—Inc-v3, Inc-v4, IncRes-v2, Res-152, Res-101, Res-50, Inc-v3ens3, Inc-v3ens4 and IncRes-v2ens here.
Attacks Inc-v3 Inc-v4 IncRes-v2* Res-152 Res-101 Res-50 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens AVG.
IncRes-v2
I 46.7 / 59.5 38.2 / 49.0 99.2 / 100.0 25.4 / 36.5 28.2 / 39.9 30.7 / 42.1 13.2 / 21.4 13.0 / 19.5 8.3 / 15.2 25.5 / 35.4
MI 76.1 / 75.8 67.9 / 68.8 99.2 / 100.0 57.6 / 56.3 57.9 / 58.9 61.3 / 63.3 32.0 / 34.7 28.4 / 28.8 20.5 / 22.0 50.2 / 51.1
DI 71.4 / 79.5 65.3 / 76.6 98.5 / 99.7 47.8 / 58.3 49.6 / 59.8 54.38 / 64.7 19.5 / 31.0 19.1 / 28.1 12.2 / 22.6 42.5 / 52.6
TI 43.5 / 52.2 41.2 / 47.8 98.8 / 99.9 26.3 / 31.4 28.6 / 34.5 30.2 / 38.0 26.7 / 35.6 24.7 / 36.4 20.8 / 32.4 30.3 / 38.5
SI 74.0 / 83.9 64.2 / 75.7 99.9 / 99.9 51.7 / 66.1 52.9 / 66.5 60.5 / 73.3 29.6 / 48.7 28.8 / 44.3 22.1 / 40.7 48.0 / 62.4
PI 72.6 / 79.0 64.1 / 72.8 100.0 / 100.0 52.2 / 59.0 53.8 / 61.2 56.9 / 63.9 34.3 / 43.4 30.9 / 38.5 25.6 / 33.2 48.8 / 56.4
Table 9. The success rates (%) of non-targeted FGSM-based/FGS2M-based attacks w.r.t. adversarial examples crafted via Res-152. We
study nine models—Inc-v3, Inc-v4, IncRes-v2, Res-152, Res-101, Res-50, Inc-v3ens3, Inc-v3ens4 and IncRes-v2ens here.
Attacks Inc-v3 Inc-v4 IncRes-v2 Res-152* Res-101 Res-50 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens AVG.
IncRes-v2
I 31.3 / 43.8 25.9 / 35.6 17.7 / 31.6 98.7 / 99.5 67.3 / 80.8 66.1 / 78.0 12.2 / 17.7 13.3 / 19.4 7.6 / 12.6 30.2 / 39.9
MI 55.9 / 59.5 50.0 / 52.2 45.9 / 50.3 98.7 / 99.5 85.2 / 88.0 83.3 / 87.6 26.9 / 29.7 25.7 / 26.8 15.3 / 16.4 48.5 / 51.3
DI 60.6 / 74.0 56.5 / 68.2 51.0 / 65.7 98.4 / 99.6 86.8 / 93.6 84.2 / 92.0 21.2 / 33.6 20.1 / 31.9 13.0 / 21.6 49.2 / 60.1
TI 25.5 / 32.6 21.9 / 28.2 11.0 / 19.1 98.2 / 99.2 53.3 / 62.8 48.2 / 56.3 18.4 / 26.2 18.7 / 25.9 12.6 / 20.0 26.2 / 33.9
SI 43.6 / 56.5 40.3 / 50.5 32.4 / 47.1 99.8 / 99.8 84.7 / 91.6 83.7 / 89.9 19.0 / 33.0 18.9 / 31.4 12.5 / 22.4 41.9 / 52.8
PI 57.5 / 63.9 50.3 / 57.8 47.4 / 55.0 99.6 / 99.7 82.7 / 90.6 81.8 / 87.9 31.7 / 38.1 29.5 / 37.4 21.2 / 27.1 50.3 / 57.2
13
```

<!-- pdf-extraction:end -->
