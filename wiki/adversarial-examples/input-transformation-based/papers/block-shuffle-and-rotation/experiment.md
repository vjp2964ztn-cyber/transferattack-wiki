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
  at: '2026-12-06T11:15:39+00:00'
paper_title: Boosting Adversarial Transferability by Block Shuffle and Rotation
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
In this section, we conduct empirical evaluations on Ima-
geNet dataset to evaluate the effectiveness of BSR.
4.1. Experimental Setup
Dataset. We evaluate our proposed BSR on 1000 images
belonging to 1000 categories from the validation set of Im-
ageNet dataset [24].
Models. We adopt four popular models, i.e., Inception-
v3 (Inc-v3) [35], Inception-v4 (Inc-v4), Inception-Resnet-
v3 (IncRes-v3) [36], Resnet-v2-101 (Res-101) [12],
and three ensemble adversarially trained models, i.e.,
Inc-v3ens3, Inc-v3ens4, IncRes-v2ens2 [37] as victim mod-
els to evaluate the transferability. To further verify the ef-
fectiveness of BSR, we utilize several advanced defense
methods, including HGD [17], R&P [50], NIPS-r31, Bit-
RD [53], JPEG [10], FD [20], RS [2] and NRP [23].
Baselines. To verify the effectiveness of BSR, we choose
five competitive input transformation based attacks as our
baselines, i.e. DIM [51], TIM [4], SIM [18], Admix [42]
and PAM[55]. For fairness, all the input transformations
are integrated into MI-FGSM [3].
Parameters Settings. We set the maximum perturbation
ϵ = 16, number of iteration T = 10, step size α = ϵ/T and
the decay factor µ = 1 for MI-FGSM [3]. DIM [51] adopts
the transformation probability of 0.5. TIM [4] utilizes a
kernel size of 7 × 7. The number of copies of SIM [18] and
Admix [42] is 5. Admix admixes 3 images with the strength
of 0.2. The number of scale for PAM [55] is 4, and the
number of augmented path is 3 . Our BSR splits the image
into 2 × 2 blocks with the maximum rotation angle τ =
24◦ and calculates the gradients on N = 20 transformed
images.
4.2. Evaluation on Single Model
We first evaluate the attack performance on various input
transformation based attacks, i.e., DIM TIM, SIM, Admix,
PAM, and our proposed BSR. We craft the adversaries on
the four standard trained models and test them on seven
models. The attack success rates, i.e., the misclassification
rates of the victim model on the adversarial examples, are
summarized in Tab. 1. Each column denotes the model to be
attacked and each row indicates that the attacker generates
the adversarial examples on the corresponding models.
It can be observed that for DIM and TIM, DIM exhibits
superior performance on standard trained models while
TIM exhibits better transferability on adversarially trained
models. SIM, as a special case of Admix, can achieve bet-
ter performance than DIM and TIM, while Admix shows
the best performance on standardly trained model among
the four baselines and PAM exhibits better transferability
on adversarially trained model. In contrast, our proposed
BSR, surpasses existing input transformation based attacks
while maintaining comparable performance in white-box
attacks. Remarkably, on standard trained models, BSR at-
tains an average attack success rate of 93.8%, exhibiting a
substantial improvement over Admix by a clear margin of
at least 6.5%. Similarly, on adversarially trained models,
BSR achieves an average attack success rate of 56.2%, out-
performing PAM by a significant margin of 11.0%. These
exceptional findings substantiate the superiority of BSR in
generating transferable adversarial examples, thereby high-
lighting the importance of maintaining attention heatmap
consistency across different models as a means to enhance
transferability.
1https://github.com/anlthms/nips-2017/tree/master/mmd
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
Inc-v3
DIM 98.6* 64.4 60.2 53.5 18.8 18.4 9.5
TIM 100.0* 49.3 43.9 40.2 24.6 21.7 13.4
SIM 100.0* 69.5 68.5 63.5 32.3 31.0 17.4
Admix 100.0* 82.2 81.1 73.8 38.7 37.9 19.8
PAM 100.0* 76.4 75.5 69.6 39.0 38.8 20.0
BSR 100.0* 96.2 94.7 90.5 55.0 51.6 29.3
Inc-v4
DIM 72.0 97.6* 63.8 57.2 22.6 21.1 11.7
TIM 59.1 99.7* 49.0 41.9 26.8 22.9 16.6
SIM 80.4 99.7* 73.4 69.4 48.6 45.2 29.6
Admix 89.0 99.9* 85.3 79.0 55.5 51.7 32.3
PAM 86.7 99.9* 81.6 75.9 55.4 50.5 33.2
BSR 96.1 99.9* 93.4 88.4 57.6 52.1 34.3
IncRes-v2
DIM 70.3 64.7 93.1* 58.0 30.4 23.5 16.9
TIM 62.2 55.6 97.4* 50.3 32.4 27.5 22.6
SIM 85.9 80.0 98.7* 76.1 56.2 49.1 42.5
Admix 90.8 86.3 99.2* 82.2 63.6 56.6 49.4
PAM 88.6 86.3 99.4* 81.6 66.0 58.3 51.0
BSR 94.6 93.8 98.5* 90.7 71.4 63.1 51.0
Res-101
DIM 76.0 68.4 70.3 98.0* 34.7 31.8 19.6
TIM 59.9 52.2 51.9 99.2* 34.4 31.2 23.7
SIM 74.1 69.6 69.1 99.7* 42.8 39.6 25.7
Admix 84.5 80.2 80.7 99.9* 51.6 44.7 29.9
PAM 77.4 73.9 75.7 99.9* 51.2 46.3 32.2
BSR 97.1 96.6 96.6 99.7* 78.7 74.7 55.6
Table 1. Attack success rates (%) on seven models under single model setting with various single input transformations. The adversaries
are crafted on Inc-v3, Inc-v4, IncRes-v2 and Res-101 respectively. * indicates white-box attacks.
Attack Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
BSR-DIM 98.3↑31.9 94.8↑34.6 90.1↑36.6 57.8↑39.0 54.5↑36.1 32.3↑22.8
BSR-TIM 94.7↑45.4 92.5↑48.6 87.0↑47.0 71.3↑46.7 68.4↑46.7 47.9↑34.5
BSR-SIM 99.4↑29.9 98.4↑29.9 97.8↑34.3 84.3↑52.0 81.4↑50.4 59.2↑41.8
BSR-Admix 98.9↑16.7 98.8↑17.7 98.2↑24.4 89.1↑50.4 86.9↑49.5 68.0↑48.2
BSR-PAM 98.5↑22.1 97.3↑21.8 96.9↑27.3 79.4↑40.4 75.3↑36.5 50.5↑30.5
Admix-TI-DIM 90.4 87.3 83.7 72.4 68.4 53.4
PAM-TI-DIM 89.3 85.5 80.7 73.6 69.1 52.1
BSR-TI-DIM 95.2 92.9 87.9 74.2 70.7 50.0
BSR-SI-TI-DIM 98.5 97.1 95.4 90.6 90.0 75.1
Table 2. Attack success rates (%) on seven models under single model setting with various input transformations combined with BSR. The
adversaries are crafted on Inc-v3. ↑ indicates the increase of attack success rate when combined with BSR.
4.3. Evaluation on Combined Input Transformation
Previous works [42] have shown that a good input trans-
formation based attack should not only exhibit better trans-
ferability, but also be compatible with other input trans-
formations to generate more transferable adversarial exam-
ples. Following the evaluation setting of Admix, we com-
bine our BSR with various input transformations, denoted
BSR-DIM, BSR-TIM, BSR-SIM, BSR-Admix and BSR-
PAM. Here we also combine BSR with multiple input trans-
formations, denoted as BSR-TI-DIM and BSR-SI-TI-DIM
to compare Admix-TI-DIM and PAM-TI-DIM.
Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
DIM 99.0* 97.1* 93.4* 99.7* 57.6 51.5 35.9
TIM 99.8* 97.4* 94.7* 99.8* 61.6 55.5 45.6
SIM 99.9* 99.1* 98.5* 100.0* 78.4 75.2 60.6
Admix 100.0* 99.6* 99.0* 100.0* 85.1 80.9 67.8
PAM 99.9* 99.7* 99.4* 100.0* 86.1 81.6 69.1
BSR 100.0* 99.9* 99.9* 99.9* 92.4 89.0 77.2
Admix-TI-DIM 99.6* 98.8* 98.2* 99.8* 93.1 92.4 89.4
PAM-TI-DIM 99.8* 99.8* 99.2* 99.8* 95.8 95.2 93.0
BSR–TI-DIM 99.8* 99.8* 99.7* 99.8* 96.1 95.1 90.8
BSR-SI-TI-DIM 99.9* 99.9* 99.9* 99.8* 99.1 99.1 97.0
Table 3. Attack success rates (%) on seven models under ensemble model setting with various input transformations. The adversaries are
crafted on Inc-v3, Inc-v4, IncRes-v2 and Res-101 model. * indicates white-box attacks.
Method HGD R&P NIPS-r3 Bit-RD JPEG FD RS NRP Average
Admix-TI-DIM 92.8 93.5 94.5 82.4 97.6 90.9 72.6 80.4 88.1
PAM-TI-DIM 95.4 95.3 96.4 85.9 98.4 93.4 74.0 83.8 91.6
BSR-TI-DIM 97.1 98.0 97.9 84.9 98.8 93.2 69.1 73.6 89.1
BSR-SI-TI-DIM 98.5 99.1 99.4 91.4 99.2 97.1 83.9 84.2 94.1
Table 4. Attack success rates (%) of eight defense methods by Admix, SSA and BSR input transformations. The adversaries are crafted on
Inc-v3, Inc-v4, IncRes-v2 and Res-101 synchronously.
We report the attack success rates of the adversarial ex-
amples generated on Inc-v3 in Tab. 2 and the results for
other models in Appendix. Our BSR significantly improves
the transferability of these input transformation based at-
tacks. In general, BSR can improve the attack success rate
with a range from 16.7% to 52.0%. In particular, when
combining these input transformation with BSR, the attack
performance on adversarially trained models are signifi-
cantly improved by a margin of 22.8% ∼ 52.0%. Although
Admix-TI-DIM demonstrates the best performance among
combined methods, our proposed BSR-TI-DIM surpasses
Admix-TI-DIM with a clear margin of 2.6% on average at-
tack success rates. Notably, when BSR is combined with
SI-DI-TIM, it further enhances transferability by a margin
ranging from 8.1% to 31.6%. This further supports the high
effectiveness of BSR and shows its excellent compatibility
with other input transformation based attacks.
4.4. Evaluation on Ensemble Model
Liu et al. [19] first propose ensemble attack to boost the
transferability by synchronously attacking several models.
To evaluate the compatibility of the proposed BSR with
ensemble attack, we generate the adversarial examples on
four standard trained models and test them on adversari-
ally trained models following the setting in MI-FGSM [3].
We evaluate the attack performance of single input trans-
formation as well as BSR combined with the existing input
transformations, respectively.
As shown in Tab. 3, under ensemble model setting, PAM
showcases superior white-box attack capabilities, surpass-
ing other baselines significantly with a margin of at least
0.7% for adversarially trained models. In contrast, BSR
consistently outperforms PAM on these models by a mar-
gin of 6.3% to 8.1%, and maintains comparable white-box
attack performance with Admix. Although PAM-TI-DIM
can achieve at least 93.0% attack success rate on adversari-
ally trained models. Notably, BSR-SI-TI-DIM achieves av-
erage attack success rate of 98.4% on adversarially trained
models, surpassing PAM-TI-DIM with a margin of at least
3.1%. Such remarkable attack performance validates the
remarkable effectiveness of BSR for improving the trans-
ferability and poses a huge threat to security-critical appli-
cations once again.
4.5. Evaluation on Defense Method
To thoroughly evaluate the effectiveness of our proposed
method, we assess the attack performance of BSR against
several defense mechanisms, including HGD, R&P, NIPS-
r3, Bit-RD, JPEG, FD, RS and NRP. From previous exper-
iments, combined input transformations with ensemble at-
tack exhibit the best attack performance. Here we adopt
the adversarial examples generated by PAM-TI-DIM, BSR-
,QFY ,QF5HVY 5HV,QFYBens3 ,QFYBens4,QF5 HVYens





