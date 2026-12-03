---
type: Input transformation-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-03T11:56:33+00:00'
paper_title: Leveraging Spatial Invariance to Boost Adversarial Transferability
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://openaccess.thecvf.com/content/ICCV2025/papers/Zhou_Leveraging_Spatial_Invariance_to_Boost_Adversarial_Transferability_ICCV_2025_paper.pdf
  title: Leveraging Spatial Invariance to Boost Adversarial Transferability
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
4. Experiment
4.1. Setup
Dataset. Following previous work [19, 36], we perform
evaluation experiments on the ImageNet-compatible dataset
containing 1,000 images sampled from ImageNet.
Models. To evaluate the adversarial performance,
we utilize nine victim models, which include normally
trained models i.e., Inception-v3 [27] (IncV3), Inception-
v4 (IncV4), Inception-ResNet-v2 [28] (IncResV2), ResNet-
v2-50 (Res50), ResNet-v2-152 (Res152) [11], Vision
Transformer (ViT-B) [8], and adversarially trained models
(IncV3ens3, IncV3ens3, and IncResV2ens) [29]. To further
evaluate the adversarial performance, we select several de-
fense methods, including HGD [16], NRP [21], R&P [39],
RS [5], AT [38], DiffPure [22], JPEG [10], and Res-De [15].
Competitors. We select five input transformation-based
attack methods as baselines for comparison to demonstrate
the effectiveness of the proposed method. We compare SID
with two similar methods, DIM [40] and TIM [7]. Addition-
ally, we select the state-of-the-art attack methods in the past
three years, including SSA [19], SIA [36], and BSR [33],
for comparison. Furthermore, we combine different meth-
ods for comparison, e.g., SI-NI-TIM (the combined version
of SI-NI-FGSM [17] and TI-FGSM). In the experiments,
we combine all methods with MI-FGSM to ensure that all
approaches are evaluated on the same baseline.
Parameters Settings. We follow the parameters set-
tings in MI-FGSM, the number of iteration T = 10, the
maximum perturbation boundary ϵ = 16, the step size
α = ϵ/T = 1.6, and the decay factor µ = 1. For TIM,
we choose the Gaussian kernel and set the kernel size to
7 × 7. The transformation probability of DIM [40] is 0.5.
For SI-NI-FGSM, the number of copies is set to m1 = 5.
For SSA, the tuning factor of the spectrum mask ρ = 0.5,
and the standard deviation of the spatial noise σ = 1.6. For
SIA, the number of blocks s = 3. For BSR, the number of
blocks n = 2, and the maximum rotation angle τ = 24◦.
For our SID, the downsampling factor β = 0.1, the num-
ber of blocks k = 2, the probabilities of image block fusion
p = 0.5, the weight of linear fusion ω = 0.5. For SSA, SIA,
BSR, and SID, the input image is transformed for N = 20
times. The parameters of all compared methods are the de-
fault parameters from papers.
4.2. Evaluation on Trained Models
In this section, we evaluate the adversarial performance of
various attack methods on six popular models and three ad-
versarially trained models. The adversarial examples are
generated using four models, normally trained on ImageNet
and provided by PyTorch. Here, we use the attack success
rate to evaluate the effectiveness of adversarial examples.
The results are shown in Table 1. For DIM and TIM,
DIM demonstrates better transferability on normally trained
models, while TIM performs better on adversarially trained
models. Compared with them, SSA shows improvements
in performance for both white-box and black-box attacks.
As the state-of-the-art methods, SIA and BSR demonstrate
significant transferability. It can be observed that our SID
achieves performance comparable to SIA and BSR on nor-
mally trained models, with an average improvement of
3.5% and 4.0%. Notably, our method shows significant im-
provements on adversarially trained models, achieving an
average improvement of 16.8% over SIA and 13.7% over
1427
Model Attack IncV3 IncV4 Res50 Res152 IncResV2 ViT-B IncV3ens3 IncV3ens4 IncResV2ens
DIM 99.8∗ 71.5 63.3 59.7 65.5 23.8 31.6 31.0 17.5
TIM 100.0∗ 52.5 46.6 40.7 45.7 25.6 30.0 29.8 19.7
SSA 99.5∗ 88.1 82.3 81.0 85.7 39.2 56.8 56.2 35.7
SIA 100.0∗ 95.2 92.4 88.9 95.2 46.4 61.6 59.9 36.9
BSR 100.0∗ 96.2 91.5 87.1 94.7 47.0 55.0 51.6 29.3IncV3
SID 100.0∗ 97.3 93.9 92.0 95.7 58.1 77.3 73.6 52.8
DIM 76.8 99.0∗ 61.2 56.1 66.0 23.7 28.5 26.0 16.1
TIM 60.8 99.8∗ 45.6 41.5 47.9 25.5 28.4 27.3 20.5
SSA 90.7 99.5∗ 83.4 82.3 86.5 43.0 58.6 53.4 36.9
SIA 97.0 99.9∗ 90.1 87.1 94.0 44.9 56.9 53.8 35.3
BSR 96.1 99.9∗ 85.6 82.3 93.4 34.7 57.6 52.1 34.3IncV4
SID 96.8 99.9∗ 92.1 90.5 94.5 58.4 71.7 68.1 52.4
DIM 73.9 72.3 64.0 59.5 97.0∗ 24.2 32.7 30.5 22.1
TIM 62.5 58.1 54.8 49.3 98.6∗ 26.9 34.9 31.2 26.4
SSA 89.9 89.3 86.0 85.0 98.1∗ 48.7 69.0 63.3 55.4
SIA 96.5 95.8 92.9 90.4 99.7∗ 48.6 69.7 64.8 51.2
BSR 94.6 93.8 92.4 90.7 98.5∗ 51.9 71.4 63.1 51.0IncResV2
SID 96.1 95.7 94.0 92.9 99.7∗ 65.4 84.0 79.4 68.9
DIM 79.0 76.4 79.1∗ 73.6 68.2 23.8 28.3 28.2 16.1
TIM 60.9 53.2 61.5∗ 53.4 45.6 27.1 28.7 30.2 20.4
SSA 88.2 86.3 92.2∗ 87.1 81.1 38.5 48.3 46.5 31.8
SIA 94.8 95.6 95.7∗ 93.8 90.4 38.5 50.3 45.1 27.2
BSR 96.8 97.6 96.6∗ 95.3 94.2 50.0 69.6 63.9 46.3Res50
SID 97.2 97.6 97.3∗ 97.2 94.9 62.9 78.3 72.4 54.0
DIM 49.3 43.4 47.5 44.0 36.1 99.8∗ 47.0 51.5 23.8
TIM 42.1 34.9 37.9 34.7 27.2 100.0∗ 39.1 41.0 27.1
SSA 66.4 62.2 67.9 63.9 55.6 99.8∗ 62.5 63.1 38.5
SIA 80.1 75.9 79.5 76.9 69.3 100.0∗ 79.5 81.1 38.5
BSR 78.1 73.9 75.6 73.6 68.3 99.0∗ 80.2 82.6 50.0ViT-B
SID 81.0 76.5 82.4 78.2 73.0 99.8∗ 81.9 86.5 62.9
Table 1. The attack success rates (%) on nine pre-trained models. The adversarial examples are crafted on IncV3, IncV4, IncResV2, and
Res50, respectively. ∗ indicates white-box attacks.
Attack IncV4 Res50 Res152 IncResV2 ViT-B IncV3ens3 IncV3ens4 IncResV2ens AVG.
SSA-NI 84.3 80.5 76.0 82.8 36.0 36.5 35.3 19.0 56.3
SIA-NI 94.9 89.3 87.4 93.5 38.9 51.3 49.0 28.2 66.5
BSR-NI 91.9 86.1 81.9 89.1 41.3 55.3 54.3 33.8 66.7
SID-NI 94.8 90.3 87.4 92.8 53.5 67.0 63.2 41.6 73.8
TI-DIM 71.3 60.4 55.5 64.8 29.9 42.7 42.0 29.0 49.4
SSA-TI-DIM 92.1 87.6 87.0 90.6 59.8 81.8 81.6 69.8 81.2
SIA-TI-DIM 97.1 92.4 90.3 94.9 61.3 82.5 78.8 65.9 82.9
BSR-TI-DIM 95.2 86.6 82.3 92.9 52.7 74.2 70.7 50.0 75.6
SID-TIM 95.8 89.9 87.6 92.4 64.3 83.9 81.7 70.1 83.2
SID-SI-TIM 96.3 93.6 92.1 95.8 75.5 90.9 89.6 80.3 89.2
Table 2. The attack success rates (%) of black-box attacks on eight pre-trained models. The adversarial examples are crafted on IncV3
with the gradient-based method and various input transformations.
BSR. This demonstrates the effectiveness of SID.
4.3. Evaluation on Ensemble Attacks
FGSM-based adversarial attacks can be flexibly combined,
and we show the results of different combinations in Ta-
ble 2. The momentum method is replaced with Nesterov
accelerated gradient, denoted as SSA-NI, SIA-NI, BSR-NI,
and SID-NI. Additionally, we combine SID with TIM and
SIM, denoted as SID-TIM and SID-SI-TIM, to compare TI-
DIM, SSA-TI-DIM, SIA-TI-DIM, and BSR-TI-DIM.
When combined with Nesterov accelerated gradient,
SIA-NI demonstrates competitive performance on the CNN
architecture models, closely matching that of our proposed
SID-NI. BSR-NI demonstrates superior performance rela-
tive to SIA-NI on ViT-B and adversarially trained models,
though it still falls short of SID-NI by 7.8% to 12.2%. On
average, our SID-NI achieves a performance improvement
of 7.1% and 7.3%, compared with BSR-NI and SIA-NI.
Given that DIM also manipulates image size similarly to
SID, we combine it with the comparative methods for fair-
ness. It is noteworthy that SIA-TI-DIM demonstrates strong
performance. However, in the case of adversarially trained
models, SID-TIM shows a consistent improvement. On av-
erage, SID-TIM without DIM outperforms SIA-TI-DIM by
0.3%. Furthermore, SID-SI-TIM, which incorporates SIM,
achieves a significant improvement of 6.3% in average.
1428
Attack IncV3 IncV4 Res50 Res152 IncResV2 ViT-B IncV3ens3 IncV3ens4 IncResV2ens
DIM 97.3∗ 93.5∗ 74.3∗ 71.2 88.9∗ 41.8 55.0 52.6 41.7
TIM 97.4∗ 95.7∗ 89.0∗ 86.3 94.1∗ 41.0 54.8 52.4 36.0
SSA 97.6∗ 97.5∗ 96.0∗ 94.8 96.0∗ 65.8 83.5 81.3 70.7
SIA 100.0∗ 99.9∗ 98.8∗ 98.6 99.7∗ 72.6 89.4 84.3 69.6
BSR 99.9∗ 100.0∗ 98.7∗ 98.1 99.8∗ 72.2 92.1 88.9 73.7
SID 99.9∗ 99.9∗ 98.9∗ 99.0 99.6∗ 86.5 95.8 93.8 86.1
SSA-TI-DIM 98.6∗ 98.6∗ 96.6∗ 96.2 97.6∗ 85.7 94.1 93.5 90.3
SIA-TI-DIM 99.9∗ 99.7∗ 98.5∗ 97.3 99.6∗ 85.5 96.1 95.2 91.6
BSR-TI-DIM 99.9∗ 99.9∗ 97.3∗ 97.3 99.8∗ 77.2 95.5 93.2 86.6
SID-TIM 99.9∗ 99.8∗ 98.0∗ 98.0 99.4∗ 89.6 96.8 96.3 93.9
SID-SI-TIM 100.0∗ 100.0∗ 98.5∗ 98.9 99.9∗ 93.1 98.6 97.6 95.9
Table 3. The attack success rates (%) on nine pre-trained models under ensemble model setting with various input transformations. The
adversarial examples are crafted on IncV3, IncV4, IncResV2, and Res50. ∗ indicates white-box attacks.
Method R&P NRP HGD AT Res-De DiffPure JPEG RS AVG.
SSA-TI-DIM 92.0 73.0 90.3 53.8 96.5 59.2 91.5 79.3 79.5
SIA-TI-DIM 93.9 53.4 96.3 52.3 99.3 48.4 92.4 77.4 76.7
BSR-TI-DIM 91.5 47.3 95.5 51.9 98.5 43.6 90.8 76.7 74.5
SID-TIM 94.5 63.9 96.5 54.4 98.4 59.4 92.7 79.9 80.0
SID-SI-TIM 96.7 78.9 97.3 57.2 98.4 70.6 93.8 82.2 84.3
Table 4. The attack success rates (%) on eight defense methods. The adversarial examples are crafted on IncV3, IncV4, IncResV2, and
Res50 simultaneously.
4.4. Evaluation on Ensemble Models
Ensemble model attack [18, 41] is an effective method to
enhance the adversarial transferability. We utilize IncV3,
IncV4, Res50, and IncResV2 to generate adversarial exam-
ples. Additionally, we discuss two situations: single input
transformation and ensemble input transformation.
As shown in Table 3, for the single input transforma-
tion, SIA and BSR exhibit comparable performance, with
our SID slightly outperforming both attack methods on nor-
mally trained CNN architecture models. However, on ViT-
B and adversarially trained models, our SID shows an im-
provement of 4.9% to 14.3% over the best-performing BSR.
On average, SID outperforms SIA and BSR by 5.2% and
4.0%, respectively. For the ensemble input transforma-
tion, SIA-TI-DIM performs excellently across all models,
with its average performance surpassing that of other attack
methods. In contrast, SID-TIM, which integrates only TIM,
still outperforms SIA-TI-DIM. Notably, SID-TIM shows
a 1.0% improvement on average. Besides, SID-SI-TIM
achieves a 98.1% attack success rate on average, showing
an improvement of over 2.2% compared with other attack
methods. This further demonstrates the significant effec-
tiveness of SID in improving the adversarial transferability.
4.5. Evaluation on Defense Methods
We have demonstrated the significant effectiveness of our
SID against adversarially trained models in Secs. 4.2 to 4.4.
To further evaluate its effectiveness, we assess the attack
performance of SID against eight different defense meth-
ods. The results are shown in Table 4. In light of the previ-
ous results, we combine input transformations with ensem-
ble attacks to achieve better performance.
Our SID-SI-TIM achieves an average attack success rate
of 84.3% against various defense methods, surpassing SSA-
TI-DIM by 4.8%. Besides, our SID-TIM outperforms SSA-
TI-DIM by 0.5%. Notably, when facing the most effec-
tive defense AT, SID-SI-TIM and SID-TIM exceed SSA-
TI-DIM by 3.4% and 0.6%, respectively. Additionally, in
the case of the diffusion-based defense method, DiffPure,
SID-SI-TIM outperforms SSA-TI-DIM by 11.4%. These
results further demonstrate the effectiveness of SID.
4.6. Ablation Study
Here we use IncV3 to craft the adversarial examples.
Multi-scale Vs. Fixed-scale. DIM transforms images
by random padding. However, unlike DIM, we downsample
the image content before padding, ensuring that the dimen-
sions of the transformed images remain unchanged. Addi-
tionally, our method adjusts the size according to the num-
ber of transformations, generating multiple scaled trans-
formed images in a single iteration. For fairness, we ap-
ply N times transformations to DIM, denoted as DIM-n,
and SID does not employ the local image fusion. As shown
in Figure 3a, our multi-scale method outperforms DIM-n
across multiple models. This indicates that multi-scale ef-
fectively enhances the adversarial transferability.
The impact of Linear Fusion and Frequency Fusion.
In local image fusion, we propose two fusion methods that
integrate the global image from both spatial and frequency
domains. As shown in Figure 3b, we explore the impact
of two fusion methods. When using the two fusion meth-
ods individually, we set the probabilities to p = 0.5 and do
1429
(a)
 (b)
 (c)
 (d)
