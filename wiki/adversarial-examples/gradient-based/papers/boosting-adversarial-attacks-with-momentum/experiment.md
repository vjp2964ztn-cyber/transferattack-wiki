---
type: Gradient-based
title: Experiment
description: 查阅数据与模型设置、单模型基线和集成对照，并定位 Table 1–3 和竞赛结果。
status: draft
coverage: partial
tags:
- paper
paper_title: Boosting Adversarial Attacks with Momentum
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1710.06081v3
  title: Boosting Adversarial Attacks with Momentum
related:
- method.md
- acknowledge.md
- conclusion.md
- appendix.md
- ../../../thoughts/notes/dim-confound.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
4. Experiments
In this section, we conduct extensive experiments on
the ImageNet dataset [19] to validate the effectiveness of
the proposed methods. We ﬁrst specify the experimen-
tal settings in Sec. 4.1. Then we report the results for
attacking a single model in Sec. 4.2 and an ensemble of
models in Sec. 4.3. Our methods won both the NIPS
2017 Non-targeted and Targeted Adversarial Attack com-
petitions, with the conﬁgurations introduced in Sec. 4.4.
4.1. Setup
We study seven models, four of which are normally
trained models—Inception v3 (Inc-v3) [22], Inception v4
(Inc-v4), Inception Resnet v2 (IncRes-v2) [21], Resnet v2-
152 (Res-152) [7] and the other three of which are trained
by ensemble adversarial training—Inc-v3ens3, Inc-v3ens4,
IncRes-v2ens [24]. We will simply call the last three models
as “adversarially trained models” without ambiguity.
It is less meaningful to study the success rates of attacks
if the models cannot classify the original image correctly.
Therefore, we randomly choose 1000 images belonging to
the 1000 categories from the ILSVRC 2012 validation set,
which are all correctly classiﬁed by them.
In our experiments, we compare our methods to one-
step gradient-based methods and iterative methods. Since
optimization-based methods cannot explicitly control the
distance between the adversarial examples and the corre-
sponding real examples, they are not directly comparable to
ours, but they have similar properties with iterative meth-
ods as discussed in Sec. 2.1. For clarity, we only report the
results based on L∞ norm bound for non-targeted attacks,
and leave the results based on L2 norm bound and targeted
attacks in the supplementary material. The ﬁndings in this
paper are general across different attack settings.
4.2. Attacking a single model
We report in Table 1 the success rates of attacks against
the models we consider. The adversarial examples are gen-
erated for Inc-v3, Inc-v4, InvRes-v2 and Res-152 respec-
tively using FGSM, iterative FGSM (I-FGSM) and MI-
FGSM attack methods. The success rates are the misclassi-
ﬁcation rates of the corresponding models with adversarial
images as inputs. The maximum perturbation ϵ is set to 16
among all experiments, with pixel value in [0, 255]. The
number of iterations is 10 for I-FGSM and MI-FGSM, and
the decay factor µ is 1.0, which will be studied in Sec. 4.2.1.
From the table, we can observe that MI-FGSM remains
as a strong white-box adversary like I-FGSM since it can at-
tack a white-box model with a near 100% success rate. On
the other hand, it can be seen that I-FGSM reduces the suc-
cess rates for black-box attacks than one-step FGSM. But
by integrating momentum, our MI-FGSM outperforms both
FGSM and I-FGSM in black-box attacks signiﬁcantly. It
obtains more than 2 times of the success rates than I-FGSM
in most black-box attack cases, demonstrating the effective-
ness of the proposed algorithm. We show two adversarial
images in Fig. 1 generated for Inc-v3.
It should be noted that although our method greatly im-
proves the success rates for black-box attacks, it is still inef-
fective for attacking adversarially trained models (e.g., less
than 16% for IncRes-v2ens) in the black-box manner. Later
we show that ensemble-based approaches greatly improve
the results in Sec. 4.3. Next, we study several aspects of
MI-FGSM that are different from vanilla iterative methods,
to further explain why it performs well in practice.
4.2.1 Decay factor µ
The decay factor µ plays a key role for improving the suc-
cess rates of attacks. If µ = 0, momentum-based iterative
5
Decay Factor 7
0 0.20.40.60.8 1 1.21.41.61.8 2
Success Rate (%)
0
20
40
60
80
100
Inc-v3
Inc-v4
IncRes-v2
Res-152
Figure 2. The success rates (%) of the adversarial examples gener-
ated for Inc-v3 against Inc-v3 (white-box), Inc-v4, IncRes-v2 and
Res-152 (black-box), with µ ranging from 0.0 to 2.0.
Number of Iterations
1 2 3 4 5 6 7 8 9 10
Success Rate (%)
0
20
40
60
80
100
Inc-v3 vs. MI-FGSM
Inc-v3 vs. I-FGSM
Inc-v4 vs. MI-FGSM
Inc-v4 vs. I-FGSM
IncRes-v2 vs. MI-FGSM
IncRes-v2 vs. I-FGSM
Res-152 vs. MI-FGSM
Res-152 vs. I-FGSM
Figure 3. The success rates (%) of the adversarial examples gener-
ated for Inc-v3 model against Inc-v3 (white-box), Inc-v4, IncRes-
v2 and Res-152 (black-box). We compare the results of I-FGSM
and MI-FGSM with different iterations. Please note that the curves
of Inc-v3 vs. MI-FGSM and Inc-v3 vs. I-FGSM overlap together.
methods trivially turn to vanilla iterative methods. There-
fore, we study the appropriate value of the decay factor.
We attack Inc-v3 model by MI-FGSM with the perturba-
tion ϵ = 16, the number of iterations 10, and the de-
cay factor ranging from 0.0 to 2.0 with a granularity 0.1.
We show the success rates of the generated adversarial ex-
amples against Inc-v3, Inc-v4, IncRes-v2 and Res-152 in
Fig. 2. The curve of the success rate against a black-box
model is unimodal whose maximum value is obtained at
around µ = 1.0. When µ = 1.0, another interpretation of
gt deﬁned in Eq. (6) is that it simply adds up all previous
gradients to perform the current update.
4.2.2 The number of iterations
We then study the effect of the number of iterations on the
success rates when using I-FGSM and MI-FGSM. We adopt
the same hyper-parameters (i.e., ϵ = 16, µ = 1.0) for at-
tacking Inc-v3 model with the number of iterations ranging
from 1 to 10, and then evaluate the success rates of adversar-
ial examples against Inc-v3, Inc-v4, IncRes-v2 and Res-152
Iterations
2 4 6 8 10 12 14 16 18 20
Cosine Similarity
0.86
0.88
0.9
0.92
0.94
0.96
0.98
1
I-FGSM
MI-FGSM
Figure 4. The cosine similarity of two successive perturbations in
I-FGSM and MI-FGSM when attacking Inc-v3 model. The results
are averaged over 1000 images.
models, with the results shown in Fig. 3.
It can be observed that when increasing the number of
iterations, the success rate of I-FGSM against a black-box
model gradually decreases, while that of MI-FGSM main-
tains at a high value. The results prove our argument that the
adversarial examples generated by iterative methods eas-
ily overﬁt a white-box model and are not likely to trans-
fer across models. But momentum-based iterative methods
help to alleviate the trade-off between the white-box attacks
and the transferability, thus demonstrating a strong attack
ability for white-box and black-box models simultaneously.
4.2.3 Update directions
To interpret why MI-FGSM demonstrates better transfer-
ability, we further examine the update directions given by I-
FGSM and MI-FGSM along the iterations. We calculate the
cosine similarity of two successive perturbations and show
the results in Fig. 4 when attacking Inc-v3. The update di-
rection of MI-FGSM is more stable than that of I-FGSM
due to the larger value of cosine similarity in MI-FGSM.
Recall that the transferability comes from the fact that
models learn similar decision boundaries around a data
point [12]. Although the decision boundaries are similar,
they are unlikely the same due to the highly non-linear
structure of DNNs. So there may exist some exceptional
decision regions around a data point for a model (holes as
shown in Fig. 4&5 in [12]), which are hard to transfer to
other models. These regions correspond to poor local max-
ima in the optimization process and the iterative methods
can easily trap into such regions, resulting in less transfer-
able adversarial examples. On the other hand, the stabilized
update directions obtained by the momentum methods as
observed in Fig. 4 can help to escape from these excep-
tional regions, resulting in better transferability for adver-
sarial attacks. Another interpretation is that the stabilized
updated directions make the L2 norm of the perturbations
larger, which may be helpful for the transferability.
6
Ensemble method FGSM I-FGSM MI-FGSM Ensemble Hold-out Ensemble Hold-out Ensemble Hold-out
-Inc-v3
Logits 55.7 45.7 99.7 72.1 99.6 87.9
Predictions 52.3 42.7 95.1 62.7 97.1 83.3
Loss 50.5 42.2 93.8 63.1 97.0 81.9
-Inc-v4
Logits 56.1 39.9 99.8 61.0 99.5 81.2
Predictions 50.9 36.5 95.5 52.4 97.1 77.4
Loss 49.3 36.2 93.9 50.2 96.1 72.5
-IncRes-v2
Logits 57.2 38.8 99.5 54.4 99.5 76.5
Predictions 52.1 35.8 97.1 46.9 98.0 73.9
Loss 50.7 35.2 96.2 45.9 97.4 70.8
-Res-152
Logits 53.5 35.9 99.6 43.5 99.6 69.6
Predictions 51.9 34.6 99.9 41.0 99.8 67.0
Loss 50.4 34.1 98.2 40.1 98.8 65.2
Table 2. The success rates (%) of non-targeted adversarial attacks of three ensemble methods. We report the results for an ensemble of
white-box models and a hold-out black-box target model. We study four models—Inc-v3, Inc-v4, IncRes-v2 and Res-152. In each row, “-”
indicates the name of the hold-out model and the adversarial examples are generated for the ensemble of the other three models by FGSM,
I-FGSM and MI-FGSM respectively. Ensemble in logits consistently outperform other methods.
The size of perturbation 0
1 4 71013161922252831343740
Success Rate (%)
0
10
20
30
40
50
60
70
80
90
100 Inc-v3 vs. MI-FGSM
Res-152 vs. MI-FGSM
Inc-v3 vs. I-FGSM
Res-152 vs. I-FGSM
Inc-v3 vs. FGSM
Res-152 vs. FGSM
Figure 5. The success rates (%) of the adversarial examples gen-
erated for Inc-v3 against Inc-v3 (white-box) and Res-152 (black-
box). We compare the results of FGSM, I-FGSM and MI-FGSM
with different size of perturbation. The curves of Inc-v3 vs. MI-
FGSM and Inc-v3 vs. I-FGSM overlap together.
4.2.4 The size of perturbation
We ﬁnally study the inﬂuence of the size of adversarial per-
turbation on the success rates. We attack Inc-v3 model by
FGSM, I-FGSM and MI-FGSM with ϵ ranging from 1 to
40 with the image intensity [0, 255], and evaluate the per-
formance on the white-box model Inc-v3 and a black-box
model Res-152. In our experiments, we set the step size α
in I-FGSM and MI-FGSM to 1, so the number of iterations
grows linearly with the size of perturbation ϵ. The results
are shown in Fig. 5.
For the white-box attack, iterative methods reach the
100% success rate soon, but the success rate of one-step
FGSM decreases when the perturbation is large. The phe-
nomenon largely attributes to the inappropriate assumption
of the linearity of the decision boundary when the pertur-
bation is large [12]. For the black-box attacks, although
the success rates of these three methods grow linearly with
the size of perturbation, MI-FGSM’s success rate grows
faster. In other words, to attack a black-box model with a
required success rate, MI-FGSM can use a smaller perturba-
tion, which is more visually indistinguishable for humans.
4.3. Attacking an ensemble of models
In this section, we show the experimental results of at-
tacking an ensemble of models. We ﬁrst compare the three
ensemble methods introduced in Sec. 3.2, and then demon-
strate that the adversarially trained models are vulnerable to
our black-box attacks.
4.3.1 Comparison of ensemble methods
We compare the ensemble methods for attacks in this sec-
tion. We include four models in our study, which are Inc-
v3, Inc-v4, IncRes-v2 and Res-152. In our experiments, we
keep one model as the hold-out black-box model and attack
an ensemble of the other three models by FGSM, I-FGSM
and MI-FGSM respectively, to fully compare the results of
the three ensemble methods, i.e., ensemble in logits, ensem-
ble in predictions and ensemble in loss. We set ϵ to 16, the
number of iterations in I-FGSM and MI-FGSM to 10, µ in
MI-FGSM to 1.0, and the ensemble weights equally. The
results are shown in Table 2.
It can be observed that the ensemble in logits outper-
forms the ensemble in predictions and the ensemble in loss
consistently among all the attack methods and different
models in the ensemble for both the white-box and black-
box attacks. Therefore, the ensemble in logits scheme is
more suitable for adversarial attacks.
Another observation from Table 2 is that the adversar-
ial examples generated by MI-FGSM transfer at a high rate,
enabling strong black-box attacks. For example, by attack-
ing an ensemble of Inc-v4, IncRes-v2 and Res-152 fused
in logits without Inc-v3, the generated adversarial examples
can fool Inc-v3 with a 87.9% success rate. Normally trained
models show their great vulnerability against such an attack.
7
Attack Ensemble Hold-out
-Inc-v3ens3
FGSM 36.1 15.4
I-FGSM 99.6 18.6
MI-FGSM 99.6 37.6
-Inc-v3ens4
FGSM 33.0 15.0
I-FGSM 99.2 18.7
MI-FGSM 99.3 40.3
-IncRes-v2ens
FGSM 36.2 6.4
I-FGSM 99.5 9.9
MI-FGSM 99.7 23.3
Table 3. The success rates (%) of non-targeted adversarial attacks
against an ensemble of white-box models and a hold-out black-box
target model. We include seven models—Inc-v3, Inc-v4, IncRes-
v2, Res-152, Inc-v3ens3, Inc-v3ens4 and IncRes-v2ens. In each row,
“-” indicates the name of the hold-out model and the adversarial
examples are generated for the ensemble of the other six models.
4.3.2 Attacking adversarially trained models
To attack the adversarially trained models in the black-box
manner, we include all seven models introduced in Sec. 4.1.
Similarly, we keep one adversarially trained model as the
hold-out target model to evaluate the performance in the
black-box manner, and attack the rest six model in an en-
semble, whose logits are fused together with equal ensem-
ble weights. The perturbation ϵ is 16 and the decay factor µ
is 1.0. We compare the results of FGSM, I-FGSM and MI-
FGSM with 20 iterations. The results are shown in Table 3.
It can be seen that the adversarially trained models
also cannot defend our attacks effectively, which can fool
Inc-v3ens4 by more than 40% of the adversarial examples.
Therefore, the models obtained by ensemble adversarial
training, the most robust models trained on the ImageNet
as far as we are concerned, are vulnerable to our attacks in
the black-box manner, thus causing new security issues for
developing algorithms to learn robust deep learning models.
4.4. Competitions
There are three sub-competitions in the NIPS 2017 Ad-
versarial Attacks and Defenses Competition, which are the
Non-targeted Adversarial Attack, Targeted Adversarial At-
tack and Defense Against Adversarial Attack. The organiz-
ers provide 5000 ImageNet-compatible images for evaluat-
ing the attack and defense submissions. For each attack,
one adversarial example is generated for each image with
the size of perturbation ranging from 4 to 16 (speciﬁed by
the organizers), and all adversarial examples run through all
defense submissions to get the ﬁnal score. We won the ﬁrst
places in both the non-targeted attack and targeted attack
by the method introduced in this paper. We will specify the
conﬁgurations in our submissions.
For the non-targeted attack2, we implement the MI-
FGSM for attacking an ensemble of Inc-v3, Inc-v4, IncRes-
2Source code is available at https://github.com/dongyp13/
Non-Targeted-Adversarial-Attacks.
v2, Res-152, Inc-v3ens3, Inc-v3ens4, IncRes-v2ens and Inc-
v3adv [10]. We adopt the ensemble in logits scheme. The
ensemble weights are set as 1/7.25 equally for the ﬁrst seven
models and 0.25/7.25 for Inc-v3adv. The number of iterations
is 10 and the decay factor µ is 1.0.
For the targeted attack3, we build two graphs for attacks.
If the size of perturbation is smaller than 8, we attack Inc-v3
and IncRes-v2ens with ensemble weights 1/3 and 2/3; oth-
erwise we attack an ensemble of Inc-v3, Inc-v3ens3, Inc-
v3ens4, IncRes-v2ens and Inc-v3adv with ensemble weights
4/11, 1/11, 1/11, 4/11 and 1/11. The number of iterations is 40
and 20 respectively, and the decay factor µ is also 1.0.
```

## 原文图表

![fig2.png · PDF 第 6 页](assets/fig2.png)
![fig3.png · PDF 第 6 页](assets/fig3.png)
![fig4.png · PDF 第 6 页](assets/fig4.png)
![fig5.png · PDF 第 7 页](assets/fig5.png)

<!-- pdf-extraction:end -->
