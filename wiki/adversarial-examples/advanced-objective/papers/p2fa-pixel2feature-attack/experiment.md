---
type: Advanced objective
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Pixel2Feature Attack (P2FA): Rethinking the Perturbed Space to Enhance Adversarial Transferability'
section: experiment
resource: paper.pdf#page=6
sources:
- id: pdf
  resource: paper.pdf#page=6
  title: 原始 PDF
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
4.1. Setup
Dataset. For a fair comparison, we adhere to previous
work by utilizing the ImageNet-NIPS dataset (Kurakin et al.,
2018), which comprises 1000 images for the NIPS 2017
adversarial competition.
Target Models. We employ seventeen classification models
as target models to evaluate the performance of different
attacks. Among these, seven are normally trained models:
Inception-V3 (Inc-v3) (Szegedy et al., 2016), Inception-
V4 (Inc-v4) (Szegedy et al., 2017), Inception-ResNet-V2
(IncRes-v2) (Szegedy et al., 2017), ResNet-50 (Res-50) (He
et al., 2016a), ResNet-152 (Res-152) (He et al., 2016a),
VGG16 (Vgg-16) (Simonyan, 2014), and VGG19 (Vgg-19)
(Simonyan, 2014). In addition, we select six advanced de-
fense methods, including Adv-Inc-v3 (Kurakin et al., 2016),
Adv-Ens-IncRes-v2 (Tram`er et al., 2017), random resizing
and padding (R&P) (Xie et al., 2017), feature distillation
(FD) (Liu et al., 2019), JPEG compression (JPEG) (Guo
et al., 2017) and bit-depth compression (Bit-Red) (Liu et al.,
2017). Finally, we select four vision transformers, including
PiT-S (Heo et al., 2021), CaiT-S (Touvron et al., 2021b),
DeiT-B (Touvron et al., 2021a), Swin-B (Liu et al., 2021).
Baseline Methods. We select six advanced feature-level at-
tack methods as our baselines: FIA (Wang et al., 2021), RPA
(Zhang et al., 2022b), NAA (Zhang et al., 2022a), DANAA
(Jin et al., 2023), SFVA (Ren et al., 2023), and BFA (Wang
et al., 2024b). In addition, we integrated all the methods
with two classic input transformation methods: PIM (Gao
et al., 2020) and DIM (Xie et al., 2019), to compare the
compatibility of the different attacks. When PIM and DIM
are combined with the baselines and P2FA, we denote them
as PIDI-FIA, PIDI-RPA, PIDI-NAA, PIDI-DANAA, PIDI-
SFVA, PIDI-BFA, PIDI-P2FA. We also integrated all the
methods with two up-to-date input transformation methods:
BSR (Wang et al., 2024a) and SIA (Wang et al., 2023)(The
experimental results are provided in Table 6 and Table 7 in
A.3 of the Appendix.)
Implementation Details. For a fair comparison, we adhere
6
Pixel2Feature Attack (P2FA): Rethinking the Perturbed Space to Enhance Adversarial Transferability
Table 2. Success rate of different attacks against normally trained models. The first column shows surrogate models, the first row lists
target models and the last column represents the average attack success rate. The best results are highlighted in bold.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-50 Res-152 Vgg-16 Vgg-19 Average
Inc-v3
FIA 98.8 86.2 78.7 82.0 75.4 85.1 83.7 84.3
RPA 98.7 86.6 81.8 85.4 79.5 86.4 85.0 86.2
NAA 97.7 81.0 73.9 78.4 72.1 81.9 79.2 80.6
DANAA 98.1 82.3 76.7 81.3 73.6 84.8 81.8 82.7
SFVA 98.8 87.0 83.0 86.0 80.9 87.7 85.2 86.9
BFA 100.0 95.1 92.0 91.9 90.5 93.3 92.4 93.6
P2FA(Ours) 100.0 96.5 94.9 95.2 92.5 94.8 96.0 95.7
Inc-v4
FIA 83.9 96.7 77.2 79.6 72.6 84.8 83.2 82.6
RPA 87.5 98.1 80.3 82.8 78.6 88.1 87.6 86.1
NAA 81.4 97.8 73.7 77.3 69.9 84.8 82.5 81.1
DANAA 82.1 98.0 77.5 81.1 74.7 85.8 84.9 83.4
SFVA 86.7 98.2 79.0 82.6 78.2 88.6 87.1 85.8
BFA 94.8 99.5 90.6 91.4 88.9 93.6 92.6 93.1
P2FA(Ours) 96.3 100.0 92.2 93.6 91.1 95.8 95.0 94.9
IncRes-v2
FIA 75.7 74.5 92.9 69.8 62.5 77.0 73.7 75.2
RPA 78.8 78.9 91.9 76.9 68.0 78.6 76.9 78.6
NAA 70.4 70.0 91.9 68.4 59.0 73.9 72.1 72.2
DANAA 76.9 76.1 94.2 73.5 66.7 78.4 77.3 77.6
SFVA 81.0 78.7 93.7 77.7 71.3 81.1 79.8 80.5
BFA 92.3 91.6 99.3 87.1 83.2 87.0 86.3 89.5
P2FA(Ours) 93.7 93.5 100.0 90.8 86.5 91.1 91.5 92.4
Res-152
FIA 76.2 78.4 62.5 98.0 100.0 91.9 88.7 85.1
RPA 87.4 86.3 74.2 99.0 100.0 95.1 94.4 90.9
NAA 81.7 79.5 71.8 97.8 99.9 92.5 91.2 87.8
DANAA 84.8 83.2 74.7 98.4 100.0 93.1 92.7 89.6
SFVA 86.8 85.6 78.2 99.4 100.0 94.9 94.2 91.3
BFA 92.7 92.3 85.4 99.6 100.0 97.0 96.9 94.8
P2FA(Ours) 94.9 94.4 88.7 99.9 100.0 98.0 98.4 96.3
to the parameter settings of FIA (Wang et al., 2021). Specif-
ically, we set the maximum perturbation to ϵ = 16 and the
number of integrations steps for the aggregated gradient to
N = 30. In addition, we set the decay factor to µ = 1.0 for
all the baselines, as they are optimized using the momentum
method. For the input transformation methods, we set the
transformation probability of the DIM to 0.7, the amplifica-
tion factor of the PIM to 2.5 and the kernel size to 3. We
select consistent intermediate layers for the feature-level
attacks: Mixed 5b for the Inc-v3 model, feature.6 for the
Inc-v4 model, Conv2d 4a for the IncRes-v2 model and the
last layer of block2 for the Res-152 model. For the proposed
P2FA, We set the step size to 105, the number of perturba-
tions to 3, and utilize the feature importance derived from
BFA.
4.2. Comparison of Transferability
In this section, we compare the transferability between the
proposed P2FA and the baselines. We select Inc-v3, Inc-
v4, IncRes-v2, and Res-152 as surrogate model to generate
adversarial examples, respectively, and then attack other
normally trained models, defense models and vision trans-
formers.
Attacking Normally Trained Models. Table 2 report the
attack success rates of the adversarial examples generated by
the proposed P2FA and baselines on normally trained mod-
els. The results demonstrate that P2FA exhibits a significant
advantage over baseline attacks, with an average improve-
ment of 2.1% compared to the best results of baselines. In
addition, our method can be integrated with the classic input
transformation methods, PIM and DIM, to further improve
the transferability. As shown in Table 3, the attack success
rate of PIDI-P2FA significantly improves to 97.4% after
combining PIM and DIM. In contrast, PIDI-BFA, the top-
performing baseline, achieves an average attack success
rate of 93.3%. Furthermore, Table 6 also demonstrates the
superiority of P2FA when combined with BSR or SIA in
attacking normally trained models. All these experiments
validate the effectiveness of P2FA.
Attacking Defense Models. Next, we evaluate the effective-
ness of our proposed P2FA and other baseline attacks on the
defense models. To enhance transferability, we integrate all
attack methods with the classic input transformation meth-
ods PIM and DIM. The results in Table 4 demonstrate that
7
Pixel2Feature Attack (P2FA): Rethinking the Perturbed Space to Enhance Adversarial Transferability
Table 3. Success rate of different attacks integrated with PIM and DIM against normally trained models. The first column shows source
models, the first row lists target models and the last column represents the average attack success rate. The best results are highlighted in
bold.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-50 Res-152 Vgg-16 Vgg-19 Average
Inc-v3
PIDI-FIA 99.1 89.3 84.7 86.9 79.0 87.2 86.8 87.6
PIDI-RPA 99.7 90.4 86.9 89.7 85.2 89.9 89.1 90.1
PIDI-NAA 98.0 83.0 78.6 83.3 75.9 85.3 83.0 83.9
PIDI-DANAA 98.9 86.1 81.9 85.7 81.2 88.9 85.8 86.9
PIDI-SFVA 99.1 88.8 85.4 88.3 83.7 89.6 88.4 89.0
PIDI-BFA 100.0 95.7 93.0 93.2 91.2 93.8 92.7 94.2
PIDI-P2FA(Ours) 100.0 98.4 97.3 97.3 96.7 97.0 97.4 97.7
Inc-v4
PIDI-FIA 87.6 97.9 83.0 84.6 79.4 88.1 87.5 86.9
PIDI-RPA 91.4 99.1 86.1 87.1 84.3 90.0 89.6 89.7
PIDI-NAA 84.5 98.1 79.1 83.4 75.7 88.4 85.2 84.9
PIDI-DANAA 85.7 97.5 80.8 84.1 78.6 88.0 87.2 86.0
PIDI-SFVA 88.0 98.4 81.1 86.0 81.6 90.4 87.9 87.6
PIDI-BFA 95.3 99.6 91.8 92.9 89.4 93.2 93.1 93.6
PIDI-P2FA(Ours) 98.9 100.0 96.9 97.2 95.8 97.9 97.9 97.8
IncRes-v2
PIDI-FIA 80.3 77.2 94.5 75.8 69.2 78.3 78.0 79.0
PIDI-RPA 83.3 81.2 94.1 80.0 73.3 82.0 78.9 81.8
PIDI-NAA 72.4 69.5 92.8 69.0 60.4 73.4 71.5 72.7
PIDI-DANAA 80.2 78.8 93.0 77.9 68.8 80.8 77.3 79.5
PIDI-SFVA 81.8 79.1 94.9 78.3 72.7 79.9 78.2 80.7
PIDI-BFA 92.6 90.8 99.1 87.2 83.1 88.1 86.3 89.6
PIDI-P2FA(Ours) 96.4 96.2 100.0 94.3 91.8 93.7 93.4 95.1
Res-152
PIDI-FIA 88.6 87.6 79.6 98.8 100.0 95.3 94.2 92.0
PIDI-RPA 91.5 90.0 83.2 99.6 100.0 96.3 96.2 93.8
PIDI-NAA 85.4 84.6 79.9 98.2 99.9 94.3 92.3 90.7
PIDI-DANAA 89.0 86.9 83.3 98.8 100.0 95.4 94.3 92.5
PIDI-SFVA 90.7 89.3 83.3 99.6 100.0 96.2 96.6 93.7
PIDI-BFA 93.9 93.1 89.2 99.7 100.0 97.4 97.4 95.8
PIDI-P2FA(Ours) 99.1 98.4 97.7 99.9 100.0 99.4 99.2 99.1
our proposed P2FA achieves an average attack success rate
of 62.6%, surpassing all baselines by over 7.0%. Further-
more, Table 7 also demonstrates the superiority of P2FA
when combined with BSR or SIA in attacking defense mod-
els. This indicates that our attack method is highly effective
in targeting defense models.
Attacking Vision Transformers. Finally, we evaluate the
effectiveness of our proposed P2FA and other baseline at-
tacks on the vision transformers. We integrate all attack
methods with the classic input transformation methods PIM
and DIM. The results in Table 4 demonstrate that our pro-
posed P2FA achieves an average attack success rate of
74.9%, surpassing all baselines by over 15%. Furthermore,
Table 7 also demonstrates the superiority of P2FA when
combined with BSR or SIA in attacking vision transformers.
This indicates that our attack method poses a significant
threat to advanced vision transformers.
4.3. Ablation Study
In this section, we conduct an ablation study to analyze the
three key factors that affect our proposed P2FA. The first
factor is the step size λ, which determines the magnitude
of perturbations along the direction of feature importance
in the feature space. The second factor is the number of
perturbations T , representing how many times features are
perturbed along the direction of feature importance. The
final factor is the effect of the choice of feature importance
on the performance of our algorithm. Due to page limita-
tions, the figures for the ablation study are shown in A.4 of
the Appendix.
Step Size. We analyze the effect of using different step sizes
on P2FA. Using Inc-v3 as the surrogate model, we evaluate
step sizes of 1, 10, 102, 103, 104, 105, 106 to analyze the
transferability of the adversarial examples generated with
different step sizes. The results are shown in Fig. 3, indicate
that the attack success rate stabilizes when the step size
exceeds 104, reaching its peak at 105. Consequently, we
select 105 as the optimal step size.
Number of Perturbations. We analyze the effect of the
number of perturbations along the direction of feature im-
portance in the feature space on P2FA. Using Inc-v3 as a
surrogate model, we vary the number of perturbations from
8
Pixel2Feature Attack (P2FA): Rethinking the Perturbed Space to Enhance Adversarial Transferability
Table 4. Success rate of different attacks integrated with PIM and DIM against defense models and vision transformers. The first column
shows source models, the first row lists target models and the last column represents the average attack success rate. The best results are
highlighted in bold.
Model Attack Adv-Inc-v3 Adv-Ens-IncRes-v2 R&P FD JPEG Bit-Red PiT-S CaiT-S DeiT-B Swin-B Average
Inc-v3
PIDI-FIA 65.0 34.4 37.3 53.9 46.7 34.7 54.6 39.7 43.4 27.4 43.7
PIDI-RPA 66.7 41.2 45.7 52.8 50.8 41.9 62.2 47.2 49.0 34.1 49.2
PIDI-NAA 55.4 34.8 39.3 41.6 45.3 34.4 56.4 40.4 44.9 32.8 42.5
PIDI-DANAA 59.7 39.2 48.0 47.4 50.8 42.3 63.5 48.5 51.0 38.2 48.9
PIDI-SFVA 61.3 40.5 46.1 48.8 49.2 40.3 62.2 46.0 51.5 35.9 48.2
PIDI-BFA 72.4 45.9 50.5 57.8 57.1 46.3 73.4 59.3 59.6 46.2 56.9
PIDI-P2FA(Ours) 76.7 51.8 58.0 63.3 61.3 52.8 85.2 73.0 75.9 60.3 65.8
Inc-v4
PIDI-FIA 60.7 36.6 40.7 52.2 43.7 37.3 54.7 40.1 40.3 32.5 43.9
PIDI-RPA 62.2 42.0 44.8 52.3 49.0 42.1 62.4 45.8 47.6 39.3 48.8
PIDI-NAA 51.5 35.5 38.9 41.9 44.5 35.8 58.2 41.9 45.1 37.4 43.1
PIDI-DANAA 55.2 40.7 46.4 45.7 44.2 44.3 61.5 49.1 50.5 43.5 48.1
PIDI-SFVA 58.0 44.2 47.9 47.7 47.4 44.5 63.7 50.4 50.7 43.6 49.8
PIDI-BFA 66.5 46.6 51.4 53.5 51.4 46.1 72.7 56.4 58.7 49.6 55.3
PIDI-P2FA(Ours) 71.8 52.5 57.9 59.6 55.0 52.1 84.9 73.2 74.6 65.7 64.7
IncRes-v2
PIDI-FIA 64.2 40.9 42.5 54.6 44.7 41.2 43.2 31.7 32.0 21.8 41.7
PIDI-RPA 66.6 52.1 52.7 58.1 52.6 52.1 53.1 43.1 43.3 30.4 50.4
PIDI-NAA 51.8 37.8 38.6 46.6 42.3 37.9 42.1 30.9 33.5 24.5 38.6
PIDI-DANAA 58.6 47.8 52.5 51.8 47.8 50.7 53.4 41.5 42.4 34.6 48.1
PIDI-SFVA 58.4 46.9 47.7 52.1 50.1 46.9 51.4 43.6 45.1 33.4 47.6
PIDI-BFA 72.6 61.2 61.4 60.8 56.8 60.8 64.6 52.9 53.1 40.8 58.5
PIDI-P2FA(Ours) 79.9 65.8 68.8 67.7 62.9 68.0 78.5 68.7 67.4 54.7 68.2
Res-152
PIDI-FIA 57.3 33.5 38.9 54.1 45.5 34.5 52.9 36.7 41.8 30.2 42.5
PIDI-RPA 59.8 40.4 46.6 53.7 51.1 39.8 65.1 47.3 53.5 42.2 50.0
PIDI-NAA 52.8 38.4 44.7 47.1 48.4 38.3 68.1 50.9 56.5 47.6 49.3
PIDI-DANAA 55.0 41.2 49.0 50.6 50.6 44.1 72.5 56.0 60.5 54.1 53.4
PIDI-SFVA 57.6 42.5 50.2 52.8 51.9 42.9 71.4 56.3 61.2 52.6 53.9
PIDI-BFA 61.6 45.0 50.6 56.4 55.8 45.3 78.2 59.7 66.6 55.5 57.5
PIDI-P2FA(Ours) 71.6 55.2 62.6 66.8 63.6 55.8 92.4 82.2 84.9 76.4 71.2
1 to 10 to analyze their effect on transferability. The results,
as illustrated in Fig. 4, demonstrate that the attack success
rate peaks when the number of perturbations is 3. Conse-
quently, we select 3 as the optimal number of perturbations
for our study.
Feature Importance. We analyze the impact of employing
different feature importance assessment methods on P2FA.
Using Inc-v3 as a surrogate model, we incorporate the fea-
ture importance metrics from FIA, RPA, NAA, DANAA,
SFVA, and BFA into our algorithm. The results are shown
in Fig. 5, indicating that the highest performance is achieved
when utilizing the feature importance derived from BFA.
Therefore, we select the feature importance of BFA and
dynamically compute it in each iteration.
```

<!-- pdf-extraction:end -->
