---
type: Input transformation-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-07T07:04:08+00:00'
paper_title: Boosting Adversarial Transferability through Augmentation in Hypothesis Space
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
4. Experiments
4.1. Implementation
We use the publicly available benchmark TransferAt-
tack [49] to evaluate OPSimg and our implemented 3D
Transfer Attack Benchmark (3DTAB) to evaluate OPSpc.
3DTAB is implemented in PyTorch and incorporates the lat-
est research in point cloud classification and 3D adversarial
domains. For specific details, please refer to Appendix. We
report results on a workstation equipped with an Intel i9-
10980XE (36) @ 4.600GHz and 128GB of memory. Our
experiments were conducted on an RTX 3090 GPU.
4.2. Evaluation on Image Classification
We conduct empirical evaluations on the ImageNet dataset
to evaluate the effectiveness of OPSimg. Further details on
the experimental setup and analysis are presented below.
Dataset. Following previous works [46, 69], we evalu-
ate OPSimg on 1,000 images belonging to 1,000 categories
from the validation set of the ImageNet dataset [40]. Un-
less otherwise specified, the batch size for the attacks in the
experiments is uniformly set to 32.
Models. We evaluate OPSimg on both normally trained
models and robust models. For the normally trained models,
we select eight widely used architectures: ResNet-18 [14],
ResNet-101 [14], ResNeXt-50 [61], DenseNet-121 [16],
ViT [6], PiT [15], Visformer [3], and Swin [29]. All mod-
els are pretrained on the ImageNet dataset. For the robust
models, we consider three defense strategies: adversarial
training [43, 53], provable defense [4], and input purifica-
tion [20, 34], covering five different defense methods.
Baseline. OPS uses input transformations for augmenta-
tion, which are related to input transformation-based meth-
ods, while MI, used to solve the stochastic optimization
problem, is related to gradient-based methods. Therefore,
we focus on these two categories. Among the gradient-
based methods, we compare four approaches: VMI [47],
GRA [37], PGN [8], and NCS [39]. For input transfor-
mation methods, we also compare four approaches: De-
CoWA [24], SIA [50], BSR [46], and L2T [69].
Parameters Settings. We keep the parameter settings of
all baseline methods consistent with those in their respec-
tive papers. For OPS, the hyperparameters can be divided
into two parts. The first part pertains to the hyperparame-
ters for constructing the stochastic optimization problem in
Eq. (8). We set the order list Klist = [1, 2, 3, 4] and the ra-
dius list Rlist = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0] × ϵ. The variable
parameters Ne and Np are set to 5 by default. The second
part involves the hyperparameters for solving the optimiza-
tion problem in Eq. (8). We follow the default settings of
MI, setting the perturbation budget ϵ = 16, the number of
iterations T = 10, the step size α = 1.6, and the decay
factor µ = 1.
19179
Category Attack ResNet-18 =⇒ ResNet-18 ResNet-101 ResNext-50 DenseNet-121 ViT PiT Visformer Swin
Gradient-based
VMI (2021) 100.0* 62.2 65.7 89.5 28.3 39.4 53.2 59.1
GRA (2022) 100.0* 66.2 72.0 94.2 30.7 41.0 54.8 63.6
PGN (2023) 100.0* 69.3 71.7 94.9 32.5 43.5 56.7 65.7
NCS (2024) 100.0* 78.8 82.2 96.9 43.3 53.7 67.9 74.8
Input
transformation-
based
SIA (2023) 100.0* 86.4 89.9 99.3 42.5 59.1 77.2 76.7
DeCoWA (2024) 100.0* 84.8 88.0 98.7 56.1 65.2 79.8 79.8
BSR (2024) 100.0* 85.1 88.4 98.6 41.1 58.1 76.1 75.6
L2T (2024) 100.0* 88.6 90.0 98.5 51.6 64.7 79.5 79.9
OPSimg (Ours)
OPS(10, 5, 5) 99.8* 88.8 90.3 98.6 58.7 68.1 81.4 82.1
OPS(10, 10, 10) 100.0* 94.8 95.6 99.7 71.2 77.1 88.7 89.9
OPS(10, 30, 30) 100.0* 97.1 97.5 99.9 76.3 82.1 92.6 93.6
Table 1. Attack success rates (%) of different attack algorithms on seven normally trained image classifiers, using ResNet-18 as the
surrogate model. The best results are highlighted in bold, and * indicates white-box attacks.
Category Attack ResNet-18 =⇒ Inc-v3
(ens3)
Inc-v4
(ens4)
IncRes-v2
(ens)
ResNet-50
(fast-2px)
ResNet-50
(fast-4px)
ResNet-50
(RS)
ResNet-101
(HGD)
ResNet-101
(NRP)
Gradient-based
VMI (2021) 57.1 55.8 45.0 31.0 35.6 26.2 54.0 42.0
GRA (2022) 66.5 66.9 51.8 40.1 40.9 34.6 59.4 53.6
PGN (2023) 68.5 68.2 54.1 41.7 41.2 35.3 63.2 57.3
NCS (2024) 78.0 77.6 63.0 41.7 40.8 36.0 73.9 64.2
Input
transformation-
based
SIA (2023) 87.5 87.4 78.5 46.2 44.4 35.3 86.9 57.3
DeCoWA (2024) 79.5 77.5 64.7 37.0 38.9 28.7 80.3 52.3
BSR (2024) 77.3 76.7 62.8 36.9 38.6 27.1 78.7 48.2
L2T (2024) 86.7 87.1 76.7 44.1 43.0 33.6 87.6 62.2
OPSimg (Ours)
OPS(10, 5, 5) 89.9 91.4 85.0 51.1 47.1 42.7 90.6 69.7
OPS(10, 10, 10) 96.0 96.0 92.4 56.8 50.3 50.9 95.9 81.9
OPS(10, 30, 30) 97.3 97.8 95.5 61.2 52.2 57.8 97.8 86.4
Table 2. Attack success rates (%) of different attack algorithms on eight image classifiers with various defenses, using ResNet-18 as the
surrogate model. The best results are highlighted in bold.
4.2.1 Evaluation on Normally Trained Models
We first evaluate the adversarial transferability of OPSimg
on models trained normally. As shown in Tab. 1, com-
pared to recent attack methods, our method achieves the
highest transferability across all target models. Even the
lightest configuration OPSimg(10, 5, 5) surpasses all base-
line methods. Furthermore, in the most challenging cross-
architecture attack scenario (ResNet18 ⇒ ViT), OPSimg
achieves an attack success rate of over 75%, far surpass-
ing other methods. Delving deeper, we use this attack sce-
nario as a lens to highlight the significant advantages of our
method in terms of both performance and computational
overhead in Fig. 2. Due to memory constraints, we set the
batch size for L2T to 2, and correspondingly, scaling up its
memory usage by a factor of 16.
Experiment Analysis. We observe that DIM and DEM sur-
passed our curve, with the latter being an improved algo-
rithm based on the former. This phenomenon is primarily
due to the fact that most operators are not as effective as
DIM. The study by Zhao et al. indicates that DIM performs
better in terms of input diversity. When Np is relatively
small, our method has a greater probability of not sampling
DIM operators, resulting in lower outcomes. However, our
method clearly has a higher ceiling, which also suggests that
subsequent research can quickly evaluate the effectiveness
of their methods based on our curve.
4.2.2 Evaluation on Robust Models
We further evaluate the effectiveness of OPSimg on robust
models. We consider three ensemble adversarial training
models [43], two fast adversarial training models [53], a
certified defense based on randomized smoothing (RS) [4],
and two input purification methods: High-level Representa-
tion Guided Denoiser (HGD) [20] and Neural Representa-
tion Purifier (NRP) [34]. As shown in Tab. 2, Our method
once again achieves the highest transferability across all ap-
proaches, demonstrating the practicality and effectiveness
of OPSimg in a wide range of applications.
19180
Category Attack Used Budget (↓) PointNet =⇒ PointNet PointConv DGCNN PointCNN CurveNet Point-PN PT-v1 PT-v2 RSCNN
White box-
Attack
KNN 0.17 99.4* 21.3 18.4 11.3 34.5 31.2 16.4 29.7 25.5
GeoA3 0.08 85.7* 35.6 26.8 30.7 27.1 46.3 27.5 36.7 28.0
HiT-ADV 0.11 90.3* 11.4 4.7 11.5 5.0 29.0 13.2 8.0 8.0
Transfer-
Attack
AdvPC 0.06 99.6* 39.7 19.7 23.6 20.4 37.3 15.8 36.6 16.1
AOF 0.09 98.8* 64.8 41.9 50.0 39.1 59.8 28.6 60.9 35.3
PF-Attack 0.16 93.5* 68.3 38.1 48.1 43.1 61.8 34.2 57.6 41.1
OPSpc (Ours) OPS ϵ=0.06 0.06 93.4* 76.8 50.0 67.5 44.8 60.6 38.2 67.3 47.2 OPS ϵ=0.18 0.18 100.0* 97.5 97.1 96.4 96.3 97.3 91.6 97.5 95.2
Table 3. Attack success rates (%) of different attack algorithms on nine normally trained point cloud classifiers, using PointNet as the
surrogate model. The best results are highlighted in bold, and * indicates white-box attacks. We evaluated the attack budget used by
adversarial examples generated by different methods. We use OPS ϵ=0.06 to compare with other methods, while the results of OPS ϵ=0.18
are provided for reference only.
Defense Attack PointNet =⇒ PointNet PointConv DGCNN PointCNN CurveNet Point-PN PT-v1 PT-v2 RSCNN
Dup-Net
KNN 22.6* 44.0 38.5 77.0 13.5 51.0 81.0 30.0 14.0
GeoA3 42.9* 67.0 56.5 80.5 32.0 66.0 83.5 55.5 29.0
HiT-ADV 53.5* 47.5 41.5 80.5 11.0 53.5 81.0 31.0 13.0
AdvPC 36.7* 75.5 54.0 84.5 16.3 66.0 81.0 51.5 16.0
AOF 30.4* 50.2 30.7 37.8 31.3 48.1 26.0 33.4 24.6
PF-Attack 56.0* 87.0 75.0 87.0 38.5 77.0 83.0 68.0 38.5
OPSpc (Ours) 88.0* 94.0 79.5 88.0 45.5 78.5 86.0 72.0 53.0
IF-Defense
KNN 15.9* 23.0 17.0 25.7 17.4 29.3 18.0 19.5 13.6
GeoA3 31.2* 37.8 27.7 35.1 27.8 39.6 27.1 31.2 25.7
HiT-ADV 40.0* 36.7 22.3 31.6 21.2 41.8 22.7 29.1 19.1
AdvPC 17.8* 34.0 22.1 29.6 18.5 35.7 20.7 24.2 15.9
AOF 30.4* 50.2 30.7 37.8 31.3 48.1 26.0 33.4 24.6
PF-Attack 38.2* 55.1 36.3 44.7 38.5 51.8 30.9 40.8 35.1
OPSpc (Ours) 61.7* 61.4 43.7 45.7 41.1 56.7 35.5 43.7 40.7
Table 4. Attack success rates (%) of different attack algorithms against point cloud defenses Dup-Net and IF-Defense, using PointNet as
the surrogate model. The best results are highlighted in bold, and * indicates white-box attacks.
4.3. Evaluation on 3D Point Cloud Classification
In this section, we evaluate the effectiveness of OPSpc on
the ModelNet40 dataset, with further details regarding the
experimental setup and analysis provided below.
Dataset. We use the preprocessed ModelNet40 [36, 57]
for model training and evaluation of the attack methods.
Unlike previous studies [12, 13, 25], we expand the num-
ber of test samples from 250 to 1,000. Specifically, we ran-
domly select 25 samples from each category for evaluation.
Model. Similar to the experimental setup in images, we
evaluate OPSpc on both normally trained models and ro-
bust models. For the normally trained models, we con-
duct experiments using nine different architectures, in-
cluding: PointNet [36], DGCNN [51], PointConv [55],
PointCNN [19], CurveNet [33], PT-v1 [65], PT-v2 [56],
RSCNN [28] and Point-PN [64]. For the robust models, we
consider two classic defense methods: DUPNet [68] and
IF-Defense [58].
Baseline. The baseline we adopt consists of two parts:
(1) White-box attack in 3D point cloud: KNN [44],
GeoA3 [52], HiT-Adv [30] and (2) Transfer-based attack
in 3D point cloud: AdvPC [12], AOF [25], PF-Attack [13].
Parameters Settings. Following previous works [13],
We constrain the perturbation norm for each point to be less
than 0.18. We maintain the parameter settings for all base-
line methods consistent with those in their respective pa-
pers. For OPSpc, the settings are largely the same as those
for OPSimg, with the only modification being the radius list
Rlist = [0.5, 0.75, 1.0, 1.25] × ϵ.
Evaluation on Normally Trained Models. Similar to
the experiments in the images, we first compare against
the baseline methods on the normally trained models. As
shown in Tab. 3, the results of the default setting of OPSpc
(i.e., OPS(10, 5, 5)) have significantly surpassed all baseline
methods. We believe this is partly due to the insufficient use
of the budget in previous methods. To ensure a fair com-
19181
Np
N OPS OPSpcimge
Figure 3. Heatmap visualization of the impact of parameters Ne
and Np on attack success rate (%). Ne and Np are set to 1, 2, 3, 4,
5, 10, 15, 20, 25, and 30, respectively.








