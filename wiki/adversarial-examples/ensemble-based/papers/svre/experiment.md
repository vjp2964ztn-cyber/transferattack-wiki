---
type: Ensemble-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2111.10752v2
  title: Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
4. Experiments
This section first introduces the experimental setup, then
reports the attack success rate on normally trained models
and defense models, showing that SVRE outperforms Ens
significantly for black-box attacks. We further demonstrate
that SVRE increases the average loss on black-box models
by a large margin. In the end, we perform ablation studies to
manifest the effectiveness of the key parameters in SVRE.
4.1. Experimental Setup
Dataset. We conduct experiments on an ImageNet-
compatible dataset1 which is comprised of 1,000 images
and is widely used in recent FGSM-based attacks [4, 5].
Networks. We consider four normally trained net-
works, i.e., Inception-v3 (Inc-v3) [27], Inception-v4 (Inc-
v4), Resnet-v2-152 (Res-152) [26], and Inception-Resnet-
v2 (IncRes-v2) [9]. For adversarially trained models, we
consider Inc-v3ens3, Inc-v3ens4 and IncRes-v2ens [30]. Be-
sides, we consider nine defense models which are shown
to be robust against black-box attacks, including the top-
3 defense methods in the NIPS competition: HGD [15],
R&P [33], NIPS-r3 2 and six recently proposed defense
methods: Bit-R [36], JPEG [8], FD [18], ComDefend [11],
RS [10] and NRP [21].
Baselines. We compare the proposed SVRE with Ens
based on the advanced gradient-based attacks, including I-
FGSM [7], MI-FGSM [3], TIM [4], TI-DIM [4], and SI-
TI-DIM [16]. For Ens, we adopt the ensemble method that
fuses the logits of difference models [3], which is confirmed
better than the ensemble on predictions or losses. In addi-
tion, we run the SVRE attack for 5 times with different ran-
dom seeds and average the results to reduce the impact of
randomness.
Hyper-parameters. To align with the previous
works [3, 4, 16, 35], we set the maximum perturbation ϵ =
16/255. For I-FGSM, the number of iterations is 10, and
the step size is α = 1.6. For MI-FGSM, we set the decay
factor µ1 to 1.0. For TIM, we adopt the Gaussian kernel
with size 7 × 7. For TI-DIM, the transformation probability
p is set to 0.5. For SI-TI-DIM, we set the number of copies
m to 5. For SVRE, we set the internal update frequency M
to four times the number of ensemble models and the inter-
nal step size β is set the same as α, the internal decay factor
µ2 is set to 1.0.
4.2. Attack Normally Trained Models
We first compare the performance of our method on the
normally trained models, including Inc-v3, Inc-v4, Res-152
1https://github.com/cleverhans- lab/cleverhans/
tree / master / cleverhans _ v3 . 1 . 0 / examples / nips17 _
adversarial_competition/dataset
2https : / / github . com / anlthms / nips - 2017 / tree /
master/mmd
Table 1. The attack success rates (%) of adversarial examples
against the hold-out model. We study four normal models: Inc-v3,
Inc-v4, IncRes-v2 and Res-101. For each model, the adversarial
examples are crafted on an ensemble of the other three.
Base Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Average
I-FGSM Ens 77.30 66.70 58.50 48.80 62.83 SVRE 89.24 83.64 77.60 65.58 79.02
MI-FGSM Ens 90.30 86.60 82.20 77.40 84.13 SVRE 96.84 95.30 92.80 89.40 93.59
TIM Ens 91.70 88.70 84.30 79.20 85.98 SVRE 96.10 93.66 90.18 85.36 91.33
TI-DIM Ens 95.70 94.10 93.20 90.10 93.28 SVRE 97.78 96.86 95.92 93.98 96.14
SI-TI-DIM Ens 97.60 97.60 97.20 95.90 97.08 SVRE 98.80 98.88 97.90 97.82 98.35
and IncRes-v2. Specifically, we keep one model as the hold-
out black-box model and generate adversarial examples on
an ensemble of the other three models by Ens and SVRE
integrated with various base methods.
Table 1 shows the attack performance on the hold out
model. SVRE outperforms Ens across all the test models.
The average improvement of SVRE over Ens on the base
attack of I-FGSM is significant at 16.19%. Even on the ad-
vanced attack methods, MI-FGSM, TIM, DIM and SI-TI-
DIM, the average improvements of SVRE over Ens are still
considerable, which are 9.46%, 5.35%, 2.86% and 1.27%,
respectively. The results demonstrate that SVRE can effec-
tively improve the transferability of adversarial examples on
normally trained models.
4.3. Attack Advanced Defense Models
To further validate the efficacy of our method in prac-
tice, we continue to evaluate SVRE on models with various
advanced defenses. Specifically, we craft the adversarial
examples on the ensemble of four normally trained mod-
els, i.e., Inc-v3, Inc-v4, Res-15 and IncRes-v2, and test the
transferability of the crafted adversaries on defense models.
We first evaluate the transferability of the adversaries on
three adversarially trained models, Inc-v3ens3, Inc-v3ens4
and IncRes-v2ens. The results are shown in Table 2. We see
that SVRE outperforms Ens on the black-box attack of each
adversarially trained models by a large margin. Among
the base methods that the ensemble attacks integrate with,
SVRE exhibits the highest improvement on TIM, as SVRE-
TIM yields a 17.30% higher average attack success rate than
Ens-TIM. Besides, SVRE also performs well in the white-
box setting, and can slightly improve the white-box attack
performance in most cases.
In addition to the adversarially trained models, we also
evaluate the crafted examples on nine models with advanced
defense mechanisms. The results are shown in Table 3.
SVRE outperforms Ens by a clear margin across all the
comparisons. The strongest version of our method, SVRE
Table 2. The black-box attack success rates (%) against three adversarially trained models. The adversarial examples are generated on the
ensemble models, i.e., Inc-v3, Inc-v4, IncRes-v2 and Res-101.
Base Attack White-box setting Black-box setting Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens Average
I-FGSM Ens 100.00 100.00 99.60 99.80 27.10 24.50 15.70 22.43 SVRE 99.80 99.60 99.38 99.58 40.08 37.30 24.76 34.05
MI-FGSM Ens 99.90 99.90 99.70 99.50 50.50 49.30 32.30 44.03 SVRE 99.96 99.96 99.86 99.82 64.54 59.02 39.08 54.21
TIM Ens 99.80 99.70 99.40 99.20 73.50 68.10 59.70 67.10 SVRE 99.84 99.90 99.80 99.70 87.88 85.62 79.70 84.40
TI-DIM Ens 99.50 99.40 99.00 98.70 87.40 84.30 77.60 83.10 SVRE 99.86 99.80 99.68 99.34 95.32 93.66 90.08 93.02
SI-TI-DIM Ens 99.70 99.40 99.30 99.40 95.60 95.10 92.40 94.37 SVRE 99.98 99.96 99.90 99.80 98.56 97.78 95.80 97.38
Table 3. The black-box attack success rates (%) against nine models with advanced defense mechanism.
Base Attack HGD R&P NIPS-r3 Bit-R JPEG FD ComDefend RS NRP Average
I-FGSM Ens 27.00 15.20 18.90 26.00 41.80 37.10 56.00 25.20 17.30 29.39 SVRE 45.48 25.02 34.10 30.96 62.06 50.42 66.98 26.98 21.60 40.40
MI-FGSM Ens 41.30 33.00 44.60 39.70 75.90 62.80 77.50 36.90 27.30 48.78 SVRE 44.06 40.72 59.54 43.42 89.06 73.28 86.60 39.12 28.46 56.03
TIM Ens 72.50 60.50 67.20 49.30 82.60 74.80 85.10 47.80 37.60 64.16 SVRE 87.10 80.16 83.84 62.26 91.96 83.96 92.22 62.46 52.24 77.36
TI-DIM Ens 87.40 81.20 85.70 63.00 91.70 84.30 91.90 57.90 49.80 76.99 SVRE 94.86 91.92 93.22 72.88 96.48 90.76 95.98 73.60 65.38 86.12
SI-TI-DIM Ens 95.70 93.20 94.10 82.70 96.70 93.30 97.90 78.00 76.80 89.82 SVRE 97.70 96.12 97.48 86.64 98.54 95.60 99.06 85.72 85.44 93.59
integrated with SI-TI-DIM, can achieve an average attack
success rate of 93.59% on these defense models in the
black-box setting, which raises a new security issue for the
robustness of deep learning models.
4.4. Comparison on Loss
The above experiments have demonstrated that SVRE
significantly improves the attack success rate of adversarial
attacks. To provide intuitive evidence that SVRE can effec-
tively boost the transferability of adversarial examples, we
average the loss over the adversarial images generated in
Section 4.3 on four white-box models and three black-box
models respectively, and depict the improvement curve for
the average loss in Figure 2. The loss can indirectly reflect
the adversarial efficacy. A higher loss indicates a stronger
adversarial intensity, and a higher loss on the black-box
model indicates a stronger transferability.
We can see in Figure 2 (b) that SVRE increases the aver-
age loss over Ens on black-box models remarkably. In terms
of the white-box setting in Figure 2 (a), SVRE and Ens are
comparative, indicating that the improvement of SVRE in
transferability is not based on the premise of sacrificing the
performance of white-box attacks.
4.5. Ablation Study on Hyper-parameters
In this subsection, we conduct a series of ablation ex-
periments to study the impact of the parameters in SVRE.
Here we attack the ensemble of Inc-v3, Inc-v4, Res-152 and
IncRes-v2 and test the transferability of the adversaries on
the adversarially trained models Inc-v3ens3, Inc-v3ens4 and
IncRes-v2ens, as the setting in Section 4.2.
On the internal update frequency M . We first analyze
the effectiveness of the internal update frequency M on the
attack success rate of SVRE. We integrate I-FGSM, MI-
FGSM and SI-MI-DIM attacks with SVRE, respectively,
and range the internal update frequency M from 0 to 32
with a granularity of 4. Note that if M = 0, SVRE trivially
degenerates to the normal ensemble method of Ens. Since
the attack success rate in the white-box setting is close to
100%, we only show the results for black-box attacks, as
I-FGSM MI-FGSM TIM TI-DIM SI-TI-DIM
10
15
20
25
30
35
40Average loss

