---
type: Gradient-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-08T14:00:38+00:00'
paper_title: Boosting the transferability of adversarial attacks with global momentum initialization
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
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
4.1. Experiment setup
Dataset. Followed by NIPS’17 Competition (Kurakin et al., 2018),
we randomly select 1000 images from the ILSVRC 2012 validation
set (Russakovsky et al., 2015), correctly classified and belonging to
different categories as our original inputs.
Models. We consider four normally trained models, including
Inception-v3 (Inc-v3) (Szegedy, Vanhoucke, Ioffe, Shlens, & Wojna,
2016), Inception-v4 (Inc-v4) (Szegedy, Ioffe, Vanhoucke, & Alemi,
2017), Inception-Resnet-v2 (IncRes-v2) and Resnet-101 (Res-101) (He,
Zhang, Ren, & Sun, 2016b) as well as three adversarially trained
models, namely ens3-adv-Inception-v3 (Inc-v3𝑒𝑛𝑠3), ens4-adv-Inception-
v3 (Inc-v3𝑒𝑛𝑠4) and ens-adv-Inception-ResNet-v2 (IncRes-v2𝑒𝑛𝑠) (Tramèr
et al., 2018). Instead of merely using Inception and ResNet as victim
models, we also choose a series of recently popular models such as
ViT (Dosovitskiy et al., 2021), Swin-b (Liu et al., 2021), Mixer-mlp (Tol-
stikhin et al., 2021), DeiT (Touvron et al., 2021), and adversarially
trained defense models as victim models. In addition, we adopt nine ad-
vanced defense methods to test the attack performance, e.g. HGD (Liao
et al., 2018), R&P (Xie, Wang, Zhang, Ren, & Yuille, 2018), NIPS-r3,2
JPEG (Guo et al., 2018), FD (Liu et al., 2019), ComDefend (Jia, Wei,
Cao, & Foroosh, 2019), NRP (Naseer, Khan, Hayat, Khan, & Porikli,
2020), RS (Cohen et al., 2019), Bit-Red (Xu, Evans, & Qi, 2018).
Baselines. We follow the standard experimental setting of Wang and
He (2021), Wang et al. (2021) and Xie et al. (2019). For optimization
methods, we regard MI-FGSM (Dong et al., 2017), NI-FGSM (Lin et al.,
2020) and the VT (Wang & He, 2021) as our baselines. Simultaneously,
for data augmentation methods, we consider DIM (Xie et al., 2019),
TIM (Dong et al., 2019), SIM, CT (Lin et al., 2020), i.e., the integrated
version of the former three methods. When combining our method
with optimization and input transformation methods, we denote final
methods as GI-VM(N)I-CT-FGSM, GI-M(N)I-CT-FGSM and GI-M(N)I-
FGSM, respectively. Moreover, we have additionally selected several
recent state-of-the-art methods as baselines such as SIA (Wang, Zhang,
& Zhang, 2023), Admix (Wang et al., 2021), EMI (Wang, Lin, Hu, Wang
and He, 2021), SSA (Long et al., 2022), PI-FGSM (Gao et al., 2020).
Hyper-parameters. We follow the standard attack settings of Wang
and He (2021), Wang et al. (2021) and Xie et al. (2019), where we
set the maximum perturbation 𝜖 to 16, the number of iteration rounds
𝑇 to 10, the iteration step size 𝛼 to 1, and the decay factor 𝜇 to 1 for
MI-FGSM and NI-FGSM. As for input transformation methods, we set
the transformation probability to 0.5 for DIM. We adopt 7 × 7 Gaussian
kernel for TIM and the scale number for SIM equals 5. For our method,
we set pre-convergence iterations 𝑃 to 5 and global search factor 𝑆 to
10.
4.2. Attack with optimization methods
Initially, we evaluate the performance of our method with the opti-
mization method only, i.e., we combine our method to NI-FGSM and
MI-FGSM respectively without considering the input transformation
methods. Here we use the attack success rate, the proportion of images
misclassified by the attack model as our metric. During the attack,
we use four normally trained models as surrogate models to generate
adversarial examples iteratively and then transfer them to all models,
the results of which are shown in Table 1.
Expert Systems With Applications 255 (2024) 124757
5
J. Wang et al.
Table 1
Attack success rates (%) of seven models using optimization method merely. The adversarial examples are crafted by Inc-v3, Inc-v4, IncRes-v2,
Res-101 respectively.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3𝑒𝑛𝑠3 Inc-v3𝑒𝑛𝑠4 IncRes-v2𝑒𝑛𝑠 Avg.
Inc-v3
MI-FGSM 100.0a 44.4 41.5 34.7 14.5 12.4 6.0 36.2
GI-MI-FGSM 100.0a 54.1 51.9 43.8 14.3 13.4 6.6 40.6
NI-FGSM 100.0a 52.1 49.9 42.6 13.7 13.9 6.0 39.7
GI-NI-FGSM 100.0a 58.7 56.0 47.5 13.4 12.0 6.8 42.1
Inc-v4
MI-FGSM 56.3 99.7a 46.7 41.3 16.4 14.8 7.6 40.4
GI-MI-FGSM 68.6 100.0a 57.0 51.0 16.1 15.8 7.7 45.2
NI-FGSM 63.3 100.0a 51.1 45.9 15.1 14.4 7.0 42.4
GI-NI-FGSM 74.7 100.0a 62.4 53.3 16.8 16.2 8.1 47.4
IncRes-v2
MI-FGSM 58.7 50.9 98.1a 45.1 21.6 17.2 11.5 43.3
GI-MI-FGSM 73.9 64.3 98.5a 57.2 23.0 17.7 12.3 49.6
NI-FGSM 61.6 54.5 99.1a 45.5 20.1 16.0 9.5 43.8
GI-NI-FGSM 77.1 68.3 99.5a 58.8 23.8 18.0 11.7 51.0
Res-101
MI-FGSM 58.8 50.8 50.8 99.1a 24.3 22.0 12.9 45.5
GI-MI-FGSM 71.1 64.6 64.2 99.3a 26.2 21.2 12.4 51.3
NI-FGSM 64.3 59.4 55.9 99.4a 24.1 21.2 12.3 48.1
GI-NI-FGSM 74.7 68.6 65.9 99.5a 26.9 21.1 12.0 52.7
a Indicates the white box attack setting.
Table 2
Attack success rates (%) of seven black models using both optimization methods and transformation methods. The adversarial examples are
crafted by Inc-v3, Inc-v4, IncRes-v2, Res-101 respectively.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3𝑒𝑛𝑠3 Inc-v3𝑒𝑛𝑠4 IncRes-v2𝑒𝑛𝑠 Avg.
Inc-v3
NI-CT-FGSM 99.5a 84.5 79.0 72.9 57.2 54.8 40.3 69.7
GI-NI-CT-FGSM 99.8a 93.7 91.0 87.1 70.1 65.9 50.0 79.7
VNI-CT-FGSM 99.0a 90.1 87.6 84.6 78.6 76.5 66.0 83.2
GI-VNI-CT-FGSM 99.3a 94.5 92.7 89.7 85.1 83.3 72.9 88.2
MI-CT-FGSM 98.7a 85.4 80.6 76.0 64.1 62.1 45.2 73.2
GI-MI-CT-FGSM 99.4a 93.4 91.8 87.6 74.9 68.8 53.5 81.3
VMI-CT-FGSM 99.0a 88.5 85.7 82.4 77.3 75.9 62.8 81.7
GI-VMI-CT-FGSM 99.5a 97.1 95.9 92.8 88.0 86.5 74.9 90.7
Inc-v4
NI-CT-FGSM 87.8 99.4a 82.5 75.9 65.8 62.6 51.3 75.0
GI-NI-CT-FGSM 95.0 99.5a 93.4 87.3 76.7 71.2 59.5 83.2
VNI-CT-FGSM 92.3 99.7a 89.2 84.9 79.9 77.1 70.5 84.8
GI-VNI-CT-FGSM 97.6 99.7a 92.6 90.7 88.1 86.2 79.8 90.7
MI-CT-FGSM 87.2 98.6a 83.3 78.3 72.2 67.2 57.3 77.7
GI-MI-CT-FGSM 94.5 99.5a 93.2 87.8 77.3 73.8 61.2 83.9
VMI-CT-FGSM 89.7 98.8a 86.3 82.0 78.1 76.2 67.5 82.7
GI-VMI-CT-FGSM 97.0 99.8a 95.5 91.7 88.3 86.8 79.4 91.2
IncRes-v2
NI-CT-FGSM 90.2 87.0 99.4a 83.2 75.0 68.9 65.1 81.3
GI-NI-CT-FGSM 96.0 95.3 99.4a 92.0 84.3 80.7 75.7 89.1
VNI-CT-FGSM 92.9 90.6 99.0a 88.2 85.2 82.5 81.8 88.6
GI-VNI-CT-FGSM 96.3 97.3 99.3a 95.4 94.4 91.6 91.0 95.0
MI-CT-FGSM 88.0 85.5 97.5a 81.6 76.0 71.5 70.2 81.5
GI-MI-CT-FGSM 95.3 94.7 99.0a 91.4 85.6 82.1 78.4 89.5
VMI-CT-FGSM 88.9 87.0 97.0a 85.0 83.4 80.5 79.4 85.9
GI-VMI-CT-FGSM 96.9 96.3 99.4a 94.4 92.6 91.0 89.9 94.4
Res-101
NI-CT-FGSM 86.1 82.2 83.3 98.5a 70.0 68.5 54.6 77.6
GI-NI-CT-FGSM 94.9 92.7 93.2 99.3a 83.4 78.3 68.7 87.2
VNI-CT-FGSM 90.7 85.5 87.2 99.1a 82.6 79.7 73.3 85.4
GI-VNI-CT-FGSM 96.3 95.6 95.5 99.4a 92.4 90.5 85.5 93.6
MI-CT-FGSM 86.5 81.8 83.2 98.9a 77.0 72.3 61.9 80.2
GI-MI-CT-FGSM 94.0 92.2 91.8 99.3a 83.9 80.4 70.0 87.4
VMI-CT-FGSM 86.9 84.2 86.4 98.6a 81.0 78.6 71.6 83.9
GI-VMI-CT-FGSM 95.8 95.3 94.9 99.3a 92.3 89.8 85.2 93.2
a Indicates the white box attack setting.
According to the results, we can see that for the four normally
trained models, our method improves the black-box attack transfer-
ability by a large margin while improving the white-box performance
2 https://github.com/anlthms/nips-2017/tree/master/mmd.
as well, e.g., for the adversarial examples generated by IncRes-v2 and
transferred to Inc-v3, the attack success rate increases from 58.7%
and 61.6% to 73.9% and 77.1%, respectively. However, at the same
time, we also notice that the improvement for the adversarial-trained
models is not as significant as that for the normally trained models.
We attribute this to the inherent low transferability of the adversarially
trained model, which results in the original attack direction not being
Expert Systems With Applications 255 (2024) 124757
6
J. Wang et al.
Table 3
Attack success rate (%) of more state-of-the-art methods and the combination with our method. Adversarial examples are generated by
Inc-v3.
Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens Average
PI-CT-MI-FGSM 99.4a 82.1 79.8 76.4 57.8 53.1 38.9 69.6
GI-PI-CT-MI-FGSM 99.5a 88.8 85.9 79.2 60.6 56.8 40.7 73.1
SSA-CT-MI-FGSM 99.8a 93.5 92.3 89.4 89.7 88.1 78.5 90.2
GI-SSA-CT-MI-FGSM 100.0a 96.9 96.3 94.2 92.4 91.3 83.2 93.5
Admix-CT-MI-FGSM 99.8a 89.2 86.4 82.7 72.5 67.3 51.5 78.5
GI-Admix-CT-MI-FGSM 100.0a 96.8 94.5 89.0 79.8 74.6 57.0 84.5
EMI-TIDIMI-FGSM 99.6a 86.4 83.0 76.1 53.7 51.0 35.0 69.3
GI-EMI-TIDIMI-FGSM 99.7a 93.7 92.3 85.6 62.4 56.4 40.5 75.8
SIA-MI-FGSM 99.6 90.5 88.6 82.7 75.5 69.5 54.7 80.2
GI-SIA-MI-FGSM 100.0a 96.4 94.9 90.9 85.2 80.1 65.6 87.6
a Represents the white-box attack setting.
able to explore a better global optimal direction even after better op-
timization. This phenomenon will be eliminated when combined with
the input transformation methods. Details are available in Section 4.3.
4.3. Attack with state-of-the-art
Further, we verify the performance of GI with both the optimization
and input transformation methods. We follow the experimental setup
CT in Lin et al. (2020) and then combine them with the gradient
optimization methods: MI-FGSM, NI-FGSM and VT respectively to test
the performance. It is crucial to note that the VT entails a non-negligible
time and space cost concerning attack performance. To ensure a fair
comparison, we test attack performance under both M(N)I-CT-FGSM
and VM(N)I-CT-FGSM. The final results are shown in Table 2. In
the M(N)I-CT-FGSM condition, our proposed method demonstrates a
notable enhancement in the attack success rate, achieving an average
improvement of 8.1%. Moreover, our approach achieves a comparable
attack performance to the previous state-of-the-art method VM(N)I-
CT-FGSM, all the while requiring less than one-tenth of the time
to execute. In particular, the final method, GI-M(N)I-VT-FGSM, can
achieve an average attack success rate of 88.2%∼95.0%, which ex-
ceeds the previous state-of-the-art method VM(N)I-CT-FGSM by 7.6%
in average.
In addition to the previously mentioned baselines, there still exits
several popular state-of-the-art methods for enhancing transferabil-
ity. Wang et al. (2023) devise the Structure Invariant Attack (SIA),
employing various data augmentation techniques to enhance transfer-
ability. Long et al. (2022) propose the use of Spectrum Simulation
Attack (SSA) in the frequency domain space to improve attack per-
formance. Admix (Wang et al., 2021) obtains better gradients for the
original image mixed with other images by data enhancement to im-
prove the transferability. EMI (Wang, Lin et al., 2021) is looking ahead
with the guidance of local gradient knowledge to get a better attack
direction. PI-FGSM (Gao et al., 2020) considers projecting the clipped
gradient knowledge to make full use of the gradient knowledge to im-
prove attack performance. We also incorporate our method into these
state-of-the-art methods to test the performance and the results are
shown in Table 3. For EMI, we utilize the official source code provided
without the integration of CT. Indeed, in all instances, our approach
exhibits a substantial improvement over the existing performance.
Aside from evaluating existing model structures, our experimen-
tation also encompasses popular model frameworks like ViT, DeiT,
Mixer-mlp, and Swin-b, along with several adversarial-trained models.
For details of the experimental outcomes, please refer to Table 4.
4.4. Attack with ensemble models
The preceding two subsections have effectively demonstrated the
generality and high performance of our approach within the single-
source white-box model setting. Liu et al. (2017) have shown that
the adversarial examples generated with the ensemble model are more
transferable. We proceed to verify the performance of our approach
under the ensemble attack scenario. The results of this evaluation are
presented in Table 5. The results indicate that our method yields a
significant improvement in the effectiveness of the black-box attack
while also enhancing the performance of the white-box attack to some
extent under both CT and VT conditions. It is noteworthy that with the
ensemble model method, our attack success rate reaches over 98.6% on
average, which means that we can basically achieve the performance
of white-box attack. Furthermore, under the white-box attack setting,
the attack success rate can reach 100% in most circumstances.
4.5. Evaluation on advanced defense methods
To further investigate the performance of our approach under ad-
vanced defense methods, we selected several official baselines from
the NIPS 2017 competition (Kurakin et al., 2018) for testing, such as
HGD (Liao et al., 2018), R&P (Xie et al., 2018), NIPS-r3, along with sev-
eral classical methods for adversarial defense, such as JPEG (Guo et al.,
2018), FD (Liu et al., 2019), ComDefend (Jia et al., 2019), NRP (Naseer
et al., 2020), RS (Cohen et al., 2019), Bit-Red (Xu et al., 2018), to
further test the performance of attacks under defense conditions. Here
we test the attack performance with the integrated model and the single
model (Inc-v3) respectively. The attack results for the integrated model
are shown in Table 6.
The results are impressive in that our attack method achieves an
average attack success rate of 91.6%∼95.4%, outperforming the previ-
ous VM(N)I-CT-FGSM method by 6.4%∼9.0%, which also indicates the
vulnerability and fragility of the existing defense methods.
4.6. Attack with video models
To verify the generality of our method, we further validate the
experimental performance in video recognition attacks. Following the
experimental setup of Wei, Chen, Wu, and Jiang (2022), we choose
UCF-101 (Soomro, Zamir, & Shah, 2012) for the dataset, NL (Wang,
Girshick, Gupta and He, 2018), SlowFast (Feichtenhofer, Fan, Malik, &
He, 2019) and TPN (Yang, Xu, Shi, Dai, & Zhou, 2020) for the video
recognition models, and Resnet-50 and Resnet-101 are chosen as the
backbone for each network, respectively.
We conduct experiments under TT (Wei et al., 2022), a pow-
erful baseline for transfer attacks against video recognition models,
FGSM (Goodfellow et al., 2015), and the proposed method (GI) in
this section, respectively. Following the standard experimental setup
of Wei et al. (2022), we set the number of iterations 𝑇 = 1 and the
maximum perturbation 𝜖 = 16. The experimental results are shown
in Table 7, which shows that the proposed method in this section
is also extremely effective in attacking the video recognition model,
and can improve the success rate of the transfer attack by more than
15% on average. Overall, this section confirms the effectiveness of the
Expert Systems With Applications 255 (2024) 124757
7
J. Wang et al.
Table 4
Attack success rates (%) under different model architectures. The adversarial examples are crafted by the ensemble of Inc-v3, Inc-v4, IncRes-v2,
Res-101 models.
Attack ViT Swin-b Mixer-mlp DeiT Resnet-101𝑎𝑑𝑣 Swin-b𝑎𝑑𝑣 Avg
MI-CT-FGSM 72.0 83.4 82.9 81.8 25.7 20.6 61.1
GI-MI-CT-FGSM 81.9 90.1 92.1 91.0 28.6 21.8 67.6
VMI-CT-FGSM 76.6 85.6 86.8 84.7 28.4 22.7 64.1
GI-VMI-CT-FGSM 87.2 92.3 94.0 94.2 30.9 25.2 70.6
Table 5
Attack success rates (%) of seven models using both optimization methods and input transformation methods. The adversarial examples are
crafted by the ensemble of Inc-v3, Inc-v4, IncRes-v2, Res-101 models.
Attack Inc-v3 Inc-v4 Inc-Res-v2 Res-101 Inc-v3𝑒𝑛𝑠3 Inc-v3𝑒𝑛𝑠4 IncRes-v2𝑒𝑛𝑠 Avg.
MI-CT-FGSM 99.4a 99.0a 97.6a 99.7a 91.3 90.1 86.6 94.8
GI-MI-CT-FGSM 100.0a 99.9a 99.8a 100.0a 98.0 97.2 95.0 98.6
NI-CT-FGSM 100.0a 100.0a 99.8a 100.0a 91.8 89.1 84.5 95.0
GI-NI-CT-FGSM 100.0a 99.9a 100.0a 100.0a 98.2 97.4 95.4 98.7
VMI-CT-FGSM 99.7a 99.1a 98.6a 100.0a 93.2 92.3 90.4 96.2
GI-VMI-CT-FGSM 100.0a 100.0a 100.0a 100.0a 98.9 98.6 97.4 99.3
VNI-CT-FGSM 99.7a 99.6a 99.2a 99.9a 94.9 93.8 92.0 97.0
GI-VNI-CT-FGSM 100.0a 100.0a 100.0a 100.0a 98.9 98.5 97.6 99.3
a Indicates the white box attack setting.
Table 6
Attack success rates (%) of nine advanced defense methods using both optimization methods and transformation methods. The adversarial
examples are crafted by the ensemble of Inc-v3, Inc-v4, IncRes-v2, Res-101 models.
Attack HGD R&P NIPS-r3 JPEG FD ComDefend NRP RS Bit-Red Avg.
MI-CT-FGSM 90.8 88.1 87.6 92.1 88.5 90.4 76.4 69.3 76.4 84.4
GI-MI-CT-FGSM 97.0 95.2 95.8 98.2 95.7 98.1 83.1 78.7 84.3 91.8
NI-CT-FGSM 90.7 86.6 86.5 92.8 89.7 91.3 69.8 64.2 72.2 82.6
GI-NI-CT-FGSM 97.6 95.7 95.9 98.3 95.9 97.3 81.4 78.8 83.8 91.6
VMI-CT-FGSM 92.8 90.4 89.9 93.4 91.2 92.2 83.3 76.9 80.4 87.8
GI-VMI-CT-FGSM 98.5 97.7 97.4 99.0 96.6 98.3 90.3 86.8 89.9 94.9
VNI-CT-FGSM 94.1 92.4 91.6 95.1 92.2 92.3 84.5 77.4 81.4 89.0
GI-VNI-CT-FGSM 98.9 98.1 98.0 99.1 97.8 98.2 90.8 87.2 90.5 95.4
Table 7
Attack success rates (%) under video models. The adversarial examples are crafted by NL-Res101, SlowFast-Res101, TPN-Res101 models
respectively.
Model Attack NL-Res101 NL-Res50 SlowFast-Res101 SlowFast-Res50 TPN-Res101 TPN-Res50 Avg.
NL-Res101
FGSM 77.2a 84.2 37.6 46.5 13.9 21.8 46.9
GI-FGSM 100.0a 91.3 34.6 49.3 15.8 18.8 51.6
TT 72.3a 72.3 49.5 57.4 30.7 44.5 54.5
GI-TT-FGSM 99.0a 87.8 61.3 69.3 43.3 57.9 69.7
SlowFast-Res101
FGSM 42.6 58.4 79.2a 63.4 28.7 38.6 51.8
GI-FGSM 41.5 57.6 99.0a 81.9 29.7 39.6 58.2
TT 58.4 65.3 71.3a 58.4 29.7 41.6 54.1
GI-TT-FGSM 77.4 82.1 98.0a 81.1 40.5 60.4 73.3
TPN-Res101
FGSM 57.4 67.3 49.5 46.5 36.6a 47.5 50.8
GI-FGSM 68.7 76.4 45.5 50.8 88.1a 59.6 64.8
TT 55.5 65.3 47.5 47.5 46.5a 52.5 52.5
GI-TT-FGSM 68.3 79.8 52.4 53.4 96.0a 67.3 69.5
a Indicates the white box attack setting.
proposed method in video recognition attacks, and also fully illustrates
the generalization and effectiveness of the proposed method in attacks
in different domains.
4.7. Ablation study
In this section, we conduct a series of ablation experiments on the
hyperparameters. We consider Inc-v3 to generate adversarial exam-
ples under the CT method and transfer them to all models, and then
do separate ablation experiments on pre-convergences as well as the
search amplification factor. All experimental hyperparameters of the
other methods are kept constant.
Pre-convergence Iterations 𝑃 . Given the sequential necessity of
both pre-convergence and global search, we first explore the effect of
pre-convergence rounds 𝑃 on the attack results. As the experimental
results in Figs. 5(a), 5(b) demonstrate, we can find that just one step
of pre-convergence yields a certain performance improvement that in-
creases gradually with incremental 𝑃 until it stabilizes. This is a strong
indication that there is gradient elimination in the unpreconverged
gradient, and that pre-convergence suppresses this phenomenon, thus
improving attack performance. Finally, we choose 𝑃 = 5 to balance the
success rate of the attack with the time taken by the attack.
Global Search Factor 𝑆. After determining the number of pre-
convergence iterations, we further investigate the effect of the global
search factor at 𝑃 = 5, the results are shown in Fig. 5(c). It can be seen
Expert Systems With Applications 255 (2024) 124757
8
J. Wang et al.
Fig. 5. Ablation experiments on pre-convergence and global search factors. (a) and (b) represent attack success rate for six black box models using different pre-convergence
iterations. (c) represents the average attack success rate of six models with different global search factors.
Table 8
Attack success rate (%) of MI-CT-FGSM and the combination with our method. Here the MI-CT-FGSM employs the same 𝑃 + 𝑇 attack iterations
to guarantee the same attack time as the our GI-MI-CT-FGSM. Adversarial examples are generated by Inc-v3.
Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3𝑒𝑛𝑠3 Inc-v3𝑒𝑛𝑠4 IncRes-v2𝑒𝑛𝑠 Avg-
MI-CT-FGSM 99.3* 85.8 84.1 87.5 48.0 43.5 28.1 68.1
GI-MI-CT-FGSM 99.4* 93.4 91.8 87.6 74.9 68.8 53.5 81.3
that the attack performance improves significantly with the increase of
the amplification factor and gradually stabilizes, which illustrates that
the global search helps the momentum to find a better global optimal
solution. In the end, we choose 𝑆 = 10.
For the sake of ensuring a fair comparison, we evaluate our method
against a baseline that employs a strategy of employing a large step size
during the initial 𝑃 steps and subsequently transitioning to a smaller
step size for the subsequent 𝑇 steps. The results are shown in Table 8.
It can be seen that without our momentum initialization, even with
a guaranteed higher number of iteration rounds, the attack success
rate can only reach 68.1%, while corresponding to our method we can
achieve an attack success rate of 81.3%. The absence of performance
improvement when simply adding extra iteration rounds further high-
lights the significance of momentum initialization. We posit that the
direct attack approach fails due to two main reasons. Firstly, the usage
of an excessively large step size results in overfitting of the attack,
as elaborated in detail in Fig. 2(a). Secondly, the issue of gradient
elimination remains unresolved, trapping the attack in a locally optimal
solution due to the unconverged direction of the attack.
```

<!-- pdf-extraction:end -->