Figure 3. The black-box attack success rates (%) on six trained models with (a) DIM-n and our multi-scale method, (b) different local
fusion methods, (c) MI-FGSM and different parts of our SID, (d) various numbers of blocks.
not employ the multi-scale approach. It can be observed
that when using linear fusion, the transferability signifi-
cantly exceeds that of frequency fusion. Notably, when both
methods are employed simultaneously, the transferability
exceeds that of either fusion method used individually.
The impact of Multi-scale and Local Image Fusion.
From the perspective of spatial invariance, we design im-
age transformation at both the global and local levels. As
shown in Figure 3c, we further explore the effectiveness of
each component and compare them with MI-FGSM. It is
evident that in normally trained models, the local image
fusion contributes more significantly to enhancing trans-
ferability, while in adversarially trained models, the multi-
scale method has a greater impact. Consequently, our SID,
which combines the advantages of both methods, achieves
the best performance across different models.
The size of Local Image Fusion. As shown in Fig-
ure 3d, when k = 2, the transferability of adversarial ex-
amples reaches its maximum. Further increases in k result
in a decline in performance. The number of blocks deter-
mines the size of the local fusion. When the number of
blocks k = 1, it corresponds to the global image fusion. As
the number of blocks increases, the fusion size decreases.
When the fusion size becomes sufficiently small, the model
is unable to effectively recognize the fused local informa-
tion, leading to a decrease in transferability.
The magnitude of Local Image Fusion. To better
demonstrate the effects brought about by the image fusion
technology, we use two fusion methods separately and con-
trol the fusion magnitude. In linear fusion, the fusion mag-
nitude represents the value of ω. As shown in Figure 4a, the
change in the fusion magnitude does not bring about ob-
vious changes. In frequency fusion, the fusion magnitude
is the proportion of the low-pass part of the original im-
age block after two-dimensional DCT transformation. As
shown in Figure 4b, it can be significantly observed that the
value reaches the maximum when the low-pass proportion
is 0.6, which is also the parameter value we selected in the
(a)
 (b)