Inc-v3
Inc-v4
IncRes-v2
Res-101
Ens SVRE
(a) White-box setting
I-FGSM MI-FGSM TIM TI-DIM SI-TI-DIM
2
4
6
8
10Average loss

Inc-v3ens3
Inc-v3ens4
IncRes-v2ens
Ens SVRE (b) Black-box setting
Figure 2. The average loss on seven models against Ens and SVRE integrated with five attacks, respectively.
0 10 20 30
Internal update frequency M
10
15
20
25
30
35
40
45Attack success rate (%)
Inc-v3ens3
Inc-v3ens4
IncRes-v2ens
(a) SVRE-I-FGSM
0 10 20 30
Internal update frequency M
25
30
35
40
45
50
55
60
65
70Attack success rate (%)
Inc-v3ens3
Inc-v3ens4
IncRes-v2ens (b) SVRE-MI-FGSM
0 10 20 30
Internal update frequency M
91
92
93
94
95
96
97
98
99
100Attack success rate (%)
Inc-v3ens3
Inc-v3ens4
IncRes-v2ens (c) SVRE-SI-TI-DIM
Figure 3. The attack success rate (%) of SVRE integrated with I-FGSM, MI-FGSM and SI-TI-DIM. It degenerates to the integration with
Ens when M = 0.
0.1 0.2 0.4 0.8 1.6 3.2 6.4 12.8 25.6
Internal step size
15
20
25
30
35
40Attack success rate (%)
Inc-v3ens3
Inc-v3ens4
IncRes-v2ens
(a) SVRE-I-FGSM
0.1 0.2 0.4 0.8 1.6 3.2 6.4 12.8 25.6
Internal step size
30
40
50
60
70Attack success rate (%)
Inc-v3ens3
Inc-v3ens4
IncRes-v2ens (b) SVRE-MI-FGSM
0.1 0.2 0.4 0.8 1.6 3.2 6.4 12.8 25.6
Internal step size
92
93
94
95
96
97
98Attack success rate (%)
Inc-v3ens3
Inc-v3ens4
IncRes-v2ens (c) SVRE-SI-TI-DIM
Figure 4. The attack success rate (%) of I-FGSM, MI-FGSM and SI-TI-DIM after integrated with SVRE on different internal step size β.
0 50 100 150 200 250 300 350 400
Total number of gradient calculations
10
15
20
25
30
35
40
45
50
55
60
65
70Attack success rate (%)
iteration=1(Ens)
iteration=10(Ens)
iteration=1(SVRE)
iteration=10(SVRE)