$WWDFN6XFFHVV5DWHV


0,)*60
%6
%5
%65
Figure 3. Attack success rates (%) of
various models on the adversarial exam-
ples generated by MI-FGSM, BS, BR and
BSR, respectively.
    
1XPEHURI%ORFNV




$WWDFN6XFFHVV5DWHV


         
1XPEHURI&RSLHV




$WWDFN6XFFHVV5DWHV


   
0D[LPXP$QJOHV




$WWDFN6XFFHVV5DWHV


  




,QFY ,QFY ,QF5HVY 5HV ,QFYens ,QFYens4 ,QF5 HVYens
Figure 4. Attack successful rates (%) of various models on the adversarial examples generated
by BSR with various numbers of blocks, number of transformed images and range of the rotation
angles. The adversarial examples are crafted on Inc-v3 model and tested on the other six models
under the black-box setting.
TI-DIM and BSR-SI-TI-DIM under the ensemble setting to
attack these defense approaches.
As shown in Tab. 4, BSR-SI-TI-DIM achieves the aver-
age attack success rate of 94.1%, which outperforms PAM-
TI-DIM by an average margin of 2.5%. Notably, even on
the certified defense RS and powerful denoiser NRP, BSR-
SI-TI-DIM achieve the attack success rate of 83.9% and
84.2%, which outperforms PAM-TI-DIM with a clear mar-
gin of 9.9% and 0.4%, respectively. Such excellent attack
performance further shows the superiority of BSR and re-
veals the inefficiency of existing defenses.
4.6. Ablation Study
To further gain insight into the performance improvement
of BSR, we conduct ablation and hyper-parameter studies
by generating the adversarial examples on Inc-v3 and eval-
uating them on the other six models.
On the effectiveness of shuffle and rotation. After
splitting the image into several blocks, we shuffle the image
blocks and rotate each block. To explore the effectiveness
of shuffle and rotation, we conduct two additional attacks,
i.e., block shuffle (BS) and block rotation (BR). As shown
in Fig. 3, BS and BR can achieve better transferability than
MI-FGSM, supporting our proposition that optimizing the
adversarial perturbation on the input image with different
attention heatmaps can eliminate the variance among atten-
tion heatmaps to boost the transferability. By combining
BS and BR, BSR exhibits the best transferability, showing
its rationality and high effectiveness in crafting transferable
adversarial examples.
On the number of blocks n. As shown in Fig. 4, when
n = 1, BSR only rotates the raw image, which cannot bring
disruption on the attention heatmaps, showing the poorest
transferability. When n > 3, increasing n results in too
much variance that cannot be effectively eliminated, de-
creasing the transferability. Hence, a suitable magnitude
of disruption on the raw image is significant to improve the
transferability and we set n = 2 in our experiments.
On the number of transformed images N . Since BSR
introduces variance when breaking the intrinsic relation,
we adopt the average gradient on N transformed images
to eliminate such variance. As shown in Fig. 4, when
N = 5, BSR can already achieve better transferability than
MI-FGSM, showing its high efficiency and effectiveness.
When we increase N , the attack performance would be fur-
ther improved and be stable when N > 20. Hence, we set
N = 20 in our experiments.
On the range of rotation angles τ . We randomly ro-
tate the image blocks with the angle −τ ≤ β ≤ τ , which
also affects the magnitude of disruption on the image. As
shown in Fig. 4, we conduct the experiments from τ = 6◦
to τ = 180◦. When τ is smaller than 24◦, increasing τ
results in more disruption on the image so as to achieve bet-
ter transferability. If we continue to increase τ , the rotation
will introduce too much disruption, which decays the per-
formance. Hence, we set τ = 24◦ in our experiments.
```

<!-- pdf-extraction:end -->