3RLQW1HW '*&11 3RLQW&11 &XUYH1HW 37Y 3RLQW&RQY 37Y 3RLQW31

3RLQW31
Figure 4. Attack success rate (%) of OPSpc across different 3D
point cloud models under varying computational overhead (Ne =
Np = 1, 5, 10, 15, 20, 25, 30)
parison, we limit the budget to 0.06 and compare it again
with the baseline methods. The results indicate that OPSpc
achieves a higher attack success rate with a lower budget,
demonstrating the superiority of our method.
Evaluation on Robust Models. For robust models, we
still set the budget of OPSpc to 0.06 for comparison with the
baseline methods. As shown in Tab. 4, OPSpc achieves the
best results under the defenses of Dup-Net and IF-Defense.
Even in a white-box setting, OPSpc demonstrates a signifi-
cant advantage. We notice that after defense with Dup-Net,
the attack success rate of most models does not decrease but
rather increases. This may be attributed to the upsampling
operation of Dup-Net, which increases the number of points
in the upsampled point cloud to four times that of the orig-
inal. This significantly alters the neighborhood information
of the point cloud, causing varying degrees of interference
with the model’s predictions.
4.4. Ablation study
Among all the parameters in the OPS algorithm, the two
variable parameters Ne and Np have the most direct im-
pact on the results. Ideally, as the number of samples in-
creases, the solution accuracy of Eq. (8) will gradually im-
proves, resulting in higher transferability. We investigate
this in depth in both images and point clouds. In the ex-
periments of this section, we set the budget for OPSpc to
ℓ∞ = 0.06 ≈ 16/255.
On the numbers of samples. We first investigate the im-
pact of Ne and Np on the success rate in specific attack sce-
narios. For OPSimg, we use the attack scenario ResNet-18
⇒ ViT. For OPSpc, we adopt the attack scenario PointNet
⇒ PT-v1. As shown in Fig. 3, the transferability of OPSimg
increases with the growth of both parameters, reaching a
plateau around 20, which aligns with our expectations. The
heatmap indicates that there is no significant priority be-
tween the two parameters; when the computational load is
comparable, whether we increase Ne or Np first has a neg-
ligible impact on the results. Therefore, in practice, we set
Ne = Np. On the other hand, although OPSpc shows a sim-
ilar trend, the increase in Ne brings a greater improvement
than the increase in Np. This may be related to the rela-
tively uniform set of operators we used. The basic opera-
tor set of OPSpc primarily consists of rigid transformations,
which leads to homogenization of the neighbors detected
(prob), resulting in poorer transferability of the generated
examples in the hypothesis space.
On different cross-architecture attacks. We further in-
vestigate the impact of computational cost on attack suc-
cess rates in more cross-architecture scenarios. As shown
in Fig. 4, for most models, the attack success rate steadily
increases with the amount of computation, then fluctuates
around an upper limit. Point-PN, however, exhibits an en-
tirely opposite trend: its attack success rate decreases as
computation increases. This model represents recent work
in parameter-free learning for point clouds and differs sig-
nificantly in design from other models, potentially offering
insights into novel defense methods.
```

<!-- pdf-extraction:end -->
