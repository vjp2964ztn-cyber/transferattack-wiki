---
type: Model-related
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-24T11:20:56+00:00'
paper_title: Generating Adversarial Examples with Better Transferability via Masking Unimportant Parameters
  of Surrogate Model
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2304.06908v1
  title: Generating Adversarial Examples with Better Transferability via Masking Unimportant Parameters
    of Surrogate Model
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
IV. EXPERIMENTAL RESULTS
In this section, we ﬁrst provide our experimental setup
in Section IV.A. Then, we demonstrate the effectiveness of
our MUP on ImageNet-compatible dataset1 in Section IV.B.
Finally, we perform some ablation studies in Section IV.C to
investigate the impact of different hyperparameters.
A. Setup
Victim Models. We consider nine publicly available models
as victim models, which have been widely used in previous
work [2], [6]. The ﬁrst three of them are normally trained
models, including Inception-v3 (Inc-v3) [1], Inception-v4 (Inc-
v4), and Inception-ResNet-v2 (IncRes-v2) [19]. The rest are
robust models: Inc-v3ens3, Inc-v3ens4, and IncRes-v2ens [20],
high-level representation guided denoiser (HGD) [21], input
transformation through resizing and padding (R&P) [22], and
the rank-3 submission in NIPS2017 adversarial competition
(NIPS-r3)2.
Surrogate Models. Following the setting of the comparative
work ghost network (GN), we ﬁrst choose Inc-v3 and Inc-v4
as the architectures of the surrogate model, since they were
experimented in [9]. To demonstrate the versatility of MUP
over more architectures, we additionally conduct experiments
on the DenseNet121 (DN121) surrogate model.
Optimizers. We use MUP to assist three optimizers for
generating adversarial examples to evaluate the compatibility
of the proposed MUP with prior works, including MIM [2],
SIM [6], and the state-of-the-art TAIG-R [7].
Hyperparameters. If not speciﬁed otherwise, the masking
ratio r is set to 15%, 30% and 25% for the surrogate model
Inc-v3, Inc-v4, and DN121, respectively. Notice that it is
independent with respect to the victim model since the victim
model is unknown in the assumptions of the transfer-based
attack. For the hyperparameters related to different optimizers,
we follow the recommended values of their corresponding
papers to set them. Speciﬁcally, we set the step size β to
1https://www.kaggle.com/google-brain/nips-2017-adversarial-learning-
development-set
2https://github.com/anlthms/nips-2017/tree/master/mmd
2, the number of iterations to 10, the momentum factor µ
for MIM to 1.0, the number of scaled images m for SIM to
5, and the number of sampling images S for TAIG-R to 20.
All the experiments are conducted with the maximum allowed
magnitude of perturbation ϵ = 16.
B. Results on ImageNet-compatible dataset
In this subsection, we will ﬁrst show that using the proposed
MUP can improve the success rate of existing optimizers.
In addition, we compared the proposed MUP with the com-
parative work ghost network (GN), which was used to assist
MIM in [9]. To follow the experimental setup of GN, we ﬁrst
consider assisting MIM, as well as Inc-v3 and Inc-v4 as the
architecture of the surrogate models. Then, a DN121 is ad-
ditionally considered as a surrogate model, which reﬂects the
versatility of MUP for different architectures of the surrogate
model. In contrast, GN cannot be applied directly to a new
architecture, as it requires speciﬁcally designed locations for
adding dropout layers, as we present in Section III.B. All of
the experiments are conducted on the ImageNet-compatible
dataset used in the NIPS 2017 adversarial competition.
We list the experimental results in Table I. The case where
the surrogate model is the same as the victim model is not
considered, as this is a white-box attack that we are not
interested in. We also report the average attack success rates
in Table I, which is averaged over all nine victim models for
DN121 and over eight victim models other than itself for Inc-
v3 and Inc-v4. From the results, we can see that the MUP-
MIM signiﬁcantly outperforms MIM in terms of attack success
rates in all experiments. Speciﬁcally, when Inc-v3, Inc-v4, and
DN121 are used as surrogate models, MUP-MIM improves the
attack success rate by 5.1%, 5.8%, and 11.3%, respectively.
MUP and GN can also be compared based on the results in
Table I. From it we can see that MUP-MIM outperforms GN-
MIM in all experiments when Inc-v3 is used as the surrogate
model. However, GN-MIM performs slightly better than MUP-
MIM in attacking IncRes-v2ens, R&D, and NIPS-r3 when Inc-
v4 is used as the surrogate model. This indicates that the
performance of MUP and GN are comparable when using
MIM to generate adversarial examples and makes us curious
about the comparison results between them when assisting an
advanced optimizer.
Therefore, we further conduct experiments to compare the
compatibility of GN and MUP with more optimizers. We con-
sidered SIM and TAIG-R and list the experimental results in
Table II. Surprisingly, although GN performs well in assisting
the MIM optimizer as claimed by [9], the results in Table II
show that using GN is worse than not using it when assisting
more advanced optimizers. For example, when using Inc-v3 as
a surrogate model, GN decreases the attack success rates of
SIM and TAIG-R optimizer by 1.1% and 4.7%, respectively,
on average. This drop is even more signiﬁcant when using
Inc-v4 as a surrogate model. On the contrary, our MUP assists
the SIM and TAIG-R well, bringing further improvements in
terms of attack success rates in all experiments. As a result,
compared to TAIG-R, using MUP improves the attack success
TABLE I
THE ATTACK SUCCESS RATES (%) OF DIFFERENT METHODS BASED ON MIM [2]. “-” INDICATES THE WHITE-BOX ATTACK.
Surrogate Model Method Average Inc-v3 Inc-v4 IncRes-v2 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens HGD R&D NIPS-r3
Inc-v3
MIM 23.4 - 54.1 48.1 21.8 21.3 10.7 6.5 10.0 14.4
GN-MIM 26.2 - 61.6 58.9 23.1 22.4 11.6 6.6 10.3 15.2
MUP-MIM 28.5 - 66.2 64.4 25.1 23.2 12.8 6.9 12.6 16.4
Inc-v4
MIM 23.8 64.2 - 49.9 18.3 18.6 10.3 6.0 9.9 12.9
GN-MIM 29.0 75.2 - 63.3 23.7 22.0 12.8 5.4 12.3 16.9
MUP-MIM 29.6 76.8 - 65.4 24.0 23.0 12.4 7.3 11.8 16.4
DN121 MIM 48.6 67.6 61.4 55.7 47.9 46.4 36.4 46.9 35.7 39.8 MUP-MIM 59.9 82.3 76.0 69.5 58.3 56.4 44.1 57.8 44.9 49.6
TABLE II
THE ATTACK SUCCESS RATES (%) OF DIFFERENT METHODS BASED ON SIM [6] AND TAIG-R [7]. “-” INDICATES THE WHITE-BOX ATTACK.
Surrogate Model Method Average Inc-v3 Inc-v4 IncRes-v2 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens HGD R&D NIPS-r3
Inc-v3
SIM 37.7 - 72.1 71.4 37.3 36.1 20.2 16.0 19.7 28.9
GN-SIM 33.6 - 74.4 72.2 30.6 29.0 15.7 9.5 15.4 22.3
MUP-SIM 42.8 - 83.6 83.0 41.8 40.5 21.8 17.3 22.1 32.4
TAIG-R 55.6 - 86.0 84.1 59.0 57.9 37.8 31.7 37.8 50.1
GN-TAIG-R 50.9 - 89.5 87.6 51.9 51.5 31.0 23.1 30.7 41.7
MUP-TAIG-R 60.5 - 92.1 90.4 63.7 63.9 40.7 34.1 42.8 56.7
Inc-v4
SIM 45.6 83.9 - 75.4 47.4 42.5 27.2 22.6 28.2 37.8
GN-SIM 34.5 81.9 - 74.1 30.3 28.6 15.7 8.0 15.3 22.4
MUP-SIM 53.2 92.9 - 90.0 56.6 52.7 31.8 25.7 32.3 43.8
TAIG-R 61.4 89.3 - 86.2 64.8 61.9 47.4 37.1 48.0 56.3
GN-TAIG-R 49.5 93.8 - 88.0 50.1 45.7 29.1 17.2 29.9 42.3
MUP-TAIG-R 66.6 94.9 - 94.0 72.1 68.7 50.2 38.4 51.6 62.9
DN121
SIM 67.8 83.1 78.5 73.8 68.3 67.5 55.1 66.6 57.2 60.4
MUP-SIM 74.0 90.3 88.7 84.2 74.0 71.4 57.5 73.7 60.5 65.5
TAIG-R 85.7 91.9 92.1 88.8 87.1 85.6 77.2 86.7 79.2 82.5
MUP-TAIG-R 88.6 95.3 94.9 92.7 89.1 88.4 80.1 89.9 81.5 85.4
rates by 4.9%, 4.2%, and 2.9% on average respectively when
Inc-v3, Inc-v4, and DN121 are used as surrogate models. In
addition, MUP improves the attack success rates of DN121
on nine victim models to at least 80.1% (IncRes-v2ens). It
should be pointed out that a high attack success rate is what
is of interest in the ﬁeld of transfer-based attack, since the goal
of a malicious adversary is to fool a DNN system with as high
a probability as possible. Thus, our MUP is more practical in
real-world attack scenarios, although it is not always better
than the GN when using a relatively weak optimizer (MIM).
C. Ablation Studies
In this subsection, we ﬁrst conduct experiments to investi-
gate the effect of the masking ratio r. Then, we have consid-
ered another metric for calculating the parameter importance
scores, to highlight the effectiveness of the Taylor expansion-
based metric now in use.
The masking ratio r plays an important role in MUP. When
r is equal to zero, it means that no parameters are masked. On
the other hand, if r is too large, most of the parameters of the
surrogate model will be set to zero, which will impair the ac-
curacy of the model prediction and lead to poor transferability.
A natural question to ask is how should the hyperparameter r
be set. Will the optimal masking ratio r vary greatly for dif-
ferent victim models? To answer this question, we enumerate
different r from {0%, 5%, 10%,··· , 45%, 50%} and conduct
experiments on Inc-v3, Inc-v4 and DN121, respectively. We
ﬁx the optimizer for generating adversarial examples as TAIG-
R since we are more interested in the performance of MUP
to assist a stronger optimizer. The experimental results of
using different masking ratios to assist TAIG-R are shown
in Fig. 3, which shows that for the same surrogate model,
the curves of attack success rates versus masking ratio r
are similar for all different victim models. Speciﬁcally, all
experiments show that the attack success rate will initially
increase, then reach the saturation region, and begin to decline
rapidly. Moreover, the saturation region does not depend on
the victim model, because all curves of the same surrogate
model have highly overlapping saturation regions. Therefore,
determining the hyperparameter r of MUP on a new surrogate
model requires only choosing any public model as the victim
model to search for an optimal r. This is critical for the
transfer-based attack because the adversary has no knowledge
of the victim model.
Finally, we additionally considered a metric for calculating
the parameter importance scores, which is simply using the
absolute value of the parameters as the importance scores,
namely Vi = |θi|. This metric was previously applied in
0 10 20 30 40 50
Masking ratio r (%)
0
20
40
60
80
100Success rates (%)
Inc-v3
Inc-v4 IncRes-v2 Inc-v3ens3 Inc-v4ens4
IncRes-v2ens HGD R&D NIPS-r3
0 10 20 30 40 50
Masking ratio r (%)
0
20
40
60
80
100Success rates (%)
Inc-v4
Inc-v3 IncRes-v2 Inc-v3ens3 Inc-v4ens4
IncRes-v2ens HGD R&D NIPS-r3
0 10 20 30 40 50
Masking ratio r (%)
40
60
80
100Success rates (%)
DN121
Inc-v3 Inc-v4 IncRes-v2
Inc-v3ens3 Inc-v4ens4 IncRes-v2ens
HGD R&D NIPS-r3
Fig. 3. The attack success rates (%) versus hyperparameter r curves. The surrogate models are Inc-v3, Inc-v4 and DN121 from left to right.
55.6
61.4
85.7
54
59.2
85.3
60.5
66.6
88.6
DN121 Inc-v3 Inc-v4
50
60
70
80
90
100
TAIG-R
MUP-TAIG-R(Absolute value)
MUP-TAIG-R(Taylor expansion)
Fig. 4. The average attack success rate (%) for different methods using
surrogate models Inc-v3, Inc-v4 and DN121, respectively.
model pruning by Han et al. [15]. By iteratively removing the
parameters with the smallest absolute value, they compressed
a VGG16 [17] model by 13X with no loss of accuracy. By
comparing it with the Taylor expansion-based metric (see (1)),
the only difference is that the latter has a gradient term
∂L(x,y,θ)
∂θi . We use the absolute value-based metric to perform the MUP algorithm with the same hyperparameter r as the
MUP with the Taylor expansion-based metric, i.e., set to
15%, 30%, and 25% Inc-v3, Inc-v4, and DN121, respectively.
The experimental results of using different metrics to assist
TAIG-R are shown in Fig. 4, which shows that MUP with
the absolute value-based metric does not boost the transfer-
based attack. We believe this is because the absolute value-
based metric is input-independent and ignores the features
of inputs. In contrast, the Taylor expansion-based metric
compensates for this shortcoming by multiplying an input-
dependent gradient term. This indicates that the metric for
calculating the importance scores is crucial for the proposed
MUP-based methods.
```

## 原文图表

![fig3-masking-ratio.png · PDF 第 7 页](assets/fig3-masking-ratio.png)
![fig4-importance-metric.png · PDF 第 7 页](assets/fig4-importance-metric.png)

<!-- pdf-extraction:end -->
