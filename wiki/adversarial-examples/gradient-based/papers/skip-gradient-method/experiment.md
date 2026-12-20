---
type: Gradient-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-20T10:19:53+00:00'
paper_title: 'Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets'
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2002.05990v1
  title: 'Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets'
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
4 COMPARISON TO EXISTING TRANSFER ATTACKS
In this section, we compare the transferability of adversarial examples crafted by our proposed SGM
and existing methods on ImageNet against both unsecured and secured target models.
Baselines. We compare SGM with FGSM, PGD, and 3 state-of-the-art transfer attacks: (1) Momen-
tum Iterative (MI) (Dong et al., 2018), (2) Diverse Input (DI) (Xie et al., 2019), and (3) Transition
Invariant (TI) (Dong et al., 2019). Note that the TI attack was originally proposed to attack secured
models, although here we include TI to attack both unsecured models and secured models. For TI
and our SGM, we test both the one-step and the iterative version, however, the other methods DI and
MI only have an iterative version. The iteration step is set to 10 and 20 for unsecured and secured
target models respectively. For all iterative methods PGD, TI and our SGM, the step size is set to
α = 2. For our proposed SGM, the decay parameter is set to γ = 0.2 (0.5) and γ = 0.5 (0.7)
5
Published as a conference paper at ICLR 2020
on ResNet and DenseNet source models in PGD (FGSM) respectively. For simplicity, we utilize
SGM to indicate FGSM+SGM in one-step attacks, and PGD+SGM in multi-step attacks. Other
parameters of existing methods are conﬁgured as in their original papers.
Threat Model. We adopt a black-box threat model in which adversarial examples are generated
by attacking a source model and then applied to attack the target model. The target model is of a
different architecture (indicated by the model name) to the source model, expect when the source
and target models are of the same architecture, where we directly use the source model as the tar-
get model (equivalent to a white-box setting). The attacks are crafted on 5000 randomly selected
ImageNet validation images that are classiﬁed correctly by all source models, and are repeated for
5 times with different random seeds. For all attack methods, we follow the standard setting (Dong
et al., 2018; Xie et al., 2019) to craft untargeted attacks under maximum L∞ perturbation ϵ = 16
with respect to pixel values in [0, 255].
Target Models. We consider two types of target models: 1) unsecured models that are trained on
ImageNet training set using traditional training; and 2) secured models trained using adversarial
training. For unsecured target model, we choose 7 state-of-the-art DNNs: VGG19 (with batch
normalization) (Simonyan & Zisserman, 2015), ResNet-152 (RN152) (He et al., 2016a), DenseNet-
201 (DN152), 154 layer Squeeze-and-Excitation network (SE154) (Hu et al., 2018), Inception V3
(IncV3) (Szegedy et al., 2016), Inception V4 (IncV3) (Szegedy et al., 2017) and Inception-ResNet
V2 (IncResV2) (Szegedy et al., 2017). For secured target models, we consider 3 robustly trained
DNNs using ensemble adversarial training (Tram`er et al., 2018): IncV3ens3 (ensemble of 3 IncV3
networks), IncV3ens4 (ensemble of 4 IncV3 networks) and IncResV2ens3 (ensemble of 3 IncResV2
networks).
Source Models. We choose 8 different source models from the ResNet family: ResNet(RN)-
18/34/50/101/152 and DenseNet(DN)-121/169/201. Whenever the input size of the source model
does not match the target model, we resize the crafted adversarial images to the input size of the tar-
get model. For VGG19, ResNet and DenseNet models, images are cropped and resized to 224×224,
while for Inception/Inception-ResNet models, images are cropped and resized to 299 × 299.
4.1 TRANSFERABILITY AGAINST UNSECURED MODELS
We ﬁrst investigate the transferability of all attack methods against 7 unsecured models, which is to
ﬁnd the best method that can generate the most transferable attacks on one source model against all
target models.
One-step Transferability. The one-step transferability is measured by the success rate of one-step
attacks, as reported in Table 2. Here, we only show the results on two source models: 1) RN152
which is the best ResNet source model with the highest success rate on average against all target
models, and 2) DN201 which is the best DenseNet source model. Also note that, when the source
and target models are the same, the result represents the white-box success rate. Overall, adversarial
examples crafted on DN201 have signiﬁcantly better transferability than those crafted on RN152,
especially for our SGM method. This is because there are ∼ 30× more skip connections that can
be manipulated by our SGM in DN201 compared to RN152. In comparison to to both FGSM
and TI, transferability is improved considerably by SGM in almost all test scenarios, except when
transferring from RN152 to VGG19/IncV3/IncV4 where SGM is outperformed by TI. This implies
that, when transfereing across different architectures (eg. ResNet → VGG/Inception), translation
adaptation may help increase the transferability of one-step perturbations. However, this advantage
of TI disappears when there are more skip connections, as is the case for the DN201 source model.
Table 2: One-step transferability: the success rates (%±std over 5 random runs) of black-box attacks
crafted by different methods on 2 source models against 7 unsecured target models. The best results
are in bold.
Source Attack VGG19 RN152 DN201 SE154 IncV3 IncV4 IncResV2
RN152
FGSM 41.96±0.52 71.53±0.34 37.49±0.10 30.00±0.56 25.66±0.07 21.55±0.16 19.90±0.49
TI 49.61±0.11 49.33±0.35 36.87±0.42 29.95±0.32 33.59±0.73 29.05±0.34 20.62±0.09
SGM 47.54±0.14 76.90±0.60 43.73±0.21 31.16±0.45 29.41±0.24 25.11±0.20 22.63±0.15
DN201
FGSM 49.87±0.17 38.89±0.29 81.51±0.33 34.94±0.53 31.21±0.47 27.08±0.23 23.87±0.45
TI 54.37±0.58 33.49±0.18 57.71±0.05 34.46±0.47 34.45±0.25 30.17±0.23 20.36±0.33
SGM 56.97±0.25 47.54±0.14 87.73±0.76 42.31±0.67 37.91±0.56 32.83±0.38 29.64±0.25
6
Published as a conference paper at ICLR 2020
RN18 RN34 RN50 RN101 RN152 DN121 DN169 DN201
Source Model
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
100Attack success rate (%)
Target model: VGG19
PGD
MI
DI
TI
SGM (ours)
RN18 RN34 RN50 RN101 RN152 DN121 DN169 DN201
Source Model
0
10
20
30
40
50
60
70
80Attack success rate (%)
Target model: SE154
PGD
MI
DI
TI
SGM (ours)
RN18 RN34 RN50 RN101 RN152 DN121 DN169 DN201
Source Model
0
10
20
30
40
50
60
70Attack success rate (%)
Target model: IncV3
PGD
MI
DI
TI
SGM (ours)
Figure 2: The attack success rates of black-box attacks crafted by different attack methods on 8
source models against 3 unsecured target models: VGG19 (left), SE154 (middle) and IncV3 (right).
Table 3: Multi-step transferability: the success rates (%±std over 5 random runs) of black-box
attacks crafted by different methods on 2 source models against 7 unsecured target models. The best
results are in bold.
Source Attack VGG19 RN152 DN201 SE154 IncV3 IncV4 IncRes
RN152
PGD 45.03±0.21 99.91±0.04 51.49±0.51 29.35±0.49 26.56±0.75 21.03±0.19 19.10±0.37
TI 54.59±0.63 99.73±0.11 63.77±0.93 41.89±0.58 37.97±0.39 36.25±1.13 28.90±0.52
MI 65.42±0.60 99.77±0.02 75.79±0.69 53.07±0.44 50.22±0.07 43.32±0.27 41.71±0.36
DI 74.01±0.48 99.90±0.02 77.81±0.80 57.49±1.22 53.95±0.68 47.16±0.52 43.47±0.30
SGM 79.90±0.69 99.87±0.03 81.56±0.35 61.83±0.17 57.22±0.51 48.57±0.09 45.44±0.36
DN201
PGD 57.61±0.82 59.84±0.76 99.89±0.02 39.78±0.69 36.01±0.59 31.76±0.27 25.92±0.13
TI 54.90±0.75 50.63±1.02 99.64±0.07 40.40±0.31 39.13±0.52 37.03±1.00 28.83±0.49
MI 75.09±0.80 76.39±0.61 99.84±0.05 64.38±0.69 59.62±0.36 54.85±0.56 50.05±0.25
DI 78.11±0.56 78.18±0.91 99.81±0.05 61.75±0.88 60.04±0.81 56.15±0.36 49.00±0.83
SGM 82.66±0.29 86.65±0.50 99.67±0.08 72.03±0.53 65.48±0.23 58.77±0.78 54.97±0.25
Multi-step Transferability. First we provide a detailed study about the transferability of all attack
methods from the 8 source models to the 3 representative unsecured target models. We then com-
pare different attack methods on two best source models against all unsecured target models: the
best ResNet source model and the best DenseNet source model. The multi-step (e.g., 10 step) trans-
ferability from all source models to three representative target models (VGG19, SE154 and IncV3)
is illustrated in Figure 2. In all transfer scenarios, our proposed SGM outperforms existing methods
consistently on almost all source models except RN18. Adversarial attacks crafted by SGM become
more transferable when there are more skip connections in the source model (e.g., from RN18 to
DN201). An interesting observation is that, when the target model is shallow such as VGG19 (left
ﬁgure in Figure 2), shallow source models transfer better, however, when the target model is deep
such as SE154 and IncV3 (middle and right ﬁgures in Figure 2), deeper source models tend to have
better transferability. We suspect this is due to the architectural similarities shared by the target and
source models. Note that against the VGG19 target model, the success rate of baseline methods all
drop signiﬁcantly when the ResNet source models become more complex (from RN18 to RN152).
The small variations at RN50 and DN121 source models may be caused by the architectural differ-
ence between RN18/34 which consist of normal residual blocks, RN50/101/152 which consist of
“bottleneck” residual blocks and DN121/169/201 which has dense skip connections.
Results for the best source models RN152 and DN201 against unsecured target models are reported
in Table 3. The proposed SGM attack outperforms existing methods by a large margin consistently
against different target models. Particularly, for transfer DN201 → SE154 (a recent state-of-the-art
DNN with only 2.251% top-5 error on ImageNet), SGM achieves a success rate of 72.03%, which
is > 7% and > 10% higher than MI and DI respectively.
Combining with Existing Methods. We further demonstrate that the adversarial transferability of
skip connections can be exploited in combination with existing techniques. The experiments are
conducted on DN201 (the best source model in the above multi-step experiments), and TI attack is
excluded as it was originally proposed against secured models and demonstrates limited improve-
ment over PGD against unsecured models. The results are reported in Table 4*. The transferability
of MI and DI is improved remarkably of 11.98% ∼ 21.98% by SGM. When combined with both MI
*For simplicity, we omit the standard deviations here as they are very small, which hardly effect the results.
7
Published as a conference paper at ICLR 2020
Table 4: Combined with existing methods: the success rates (%) of attacks crafted on source model
DN201 against 7 unsecured target models. The best results are in bold and + indicates improvement.
Attack \Target VGG19 RN152 DN201 SE154 IncV3 IncV4 IncRes
MI 75.09 76.39 99.84 64.38 59.62 54.85 50.05
MI+SGM +12.01 +13.24 99.52 +17.16 +21.88 +15.57 +18.35
DI 78.11 78.18 99.81 61.75 60.04 56.15 49.00
DI+SGM +12.28 +13.76 99.52 +20.92 +17.66 +15.78 +20.20
MI+DI 87.16 87.28 99.76 79.80 76.68 75.20 71.05
MI+DI+SGM 93.00 93.92 99.42 89.86 85.72 81.23 80.50
Table 5: Transferability against secured models: the success rates (%±std over 5 random runs) of
multi-step attacks crafted on RN152 and DN201 source models against 3 secured models. The best
results are in bold.
Source Attack IncV3ens3 IncVens4 IncResens3
RN152
PGD 12.47±1.27 10.72±1.37 6.97±0.71
TI 45.36±0.97 45.81±0.93 38.19±0.81
MI 24.20±1.15 22.04±0.98 16.10±0.56
DI 28.48±1.21 24.19±1.22 17.31±0.77
SGM 31.57±0.55 27.77±0.47 20.02±0.66
TI+SGM 52.62±0.40 52.80±0.79 43.96±0.62
DN201
PGD 18.16±0.56 15.30±0.62 10.40±0.49
TI 42.76±0.91 42.01±0.79 34.28±0.88
MI 31.79±0.83 28.21±0.15 20.60±0.38
DI 34.84±1.35 29.23±0.83 21.64±0.80
SGM 41.45±0.30 37.85±0.22 29.41±0.02
TI+SGM 46.11±1.23 47.38±0.89 39.32±0.80
and DI, SGM improves the state-of-the-art (MI+DI) transferability by a huge margin consistently
against all target models. In particular, SGM pushes the new state-of-the-art to at least 80.52%
which previously was only 71%. This illustrates that skip connections can be easily manipulated to
craft highly transferable attacks against many state-of-the-art DNN models.
4.2 TRANSFERABILITY AGAINST ROBUSTLY TRAINED MODELS
The success rates of our SGM and other baseline methods against the 3 secured target models are
reported in Table 5. Overall, with translation adaptation speciﬁcally designed for evading adversar-
ially trained models, TI achieves the best standalone transferability, while SGM is the second best
with higher success rates than either PGD, MI or DI. When combined with TI, SGM also improves
the TI attack by a considerable margin across all transfer scenarios. This indicates that, although
manipulating the skip connections alone may not sufﬁcient to attack secured models, it still can
make existing attacks more powerful. One interesting observation is that attacks crafted here on
RN152 are more transferable than those crafted on DN201, which is quite the opposite to attacking
unsecured models.
4.3 A CLOSER LOOK AT SGM
In this part, we conduct more experiments to investigate the gradient decay factor of our proposed
SGM, and explore the potential use of SGM for ensemble-based attacks and white-box attacks.
Effect of Residual Gradient Decay γ. We test the transferability of our proposed SGM with vary-
ing decay parameter γ ∈ [0.1, 1.0], where γ = 1.0 means no decay on the residual gradients.
The attacks are crafted by 10-step SGM on 5000 random ImageNet validation images. The results
against 3 target models (VGG19, SE154 and IncV3) are illustrated in Figure 3. As can be observed,
the trends are very consistent against different target models. On DenseNet source models, decreas-
ing decay parameter (increasing decay strength) tends to improve transferability until it exceeds a
certain threshold, e.g., γ = 0.5. This is because the decay encourages the attack to focus on more
transferable low-level information, however, it becomes less sufﬁcient if all high-level class-relevant
information is ignored. On ResNet source models, decreasing decay parameter can constantly im-
prove transferability for γ ≥ 0.2. Compared to DenseNet source models, ResNets require more
8
Published as a conference paper at ICLR 2020
1.0 0.9 0.8 0.7 0.6 0.5 0.4 0.3 0.2 0.1
Parameter γ for SGM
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
100Attack success rate (%)
Target model: VGG19
RN18
RN34
RN50
RN101
RN152
DN121
DN169
DN201
1.0 0.9 0.8 0.7 0.6 0.5 0.4 0.3 0.2 0.1
Parameter γ for SGM
0
10
20
30
40
50
60
70
80Attack success rate (%)
Target model: SE154
RN18
RN34
RN50
RN101
RN152
DN121
DN169
DN201
1.0 0.9 0.8 0.7 0.6 0.5 0.4 0.3 0.2 0.1
Parameter γ for SGM
0
10
20
30
40
50
60
70Attack success rate (%)
Target model: IncV3
RN18
RN34
RN50
RN101
RN152
DN121
DN169
DN201
Figure 3: Parameter tuning: the success rates of black-box attacks crafted by 10-step SGM with
varying decay parameter γ ∈ [0.1, 1.0]. The solid and dash curves represent results on ResNet and
DenseNet source models respectively.
Table 6: Multi-step transferability of ensemble-based attack: the success rates (%±std over 5 ran-
dom runs) of multi-step attacks crafted by different methods on an ensemble of 3 source models
(e.g. RN34, RN152 and DN201) against 7 unsecured target models. The best results are in bold.
Source Attack VGG19 RN152 DN201 SE154 IncV3 IncV4 IncRes
RN34
+
RN152
+
DN201
PGD 86.69±0.20 99.99±0.01 99.99±0.02 69.65±0.71 65.95±0.35 59.30±0.32 53.91±0.40
TI 84.35±0.21 99.59±0.11 99.77±0.06 71.67±0.19 67.22±0.82 66.02±0.66 56.83±0.89
MI 92.86±0.19 99.91±0.04 99.91±0.06 86.11±0.38 83.25±0.35 79.25±1.16 76.53±0.66
DI 96.34±0.23 99.84±0.20 99.84±0.20 89.72±0.52 87.53±0.29 85.04±0.75 81.11±0.44
SGM 97.36±0.17 99.87±0.07 99.86±0.09 90.40±0.26 87.86±0.51 82.97±0.71 80.93±0.55
DI+SGM 98.65±0.08 99.84±0.04 99.86±0.04 94.36±0.19 93.08±0.41 89.56±0.07 88.27±0.43
Table 7: Transferability of ensemble-based attack against secured models: the success rates (%±std
over 5 random runs) of black-box attacks crafted on an ensemble of 3 source models (e.g. RN34,
RN152 and DN201). The best results are in bold.
Source Attack IncV3ens3 IncVens4 IncResens3
RN34
+
RN152
+
DN201
PGD 37.63±0.37 32.69±0.62 23.49±0.55
TI 75.04±0.50 75.94±0.63 66.24±0.45
MI 54.68±0.27 50.24±0.48 39.27±0.33
DI 65.29±0.31 57.48±0.45 46.41±0.42
SGM 66.08±0.42 62.22±0.73 51.16±0.12
TI+SGM 87.65±1.00 85.11±0.27 77.75±0.41
decay on the residual gradients. Recalling that skip connections reveal more transferable informa-
tion of the source model, ResNets require more penalty on the residual gradients to increase the
importance of skip gradients that reveal more transferable information of the source model.
As for the selection of γ under a scenario without knowing the target model, from Figure 3 and
Appendix C, we can see that the inﬂuence of γ is more related to the source model rather than the
target model, that is, given a source model, the best γ against different target models are generally
the same. This makes the selection of γ quite straightforward: choosing the best γ on the source
model(s). For instance, in Figure 3, suppose the unknown target model is SE154 (middle ﬁgure),
the adversary could tune γ on source model DN201 to attack VGG19 (left ﬁgure) and ﬁnd the best
γ = 0.5. The attacks crafted on DN201 with γ = 0.5 indeed achieved the best success rate against
the SE154 target model (and other target models).
Ensemble-based Attacks. It has been shown that attacking multiple source models simultaneously
can improve the transferability of the crafted adversarial examples, and is commonly adopted in
practice. We follow the ensemble-based strategy (Liu et al., 2017) and craft attacks on an ensemble
of RN34, RN152 and DN201. According to the discussion above, we select the best γ individually
for each source model: choose γ for source RN34 and RN152 against target DN201, and γ for
source DN201 against target RN152. The success rates (transferability) against 7 unsecured models
and 3 secured models are reported in Table 6 and Table 7 respectively. Similar to the results of single
source model attacks, against unsecured target models, SGM has a similar standalone performance
with DI, better than the others (except the two “white-box” scenarios against RN152 and DN201).
When combined with other methods, e.g. DI, it improves the success rates again by a large margin.
9
Published as a conference paper at ICLR 2020
RN18 RN34 RN50 RN101 RN152 DN121 DN169 DN201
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
100White-box success rate (%)
FGSM SGM
(a) White-box (ϵ = 8)
1 2 4 8 16 32 64
Maximum perturbation ε
60
70
80
90
100Attack success rate (%)
RN18
RN34
RN50
RN101
RN152 (b) Varying ϵ on ResNets
1 2 4 8 16 32 64
Maximum perturbation ε
60
70
80
90
100Attack success rate (%)
DN121 DN169 DN201 (c) Varying ϵ on DenseNets
Figure 4: White-box success rate for FGSM versus SGM. In (b) and (c), each color corresponds to
one model, with FGSM is represented by solid curve and SGM is represented by dashed curve.
Against secured models, SGM achieves the second best standalone transferability, with TI is still
the best. When combined with TI, SGM improves the success rate by ∼ 10% consistently against
all secured target models. In particular, against IncV3ens3, TI+SGM achieves higher success rate
(87.65%) than reported in (Dong et al., 2019) (84.8%), even if only 3 source models are used here
and the source models (e.g. RN34, RN152 and DN201) are all of different architecture to IncV3
target model ((Dong et al., 2019) uses 6 source models including even the IncV3 model). From all
aspects analyzed above, the existence of skip connections makes transferable attacks much easier to
craft in practice.
Improving Weak White-box Attacks. In addition to the black-box transferability, we next show
that SGM can also improve the weak (one-step) white-box attack FGSM. Note that the one-step
version of SGM is equivalent to FGSM plus residual gradient decay. Our experiments are conducted
on the 8 source models, and the white-box success rates under maximum L∞ perturbation ϵ = 8
(a typical white-box setting) are shown in Figure 4a. As can be observed, using SGM can help
improve the adversarial strength (i.e., higher success rate). We then vary the maximum perturbation
ϵ ∈ [1, 64], and show the results on ResNet and DenseNet models separately in Figure 4b and
Figure 4c. Compared to FGSM, SGM can always give better adversarial strength, except when ϵ is
extremely small (ϵ≤ 2). When the perturbation space becomes inﬁnitely small, the loss landscape
within the space becomes ﬂat and the gradient points to the optimal perturbation direction. However,
when the perturbation space expands, one-step gradient becomes less accurate due to changes in
the loss landscape (success rate decreases as ϵ increases from 4 to 16), and in this case, the skip
gradient which contains more low-level information is more reliable than the residual gradient (the
improvement is more signiﬁcant for ϵ∈ [4, 16] ). Another interesting observation is that adversarial
strength decreases when the model becomes more complex from RN18 to RN152, or DN121 to
DN201. This is likely because the loss landscape of complex models is steeper than shallow models,
making one-step gradient less reliable.
```

## 原文图表

![fig2-unsecured-transfer.png · PDF 第 7 页](assets/fig2-unsecured-transfer.png)
![fig3-gamma-tuning.png · PDF 第 9 页](assets/fig3-gamma-tuning.png)
![fig4-whitebox.png · PDF 第 10 页](assets/fig4-whitebox.png)

<!-- pdf-extraction:end -->
