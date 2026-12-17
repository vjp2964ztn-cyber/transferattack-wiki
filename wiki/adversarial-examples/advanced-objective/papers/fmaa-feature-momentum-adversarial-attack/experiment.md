---
type: Advanced objective
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Enhancing the Transferability via Feature-Momentum Adversarial Attack
section: experiment
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2204.10606v1
  title: Enhancing the Transferability via Feature-Momentum Adversarial Attack
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
4 Experiments
4.1 Experimental Settings
Dataset. We evaluate the proposed method on the ImageNet-
compatible dataset [Deng et al., 2009; Kurakin et al., 2018]
as in previous works [Wang et al., 2021]. This dataset is used
in NIPS 2017 adversarial competition, including 1000 images
in total.
Compared Attack Methods. Our method is compared with
various state-of-the-art attacks, e.g., MIM [Dong et al., 2018],
DIM [Xie et al., 2019], TIM[Dong et al., 2019], PIM [Gao et
al., 2020], NRDM [Naseer et al., 2018], FDA [Ganeshan et
al., 2019], FIA [Wang et al., 2021] and VIM [Wang and He,
2021]. Moreover, we also compare our method with their
variants, e.g., the combination of TIM and DIM as TIDIM,
the combination of PIM and DIM as PIDIM, and the combi-
nation of PIM, TIM and DIM as PITIDIM. The settings of
each method are described in Supplementary.
Models. Our method is validated on several models, cov-
ering different original and defense models. The original
models contain Inception-V3 (Inc-v3) [Szegedy et al., 2016],
Inception-V4 (Inc-v4) [Szegedy et al., 2017], Inception-
ResNet-V2 (IncRes-v2), ResNet-V1-50 (Res-v1-50) [He
et al., 2016], ResNet-V1-152 (Res-v1-152), ResNet-V2-
50 (Res-v2-50), ResNet-V2-152 (Res-v2-152), Vgg-16 [Si-
monyan and Zisserman, 2014] and Vgg-19. The defense
models are adversarially trained [Kurakin et al., 2016; Tram`er
et al., 2017], which includes Adv-Inc-v3, Adv-IncRes-v2,
Ens3-Inc-v3, Ens4-Inc-v3, and Ens-IncRes-v2. For all the
experiments, we select Inc-v3, IncRes-v2, Res-v1-152, vgg-
16 as source models and attack all of the models.
Implementation Details. The setting of parameters are as
follows: The perturbation budget ϵ = 16, the maximum it-
eration number T = 10, the step size α = ϵ/T , the feature-
momentum weight λ = 1.1, the general momentum weight
µ = 1. For random transformation of T , we use random pixel
masking as in FIA [Wang et al., 2021], where each pixel has
a dropping probability of p. In our case, we set the drop-
ping probability of start iteration as 0.4 and use 0.1 for the
rest of the iterations. The number of transformation is set to
n = 30. The layer chosen for the attack is set as follows: we
select Conv 4a for Inc-V3, Conv3 3 for Vgg-16, Conv 4a for
IncRes-V2, and the last layer of the second block for Res-v1-
152.
4.2 Results
Attacking Original Models. Table 1 shows the attack per-
formance of different methods on various original target
models. The leftmost column denotes the source models
and the top row denotes the target models. The same of
source and target model represents white-box attack and dif-
ferent ones represent black-box attack. From Table 1 we
can observe that the proposed FMAA method outperforms
all other attack methods by a large margin on black-box at-
tack settings, and also achieves high attack success rates
on white-box attack settings. Speciﬁcally, the attack per-
formance of our method using Inc-v3, IncRes-v2, Res-v1-
152 and Vgg-16 are 86.2%, 85.7%, 93.7%, 97.7% on aver-
age over all target models, which is improved by approxi-
mate 9.1%, 10.0%, 4.2%, 1.7% compared to the most recent
method FIA. The signiﬁcant improvement demonstrates the
effectiveness of our method on transferability. We can also
observe that the attack performance using Vgg-16 achieves
the best performance compared to other more complex source
models (over 95%), which is consistent with the analysis in
work [Wang et al., 2021] that the complexity of the source
model can affect the transferability.
In addition, we also evaluate the performance of differ-
ent combined methods. In particular, our method is com-
bined with PIM and PIDIM in order and compared with the
combined methods PIDIM, FIA+PIDIM. The results show
that with the combination of PIM or PIDIM, our method
can further boost the attack success rate on all target mod-
els and achieve the best performance compared to others.
i.e., 90.5%, 91.4%, 96.6%, 98.5% on average, which outper-
forms FIA+PIDIM by approximate 8.4%, 9.7%, 3.1%, 5.0%
respectively.
Attacking Defense Models. Table 2 shows the attack per-
formance of different methods on various defense models.
As these models are adversarially trained, they can resist the
adversarial attacks, which result in a degradation of attack
success rate compared to attacking original models. We can
observe that our method still achieves the best attack perfor-
mance than others, which are 53.3%, 66.8%, 79.4%, 92.8%,
improved by 6.7%, 18.9%, 4.4%, 2.2% on average compared
to FIA. Note TIM is dedicated to attacking defense models,
thus we do not include it in Table 1. Similar to the above anal-
ysis, the attack performance using Vgg-16 is greatly higher
than other source models, which represents the defense mod-
els likely obey the relationship between the complexity of
models and transferability. For the comparison with com-
bined methods, our method with PIM, PIDIM, PITIM and
PITIDIM can still achieve the best performance. The results
of this Table show a similar trend as in Table 1, which cor-
roborates the superiority of our method on transferability.
Attacking Ensemble Models. Moreover, we study the ef-
fectiveness of our method using an ensemble of models fol-
lowing the settings in work [Liu et al., 2016]. Speciﬁcally,
we ensemble Vgg-16, Vgg-19, Res-v1-50 and Res-v1-152
as source models to attack defense models. The results are
shown in Table 3, which reveals that our method improves
the performance by 3.6%.
4.3 Ablation Study
This section studies different settings of our method, includ-
ing different feature-momentum weights, different layers to
attack, different drop probabilities.
Effect of Feature-Momentum Weight. This part inves-
tigates the effect of different feature-momentum weight λ.
The source model of this experiment is Inc-v3 and the λ is
changed from 0 to 4.0 with the step of 0.5. Fig. 3 illustrates
the effect of using different λ to attack IncRes-v2, Vgg-16,
Adv-Inc-V3, and Ens4-Inc-v3. Note the weight λ = 0 de-
notes no momentum is applied. We can observe that the
curve on different target models shows a similar trend that
the attack success rate raises with weight increasing and then
drops when the weight turns too large. For all target models,
the range [1.0, 1.5] is an optimal choice.
0.0 0.5 1.0 1.5 2.0 2.5 3.0 3.5 4.0
Feature-Momentum Weight
0
25
50
75
100Attack Success Rate
Target Model: Res-v1-50
0.0 0.5 1.0 1.5 2.0 2.5 3.0 3.5 4.0
Feature-Momentum Weight
0
25
50
75
100Attack Success Rate
Target Model: Vgg-16
0.0 0.5 1.0 1.5 2.0 2.5 3.0 3.5 4.0
Feature-Momentum Weight
0
25
50
75
100Attack Success Rate
Target Model: Adv-Inc-v3
0.0 0.5 1.0 1.5 2.0 2.5 3.0 3.5 4.0
Feature-Momentum Weight
0
25
50
75
100Attack Success Rate
Target Model: Ens4-Inc-v3
Figure 3: The effect of feature-momentum weight λ on attack suc-
cess rate. The top ﬁgures show the performance of attacking two
original models Res-v1-50 and Vgg-16, while the bottom ones cor-
respond to defense models Adv-Inc-v3 and Ens4-Inc-v3.
Attacking Various Layers. We study the effect of attack-
ing various layers in this part. Speciﬁcally, we choose
Inc-v3 and Vgg-16 as the source models. As the shal-
low and deep layers contain different levels of features,
we select the layers from shallow to deep and also deﬁne
several layer combinations for comprehensive study. For
Table 1: Success rate (%) of different methods attacking different original models. Source models are listed in the ﬁrst column and target
models are listed in the ﬁrst row.
Attack Inc-v3 Inc-v4 IncRes-v2 Res-v1-50 Res-v1-152 Res-v2-50 Res-v2-152 Vgg-16 Vgg-19
Inc-v3
MIM 100.0 42.5 38.8 39.0 32.8 34.7 32.4 40.0 38.3
DIM 99.0 64.5 61.9 53.1 47.5 54.8 51.8 53.0 52.8
PIM 100.0 49.2 47.3 46.4 38.5 42.8 37.1 51.3 48.7
NRDM 81.3 52.6 49.8 51.4 39.7 56.8 43.7 44.8 44.6
FDA 74.4 46.8 41.4 38.9 32.2 50.1 38.5 33.3 33.7
FIA 97.8 80.2 78.2 73.9 67.5 77.1 71.4 73.3 74.3
VIM 100.0 70.3 66.9 57.7 51.5 58.1 55.6 57.9 53.1
FMAA 99.6 90.7 89.6 83.2 77.9 86.7 83.9 81.9 82.2
PIDIM 99.9 71.9 67.5 58.5 52.2 60.4 53.0 63.0 61.0
FIA+PIDIM 96.9 82.7 81.0 81.7 77.6 80.8 75.7 80.6 81.9
FMAA+PIM 99.8 93.5 92.6 87.6 83.6 88.4 87.3 86.4 86.6
FMAA+PIDIM 99.5 92.2 92.2 90.2 87.1 89.3 86.6 86.6 88.2
IncRes-v2
MIM 60.4 51.1 99.0 46.2 39.7 48.9 42.8 47.3 42.5
DIM 73.0 66.0 95.4 58.0 53.6 60.6 58.6 56.5 53.3
PIM 65.2 58.4 99.3 51.7 45.7 52.7 46.7 57.1 55.5
NRDM 70.6 67.4 77.5 64.6 52.7 73.0 59.7 53.3 52.4
FDA 69.2 68.0 78.2 62.1 50.1 73.8 56.2 49.2 44.8
FIA 80.1 77.7 89.1 73.7 68.5 75.3 71.1 73.1 73.0
VIM 78.7 76.0 99.0 66.2 61.5 70.0 66.3 64.2 61.3
FMAA 90.5 87.5 97.0 83.0 80.3 85.6 83.9 82.1 81.8
PIDIM 80.6 77.6 97.9 65.2 60.5 69.2 65.4 67.2 66.6
FIA+PIDIM 84.7 80.4 91.6 82.2 78.2 80.9 75.9 81.1 80.5
FMAA+PIM 94.3 93.1 99.4 89.4 87.0 90.6 88.9 87.5 87.2
FMAA+PIDIM 93.9 91.7 97.8 90.7 88.7 89.8 88.7 88.3 88.9
Res-v1-152
MIM 59.4 52.6 52.3 90.9 99.8 68.8 66.1 73.8 71.0
DIM 79.8 69.1 70.1 93.5 99.8 81.8 80.7 84.0 84.2
PIM 66.7 57.0 55.4 92.7 99.8 72.2 70.2 79.7 79.3
NRDM 70.6 66.1 53.7 88.4 96.1 76.4 63.2 78.1 78.3
FDA 70.6 66.8 56.2 88.7 94.2 78.7 67.2 76.7 77.8
FIA 86.2 83.2 81.7 96.8 99.5 90.7 87.4 90.2 89.8
VIM 79.9 72.7 73.2 94.9 99.9 85.8 84.4 86.4 84.2
FMAA 92.6 88.9 88.7 98.6 99.8 94.4 92.2 94.5 93.7
PIDIM 83.1 74.7 76.2 96.1 99.9 87.3 85.8 88.5 89.5
FIA+PIDIM 92.8 88.5 87.9 97.7 99.5 93.6 91.5 95.2 94.5
FMAA+PIM 95.4 91.9 91.0 99.5 99.8 96.4 95.4 97.4 96.9
FMAA+PIDIM 95.6 93.3 93.3 99.0 100.0 96.5 96.4 97.4 97.5
Vgg-16
MIM 82.7 82.4 75.9 88.6 83.8 83.6 78.6 100.0 97.0
DIM 88.4 87.4 80.9 90.4 88.2 88.3 82.6 100.0 98.6
PIM 87.0 86.6 82.3 90.7 87.4 88.3 82.6 100.0 97.4
NRDM 79.7 77.5 61.7 78.8 73.8 74.4 66.6 92.7 91.7
FDA 80.8 81.7 68.1 80.2 78.2 75.8 69.4 94.5 95.2
FIA 96.2 96.7 93.0 96.8 94.0 95.4 92.3 99.9 99.5
VIM 87.3 87.8 82.9 91.6 88.7 88.0 83.7 100.0 96.4
FMAA 98.0 98.4 95.6 98.4 96.6 97.1 95.8 99.9 99.5
PIDIM 89.8 89.6 84.8 93.6 91.3 89.9 86.1 100.0 98.3
FIA+PIDIM 97.1 97.5 95.1 97.7 95.7 96.4 94.3 100.0 99.6
FMAA+PIM 98.6 98.7 97.1 98.7 97.6 97.9 96.7 99.9 99.7
FMAA+PIDIM 98.7 98.4 97.3 99.2 97.7 98.2 97.1 100.0 99.6
source model Inc-v3, we select layers of Conv 2b, Conv 4a,
Mixed5b, Mixed6a and Mixed7a. For source model Vgg-16,
we select layers of Conv1 2, Conv2 2, Conv3 3, Conv4 3
and Conv5 3. For layer combinations, we select seven
combinations as follows: (Conv 4a, Mixed5b), (Conv 2b,
Mixed7a), (Conv 4a, Mixed6a), (Conv 2b, Mixed5b),
(Mixed5b, Mixed7a), (Conv 2b, Mixed5b , Mixed7a),
(Conv 4a, Mixed5b, Mixed6a) for Inc-v3 and (Conv3 3,
Conv4 3), (Conv1 2, Conv5 3), (Conv2 2, Conv4 3),
(Conv1 2, Conv3 3), (Conv3 3, Conv5 3), (Conv1 2,
Conv3 3, Conv5 3), (Conv2 2, Conv3 3, Conv4 3) for Vgg-
16. These combinations are denoted as layer a ∼ g. Fig.
4 (top) shows the performance of attacking various layers,
which reveals that attacking the middle layer can achieve the
best performance for both of source models. Fig. 4 (bottom)
shows the performance of attacking various layer combina-
tions. We can observe that the combination a and g, which
includes the layers in the middle of the network, perform best.
Effect of Drop Probability. This part studies the effect of
different drop probability in random pixel masking. As afore-
mentioned, we use two drop probabilities at the start iteration
and the rest iterations. We denote these two probabilities as
p1 and p2. We change these two probabilities from 0.1 to
0.5 with the step of 0.1. As shown Fig. 5, the top and bot-
tom denote the performance of attacking two original models
(IncRes-v2 and Vgg-16), and two defense models (Adv-Inc-
v3 and Ens4-Inc-v3). We can observe that a large p1 with a
small p2 can perform well, which is probably because the ran-
Table 2: Success rate (%) of different methods attacking different
defense models. Source models are listed in the ﬁrst column and
target models are listed in the ﬁrst row.
Attack Adv- Adv- Ens3- Ens4- Ens- Inc-v3 IncRes-v2 Inc-v3 Inc-v3 IncRes-v2
Inc-v3
MIM 23.2 17.6 14.6 16.1 7.5
DIM 27.9 28.1 22.3 23.1 11.6
TIM 31.9 26.3 30.9 31.2 22.2
PIM 27.1 20.4 14.3 16.8 7.9
FIA 57.3 57.8 45.2 46.5 26.2
VIM 37.3 39.0 33.7 33.9 18.8
FMAA 68.1 69.3 51.4 49.8 27.9
PIDIM 33.4 27.6 19.5 21.2 10.2
TIDIM 46.7 40.9 44.4 45.7 33.5
PITIDIM 50.8 43.0 46.1 49.8 34.8
FIA+PIDIM 61.1 60.9 48.1 48.3 30.4
FIA+PITIDIM 63.7 57.3 61.9 63.0 51.8
FMAA+PIM 69.4 71.1 48.2 49.3 24.3
FMAA+PIDIM 72.6 73.4 53.2 54.1 31.2
FMAA+PITIM 75.7 69.0 74.6 75.3 62.8
FMAA+PITIDIM 77.8 70.6 76.4 75.0 62.9
IncRes-v2
MIM 26.4 30.7 21.0 24.4 11.9
DIM 33.9 43.3 32.7 31.1 20.5
TIM 40.2 44.7 41.5 41.5 38.2
PIM 30.7 29.0 19.0 20.4 10.9
FIA 53.6 57.4 47.4 45.9 35.5
VIM 45.0 60.5 48.6 46.0 38.2
FMAA 74.5 79.6 67.2 61.5 51.4
PIDIM 35.7 42.8 28.0 27.7 16.0
TIDIM 51.1 54.5 52.1 51.3 49.8
PITIDIM 59.9 63.7 57.7 59.5 55.0
FIA+PIDIM 59.6 62.5 51.0 47.2 37.3
FIA+PITIDIM 56.1 53.0 54.7 56.7 51.1
FMAA+PIM 77.8 84.2 67.0 61.4 47.4
FMAA+PIDIM 79.8 82.7 68.1 62.2 47.1
FMAA+PITIM 77.5 78.4 78.8 76.4 75.0
FMAA+PITIDIM 77.6 78.6 78.1 77.1 74.6
Res-v1-152
MIM 46.7 43.7 45.9 47.0 36.0
DIM 67.3 63.6 65.0 65.5 54.5
TIM 42.7 38.4 44.3 48.9 38.7
PIM 52.1 48.8 51.9 50.0 38.1
FIA 80.9 75.5 76.1 75.5 67.0
VIM 72.5 69.6 71.1 71.4 62.5
FMAA 85.7 80.8 80.4 80.0 70.1
PIDIM 72.3 69.3 68.7 67.8 56.3
TIDIM 53.4 47.2 57.2 59.7 47.3
PITIDIM 62.3 56.7 66.0 68.2 58.5
FIA+PIDIM 88.2 86.3 84.6 83.7 77.0
FIA+PITIDIM 68.8 65.8 70.4 74.7 65.5
FMAA+PIM 89.2 85.8 84.8 82.9 73.3
FMAA+PIDIM 91.7 90.1 88.8 87.8 81.8
FMAA+PITIM 71.7 68.3 73.1 76.5 66.5
FMAA+PITIDIM 72.3 69.1 75.4 78.7 67.4
Vgg-16
MIM 75.7 68.8 76.3 73.2 60.8
DIM 81.9 76.9 81.5 80.7 70.2
TIM 55.1 46.3 55.9 58.8 44.8
PIM 81.7 75.1 79.1 76.8 66.9
FIA 92.8 90.6 91.7 91.7 86.3
VIM 83.2 77.0 80.6 81.5 71.5
FMAA 95.3 91.6 94.3 94.2 88.6
PIDIM 83.8 78.4 82.2 81.3 71.1
TIDIM 60.9 52.6 62.4 65.8 52.1
PITIDIM 66.2 57.6 66.6 70.0 56.8
FIA+PIDIM 95.6 93.8 94.7 94.3 90.6
FIA+PITIDIM 76.0 72.6 79.2 82.5 72.4
FMAA+PIM 96.7 93.6 95.8 94.9 90.4
FMAA+PIDIM 97.0 94.5 96.5 96.2 91.0
FMAA+PITIM 74.4 68.8 78.2 79.7 68.6
FMAA+PITIDIM 75.2 71.6 79.5 81.9 70.8
dom transformation at the beginning can affect the following
iterations, such that a small p2 is sufﬁcient.
```

## 原文图表

![fig3-lambda-effect.png · PDF 第 4 页](assets/fig3-lambda-effect.png)
![fig4-layer-effect.png · PDF 第 6 页](assets/fig4-layer-effect.png)
![fig5-drop-probability.png · PDF 第 6 页](assets/fig5-drop-probability.png)

<!-- pdf-extraction:end -->