Figure 4. The black-box attack success rates (%) on six trained
models with (a) various magnitude of the linear fusion, (b) various
magnitude of the frequency fusion.
experiment. As the magnitude increases, the original image
block is modified, resulting in the loss of global semantics
and a decrease in the attack success rate.
```

<!-- pdf-extraction:end -->

## 设置速查

按本方向 R9 要求逐项记录，数据出自原文 §4.1（p.5）。

| 项 | 值 |
|---|---|
| 变换种类 | 多尺度下采样；随机位置（pad 加水平翻转）；局部块融合，分线性与频域两种 |
| 采样分布 | 下采样比例随迭代递减 `1−β·n/N`；块位置与融合方式随机；融合概率 `p=0.5` |
| 每次迭代变换次数 | `N=20`，仅 SSA、SIA、BSR、SID 设此项 |
| 无变换对照 | 有。所有方法统一叠在 MI-FGSM 上，基线即无变换的 MI-FGSM |
| 迭代与预算 | `T=10`，`ε=16/255`，`α=ε/T=1.6/255`，`μ=1` |
| 本方法超参 | `β=0.1`（下采样因子），`k=2`（块数），`p=0.5`（融合概率），`ω=0.5`（线性融合权重） |
| 评测集 | ImageNet 兼容集 1000 张，6 个常规训练模型加 3 个对抗训练模型 |
| 对照方法 | DIM、TIM、SSA、SIA、BSR，全部与 MI-FGSM 组合 |
