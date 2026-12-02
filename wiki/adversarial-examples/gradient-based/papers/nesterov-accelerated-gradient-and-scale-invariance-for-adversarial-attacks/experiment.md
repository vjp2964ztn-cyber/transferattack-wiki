---
type: Gradient-based
title: Experiment
description: 查阅 ImageNet 评估设置、图 1–2 与表 1–4，包括 §4.6 的 NI-FGSM 与 MI-FGSM 迭代对照。
status: draft
coverage: partial
tags:
- paper
generated:
  by: process:codex
  at: '2026-12-02T14:46:11+00:00'
paper_title: Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1908.06281v5
  title: Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks
related:
- method.md
- acknowledge.md
- /adversarial-examples/thoughts/problems/P-0003-ni-fgsm-paper-parameters.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
4 EXPERIMENTAL RESULTS
In this section, we provide experimental evidence on the advantage of the proposed methods. We
ﬁrst provide experimental setup, followed by the exploration of the scale-invariance property for
deep learning models. We then compare the results of the proposed methods with baseline methods
in Section 4.3 and 4.4 on both normally trained models and adversarially trained models. Beyond
the defense models based on adversarial training, we also quantify the effectiveness of the proposed
methods on other advanced defense in Section 4.5. Additional discussions, the comparison between
NI-FGSM and MI-FGSM and the comparison with classic attacks, are in Section 4.6. Code is
available at https://github.com/JHL-HUST/SI-NI-FGSM.
5
Published as a conference paper at ICLR 2020
Algorithm 1 SI-NI-FGSM
Input: A clean example x with ground-truth label ytrue; a classiﬁer f with loss function J;
Input: Perturbation size ϵ; maximum iterations T ; number of scale copies m and decay factor µ.
Output: An adversarial example xadv
1: α = ϵ/T
2: g0 = 0; xadv 0 = x
3: for t = 0 to T − 1 do
4: g = 0
5: Get xnes t by Eq.(6) ⊿ make a jump in the direction of previous accumulated gradients
6: for i = 0 to m− 1 do ⊿ sum the gradients over the scale copies of the input image
7: Get the gradients by ∇xJ(Si(xnes t ),ytrue)
8: Sum the gradients as g = g + ∇xJ(Si(xnes t ),ytrue)
9: Get average gradients as g = 1 m ·g
10: Update gt+1 by gt+1 = µ·gt + g ‖g‖1
11: Update xadv t+1 by Eq.(8)
12: return xadv = xadv T
4.1 EXPERIMENTAL SETUP
Dataset. We randomly choose 1000 images belonging to the 1000 categories from ILSVRC 2012
validation set, which are almost correctly classiﬁed by all the testing models.
Models. For normally trained models, we consider Inception-v3 (Inc-v3) (Szegedy et al., 2016),
Inception-v4 (Inc-v4), Inception-Resnet-v2 (IncRes-v2) (Szegedy et al., 2017) and Resnet-v2-101
(Res-101) (He et al., 2016). For adversarially trained models, we consider Inc-v3ens3, Inc-v3ens4
and IncRes-v2ens (Tramr et al., 2018).
Additionally, we include other advanced defense models: high-level representation guided denoiser
(HGD) (Liao et al., 2018), random resizing and padding (R&P) (Xie et al., 2018), NIPS-r31, feature
distillation (FD) (Liu et al., 2019), purifying perturbations via image compression model (Comde-
fend) (Jia et al., 2019) and randomized smoothing (RS) (Cohen et al., 2019).
Baselines. We integrate our methods with DIM (Xie et al., 2019), TIM, and TI-DIM (Dong et al.,
2019), to show the performance improvement of SI-NI-FGSM over these baselines. Denote our
SI-NI-FGSM integrated with other attacks as SI-NI-DIM, SI-NI-TIM, and SI-NI-TIM-DIM, respec-
tively.
Hyper-parameters. For the hyper-parameters, we follow the settings in (Dong et al., 2018) with
the maximum perturbation as ϵ = 16, number of iteration T = 16, and step size α = 1.6. For
MI-FGSM, we adopt the default decay factor µ = 1.0. For DIM, the transformation probability is
set to 0.5. For TIM, we adopt the Gaussian kernel and the size of the kernel is set to 7 × 7. For our
SI-NI-FGSM, the number of scale copies is set to m = 5.
4.2 SCALE-INVARIANT PROPERTY
To validate the scale-invariant property of deep neural networks, we randomly choose 1,000 original
images from ImageNet dataset and keep the scale size in the range of [0.1, 2.0] with a step size 0.1.
Then we feed the scaled images into the testing models, including Inc-v3, Inc-v4, IncRes-2, and
Res-101, to get the average loss over 1,000 images.
As shown in Figure 1, we can easily observe that the loss curves are smooth and stable when the
scale size is in range [0.1, 1.3]. That is, the loss values are very similar for the original and scaled
images. So we assume that the scale-invariant property of deep models is held within [0.1, 1.3],
and we leverage the scale-invariant property to optimize the adversarial perturbations over the scale
copies of the input images.
1https://github.com/anlthms/nips-2017/tree/master/mmd
6
Published as a conference paper at ICLR 2020
0 0.5 1 1.5 2
0.2
0.4
0.6
Scale Size
Average Loss Value
Inc-v3
Inc-v4
IncRes-v2
Res-101
Figure 1: The average losses for Inc-v3, Inc-v4, IncRes-v2 and Res-101 at each scale size. The
results are averaged over 1000 images.
4.3 ATTACKING A SINGLE MODEL
In this subsection, we integrate our SI-NI-FGSM with TIM, DIM and TI-DIM, respectively, and
compare the black-box attack success rates of our extensions with the baselines under single model
setting. As shown in Table 1, our extension methods consistently outperform the baseline attacks by
10% ∼ 35% under the black-box setting, and achieve nearly 100% success rates under the white-box
setting. It indicates that SI-NI-FGSM can serve as a powerful approach to improve the transferability
of adversarial examples.
4.4 ATTACKING AN ENSEMBLE OF MODELS
Following the work of (Liu et al., 2016), we consider to show the performance of our methods by
attacking multiple models simultaneously. Speciﬁcally, we attack an ensemble of normally trained
models (including Inc-v3, Inc-v4, IncRes-v2 and Res-101) with equal ensemble weights using TIM,
SI-NI-TIM, DIM, SI-NI-DIM, TI-DIM and SI-NI-TI-DIM, respectively.
As shown in Table 2, our methods improve the attack success rates across all experiments over the
baselines. In general, our methods consistently outperform the baseline attacks by 10% ∼ 30%
under the black-box setting. Especially, SI-NI-TI-DIM, the extension by combining SI-NI-FGSM
with TI-DIM, can fool the adversarially trained models with a high average success rate of 93.5%. It
indicates that these advanced adversarially trained models provide little robustness guarantee under
the black-box attack of SI-NI-TI-DIM.
4.5 ATTACKING OTHER ADVANCED DEFENSE MODELS
Besides normally trained models and adversarially trained models, we consider to quantify the ef-
fectiveness of our methods on other advanced defenses, including the top-3 defense solutions in the
NIPS competition (high-level representation guided denoiser (HGD, rank-1) (Liao et al., 2018), ran-
dom resizing and padding (R&P, rank-2) (Xie et al., 2018) and the rank-3 submission (NIPS-r3), and
three recently proposed defense methods (feature distillation (FD) (Liu et al., 2019), purifying per-
turbations via image compression model (Comdefend) (Jia et al., 2019) and randomized smoothing
(RS) (Cohen et al., 2019)).
We compare our SI-NI-TI-DIM with MI-FGSM (Dong et al., 2018), which is the top-1 attack solu-
tion in the NIPS 2017 competition, and TI-DIM (Dong et al., 2019), which is state-of-the-art attack.
We ﬁrst generate adversarial examples on the ensemble models, including Inc-v3, Inc-v4, IncRes-
v2, and Res-101 by using MI-FGSM, TI-DIM, and SI-NI-TI-DIM, respectively. Then, we evaluate
the adversarial examples by attacking these defenses.
As shown in Table 3, our method SI-NI-TI-DIM achieves an average attack success rate of 90.3%,
surpassing state-of-the-art attacks by a large margin of 14.7%. By solely depending on the trans-
7
Published as a conference paper at ICLR 2020
Table 1: Attack success rates (%) of adversarial attacks against seven models under single-
model setting. The adversarial examples are crafted on Inc-v3, Inc-v4, IncRes-v2, and Res-101
respectively. * indicates the white-box attacks.
(a) Comparison of TIM and the SI-NI-TIM extension.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
Inc-v3 TIM 100.0* 47.8 42.8 39.5 24.0 21.4 12.9 SI-NI-TIM (Ours) 100.0* 77.2 75.8 66.5 51.8 45.9 33.5
Inc-v4 TIM 58.5 99.6* 47.5 43.2 25.7 23.3 17.3 SI-NI-TIM (Ours) 83.5 100.0* 76.6 68.9 57.8 54.3 42.9
IncRes-v2 TIM 62.0 56.2 97.5* 51.3 32.8 27.9 21.9 SI-NI-TIM (Ours) 86.4 83.2 99.5* 77.2 66.1 60.2 57.1
Res-101 TIM 59.0 53.6 51.8 99.3* 36.8 32.2 23.5 SI-NI-TIM (Ours) 78.3 74.1 73.0 99.8* 58.9 53.9 43.1
(b) Comparison of DIM and the SI-NI-DIM extension.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
Inc-v3 DIM 98.7* 67.7 62.9 54.0 20.5 18.4 9.7 SI-NI-DIM (Ours) 99.6* 84.7 81.7 75.4 36.9 34.6 20.2
Inc-v4 DIM 70.7 98.0* 63.2 55.9 21.9 22.3 11.9 SI-NI-DIM (Ours) 89.7 99.3* 84.5 78.5 47.6 45.0 28.9
IncRes-v2 DIM 69.1 63.9 93.6* 57.4 29.4 24.0 17.3 SI-NI-DIM (Ours) 89.7 86.4 99.1* 81.2 55.0 48.2 38.1
Res-101 DIM 75.9 70.0 71.0 98.3* 36.0 32.4 19.3 SI-NI-DIM (Ours) 88.7 84.2 84.4 99.3* 52.4 48.0 33.2
(c) Comparison of TI-DIM and the SI-NI-TI-DIM extension.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
Inc-v3 TI-DIM 98.5* 66.1 63.0 56.1 38.6 34.9 22.5 SI-NI-TI-DIM (Ours) 99.6* 85.5 80.9 75.7 61.5 56.9 40.7
Inc-v4 TI-DIM 72.5 97.8* 63.4 54.5 38.1 35.2 25.3 SI-NI-TI-DIM (Ours) 88.1 99.3* 83.7 77.0 65.0 63.1 49.4
IncRes-v2 TI-DIM 73.2 67.5 92.4* 61.3 46.4 40.2 35.8 SI-NI-TI-DIM (Ours) 89.6 87.0 99.1* 83.9 74.0 67.9 63.7
Res-101 TI-DIM 74.9 69.8 70.5 98.7* 52.6 49.1 37.8 SI-NI-TI-DIM (Ours) 86.4 82.6 84.6 99.0* 72.6 66.8 56.4
Table 2: Attack success rates (%) of adversarial attacks against seven models under multi-
model setting. * indicates the white-box models being attacked.
Attack Inc-v3* Inc-v4* IncRes-v2* Res-101* Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
TIM 99.9 99.3 99.3 99.8 71.6 67.0 53.2
SI-NI-TIM (Ours) 100.0 100.0 100.0 100.0 93.2 90.1 84.5
DIM 99.7 99.2 98.9 98.9 66.4 60.9 41.6
SI-NI-DIM (Ours) 100.0 100.0 100.0 99.9 88.2 85.1 69.7
TI-DIM 99.6 98.8 98.8 98.9 85.2 80.2 73.3
SI-NI-TI-DIM (Ours) 99.9 99.9 99.9 99.9 96.0 94.3 90.3
ferability of adversarial examples and attacking on the normally trained models, SI-NI-TI-DIM can
fool the adversarially trained models and other advanced defense mechanism, raising a new secu-
rity issue for the development of more robust deep learning models. Some adversarial examples
generated by SI-NI-TI-DIM are shown in Appendix B.
Table 3: Attack success rates (%) of adversarial attacks against the advanced defense methods.
Attack HGD R&P NIPS-r3 FD ComDefend RS Average
MI-FGSM 36.9 29.3 40.8 51.6 47.5 27.1 38.9
TI-DIM 84.8 75.3 80.7 83.5 79.1 50.3 75.6
SI-NI-TI-DIM (Ours) 96.1 91.3 94.4 95.4 93.3 71.4 90.3
8
Published as a conference paper at ICLR 2020
4.6 FURTHER ANALYSIS
NI-FGSM vs. MI-FGSM. We perform additional analysis for the difference between NI-FGSM
with MI-FGSM (Dong et al., 2018). The adversarial examples are crafted on Inc-v3 with various
number of iterations ranging from 4 to 16, and then transfer to attack Inc-v4 and IncRes-v2. As
shown in Figure 2, NI-FGSM yields higher attack success rates than MI-FGSM with the same num-
ber of iterations. In another view, NI-FGSM needs fewer number of iterations to gain the same
attack success rate of MI-FGSM. The results not only indicate that NI-FGSM has a better transfer-
ability, but also demonstrate that with the property of looking ahead, NI-FGSM can accelerate the
generation of adversarial examples.
(a) Inc-v3 model
 (b) Inc-v4 model
 (c) IncRes-v2 model
Figure 2: Attack success rates (%) of NI-FGSM and MI-FGSM on various number of itera-
tions. The adversarial examples are crafted on Inc-v3 model against (a) Inc-v3 model, (b) Inc-v4
model and (c) IncRes-v2 model.
Comparison with classic attacks. We consider to make addition comparison with classic attacks,
including FGSM (Goodfellow et al., 2014), I-FGSM (Kurakin et al., 2016), PGD (Madry et al.,
2018) and C&W (Carlini & Wagner, 2017). As shown in Table 4, our methods achieve 100% attack
success rate which is the same as C&W under the white-box setting, and signiﬁcantly outperform
other methods under the black-box setting.
Table 4: Attack success rates (%) of adversarial attacks against the models. The adversarial
examples are crafted on Inc-v3 using FGSM, I-FGSM, PGD, C&W, NI-FGSM, and SI-NI-FGSM.
* indicates the white-box model being attacked.
Attack Inc-v3* Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens Average
FGSM 67.1 26.7 25.0 24.4 10.5 10.0 4.5 24.0
I-FGSM 99.9 20.7 18.5 15.3 3.6 5.8 2.9 23.8
PGD 99.5 17.3 15.1 13.1 6.1 5.6 3.1 20.9
C&W 100.0 18.4 16.2 14.3 3.8 4.7 2.7 22.9
NI-FGSM (Ours) 100.0 52.6 51.4 41.0 12.9 12.8 6.4 39.6
SI-NI-FGSM (Ours) 100.0 76.0 73.3 67.6 31.6 30.0 17.4 56.6
```

## 原文图表

![algorithm-1.png · PDF 第 6 页](assets/algorithm-1.png)
![figure-1.png · PDF 第 7 页](assets/figure-1.png)
![table-1.png · PDF 第 8 页](assets/table-1.png)
![table-2.png · PDF 第 8 页](assets/table-2.png)
![table-3.png · PDF 第 8 页](assets/table-3.png)
![figure-2.png · PDF 第 9 页](assets/figure-2.png)
![table-4.png · PDF 第 9 页](assets/table-4.png)

<!-- pdf-extraction:end -->
