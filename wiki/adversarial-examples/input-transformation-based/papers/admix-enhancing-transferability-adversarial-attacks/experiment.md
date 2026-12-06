---
type: Input transformation-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Admix: Enhancing the Transferability of Adversarial Attacks'
section: experiment
resource: paper.pdf#page=4
sources:
- id: pdf
  resource: paper.pdf#page=4
  title: 原始 PDF
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=4)

<!-- pdf-extraction:start -->

## 原文

```text
4. Experiments
In this section, to validate the effectiveness of the pro-
posed approach, we conduct extensive empirical evalua-
tions on the standard ImageNet dataset [26].
4.1. Experimental Setup
Dataset. We evaluate the proposed method on 1,000 im-
ages pertaining to 1,000 categories that are randomly sam-
pled from the ILSVRC 2012 validation set [26] provided by
Lin et al. [18].
Baselines. We adopt three competitive input transforma-
tions as our baselines, i.e. DIM [38], TIM [5] and SIM [18]
and their combinations, denoted as SI-TIM, SI-DIM and SI-
TI-DIM, respectively. All the input transformations are in-
tegrated into MI-FGSM [4].
16161
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
Inc-v3
DIM 99.0* 64.3 60.9 53.2 19.9 18.3 9.3
TIM 100.0* 48.8 43.6 39.5 24.8 21.3 13.2
SIM 100.0* 69.4 67.3 62.7 32.5 30.7 17.3
Admix 100.0* 82.6 80.9 75.2 39.0 39.2 19.2
Inc-v4
DIM 72.9 97.4* 65.1 56.5 20.2 21.1 11.6
TIM 58.6 99.6* 46.5 42.3 26.2 23.4 17.2
SIM 80.6 99.6* 74.2 68.8 47.8 44.8 29.1
Admix 87.8 99.4* 83.2 78.0 55.9 50.4 33.7
IncRes-v2
DIM 70.1 63.4 93.5* 58.7 30.9 23.9 17.7
TIM 62.2 55.4 97.4* 50.5 32.8 27.6 23.3
SIM 84.7 81.1 99.0* 76.4 56.3 48.3 42.8
Admix 89.9 87.5 99.1* 81.9 64.2 56.7 50.0
Res-101
DIM 75.8 69.5 70.0 98.0* 35.7 31.6 19.9
TIM 59.3 52.1 51.8 99.3* 35.4 31.3 23.1
SIM 75.2 68.9 69.0 99.7* 43.7 38.5 26.3
Admix 85.4 80.8 79.6 99.7* 51.0 45.3 30.9
Table 2: Attack success rates (%) on seven models under single model setting with various single input transformations. The
adversaries are crafted on Inc-v3, Inc-v4, IncRes-v2 and Res-101 model respectively. * indicates white-box attacks.
Models. We study four popular normally trained mod-
els, i.e. Inception-v3 (Inc-v3) [30], Inception-v4 (Inc-v4),
Inception-Resnet-v3 (IncRes-v3) [29] and Resnet-v2-101
(Res-101) [9] and three ensemble adversarially trained
models, i.e. ens3-adv-Inception-v3 (Inc-v3ens3), ens4-
Inception-v3 (Inc-v3ens4), ens-adv-Inception-ResNet-v2
(IncRes-v2ens) [33]. In the following, we simply call the
last three models as adversarially trained models without
ambiguity. To further show the effectiveness of Admix, we
consider nine extra advanced defense models that are shown
to be robust against black-box attacks on ImageNet dataset,
namely HGD [17], R&P [37], NIPS-r31, Bit-Red [39],
FD [20], JPEG [8], RS [3], ARS [27] and NRP [23].
Attack setting. We follow the attack settings in [4] with
the maximum perturbation of ϵ = 16, number of iteration
T = 10, step size α = 1.6 and the decay factor for MI-
FGSM µ = 1.0. We adopt the Gaussian kernel with size
7 × 7 for TIM, the transformation probability p = 0.5 for
DIM, and the number of copies m = 5 for SIM. For a fair
comparison, we set m1 = 5 with γi = 1/2i as in SIM, and
randomly sample m2 = 3 images with η = 0.2 for Admix.
4.2. Evaluation on Single Input Transformation
We first evaluate the attack performance of various sin-
gle input transformations, namely DIM, TIM, SIM and the
proposed Admix attack. We craft adversaries on four nor-
mally trained networks respectively and test them on all the
seven considered models. The attack success rates, i.e. the
misclassification rates of the corresponding models with ad-
versaries as the inputs, are shown in Table 2. The models we
attack are on rows and the models we test are on columns.
1https://github.com/anlthms/nips-2017/tree/
master/mmd
We can see that TIM exhibits the weakest transferability
on normally trained models among four input transforma-
tions, but outperforms DIM on adversarially trained mod-
els. SIM achieves better transferability than DIM and TIM
on both normally trained models and adversarially trained
models. Compared with the three competitive baselines,
Admix achieves much better transferability on all the mod-
els and maintains high attack success rates under white-box
setting. For instance, both Admix and SIM achieve the at-
tack success rates of 100% for white-box attack on Inc-v3
model, however for black-box attack, Admix achieves the
attack success rates of 82.6% on Inc-v4 model and 39.0%
on Inc-v3ens3 model while the powerful baseline SIM only
achieves 69.4% on Inc-v4 and 30.7% on Inc-v3ens3.
4.3. Evaluation on Combined Input Transformation
Lin et al. [18] show that combining SIM with TIM and
DIM could further boost the transferability of the crafted
adversaries. Here we evaluate the generalization of Admix
to other input transformations. Since SIM is a special case
of Admix, we compare the attack success rates of TIM and
DIM integrated with SIM and Admix, denoted as SI-DIM,
SI-TIM, SI-TI-DIM, Admix-DIM, Admix-TIM and Admix-
TI-DIM respectively. We summarize the results in Table 3.
In general, the transformations combined with Admix
achieves better transferability than the ones combined with
SIM on all models. Taking the adversaries crafted on Inc-v3
model for example, Admix-DIM outperforms SI-DIM with
a clear margin of 4% ∼ 7%, Admix-TIM outperforms SI-
TIM with a large margin of 8% ∼ 12 % and Admix-TI-DIM
outperforms SI-TI-DIM with a clear margin of 5% ∼ 7%.
Such remarkable improvements demonstrate the high effec-
tiveness of the proposed method by adopting extra informa-
tion from other categories for the gradient calculation.
16162
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
Inc-v3 SI-DIM 98.9* 85.0 81.3 76.3 48.0 45.1 24.9 Admix-DIM 99.8* 90.5 87.7 83.5 52.2 49.9 28.6
Inc-v4 SI-DIM 89.3 98.8* 85.6 79.9 58.4 55.2 39.3 Admix-DIM 93.0 99.2* 89.7 85.2 62.4 60.3 39.7
IncRes-v2 SI-DIM 87.9 85.1 97.5* 82.9 66.0 59.3 52.2 Admix-DIM 90.2 88.4 98.0* 85.8 70.5 63.7 55.3
Res-101 SI-DIM 87.9 83.4 84.0 98.6* 63.5 57.5 42.0 Admix-DIM 91.9 89.0 89.6 99.8* 69.7 62.3 46.6
(a) Attack success rates (%) on seven models by SIM and Admix integrated with DIM.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
Inc-v3 SI-TIM 100.0* 71.8 68.6 62.2 48.2 47.4 31.3 Admix-TIM 100.0* 83.9 80.4 74.4 59.1 57.9 39.2
Inc-v4 SI-TIM 78.2 99.6* 71.9 66.1 58.6 55.4 45.1 Admix-TIM 87.4 99.7* 82.3 77.0 68.1 65.3 53.1
IncRes-v2 SI-TIM 84.5 82.2 98.8* 77.4 71.6 64.7 61.0 Admix-TIM 90.2 88.2 98.6* 83.9 78.4 73.6 70.0
Res-101 SI-TIM 74.2 69.9 70.2 99.8* 59.5 54.5 42.8 Admix-TIM 83.2 78.9 80.7 99.7* 67.0 62.5 52.8
(b) Attack success rates (%) on seven models by SIM and Admix integrated with TIM.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
Inc-v3 SI-TI-DIM 99.1* 83.6 80.8 76.7 65.2 63.3 46.5 Admix-TI-DIM 99.9* 89.0 87.0 83.1 72.2 71.1 52.4
Inc-v4 SI-TI-DIM 87.9 98.7* 83.0 77.7 72.4 68.2 57.5 Admix-TI-DIM 90.4 99.0* 87.3 82.0 75.3 71.9 61.6
IncRes-v2 SI-TI-DIM 88.8 86.8 97.8* 83.9 78.7 74.2 72.3 Admix-TI-DIM 90.1 89.6 97.7* 85.9 82.0 78.0 76.3
Res-101 SI-TI-DIM 84.7 82.2 84.8 99.0* 75.8 73.5 63.4 Admix-TI-DIM 91.0 87.7 89.2 99.9* 81.1 77.4 70.1
(c) Attack success rates (%) on seven models by SIM and Admix integrated with TI-DIM.
Table 3: Attack success rates (%) on seven models under single model setting with various combined input transformations.
The adversaries are crafted on Inc-v3, Inc-v4, IncRes-v2 and Res-101 model respectively. * indicates white-box attacks.
4.4. Evaluation on Ensemble-model Attack
Liu et al. [19] have shown that attacking multiple models
simultaneously can improve the transferability of the gener-
ated adversarial examples. To further demonstrate the effi-
cacy of the proposed Admix, we adopt the ensemble-model
attack as in [4] by fusing the logit outputs of various mod-
els. The adversaries are generated on four normally trained
models, namely Inc-v3, Inc-v4, IncRes-v2 and Res-101 us-
ing different input transformations and the integrated input
transformations respectively. All the ensemble models are
assigned with equal weights and we test the transferability
of the adversaries on three adversarially trained models.
As shown in Table 4, Admix always achieves the high-
est attack success rates under both white-box and black-box
settings no matter for single input transformation or inte-
grated input transformation. Compared with single input
transformation, Admix achieves higher attack success rate
that is at least 6.7% higher than SIM, which achieves the
best attack performance among the three baselines. When
combined with DIM or TIM, Admix outperforms the corre-
sponding baseline with a clear margin of at least 4%. When
integrating Admix into the combination of DIM and TIM,
even though SI-TI-DIM exhibits great attack performance,
Admix can further improve the baseline for more than 2%
on three adversarially trained models. This convincingly
demonstrates the high efficacy of adopting the information
from other categories to enhance the transferability.
4.5. Evaluation on Advanced Defense Models
To further show the effectiveness of our method, we con-
sider nine extra advanced defense methods, i.e. the top-3 de-
fense methods in the NIPS 2017 competition (HGD (rank-
1) [17], R&P (rank-2) [37] and NIPS-r3 (rank-3)), three
popular input transformation based defenses (Bit-Red [39],
FD [20] and JPEG [8]), two certified defenses (RS [3] and
ARS [27]) and a powerful denoiser (NRP [23]). The tar-
get model for Bit-Red, FG, JPEG and NRP is Inc-v3ens3
and the other methods adopt the official models provided
in the corresponding papers. From the above evaluations,
16163
Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
DIM 99.4* 97.4* 94.9* 99.8* 58.1 51.1 34.9
TIM 99.8* 97.9* 95.2* 99.8* 62.2 56.8 48.0
SIM 99.9* 99.3* 98.3* 100.0* 78.8 73.9 59.5
Admix 100.0* 99.6* 99.0* 100.0* 85.5 80.9 67.8
SI-DIM 99.7* 98.9* 97.7* 99.9* 85.2 83.3 71.3
Admix-DIM 99.7* 99.5* 98.9* 100.0* 89.3 87.8 79.0
SI-TIM 99.7* 99.0* 97.6* 100.0* 87.9 85.2 80.4
Admix-TIM 99.7* 99.1* 98.1* 100.0* 91.8 89.7 85.8
SI-TI-DIM 99.6* 98.9* 97.8* 99.7* 91.1 90.3 86.8
Admix-TI-DIM 99.7* 98.9* 98.3* 100.0* 93.9 92.3 90.0
Table 4: Attack success rates (%) on seven models under ensemble-model setting with various input transformations. The
adversaries are crafted on the ensemble model, i.e. Inc-v3, Inc-v4, IncRes-v2 and Res-101. * indicates white-box attacks.
Attack HGD R&P NIPS-r3 Bit-Red FD JPEG RS ARS NRP Average
SI-TI-DIM 91.4 88.0 90.0 75.7 88.0 93.2 69.2 46.4 77.1 79.9
Admix-TI-DIM 93.7 90.3 92.4 80.1 91.9 95.4 74.9 51.4 80.7 83.3
Table 5: Attack success rates (%) on nine extra models with advanced defense by SI-TI-DIM and Admix-TI-DIM respectively.
The adversaries are crafted on the ensemble model, i.e. Inc-v3, Inc-v4, IncRes-v2 and Res-101.
SI-TI-DIM exhibits the best attack performance among all
the baselines under the ensemble-model setting. Thus, we
compare the proposed Admix-TI-DIM with SI-TI-DIM un-
der the ensemble-model setting as in Sec. 4.4.
We can observe from Table 5 that the proposed Admix-
TI-DIM achieves higher attack success rates on all the de-
fense models than SI-TI-DIM and outperforms the baseline
with a clear margin of 3.4% on average. In general, Ad-
mix-TI-DIM results in a larger margin compared with SI-
TI-DIM when attacking more powerful defense methods.
For instance, Admix-TI-DIM outperforms the baseline more
than 5.7% and 5% on the models trained by randomized
smoothing (RS) and adversarially randomized smoothing
(ARS) that both provide certified defense.
4.6. Ablation Studies
For hyper-parameter m1, we follow the setting of
SIM [18] for a fair comparison, and choose m1 = 5. Here
we conduct a series of ablation experiments to study the
impact on Admix and Admix-TI-DIM on two other hyper-
parameters, m2 and η used in experiments.
On the number of sampled images x′. In Figure 2,
we report the attack success rates of Admix and Admix-TI-
DIM for various values of m2 with adversaries crafted on
Inc-v3 model, where η is fixed to 0.2. The attack success
rates of Admix are 100% for all values of m2 and that of
Admix-TI-DIM are at least 99.7% under white-box setting.
When m2 = 0, Admix and Admix-TI-DIM degenerate to
SIM and SI-TI-DIM respectively, and exhibit the weakest
transferability. When m2 ≤ 3, the transferability on all
models increases when we increase the value of m2. When
m2 > 3, the transferability tends to decrease on normally
trained models but still increases on adversarially trained
models. Since a bigger value of m2 indicates a higher com-
putation cost, we set m2 = 3 to balance the computational
cost and attack performance.
On the admixed strength of sampled image x′. In Fig-
ure 3, we report the attack success rates of Admix and Ad-
mix-TI-DIM for various values of η with adversaries crafted
on Inc-v3 model, where m2 is fixed to 3. The attack suc-
cess rates of Admix and Admix-TI-DIM are at least 99.9%
and 99.7% for various values of η respectively under white-
box setting. When η = 0, Admix and Admix-TI-DIM also
degenerate to SIM and SI-TI-DIM respectively, which ex-
hibit the weakest transferability. When we increase η, the
transferability increases rapidly and achieves the peak when
η = 0.2 for Admix on adversarially trained models and
η = 0.2 or η = 0.25 for Admix-TI-DIM on all models.
In general, we set η = 0.2 for better performance.
4.7. Discussion
The admix operation adds a small portion of the sampled
image from other category to the original input but does
not mix the labels. To verify the effectiveness of the two
strategies, we evaluate the performance of mixup without la-
bel mixing and admix with label mixing for attacks, termed
Mixupwlm and Admixlm respectively. As shown in Figure 4,
Mixupwlm achieves better attack performance than Mixup,
which validates our hypothesis that the fact Mixup mixes
the labels and hence introduces the gradient of other cate-
gory will weaken the attack performance. We also see that
Admixlm achieves higher attack success rates than Mixup
and Mixupwlm, highlighting the importance that the input
image should be dominant in the mixed image. Thus, Ad-
mix lets the input image be the dominant but does not mix
the labels, and achieves the best attack performance.
16164
0 1 2 3 4 5
Number of sampled images m2
0
20
40
60
80
100Attack Success Rates (%)
Inc-v4
IncRes-v2
Res-101
Inc-v3ens3
Inc-v3ens4
IncRes-v2ens
(a) Admix
0 1 2 3 4 5
Number of sampled images m2
0
20
40
60
80
100Attack Success Rates (%)
Inc-v4
IncRes-v2
Res-101
Inc-v3ens3
Inc-v3ens4
IncRes-v2ens (b) Admix-TI-DIM
Figure 2: Attack success rates (%) on the other six models
with adversaries crafted by Admix and Admix-TI-DIM on
Inc-v3 model for various number of sampled images, m2.
0.0 0.050.1 0.150.2 0.250.3 0.350.4 0.450.5
Admixed strength of sampled image
0
20
40
60
80
100Attack Success Rates (%)
Inc-v4
IncRes-v2
Res-101
Inc-v3ens3
Inc-v3ens4
IncRes-v2ens
(a) Admix
0.0 0.050.1 0.150.2 0.250.3 0.350.4 0.450.5
Admixed strength of sampled image
0
20
40
60
80
100Attack Success Rates (%)
Inc-v4
IncRes-v2
Res-101
Inc-v3ens3
Inc-v3ens4
IncRes-v2ens (b) Admix-TI-DIM
Figure 3: Attack success rates (%) on the other six models
with adversaries crafted by Admix and Admix-TI-DIM on
Inc-v3 model for various strength of the sampled image, η.
Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
0
20
40
60
80
100Attack Success Rates (%)
71.8
44.2
41.1
39.0
13.5 13.4
7.2
98.6
67.6
63.6
55.1
19.4 20.8
9.5
99.4
74.6
72.1
63.8
25.0 23.8
11.3
100.0
82.6 80.9
75.2
39.0 39.2
19.2
Mixup
Mixupwlm
Admixlm
Admix
Figure 4: Attack success rates (%) on seven models with
adversaries crafted by Mixup, Mixupwlm, Admixlm and the
proposed Admix on Inc-v3 model.
We further provide a brief discussion on why Admix
helps craft more transferable adversarial examples. Ad-
mix adds a small portion of the image from other class that
moves the data point towards other class, i.e. closer to the
decision boundary. We hypothesize that Admix utilizes the
data points closer to the decision boundary for gradient cal-
culation so that it could obtain more accurate update direc-
tion. Similar strategy has also been used by NI-FGSM [18]
which looks ahead for the gradient calculation. To verify
this hypothesis, we adopt Cutmix input transformation [40],
which randomly cuts a patch of input image and pastes a
patch from another image designed for standard training,
with the same procedure as Admix. Note that Cutmix is
not an interpolation of two images and does not guaran-
tee the data point to be closer to the decision boundary.
As shown in Figure 5, Cutmix exhibits better transferabil-
ity on normally trained models but lower transferability on
adversarially trained models when compared with SIM, and
both Cutmix and SIM exhibit much lower transferability
than Admix. This indicates that adopting information from
other categories cannot always enhance the transferability
and validate the hypothesis.
Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
0
20
40
60
80
100Attack Success Rates (%)
69.4 67.3
62.7
32.5 30.7
17.3
78.1 76.4
69.6
30.9 28.6
16.2
82.6 80.9
75.2
39.0 39.2
19.2
SIM
Cutmix
Admix
Figure 5: Attack success rates (%) on the other six models
with adversaries crafted by SIM, Cutmix and the proposed
Admix on Inc-v3 model.
```

## 原文图表

![fig2-num-sampled.png · PDF 第 8 页](assets/fig2-num-sampled.png)
![fig3-admix-strength.png · PDF 第 8 页](assets/fig3-admix-strength.png)
![fig4-mixup-variants.png · PDF 第 8 页](assets/fig4-mixup-variants.png)
![fig5-cutmix.png · PDF 第 8 页](assets/fig5-cutmix.png)

<!-- pdf-extraction:end -->
