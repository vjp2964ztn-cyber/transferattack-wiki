---
type: Ensemble-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Learning Transferable Adversarial Examples via Ghost Networks
section: experiment
resource: paper.pdf#page=4
sources:
- id: pdf
  resource: paper.pdf#page=4
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1812.03413v3
  title: Learning Transferable Adversarial Examples via Ghost Networks
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=4)

<!-- pdf-extraction:start -->

## 原文

```text
Experiments
In this section, we give a comprehensive experimental eval-
uation of the proposed Ghost Networks. In order to dis-
tinguish models trained from scratch and the ghost net-
works we generate, we call the former one the base net-
work or base model in the rest of this paper. We release
source code and provide additional experimental results in
https://github.com/LiYingwei/ghost-network.
Experimental Setup
Base Networks. 9 base models are used in our experiments,
including 6 normally trained models, i.e., Resnet v2-{50,
101, 152} (Res-{50, 101, 152}) (He et al. 2016b), Inception
Methods Settings Res-50 Res-101 Res-152 IncRes-v2 Inc-v3 Inc-v4 CCMT #S #L #I I- MI- I- MI- I- MI- I- MI- I- MI- I- MI-
Exp. S1 B 1 1 1 16.3 29.4 17.8 31.3 16.7 29.6 8.3 20.0 5.3 13.7 7.3 18.4 1
Exp. S2 M 1 1 1 8.4 17.4 6.1 19.9 6.4 17.9 5.7 15.2 1.7 5.6 1.9 7.2 1
Exp. S3 M 1 10 10 23.4 39.4 23.7 40.1 21.1 38.0 11.2 26.8 6.3 17.6 10.0 22.4 1
Exp. S4 M 10 1 10 28.8 44.5 29.9 43.2 25.6 41.9 13.1 30.4 6.3 17.9 9.3 25.6 10
Exp. S5 M 10 10 100 35.9 50.6 35.9 51.4 60.1 64.9 14.6 33.3 12.3 28.3 19.4 37.4 10
Table 1: The average black-box attack rate (%) comparison of different methods over two iterative methods, “I-” for I-FGSM
and “MI-” for MI-FGSM. MT denotes model type (either B for the base model, or M for ghost networks), #I denotes the
number of intrinsic models, and #S (or #L) denotes the number of models for standard (or longitudinal) ensemble in each
iteration (branch). CC denotes the computational cost, which is a relative value and we set the CC of Exp. S1 as 1. We marked
all highest attack success rate under the same CC in boldface.
Res-50Res-101Res-152IncRes-v2Inc-v3Inc-v4Inc-v3 ens3 IncRes-v2 ens Inc-v3 ens4
0
0.2
0.4
0.6
0.8
1
Attack Rate
Exp. S1
Exp. S2
Exp. S3
Exp. S4
Exp. S5
(a)
Res-50Res-101Res-152IncRes-v2Inc-v3Inc-v4Inc-v3 ens3 IncRes-v2 ens Inc-v3 ens4
0
0.2
0.4
0.6
0.8
1
Attack Rate
Exp. S1
Exp. S2
Exp. S3
Exp. S4
Exp. S5 (b)
Res-50Res-101Res-152IncRes-v2Inc-v3Inc-v4Inc-v3 ens3 IncRes-v2 ens Inc-v3 ens4
0
0.2
0.4
0.6
0.8
1
Attack Rate
Exp. S1
Exp. S2
Exp. S3
Exp. S4
Exp. S5 (c)
Res-50Res-101Res-152IncRes-v2Inc-v3Inc-v4Inc-v3 ens3 IncRes-v2 ens Inc-v3 ens4
0
0.2
0.4
0.6
0.8
1
Attack Rate
Exp. S1
Exp. S2
Exp. S3
Exp. S4
Exp. S5 (d)
Figure 6: The attack rate (%) comparison when attacking Res-50 (a)(b) and Inc-v3 (c)(d) with I-FGSM (a)(c) and MI-FGSM
(b)(d).
Methods Settings Attack Rate CCMT #B #S #L #I I- MI-
Exp. M1 B 1 1 1 1 25.5 37.2 1
Exp. M2 B 3 3 1 3 33.6 46.8 3
Exp. M3 M 1 3 1 3 28.9 37.2 3
Exp. M4 M 3 3 1 3 26.3 40.8 3
Exp. M5 M 1 3 10 30 38.3 52.5 3
Exp. M6 M 3 3 10 30 41.1 54.3 3
Table 2: The comparison of attack rate (%) of multi-model
attack. “I-”, “MI-”, MT, #S, #L, #I and CC have the same
meaning as in Table 1. #B denotes the number of base mod-
els. We test on the 9 networks described in the Experimen-
tal Setup section and report the average performances.
v3 (Inc-v3) (Szegedy et al. 2017), Inception v4 (Inc-v4) and
Inception Resnet v2 (IncRes-v2) (Szegedy et al. 2016), and 3
adversarially-trained models (Tram`er et al. 2018) , i.e., Inc-
v3ens3, Inc-v3ens4 and IncRes-v2ens.
Datasets. Because it is less meaningful to attack images that
are originally misclassiﬁed, following Xie et al. (2019), we
select 5000 images from the ILSVRC 2012 validation set,
which can be correctly classiﬁed by all the 9 base models.
Attacking Methods. We employ two iteration-based attack
methods mentioned in the Backgrounds section to evaluate
the adversarial robustness, i.e., I-FGSM and MI-FGSM.
Parameter Speciﬁcation. If not speciﬁed otherwise, we fol-
low the default settings in Kurakin, Goodfellow, and Bengio
(2017a), i.e., step size α = 1 and the total iteration number
N = min(ϵ + 4, 1.25ϵ). We set the maximum perturbation
ϵ = 8 (the iteration number N = 10 in this case). For the
momentum term, the decay factor µ is set to be 1 as in Dong
et al. (2018).
Analysis of Ghost Networks
In order to learn adversarial examples with good transfer-
ability, there are generally two requirements for the intrinsic
models. First, each model should have a low test error. Sec-
ond, different models should be diverse (i.e., converge at dif-
ferent local minima). To show the generated ghost networks
are qualiﬁed for adversarial attack, we experiment with the
whole ILSVRC 2012 validation set.
Descriptive Capacity. In order to quantitatively measure the
descriptive capacity of the generated ghost networks, we plot
the relationship between the magnitude of erosion Λ and
top-1 classiﬁcation accuracy.
We apply dropout erosion to non-residual networks (Inc-
v3 and Inc-v4) and skip connection erosion to residual net-
works (Res-50, Res-101, Res-152 and IncRes-v2). Fig. 4 (a)
and (b) present the accuracy curves of the dropout erosion
and skip connection erosion, respectively.
The classiﬁcation accuracies of different models are nega-
tively correlated to the magnitude of erosion Λ as expected.
By choosing the performance drop approximately equal to
10% as a threshold, we can determine the value of Λ in-
dividually for each network. Speciﬁcally, in our following
experiments, Λs are 0.006, 0.012, 0.22, 0.16, 0.12 and 0.08
for Inc-v3, Inc-v4, Res-50, Res-101, Res-152, and IncRes-
v2 respectively unless otherwise speciﬁed. As emphasized
throughout this paper, it is extremely cheap to generate a
huge number of ghost networks that still preserve relative
low error rates.
Model Diversity. To measure diversity, we use Res-50 as
the backbone model. We denote the base Res-50 described
in the Experimental Setup section as Res-50-A, and inde-
pendently train two additional models with the same archi-
tecture, denoted by Res-50-B and Res-50-C. Meanwhile, we
apply skip connection erosion to Res-50-A, then obtain three
ghost networks denoted as Res-50S-A, Res-50S-B, and Res-
50S-C, respectively.
We employ the Jensen-Shannon Divergence (JSD) as the
evaluation metric for model diversity. Concretely, we com-
pute the pairwise similarity of the output probability distri-
bution (i.e., the predictions after softmax layer) for each pair
of networks as in Huang et al. (2017). Given any image, let
X and Y denote the softmax outputs of two networks, then
JSD(X||Y ) = 1 2D(X‖Z) + 1 2D(Y‖Z), (12)
where Z is the average of X and Y , i.e., Z = (X + Y )/2.
D(·) is the Kullback-Leibler divergence.
In Fig. 5, we report the averaged JSD for all pairs of
networks over the ILSVRC 2012 validation set. As can be
drawn, the diversity among ghost networks is comparable or
even more signiﬁcant than independently trained networks.
Based on the analysis of descriptive capacity and model
diversity, we can see that generated ghost networks can pro-
vide accurate yet diverse descriptions of the data manifold,
which is beneﬁcial to learn transferable adversarial exam-
ples as we will experimentally prove below.
Single-model Attack
Firstly, we evaluate the ghost networks in single-model at-
tack, where attackers can only access one base model B
trained from scratch. To demonstrate the effectiveness of our
method, we design ﬁve experimental comparisons. The set-
ting, black-box attack success rate, and properties are shown
in Table 1. The difference among ﬁve experiments is the type
of model to attack, the number of models ensembled by stan-
dard ensemble (Liu et al. 2017) in each iteration, and the
number of models ensembled by longitudinal ensemble in
each branch of the standard ensemble. For example, Exp. S5
combines two ensemble methods, that is, we do a standard
ensemble of 10 models for each iteration of attack and a lon-
gitudinal ensemble of 10 models. Therefore, in Exp. S5, the
intrinsic number of models is 100.
We attack 6 normally-trained networks and test on all the
9 networks (include 3 adversarially-trained networks). The
attack rate is shown in Table 1. To save space, we report the
average attack rate for black-box models. Individual cases
are shown in Fig. 6.
As can be drawn from Table 1, a single ghost network
is worse than the base network (Exp. S2 vs. Exp. S1), be-
cause the descriptive power of ghost networks is inferior
to base networks. However, by leveraging the longitudinal
ensemble, our work achieves a much higher attack rate in
most settings (Exp. S3 vs. Exp. S1). This observation ﬁrmly
demonstrates the effectiveness of ghost networks in learning
transferable adversarial examples. It should be mentioned
that the computational cost of Exp. S3 almost remains the
same as Exp. S1 for two reasons. First, the 10 ghost net-
works used in Exp. S3 are not trained but eroded from the
base model and used on-the-ﬂy. Second, multiple ghost net-
works are fused via the longitudinal ensemble, instead of the
standard ensemble method in Liu et al. (2017).
The proposed ghost networks can also be fused via the
standard ensemble method, as shown in Exp. S4. In this case,
we achieve a higher attack rate at the sacriﬁce of computa-
tional efﬁciency. This observation inspires us to combine the
standard ensemble and the longitudinal ensemble as shown
in Exp. S5. As we can see, Exp. S5 consistently beats all the
compared methods in all the black-box settings. Of course,
Exp. S5 is as computational expensive as Exp. S4. However,
the additional computational overhead stems from the stan-
dard ensemble rather than longitudinal ensemble.
Note that in all the experiments presented in Table 1,
we use only one individual base model. Even in the case
of Exp. S3, all the to-be-fused models are ghost networks.
However, the generated ghost networks are never stored or
trained, meaning no extra space complexity. Therefore, the
beneﬁt of ghost networks is obvious. Especially when com-
paring Exp. S5 and Exp. S1, ghost networks can achieve a
substantial improvement in black-box attack.
Based on the experimental results above, we arrive at a
similar conclusion as Liu et al. (2017): the number of intrin-
sic models is essential to improve the transferability of ad-
versarial examples. However, a different conclusion is that it
is less necessary to train different models independently. In-
stead, ghost networks is a computationally cheap alternative
enabling good performance. When the number of intrinsic
models increases, the attack rate will increase. We will fur-
ther exploit this phenomenon in multi-model attack.
In Fig. 6, we select two base models, i.e., Res-50, and Inc-
v3, to attack and present their performances when testing on
all the 9 base models. It is easy to observe the improvement
of transferability by adopting ghost networks.
Multi-model Attack
We evaluate ghost networks in multi-model setting, where
attackers have access to multiple base models.
Same Architecture and Different Parameters We ﬁrstly
evaluate a simple setting of multi-model attack, where base
models share the same network architecture but have differ-
ent weights. The same three Res-50 models as in the Anal-
ysis of Ghost Networks section are used. The settings of 6
experiments are shown in Table 2. Besides a new parameter
#B (the number of trained-from-scratch models), others are
the same as the single model attack setting. When #B is 1,
we will use Res-50-A as the only one base model, and set-
tings are the same as single-model attack. When #B is 3, #S
is always 3, and each branch of the standard ensemble is as-
signed to a different base model. In Exp. M4 and Exp. M6,
the ghost network(s) in each standard ensemble branch will
Methods Hold-out Ensemble -Res-50 -Res-101 -Res-152 -IncRes-v2 -Inc-v3 -Inc-v4 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
I-FGSM 71.08 71.16 67.92 46.60 59.98 50.86 15.94 8.54 13.72
I-FGSM + ours 80.22 79.80 77.02 60.20 73.18 67.84 25.80 13.56 21.42
MI-FGSM 79.32 79.14 77.26 64.24 72.22 66.64 29.98 16.66 26.16
MI-FGSM + ours 87.14 86.14 84.64 74.18 82.06 79.18 39.56 21.24 32.68
Table 3: The attack rate (%) comparison of multi-model attack. “Ensemble” means attack all 6 naturally-trained models. “Hold-
out” means attack 5 out of 6 models. The sign “-” indicates the name of the hold-out model.
Methods Black-box Attack White-box Attack TsAIL iyswim Anil Thomas Average Inc-v3 adv IncRes-v2 ens Inc-v3 Average
No.1 Submission 13.60 43.20 43.90 33.57 94.40 93.00 97.30 94.90
No.1 Submission+ours 14.80 52.28 51.68 39.59 97.62 96.00 95.48 96.37
Table 4: The attack rate (%) comparison in the NeurIPS 2017 Adversarial Challenge.
be generated by the base model assigned to that branch.
The adversarial examples generated by each method are
used to test on all the 9 models. We report the average attack
rates in Table 2. It is easy to understand that Exp. M2 per-
forms better than Exp. M1, Exp. M3, and Exp. M4 as it has
three independently trained models. However, by comparing
Exp. M5 with Exp. M2, we observe a signiﬁcant improve-
ment of attack rate. For example, By using MI-FGSM as the
attack method, Exp. M5 beats Exp. M2 by 6.70. Although
Exp. M5 only has 1 base model and Exp. M2 has 3, Exp. M5
actually fuses 30 intrinsic models. Such a result further sup-
ports our previous claim that the number of intrinsic models
is essential, but it is less necessary to obtain them by train-
ing from scratch independently. Similarly, Exp. M6 yields
the best performance as it has 3 independently trained mod-
els and 30 intrinsic models.
Different Architectures Besides the baseline comparison
above, we then evaluate ghost networks in the multi-model
setting following Liu et al. (2017). We attack an ensemble of
5 out of 6 normally-trained models in this experiment, then
test the hold-out network (black-box setting). We also attack
an ensemble of 6 normally-trained models and test on the 3
adversarially-trained networks to evaluate the transferability
of the generated adversarial examples in black-box attack.
The results are summarized in Table 3, the performances
in black-box attack are signiﬁcantly improved. For exam-
ple, when holding out Res-50, our method improves the
performance of I-FGSM from 71.08 to 80.22, and that of
MI-FGSM from 79.32 to 87.14. When testing on the three
adversarially-trained networks, the improvement is more no-
table. These results further testify the ability of ghost net-
works to learn transferable adversarial examples.
NeurIPS 2017 Adversarial Challenge
Finally, we evaluate our method in a benchmark test of
the NeurIPS 2017 Adversarial Challenge (Kurakin et al.
2018). For performance evaluation, we use the top-3 defense
submissions (black-box models), i.e., TsAIL1, iyswim2 and
1https://github.com/lfz/Guided-Denoise
2https://github.com/cihangxie/NIPS2017 adv challenge defense
Anil Thomas3, and three ofﬁcial baselines (white-box mod-
els), i.e., Inc-v3adv, IncRes-v2ens and Inc-v3. The test dataset
contains 5000 images with the same 1000-class labels as Im-
ageNet (Deng et al. 2009).
Following the experimental setting of the No.1 attack sub-
mission (Dong et al. 2018), we attack on an ensemble of
Inc-v3, IncRes-v2, Inc-v4, Res-152, Inc-v3ens3, Inc-v3ens4,
IncRes-v2ens and Inc-v3adv (Kurakin, Goodfellow, and Ben-
gio 2017b). The ensemble weights are set to 1/7.25 equally
for the ﬁrst seven networks and 0.25/7.25 for Inc-v3adv. The
total iteration number is set to 10, and the maximum pertur-
bation ϵ is randomly selected from {4, 8, 12, 16}. The step
size α = ϵ/10. The results are summarized in Table 4. Con-
sistent with previous experiments, we observe that by apply-
ing ghost networks, the performance of the No. 1 submission
can be signiﬁcantly improved, especially with black-box at-
tack. For example, the average performance of black-box
attack is changed from 33.57 to 39.59, an improvement of
6.02. The most remarkable improvement is achieved when
testing on iyswim, where ghost networks leads to an im-
provement of 9.08. This suggests that our proposed method
can generalize well to other defense mechanisms.
```

<!-- pdf-extraction:end -->