Inc-v3ens3
Inc-v3ens4
IncRes-v2ens
Ens SVRE
Figure 5. The attack success rate (%) of SVRE-MI-FGSM and Ens-MI-FGSM for different total number of gradient calculations.
shown in Figure 3. A first glance shows that our SVRE has
achieved an impressive improvement over Ens (M = 0). As
the number of iterations increases, the attack success rate in-
creases and reaches the peak at about M = 16. We also ob-
serve from the convex curve that either too many iterations
or too few iterations may cause the adversarial examples to
overfit the current model and harm the attack transferability.
On the internal step size β. The internal step size β
plays a crucial role in improving the attack success rate,
as it determines the extent of the data point update in each
inner loop. Similarly, we perform SVRE integrated with
I-FGSM, MI-FGSM and SI-MI-DIM respectively, fix α =
1.6 and let β ranges from 0.1 doubled to 25.6. As shown
in Figure 4, the performance of SVRE varies with the step
size, and the best step size varies for different methods. For
a fair comparison, we did not deliberately set different best
parameters for each method but choose β = 1.6. For prac-
tical applications, the best step size can be adopted for a
specific attack to obtain a higher performance.
On the number of iterations T . For the same num-
ber of iterations, SVRE has more gradient calculations due
to its inner loop. To show that the gains of SVRE is not
simply from increasing the number of gradient calculations,
we perform additional analysis on the total number of it-
erations. Taking the internal update frequency M = 16
and the number of ensemble models K = 4 as an exam-
ple, each iteration requires 4 queries of the model in Ens,
while for SVRE, the inner loop requires 16 × 2 = 32 addi-
tional queries. The overall number of queries for SVRE is
9 times that of Ens. Then, what if we increase the number
of iterations for other methods? One can observe from Fig-
ure 5 that the attack success rate of Ens-MI-FGSM against
black-box models gradually decays with the increment on
the total number of gradient calculations, and there is a big
gap even when the total number reaches 360. This experi-
ment demonstrates that simply increasing the number of it-
erations on Ens could not gain the high attack performance
of SVRE.
```

<!-- pdf-extraction:end -->
