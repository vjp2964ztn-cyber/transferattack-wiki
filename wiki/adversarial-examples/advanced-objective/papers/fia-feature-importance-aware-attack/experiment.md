---
type: Advanced objective
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T07:37:12+00:00'
paper_title: Feature Importance-aware Attack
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
sarial images without any constraints. For FDA, although
it introduced a similar idea of utilizing feature activation to
guide the optimization, i.e., features that support the ground
truth should be suppressed, while those that do not sup-
port the ground truth should be enhanced. However, FDA
uses the mean across channels as the distinguishable crite-
rion, which cannot effectively avoid model-specific infor-
mation. By contrast, the proposed FIA provides more in-
trinsic feature importance by the aggregate gradient, and
hence achieving higher transferable adversarial examples.
Quantitative comparison in the experimental evaluations
demonstrate the superior performance of the proposed FIA.
5. Experimental Evaluation
5.1. Experiment Setup
Dataset: For fair comparison, we follow the previous
works [6, 8] to use the ImageNet-compatible dataset [1],
7643
Table 2. Success rate of different attacks against defense models. The first column shows source models, and the first row lists target
models. FIA is our method and FIA+PITIDIM is the combination of FIA and PITIDIM. The best results are highlighted in bold.
Attack Adv-Inc-v3 Adv-IncRes-v2 Ens3-Inc-v3 Ens4-Inc-v3 Ens-IncRes-v2
MIM 22.9% 17.5% 15.4% 15.8% 7.8%
DIM 26.0% 24.5% 17.8% 20.8% 10.0%
TIM 32.0% 26.4% 30.1% 32.5% 22.4%
PIM 34.3% 30.2% 33.3% 38.4% 26.2%
TIDIM 40.7% 37.1% 40.8% 42.3% 30.4%
PITIDIM 41.6% 33.9% 43.1% 47.3% 31.4%
FIA 54.5% 54.9% 43.9% 42.0% 23.5%
Inc-v3
FIA+PITIDIM 64.8% 59.0% 62.5% 63.2% 50.9%
MIM 25.5% 29.9% 21.4% 22.7% 12.5%
DIM 33.1% 42.9% 30.5% 29.7% 19.0%
TIM 40.0% 43.5% 39.5% 41.5% 38.4%
PIM 39.0% 35.3% 39.4% 42.2% 32.8%
TIDIM 50.4% 55.7% 50.1% 49.5% 48.1%
PITIDIM 53.8% 55.2% 54.7% 54.5% 50.6%
FIA 54.9% 56.8% 46.9% 44.7% 37.4%
IncRes-v2
FIA+PITIDIM 55.1% 52.9% 54.9% 56.2% 50.6%
MIM 36.9% 34.8% 36.2% 37.4% 22.0%
DIM 54.3% 54.6% 53.3% 50.4% 33.5%
TIM 41.5% 37.5% 43.1% 47.6% 34.1%
PIM 40.7% 38.9% 46.9% 51.8% 38.8%
TIDIM 52.4% 48.6% 57.5% 61.1% 46.3%
PITIDIM 51.9% 49.0% 58.6% 64.8% 47.9%
FIA 70.1% 66.7% 61.4% 60.3% 41.7%
Res-152
FIA+PITIDIM 66.3% 62.5% 69.6% 72.7% 61.4%
MIM 64.3% 61.1% 64.3% 64.3% 45.0%
DIM 69.9% 66.2% 70.3% 67.8% 49.9%
TIM 52.8% 46.2% 55.1% 55.3% 41.6%
PIM 51.9% 43.2% 50.2% 56.3% 39.9%
TIDIM 59.1% 48.2% 59.6% 60.3% 47.9%
PITIDIM 51.0% 44.6% 55.6% 60.7% 43.1%
FIA 87.8% 86.3% 85.6% 86.0% 70.8%
Vgg-16
FIA+PITIDIM 74.7% 71.4% 77.3% 80.1% 67.0%
which consists of 1000 images and was used for NIPS 2017
adversarial competition.
Target Models: The proposed FIA is validated on twelve
state-of-the-art classification models, including seven nor-
mally trained models* and five adversarially trained mod-
els† (i.e., defense models). The normally trained mod-
els are Inception-V3 (Inc-v3) [29], Inception-V4 (Inc-
v4) [28], Inception-ResNet-V2 (IncRes-v2) [28], ResNet-
V1-50 (Res-50) [11], ResNet-V1-152 (Res-152) [11],
VGG16 (Vgg-16) [26], and VGG19 (Vgg-19) [26]. With
adversarial training [19, 32], the corresponding defense
models are Adv-Inc-v3, Adv-IncRes-v2, Ens3-Inc-v3,
Ens4-Inc-v3, and Ens-IncRes-v2.
Baseline Attacks: To demonstrate the effectiveness of the
proposed FIA, we compare it to diverse state-of-the-art at-
tack methods, e.g., MIM [5], DIM [35], TIM[6], PIM [8], as
well as combined versions of these methods i.e., TIDIM [6],
PIDIM [8] and PITIDIM [8]. In addition, recent feature-
level attacks are also involved, i.e., NRDM [24], FDA [7].
Parameter Settings: In all experiments, the maximum per-
turbation ϵ = 16, the iteration T = 10, and the step size
* https://github.com/tensorflow/models/tree/master/research/slim
† https://github.com/tensorflow/models/tree/archive/research/adv_imagenet_
models
α = ϵ/T = 1.6 (recap Algorithm 1). For the baseline at-
tacks, the transform probability is 0.7 in DIM, and the ker-
nel size is 15 for TIM. Since settings of PIM will vary with
target models and the ways of method combination, we will
specifically detail its settings (i.e., the amplification factor
β, project factor γ, and project kernel size kw) in each re-
lated experiment. In the proposed FIA, the drop probabil-
ity pd = 0.3 when attacking normally trained models and
pd = 0.1 when attacking defense models, and the ensemble
number N = 30 in aggregate gradient. For feature-level at-
tacks, we choose the same layer, i.e., Mixed 5b for Inc-V3,
Conv3 3 for Vgg-16, Conv 4a for InRes-V2, and the last
layer of second block for Res-152.
5.2. Comparison of Transferability
To quantitatively compare the transferability between the
proposed FIA and the baselines, we choose Inc-v3, IncRes-
v2, Res-152, Vgg-16 as the source model, respectively, and
attack the other normally trained models (Table 1) and de-
fense models (Table 2). Please note that TIM is not included
in Table 1 because it is designed for defense models. For
qualitative comparison, please refer to the supplementary.
Attacking Normally Trained Models. We follow the set-
7644
Table 3. Success rate of different attacks against defense models
when using an ensemble model which contains Res-50, Res-152,
Vgg-16, and Vgg-19. The best results are highlighted in bold.
Attack Adv- Inc-v3 Adv- IncRes-v2 Ens3- Inc-v3 Ens4- Inc-v3 Ens- IncRes-v2
MIM 71.0% 69.6% 70.6% 71.3% 51.7%
DIM 81.2% 83.6% 81.6% 79.8% 65.9%
TIM 68.0% 63.9% 70.7% 72.7% 60.7%
PIM 72.1% 66.4% 76.3% 79.3% 68.2%
TIDIM 74.4% 68.3% 75.9% 77.8% 67.1%
PITIDIM 72.1% 66.4% 76.3% 79.3% 68.2%
FIA 90.9% 90.0% 88.0% 88.4% 75.8%
tings in [8], i.e., β = 10, γ = 16 for PIM, and β = 2.5,
γ = 2 for PIDIM which is the combined version of PIM and
DIM. The project kernel size kw = 3 for the two methods.
As shown in Table 1, our method significantly outperforms
the other methods for the transferable attack, improving the
success rate by 9.5% on average. In particular, the suc-
cess rate of FIA against each of the normally trained mod-
els consistently achieves over 90% with the source model
of Vgg-16, while the other methods may drop to around
60% in the transferable attack. Our method can be eas-
ily adapted to other methods to further improve the trans-
ferability, e.g., FIA+PIDIM is the combination of FIA and
PIDIM (β = 2.5, γ = 2 and kw = 3), which results in 1%
∼ 10% increase of success rate. Finally, compared to other
feature-level attacks, i.e., NRDM and FDA, FIA performs
the best in ALL cases (white-box attack and black-box at-
tack), which demonstrates the effectiveness of the proposed
aggregate gradient in locating critical object-aware features
that dominate the decision across different models.
The results in Table 1 also give insight into relation be-
tween model complexity and transferability, i.e., less com-
plicated/smaller models tend to yield higher transferable ad-
versarial examples (on the premise that the models should
achieve similar classification accuracy). For instance, it gets
the highest success rate when using Vgg-16 as the source
model. Intuitively, those larger models (e.g., IncRes-v2 and
Res-152) provide a larger search space, making it more dif-
ficult to avoid local optimum.
Attacking Defense Models Since defense models are
trained adversarially thus showing strong robustness to ad-
versarial examples. In Table 2, the other feature-level at-
tacks are not listed because of their bad performance. In
PIM, we follow the suggestion from [8] to remove the mo-
mentum term since it may hinder the performance of at-
tacking defense models. The settings of PIM and its com-
binations are β = 10, γ = 16, and kw = 7. As shown
in Table 2, FIA or the correspondingly combined version
FIA+PITIDIM (β = 2.5, γ = 2.0, and kw = 7) outper-
forms other methods. In most cases, FIA+PITIDIM and
FIA rank the top two, and FIA+PITIDIM would further im-
prove the transferability as compared to FIA. In average,
our approach increases the success rate by about 12.8% in
5 10 15 20 25 30 35 40
Ensemble Number
66
68
70
72
74
76
78
80Attack Success Rate
Target Model: IncRes-v2
p_d=0.5
p_d=0.4
p_d=0.3
p_d=0.2
p_d=0.1
5 10 15 20 25 30 35 40
Ensemble Number
64
66
68
70
72Attack Success Rate
Target Model: Vgg-16
p_d=0.5
p_d=0.4
p_d=0.3
p_d=0.2
p_d=0.1
5 10 15 20 25 30 35 40
Ensemble Number
37
40
43
46
49
52
55Attack Success Rate
Target Model: Adv-Inc-v3
p_d=0.5
p_d=0.4
p_d=0.3
p_d=0.2
p_d=0.1
5 10 15 20 25 30 35 40
Ensemble Number
25
30
35
40
45Attack Success Rate
Target Model: Ens4-Inc-v3
p_d=0.5
p_d=0.4
p_d=0.3
p_d=0.2
p_d=0.1
Figure 5. Effect of the drop probability and ensemble number on
attack success rate. The adversarial examples are generated by
FIA with different parameter setting against the source model Inc-
v3. The drop probability changes from 0.1 to 0.5 with the step of
0.1, and the ensemble number varies from 5 to 40 with the step
of 5. The top row are success rates of attacking two normally
trained models IncRes-v2 and Vgg-16, and the bottom are results
of attacking two defense models Adv-Inc-v3 and Ens4-Inc-v3.
attacking defense models as compared to the other methods.
Since the relatively lower transferability in attacking de-
fense models, we further improve transferability by gener-
ating adversarial examples on an ensemble of models [21],
which prevents adversarial examples from falling into local
optimum of a single model. Following the setting in [8],
i.e., β = 5 and γ = 8 for PIM and its combined versions,
the results are shown in Table 3, where all methods are im-
proved, and our method still outperforms the others.
5.3. Effect of Parameters in Aggregate Gradient
There are three parameters, i.e., drop probability pd, en-
semble number N , and layer k (Eq. 3), which affects the
performance of the proposed FIA. For the first two param-
eters, we adopt Inc-v3 as the source model and modify pd
from 0.1 to 0.5 with the step of 0.1. For each pd, N is it-
erated from 5 to 40 with the step of 5. Fig. 5 illustrates the
effect of pd and N by attacking IncRes-v2, Vgg-16, Adv-
Inc-V3, and Ens4-Inc-v3, where the drop probability and
ensemble number affect the success rate in a roughly con-
sistent manner across different target models.
More specifically, the drop probability pd plays an im-
portant role in affecting the success rate, and such effect
tends to be consistent across different target models. A large
pd (e.g., 0.5) will destroy important structural information
7645
Conv_2b Conv_4a Mixed5b Mixd6a Mixed7a
Layer Name
20
40
60
80
100Attack Success Rate
Source Model: Inc-v3
Inc-v3
Inc-v4
IncRes-v2
Res-152
Vgg-16
Adv-Inc-v3
Ens4-Inc-v3
Ens-IncRes-v2
Conv1_2 Cnov2_2 Conv3_3 Conv4_3 Conv5_3
Layer Name
40
50
60
70
80
90
100Attack Success Rate
Source Model: Vgg-16
Inc-v3
Inc-v4
IncRes-v2
Res-152
Vgg-16
Adv-Inc-v3
Ens4-Inc-v3
Ens-IncRes-v2
Figure 6. Effect of layer choice on attack success rate. Different
layers from the source models (i.e., Inc-v3 and Vgg-16) are se-
lected to generate adversarial examples, whose success rates are
reported against different target models.
of an image, thus significantly reducing the success rate.
Therefore, an optimal pd for attacking normally trained
models is between 0.2 and 0.3, and it should be around 0.1
if attacking defense models. For the ensemble number N , a
larger N tends to yield a higher success rate but will satu-
rate gradually. Finally, we determine the ensemble number
N = 30, drop probability pd = 0.3 against normally trained
models, and pd = 0.1 against defense models.
Feature-level attacks are significantly affected by the
choice of feature layer k since early layers of DNNs may
be working to construct a basic feature set which is usu-
ally data-specific, and further layers may process these
extracted features to maximize the classification accuracy
of the model which makes the features become model-
specific [16]. Therefore, early layers have not learned
salient features and semantic concepts of the true classes,
and later layers are model-specific that should be avoided in
transferable attacks. By contrast, middle layers have well-
separated class representations and they are not highly cor-
related to the model architecture, thus middle layers are the
best choice to be attacked for better transferability. The
same conclusion can be drawn from Fig. 6, which reports
the success rate of attacking different target models by ad-
versarial examples optimized on different source model lay-
ers. Based on this conclusion, we first select a few mid-
dle layers for each source model and determine the final
attacked layer according to the empirical results.
5.4. Ablation Study
The key of the proposed FIA is the aggregate gradient
∆, which significantly boosts the transferability as demon-
strated in the aforementioned results. To highlight the con-
tribution of aggregate gradient, we conduct the ablation
study to compare the performance of objectives with and
without aggregate gradient. We construct three objective
functions as express in the following, where L1 optimizes
the feature divergence without constraints like most of the
baseline methods, and L3 is equivalent to our proposed loss
(Eq. 4). The L2 uses non-aggregate gradient ∆clean, i.e.,
Inc-v3 Inc-v4 IncRes-v2 Res-152 Vgg-16 Adv-Inc-v3 Ens4-Inc-v3Ens-IncRes-V2
Target Model
0
20
40
60
80
100Attack Success Rate
Source Model: Inc-v3
L1
L2
L3
Inc-v3 Inc-v4 IncRes-v2 Res-152 Vgg-16 Adv-Inc-v3 Ens4-Inc-v3Ens-IncRes-V2
Target Model
0
20
40
60
80
100Attack Success Rate
Source Model: Vgg-16
L1
L2
L3
Figure 7. Effect of aggregate gradient on attack success rate. L1
optimizes feature distortion without gradient guidance, L2 uses
raw gradient, and L3 adopts aggregate gradient.
gradient from the original clean image. Fig. 7 shows the
success rate using the three losses, respectively.
L1 =
∑ ⏐⏐fk(x) − fk(xadv ) ⏐⏐ , (8)
L2 =
∑
(∆clean ⊙ (fk(x) − fk(xadv ))), (9)
L3 =
∑
(∆ ⊙ (fk(x) − fk(xadv ))). (10)
The proposed loss L3 outperforms the others by a large
margin in all case, indicating effectiveness of the proposed
aggregate gradient.
```

<!-- pdf-extraction:end -->
