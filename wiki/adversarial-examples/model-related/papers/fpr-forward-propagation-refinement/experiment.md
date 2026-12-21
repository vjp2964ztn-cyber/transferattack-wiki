---
type: Model-related
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving Adversarial Transferability on Vision Transformers via Forward Propagation Refinement
section: experiment
resource: paper.pdf#page=6
sources:
- id: pdf
  resource: paper.pdf#page=6
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2503.15404v1
  title: Improving Adversarial Transferability on Vision Transformers via Forward Propagation Refinement
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=6)

<!-- pdf-extraction:start -->

## 原文

```text
4. Experiments
4.1. Experimental Settings
Datasets and baselines. Following the common practice
[34, 45, 49], we use 1000 images randomly selected from
the ILSVRC2012 [25] validation set. We compare our FPR
with other surrogate refinements that focus on backward
propagation: PNAPO [38], TGR [45], and GNS [51]. All
these methods are built on MIM [4].
Models and defenses. For surrogate models, we con-
sider four popular ViTs: ViT-Base (ViT-B) [5], CaiT-
Small (CaiT-S) [29], PiT-Tiny (PiT-T) [9] and Deit-Base
(Deit-B) [28]. For target models, we consider seven ViTs
and six CNNs: ViT-B [5], CaiT-S [29], PiT-Base (PiT-
B) [9], Visformer-Small (Vis-S) [3], Swin-Tiny (Swin-T)
[18], DeiT-Tiny (Deit-T) [28], and CoaT-Tiny (CoaT-T)
[43], ResNet-18 (RN-18) [8], VGG-16 [26], DenseNet-121
(DN-121) [11], EfficientNet-b0 (EN-b0) [27], MobileNet-
v3 (MN-v3) [10], and ResNeXt-50 (RNX-50) [41]. Five
popular defenses are tested: adversarial training (AT) paired
with RN-50 [30], high-level representation guided denoiser
(HGD) [16], neural representation purifier (NRP) [19], Bit
depth reduction (BDR) [42], and JPEG compression [7]. Fi-
nally, two online models, i.e., Baidu Cloud API and Aliyun
API, are also included.
Hyperparameter settings. Commonly, we set the number
of iterations as 10, the maximum perturbation bound ϵ as
16, the step size α as 1.6, and the decay factor of momen-
tum gradient µ = 1. Parameters of all baselines are the
same as their default values. For our FPR, the optimal hy-
perparameters are listed in Table 1, with a detailed analysis
in Section 4.3 discussing their sensitivity to different pa-
rameter choices. All experiments are conducted on a single
RTX 4060 GPU with 8 GB of VRAM.
4.2. Experimental Results
Different target models. We first compare FPR with base-
lines on transferring adversarial examples from ViTs to dif-
ferent ViTs and CNNs. Table 2 shows that FPR consistently
outperforms baselines in all cases, suggesting the potential
of refining the surrogate model from the perspective of for-
ward propagation. For example, when generating adversar-
ial examples on ViT-B, FPR achieves an average attack suc-
cess rate of 84.3% on six CNNs, surpassing GNS, TGR,
and PNAPO by 7.0%, 7.4%, and 15.5%, respectively, and
improves the baseline MIM by 33.4%.
Different defenses. We then evaluate different attack meth-
ods against five popular defenses. As shown in Table 3, FPR
maintains its superiority over existing surrogate refinements
in such challenging defense settings. For instance, when
generating adversarial examples on ViT-B, FPR achieves an
average attack success rate of 70.8% across five defenses,
outperforming other surrogate refinements GNS, TGR, and
PNAPO by 5.7%, 6.4%, and 12.4%, respectively, while sur-
passing the vanilla baseline, MIM, by 24.3%.
Incorporating other transfer methods. A good surrogate
refinement-based transfer method should also exhibit strong
compatibility with other (types of) transfer-based attack
methods. In this study, we integrate FPR into two advanced
gradient correction-based transferable attacks, VTM [34]
and GRA [49], as well as two latest input augmentation-
based transferable attacks, BSR [32] and SIA [36]. Specifi-
cally, we equip these four attacks with 5 augmented copies
per iteration, while keeping other parameter settings as their
default values. Results in Table 4 indicate that FPR can
effectively complement existing transfer-based attacks for
stronger transferability. For instance, when combined with
our FPR, the attack success rate of VTM increases from
57.3% to 81.7% on CNNs.
Online models. We also evaluate our FPR on two online
models, i.e., Baidu Cloud API and Aliyun API. The results,
presented in Appendix A, show that FPR still outperforms
both TGR and GNS.
4.3. Ablation Studies
Individual components. We compare each component
of FPR with the plain baseline MIM, and the two best-
performed surrogate refinements, TGR and GNS. We also
consider Dropout as a comparison to our AMD. From Ta-
ble 5, we can see that combining our AMD and MTE yields
the best transferability results. In addition, Dropout is less
effective than our AMD, indicating that directly removing
certain attention maps is rather aggressive and fails to retain
useful information.
Parameter sensitivity. Figure 4 shows the attack success
rates when varying three main parameters: diversity factor
d, scale factor s, and attenuation factor η. d controls the
diversity of the attention map. FPR achieves satisfactory
performance when d is between 25 and 30. s represents the
importance of current token embeddings. FPR achieves sat-
isfactory performance when s is between 0.6 and 0.8. η sig-
nifies the importance of historical token embeddings. FPR
achieves satisfactory performance when η is between 0.2
Model Attack ViT-B CaiT-S PiT-B Vis-S Swin-T DeiT-T CoaT-T RN-18 VGG-16 DN-121 EN-b0 MN-v3 RNX-50 Average
ViT-B
MIM [4] 97.2 61.8 40.4 42.3 54.9 65.8 44.4 51.7 57.2 51.3 50.8 51.7 38.2 50.9
PNAPO [38] 99.1 83.2 62.1 65.8 74.7 83.0 64.0 67.4 70.0 67.6 68.5 63.0 56.3 68.8
TGR [45] 99.1 86.2 63.8 69.9 81.1 94.4 70.4 79.1 79.8 75.3 83.1 79.9 60.0 76.9
GNS [51] 99.9 89.5 68.1 74.0 82.4 93.6 72.2 77.8 76.7 76.0 79.1 76.0 62.0 77.3
FPR 99.2 92.5 73.0 78.3 88.5 98.2 77.7 87.3 87.6 82.0 90.3 87.4 68.3 84.3
CaiT-S
MIM [4] 68.5 98.8 50.0 54.9 68.2 75.3 54.8 61.0 67.8 59.8 61.0 55.7 47.1 60.3
PNAPO [38] 69.8 88.2 58.1 61.0 70.3 73.8 60.1 64.8 69.7 64.3 65.5 61.7 53.2 64.4
TGR [45] 90.1 100.0 76.0 81.3 91.2 97.8 80.6 86.9 86.6 84.3 87.7 82.1 69.1 84.5
GNS [51] 91.2 100.0 78.6 82.2 91.6 97.6 81.1 86.6 87.1 84.9 89.6 81.9 70.8 85.3
FPR 93.8 100.0 81.6 85.6 95.0 98.8 86.8 87.4 88.7 88.6 90.6 82.9 76.8 88.1
PiT-T
MIM [4] 30.0 36.1 38.5 43.3 51.0 75.0 55.5 69.5 68.7 60.8 64.5 71.6 40.4 54.2
PNAPO [38] 39.5 50.9 49.6 54.9 61.6 85.4 65.0 78.7 76.7 72.2 77.9 81.0 50.8 64.9
TGR [45] 37.9 47.7 46.9 54.1 62.5 87.4 65.1 82.8 82.0 75.5 81.8 88.8 53.7 66.6
GNS [51] 37.1 44.1 46.4 51.9 59.4 84.4 63.3 79.9 78.0 71.5 76.3 84.3 48.6 63.5
FPR 44.3 56.1 57.1 62.4 69.5 91.3 72.2 88.7 86.4 80.4 87.6 91.1 60.3 72.9
DeiT-B
MIM [4] 86.0 82.4 67.0 69.5 79.7 87.7 65.3 69.0 70.5 70.1 71.4 61.4 58.2 72.2
PNAPO [38] 83.4 87.7 72.4 74.1 82.2 86.0 71.9 74.9 74.7 74.9 76.1 68.0 66.3 76.4
TGR [45] 92.4 97.1 81.2 84.3 92.6 97.9 83.5 86.0 85.2 85.0 89.9 84.5 74.6 87.2
GNS [51] 92.1 98.0 80.5 84.2 91.0 98.0 79.8 83.3 80.7 83.5 86.7 81.3 70.8 85.4
FPR 94.6 98.4 83.8 86.7 95.5 99.5 87.0 89.8 89.2 88.1 93.9 86.8 79.8 90.2
Table 2. Attack success rates (%) of different surrogate refinements on various ViTs and CNNs. The “Average” column excludes the
white-box results with grey font.
Model Method AT HGD NRP JPEG Bit Average
ViT-B
MIM [4] 43.9 29.8 42.1 57.5 59.1 46.5
PNAPO [38] 45.6 47.5 53.5 70.9 74.8 58.4
TGR [45] 49.7 50.8 61.6 77.7 82.0 64.4
GNS [51] 49.2 54.8 61.3 77.9 82.3 65.1
FPR 50.7 61.4 69.2 84.5 88.4 70.8
CaiT-S
MIM [4] 44.3 37.4 46.2 64.1 66.9 51.8
PNAPO [38] 44.8 43.7 48.2 65.2 67.3 53.8
TGR [45] 49.8 60.7 66.4 81.2 86.8 69.0
GNS [51] 49.8 62.7 67.4 82.6 88.0 70.1
FPR 51.1 68.9 70.8 86.2 90.4 73.5
PiT-T
MIM [4] 46.1 32.0 42.0 57.5 62.0 47.9
PNAPO [38] 47.5 42.9 48.5 65.5 69.8 54.8
TGR [45] 50.8 44.0 50.5 68.2 71.9 57.1
GNS [45] 48.9 38.6 49.3 65.3 68.8 54.2
FPR 51.4 49.9 56.1 73.2 77.4 61.6
DeiT-B
MIM [4] 44.7 48.1 52.2 70.3 74.9 58.1
PNAPO [38] 46.9 57.2 57.0 73.6 78.7 62.7
TGR [45] 50.2 65.2 67.8 82.2 88.1 70.7
GNS [51] 48.3 61.6 65.7 80.6 86.3 68.5
FPR 50.2 70.7 71.3 87.0 91.5 74.1
Table 3. Attack success rates (%) of different surrogate refine-
ments against various defenses. AT is trained with RN-50; HGD
is based on Inc-v3; NRP, JPEG and Bit are averaged on seven ViTs
and six CNNs.
and 0.3. Detailed results of applying the same index set (I)
to other methods and the sensitivity of the I used in AMD
are reported in Appendix B, where we also provide insights
for identifying the optimal I.
Gradient vanishing comparison. We compare the extent
of gradient vanishing in Table 6. We can conclude that gra-
dient vanishing can improve transferability, but it is not a
simple linear correlation. This aligns with our claim that the
key of AMD is to diversify attention maps in the forward
propagation, while it implicitly and mildly induces some
Method ViTs CNNs
SIA [36] 73.4 69.1
SIA+FPR 86.6 90.4
BSR [32] 69.4 66.9
BSR+FPR 84.8 89.9
VTM [34] 63.1 57.3
VTM+FPR 84.0 81.7
GRA [49] 73.6 68.3
GRA+FPR 86.1 85.3
Table 4. Attack success rates (%) of combined methods averaged
on six CNNs and six ViTs (without surrogate model ViT-B).
Method ViTs CNNs
MIM [4] 51.6 50.2
Dropout 55.8 58.9
TGR [45] 77.6 76.2
GNS [51] 80.0 74.6
AMD 82.1 78.4
MTE 78.4 79.6
FPR (AMD+MTE) 84.7 83.8
Table 5. Ablation studies of different FPR components with ViT-B
as the surrogate model. All involved methods are built on MIM.
Dropout is applied at the same index set as AMD.
gradient vanishing in the backward propagation.
50
60
70
80
90
100
50
60
70
80
90
100
50
60
70
80
90
100
50
60
70
80
90
100
20
40
60
80
100
20
40
60
80
100
20
40
60
80
100
20
40
60
80
100
0
25
50
75
100
0
25
50
75
100
0
25
50
75
100
0
25
50
75
100
ViTsCNNs
(a) Column ViT-B (b) Column CaiT-S (c) ColumnPiT-T (d) ColumnDeiT-B
0 10 20 30 35 50 10025 0 10 20 30 35 50 10025 0 10 20 30 35 50 10025 0 10 20 30 35 50 10025
Diversity Factor
0.3 0.4 0.5 0.7 0.8 0.9 1.00.6 0.3 0.4 0.5 0.7 0.8 0.9 1.00.6 0.3 0.4 0.5 0.7 0.8 0.9 1.00.6 0.3 0.4 0.5 0.7 0.8 0.9 1.00.6
Scale Factor
0 0.1 0.2 0.4 0.5 1.0 1.50.3 0 0.1 0.2 0.4 0.5 1.0 1.50.3 0 0.1 0.2 0.4 0.5 1.0 1.50.3 0 0.1 0.2 0.4 0.5 1.0 1.50.3
Attenuation Factor
ASR (%)ASR (%)ASR (%)
Figure 4. Sensitivity analysis about diversity factor, scale factor, and attenuation factor, where ASR remains relatively stable within a
certain range of values for these three factors.
Attack MIM [4] PNA [38] TGR [45] GNS [51] AMD
Mean 2.9 × 10−4 0.0 3.9 × 10−10 2.4 × 10−15 1.5 × 10−5
ASR 50.9 60.6 63.2 62.7 80.3
Table 6. Mean of attention map’s input gradient elements from 100
images over 10 iterations. All surrogate refinements adopt Index
Set (0,1,4,9,11). ASR is averaged on 13 models and ViT-B is the
surrogate model.
```

<!-- pdf-extraction:end -->
