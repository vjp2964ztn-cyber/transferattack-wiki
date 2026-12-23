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
  at: '2026-12-23T12:57:19+00:00'
paper_title: Exploring Transferable and Robust Adversarial Perturbation Generation from the Perspective
  of Network Hierarchy
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2108.07033v1
  title: Exploring Transferable and Robust Adversarial Perturbation Generation from the Perspective of
    Network Hierarchy
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
4 Experimental Results
In this section, we evaluate our proposed TRAP in various experiments. Please note that we employ
the preﬁx ‘DG-’ to represent the utilization of our dynamically guided mechanism and ‘AI-’ to
represent the utilization of our afﬁne-invariant perturbation enhancement mechanism, in the results.
4.1 Experimental Settings
Dataset. By following the experimental protocols in [22, 41], we randomly select 1000 images, which
belong to 1000 classes, from the ILSVRC2012 validation set [32]. For performance measurement,
we adopt the commonly used attack success rate (ASR).
Networks. We adopt ﬁve DNN models, i.e., Inception-v3(Inc-v3) [37], Inception-v4(Inc-v4) [36],
Inception-Resnet-v2(IncRes-v2) [36], ResNet-101(Res-101) [11], ResNet-152(Res-152) [11]. All
the models are available on Github1.
1https://github.com/Cadene/pretrained-models.pytorch
5
 
   
ƐƚĞƉƐ








^Z
 dWΎ
/>
'Ͳ/>
/>нн
'Ͳ/>нн
(a) Incv3->Incv4
 
   
ƐƚĞƉƐ








^Z
 dWΎ
/>
'Ͳ/>
/>нн
'Ͳ/>нн (b) Incv3->IncRes-v2
 
   
ƐƚĞƉƐ







^Z
dWΎ
/>
'Ͳ/>
/>нн
'Ͳ/>нн (c) Incv3->Res-101
 
   
ƐƚĞƉƐ




^Z
 dWΎ
/>
'Ͳ/>
/>нн
'Ͳ/>нн (d) Incv3->Res-152
Figure 2: Results of DGM when varying the number of iterations T . The caption ‘A’->‘B’ in each
sub-ﬁgure indicates that ‘A’ is the source model and ‘B’ is the target model.
Implementation details. In the experiments, MI-FGSM is employed as our baseline model. For fair
comparisons, all of the methods in the experiments employ Momentum-SGD as the optimizer and
the momentum factor µ is set to 1.0. The maximum perturbation for each pixel is set to be ϵ = 16.
The number of iterations T is set to 10. And step size is determined by α = ϵ/T . For DI-MI-FGSM
[47] and AI-MI-FGSM, the transformation probability p is set to 0.9. For ILA [13] and DG-ILA,
we set γ to 0.8. For DG-ILA, we set β to 0.8 and the number of iterations for the baseline phase t1
to 4. All the input images are resized to [299, 299, 3]. As for afﬁne-transformation, we determine
tx,ty by sampling from the uniform distribution [−0.1, 0.1] for each step. Similar, θ is sampled from
[−90, 90], sx,sy are sampled from [0.5, 1.5] and dx,dy are sampled from [−30, 30].
4.2 Evaluation of DGM
Table 1: The evaluation of our DGM. The source
models we used are listed in the ﬁrst column and
the target models are listed in the ﬁrst line.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Res-152
Inc-v3
TAP[49] 99.8% 81.1% 75.9% 77.6% 73.6%
TAP* 99.7% 83.9% 78.2% 77.1% 74.4%
ILA[13] 99.6% 82.1% 78.6% 76.8% 73.8%
DG-ILA(ours) 99.7% 83.6% 81.2% 79.4% 76.6%
ILA++[21] 99.7% 85.0% 81.3% 79.2% 75.5%
DG-ILA++(ours) 99.5% 85.6% 82.5% 81.0% 76.8%
Inc-v4
TAP[49] 52.8% 99.9% 45.3% 48.2% 43.2%
TAP* 79.2% 98.7% 70.3% 76.2% 73.4%
ILA[13] 77.9% 98.2% 71.3% 74.7% 70.4%
DG-ILA(ours) 78.7% 98.0% 72.8% 77.7% 73.1%
ILA++[21] 78.9% 99.0% 73.3% 77.9% 73.2%
DG-ILA++(ours) 80.2% 98.8% 74.8% 78.7% 74.9%
IncRes-v2
TAP[49] 62.8% 59.6% 96.0% 63.6% 56.8%
TAP* 79.1% 74.9% 97.1% 73.0% 69.0%
ILA[13] 76.5% 74.1% 97.0% 73.1% 68.5%
DG-ILA(ours) 82.1% 78.4% 97.5% 76.9% 72.3%
ILA++[21] 79.5% 76.1% 98.1% 75.6% 69.9%
DG-ILA++(ours) 82.7% 78.1% 98.1% 78.0% 72.7%
Res-101
TAP[49] 63.0% 56.6% 50.4% 100.0% 92.8%
TAP* 77.6% 75.2% 65.2% 100.0% 98.8%
ILA[13] 72.3% 69.5% 61.2% 100.0% 97.7%
DG-ILA(ours) 74.1% 71.7% 62.9% 100.0% 97.5%
ILA++[21] 75.6% 72.0% 65.1% 100.0% 98.3%
DG-ILA++(ours) 77.7% 74.5% 67.1% 100.0% 98.5%
Res-152
TAP[49] 63.9% 58.2% 53.6% 94.9% 100.0%
TAP* 72.1% 70.9% 63.7% 94.8% 99.2%
ILA[13] 73.7% 73.8% 67.9% 96.2% 99.7%
DG-ILA(ours) 76.6% 77.4% 68.5% 96.2% 98.7%
ILA++[21] 74.6% 75.5% 68.0% 96.7% 99.8%
DG-ILA++(ours) 76.5% 78.2% 68.9% 96.5% 99.2%
In this subsection, we focus on evaluating our
proposed DGM. Following the protocols in [13],
the same intermediate layer are selected for all
the methods. Speciﬁcally, the selected inter-
mediate layer for Inc-v3, Inc-v4, IncRes-v2,
Res-101 and Res-152 are ‘Mixed6c’, ‘feature-
9’, ‘mixed6a’, ‘layer3’ and ‘layer2’, respectively.
According to our experiments, the performance
of constraining all the layers in original TAP
[49] is actually lower than that of constraining
certain layer alone, which is implemented by us
and denoted as TAP*. Besides, the results of
ILA [13] and ILA++ [21] are reproduced with
their released source codes.
Ablation Study. The results of ablation study
are given in Table 1. As can be observed,
both DG-ILA and DG-ILA++ obviously out-
performs their original baseline methods. When
the source model is IncRes-v2, the performance
gain can reach as much as 5%. Besides, DG-
ILA performs better than another related work
TAP* in most cases and DG-ILA++ can fur-
ther improve the performance. Apparently, our
DGM can successfully boost the transferability
of black-box attack methods.
Effects of the Number of Iterations. Figure 2 presents the steps-vs-ASR results. We can observe
that DG-ILA has a sustainable advantage over ILA as the increase of iteration number. Similar
tendency can also be seen from ILA++ and DG-ILA++. A possible explanation is that the current
search direction, which is usually better than the guidance from baseline attack phase, will make
contribution for next search and such progressive manner has more potential to ﬁnd transferable
directions. As for TAP*, it may fall into overﬁtting more easily because of ﬁxed optimization
objectives.
6
 
   
ƐƚĞƉƐ






^Z
D/Ͳ&'^D
/ͲD/Ͳ&'^D
 /ͲD /Ͳ&' ^D ;A1Ϳ
 /ͲD /Ͳ&' ^D ;A2Ϳ
 /ͲD /Ͳ&' ^D ;A3Ϳ
 /ͲD /Ͳ&' ^D ;A4Ϳ
 /ͲD /Ͳ&' ^D ;A3нA4Ϳ
(a) Incv3->Incv4
 
   
ƐƚĞƉƐ






^Z
D/Ͳ&'^D
/ͲD/Ͳ&'^D
 /ͲD /Ͳ&' ^D ;A1Ϳ
 /ͲD /Ͳ&' ^D ;A2Ϳ
 /ͲD /Ͳ&' ^D ;A3Ϳ
 /ͲD /Ͳ&' ^D ;A4Ϳ
 /ͲD /Ͳ&' ^D ;A3нA4Ϳ (b) Incv3->IncRes-v2
 
   
ƐƚĞƉƐ






^Z
D/Ͳ&'^D
/ͲD/Ͳ&'^D
 /ͲD /Ͳ&' ^D ;A1Ϳ
 /ͲD /Ͳ&' ^D ;A2Ϳ
 /ͲD /Ͳ&' ^D ;A3Ϳ
 /ͲD /Ͳ&' ^D ;A4Ϳ
 /ͲD /Ͳ&' ^D ;A3нA4Ϳ (c) Incv3->Res-101
 
   
ƐƚĞƉƐ







^Z
D/Ͳ&'^D
/ͲD/Ͳ&'^D
 /ͲD /Ͳ&' ^D ;A1Ϳ
 /ͲD /Ͳ&' ^D ;A2Ϳ
 /ͲD /Ͳ&' ^D ;A3Ϳ
 /ͲD /Ͳ&' ^D ;A4Ϳ
 /ͲD /Ͳ&' ^D ;A3нA4Ϳ (d) Incv3->Res-152
Figure 4: Evaluation results of AIM and superiority of multi-form transformation when varying the
iteration number T . The sub-script ‘A’->‘B’ below each sub-plot represents that A is the source
model and B is the target model.
   
ůĂǇĞƌͲŝŶĚĞǆ




^Z
/ŶĐͲǀϰ/>
/ŶĐͲǀϰ'Ͳ/>
/ŶĐZĞƐͲǀϮ/>
/ŶĐZĞƐͲǀϮ'Ͳ/>
ZĞƐͲϭϬϭ/>
ZĞƐͲϭϬϭ'Ͳ/>
ZĞƐͲϭϱϮ/>
ZĞƐͲϭϱϮ'Ͳ/>
(a)
   
ůĂǇĞƌͲŝĚ




ZĞůĂƚŝǀĞŝĨĨĞƌĞŶĐĞ
/>
'Ͳ/>

   






 (b)
Figure 3: (a) The attack success rate comparison
across various layers. (b) The relative differences
comparison of intermediate features.
Effects of Different Layer Selections. Since
ILA is a layer-centric attack method, the to-be-
manipulated layer is speciﬁcally selected on the
source model to obtain the best performance on
the target model. Then, it is necessary to exam-
ine the performance of our DGM across various
layers. Taking Inception-v3 as the source model,
we select the layers from ‘Conv2d_1a_3x3’ to
‘last_linear’, except for the pooling and dropout
layers, as the intermediate layers for evaluation.
The results are shown in Figure 3(a). As can be
observed, DG-ILA performs better than ILA in
most of the selected layers and can give the best
performance in black-box scenarios. Note that
DG-ILA does not function very well at the bottom and top layers, which may be induced by the initial
directional guidance is less transferable and lacks basic guidance ability. Fortunately, these layers
will not be selected in practice because of their poor ASRs compared to the mid-level layers. To
further verify the effectiveness of our DGM, we also calculate the relative feature difference, which
is computed by ‖F l(X adv ) − F l(X)‖2/‖F l(X)‖2, between the benign and the corresponding
adversarial examples across various layers on Inception-v3. As can be observed from Figure 3(b),
DG-ILA gives larger mid-layer disturbance (in feature maps) than ILA, which is consistent with our
expectation and the conclusion drawn in [49] and [21].
4.3 Evaluation of AIM
Table 2: The evaluation of AIM and usefulness of
single-form transformation adopted by us.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Res-152
Inc-v3
MI-FGSM[6] 100.0% 51.3% 49.2% 46.8% 42.4%
DI-MI-FGSM[47] 98.2% 72.3% 69.5% 59.2% 58.1%
AI-MI-FGSM(A1) 99.3% 75.5% 72.5% 61.9% 60.6%
AI-MI-FGSM(A2) 96.3% 73.8% 72.0% 63.3% 62.4%
AI-MI-FGSM(A3) 97.7% 76.6% 74.0% 65.2% 64.5%
AI-MI-FGSM(A4) 98.3% 76.8% 73.3% 63.7% 64.3%
Inc-v4
MI-FGSM[6] 53.5% 100.0% 47.3% 45.9% 41.8%
DI-MI-FGSM[47] 72.4% 96.0% 69.1% 59.2% 59.1%
AI-MI-FGSM(A1) 76.9% 97.7% 72.2% 63.2% 61.4%
AI-MI-FGSM(A2) 73.2% 93.0% 69.9% 63.7% 60.8%
AI-MI-FGSM(A3) 76.1% 96.4% 70.9% 66.0% 64.8%
AI-MI-FGSM(A4) 76.7% 94.0% 70.9% 64.3% 62.5%
IncRes-v2
MI-FGSM[6] 58.6% 51.8% 98.2% 46.6% 45.8%
DI-MI-FGSM[47] 69.5% 65.4% 87.6% 55.7% 55.9%
AI-MI-FGSM(A1) 73.9% 72.4% 91.2% 61.3% 62.0%
AI-MI-FGSM(A2) 72.6% 71.5% 88.0% 63.4% 63.6%
AI-MI-FGSM(A3) 73.9% 69.7% 88.8% 65.0% 64.6%
AI-MI-FGSM(A4) 70.1% 70.0% 87.4% 61.3% 62.0%
Res-101
MI-FGSM[6] 53.1% 47.3% 39.3% 100.0% 90.5%
DI-MI-FGSM[47] 77.7% 73.5% 67.8% 100.0% 94.7%
AI-MI-FGSM(A1) 83.9% 82.4% 77.8% 100.0% 97.9%
AI-MI-FGSM(A2) 81.1% 77.6% 70.5% 99.3% 93.3%
AI-MI-FGSM(A3) 80.4% 78.0% 74.1% 99.5% 94.6%
AI-MI-FGSM(A4) 82.2% 79.6% 74.8% 99.7% 94.1%
Res-152
MI-FGSM[6] 53.6% 49.4% 41.9% 92.1% 100.0%
DI-MI-FGSM[47] 78.7% 76.6% 71.4% 96.1% 100.0%
AI-MI-FGSM(A1) 84.4% 82.6% 79.1% 96.7% 100.0%
AI-MI-FGSM(A2) 81.6% 78.1% 74.2% 94.9% 99.3%
AI-MI-FGSM(A3) 81.3% 79.6% 73.2% 96.9% 99.7%
AI-MI-FGSM(A4) 83.3% 80.5% 76.9% 95.2% 99.8%
Ablation Study. We compare three attack meth-
ods, MI-FGSM [6], DI-MI-FGSM (momentum
version of DIM) [47] and our AI-MI-FGSM, and
present quantitative results in Table 2. Note that
Ai denotes the employed single-form transfor-
mation Ai deﬁned in 5 to 8. From Table 2, a ﬁrst
glance shows that DI-MI-FGSM outperforms
MI-FGSM by a large margin and AI-MI-FGSM
is comparable to DI-MI-FGSM and even better
than it in most black-box settings. This table
veriﬁes the usefulness of our each single-form
operation when boosting the transferability of
adversarial examples.
Multi-form Operation Analysis. To further
validate the effectiveness of the multi-form
afﬁne transformation augmentation, Inception-
v3 is selected and the number of iterations are
varied. The results are presented in Figure 4.
As can be observed, if the multi-form transfor-
7
 
   
ƐƚĞƉƐ






^Z
'Ͳ/>
/DͲ'Ͳ/>
A1Ͳ ' Ͳ/>
A2Ͳ ' Ͳ/>
A3Ͳ ' Ͳ/>
A4Ͳ ' Ͳ/>
A1 A4Ͳ ' Ͳ/>
(a) Incv3->Incv4
 
   
ƐƚĞƉƐ







^Z
'Ͳ/>
/DͲ'Ͳ/>
A1Ͳ ' Ͳ/>
A2Ͳ ' Ͳ/>
A3Ͳ ' Ͳ/>
A4Ͳ ' Ͳ/>
A1 A4Ͳ ' Ͳ/>
 (b) Incv3->IncRes-v2
 
   
ƐƚĞƉƐ





^Z
'Ͳ/>
/DͲ'Ͳ/>
A1Ͳ ' Ͳ/>
A2Ͳ ' Ͳ/>
A3Ͳ ' Ͳ/>
A4Ͳ ' Ͳ/>
A1 A4Ͳ ' Ͳ/>
 (c) Incv3->Res-101
 
   
ƐƚĞƉƐ






^Z
'Ͳ/>
/DͲ'Ͳ/>
A1Ͳ ' Ͳ/>
A2Ͳ ' Ͳ/>
A3Ͳ ' Ͳ/>
A4Ͳ ' Ͳ/>
A1 A4Ͳ ' Ͳ/>
 (d) Incv3->Res-152
Figure 6: Combination results of DG-ILA and various input transformation based methods. The
caption ‘A’->‘B’ in each sub-ﬁgure represents that ‘A’ is the source model and ‘B’ is the target model.
mation is utilized, e.g., ’scaling+shearing’, the
attack success rates are superior for most of the iterations. Note that the performance of the multi-
form transformation at the beginning is lower than the single-form transformations, which may be
induced by the augmented input space with more diversity. Besides, MI-FGSM [6] tends to fall
into the overﬁtting dilemma when the number of iterations become large, while DI-MI-FGSM [47]
can slightly alleviate this problem. In general, it is undeniable that AI-MI-FGSM with multi-form
transformation surpasses DI-MI-FGSM [47] and further boost the transferability.
    
EŽŝƐĞƐƚĂŶĚĂƌĚĚĞǀŝĂƚŝŽŶ







ĞƐƚƌƵĐƚŝŽŶƌĂƚĞ
D/Ͳ&'^D
/ͲD/Ͳ&'^D
 /ͲD /Ͳ&' ^D ;A1Ϳ
 /ͲD /Ͳ&' ^D ;A2Ϳ
 /ͲD /Ͳ&' ^D ;A3Ϳ
 /ͲD /Ͳ&' ^D ;A4Ϳ
 /ͲD /Ͳ&' ^D ;A3нA4Ϳ
(a)
     
EŽŝƐĞƐƚĂŶĚĂƌĚĚĞǀŝĂƚŝŽŶ







ĞƐƚƌƵĐƚŝŽŶƌĂƚĞ
D/Ͳ&'^D
/ͲD/Ͳ&'^D
 /ͲD /Ͳ&' ^D ;A1Ϳ
 /ͲD /Ͳ&' ^D ;A2Ϳ
 /ͲD /Ͳ&' ^D ;A3Ϳ
 /ͲD /Ͳ&' ^D ;A4Ϳ
 /ͲD /Ͳ&' ^D ;A3нA4Ϳ (b)
Figure 5: Comparison of destruction rate for var-
ious methods under corruption. The lower the
curve, the more robust against Gaussian corrup-
tion.
Robustness Analysis. To evaluate the robust-
ness of the generated adversarial examples from
our method, we adopt Gaussian noise and Gaus-
sian blurring to corrupt the generated adversar-
ial examples to observe their attacking perfor-
mances. Here, we uses the destruction rate,
which is proposed in [19, 44], to quantify the
robustness. Without loss of generality, we se-
lect Inception-v3 and Res-101 as the source and
target models respectively. 1000 images, which
is the same as previous experiments, are still
utilized. The destruction results under Gaussian
blurring and Gaussian noise are shown in Figure
5(a) and Figure 5(b) respectively. As can be ob-
served, the adversarial examples synthesized by
AI-MI-FGSM are more robust than the baseline
methods. Note that our multi-form transformation, e.g. ’scaling+shearing’, obviously boosts the
performance.
4.4 Evaluation of TRAP
Effects of the Combination of DGM and AIM. To verify the effectiveness of combining the two
proposed mechanisms, i.e., DGM and AIM, we select different input transformations and execute
Algorithm 1 to generate the ﬁnal adversarial examples. The results are shown in Figure 6. As
can be observed, the obvious performance improvement indicates that our two mechanisms can
collaborate complementarily, even with single basic transformations. If we exploit the multi-form
afﬁne transformation in the combination, the results are comparative with the best performance of
single-form and even better, especially on Res-101.
Comparison with State-of-the-Arts. Here, the proposed TRAP is compared to the existing SOTAs
on ﬁve models, which are employed in the previous experiments, as well as three defense models, i.e.,
adv-ResNet152 Baseline (adv-Res152B), adv-ResNet152 Denoise (adv-Res152D), adv-ResNeXt101
DenoiseAll (adv-ResNeXtDA) [46]. Note that we have subtracted the ratio of wrongly predicted
benign images in the reported ASR results. Because these models are very robust and in order to
reach full convergence, we perform 300 steps for all comparative attack methods. As can be observed
from Table 3, our TRAP signiﬁcantly outperforms the existing SOTAs on the normally trained models
in most of the cases. Meanwhile, our TRAP gives better performance on the defended models in
most of the cases.
8
Table 3: The ASRs of our TRAP and other SOTAs on ﬁve normally trained models and three defense
models.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Res-152 adv-Res152B adv-Res152D adv-ResNeXtDA
Inc-v3
MI-FGSM[6] 100.0% 36.8% 35.6% 34.2% 31.3% 0.8% 0.7% 0.7%
DI-MI-FGSM[47] 100.0% 89.0% 85.7% 76.7% 75.4% 2.7% 2.7% 2.9%
TI-MI-FGSM[7] 100.0% 40.0% 36.9% 35.9% 33.9% 0.4% 0.8% 1.1%
TAP[49] 99.7% 86.2% 81.2% 77.5% 76.8% 1.9% 2.4% 2.1%
ILA[13] 99.8% 85.6% 81.5% 80.3% 76.8% 2.3% 2.5% 2.4%
ILA++[21] 99.8% 86.7% 84.7% 82.2% 79.6% 2.5% 2.8% 2.7%
TRAP(ours) 99.7% 96.5% 94.7% 93.6% 92.4% 3.7% 4.6% 3.1%
Res-101
MI-FGSM[6] 44.2% 37.6% 31.3% 100.0% 86.3% 0.9% 1.1% 1.3%
DI-MI-FGSM[47] 93.5% 93.6% 88.7% 100.0% 100.0% 2.6% 3.1% 4.4%
TI-MI-FGSM[7] 52.3% 46.0% 40.2% 100.0% 88.8% 1.4% 1.7% 2.8%
TAP[49] 76.3% 74.9% 62.1% 100.0% 98.9% 0.7% 1.6% 1.6%
ILA[13] 75.1% 73.1% 65.3% 100.0% 98.7% 1.1% 1.7% 2.4%
ILA++[21] 77.5% 75.5% 68.1% 100.0% 99.2% 1.3% 1.7% 2.7%
TRAP(ours) 93.0% 93.8% 89.6% 100.0% 100.0% 3.8% 3.5% 3.4%
```

## 原文图表

![fig2-dgm-iterations.png · PDF 第 6 页](assets/fig2-dgm-iterations.png)
![fig3-layer-selection.png · PDF 第 7 页](assets/fig3-layer-selection.png)
![fig4-aim-iterations.png · PDF 第 7 页](assets/fig4-aim-iterations.png)
![fig5-robustness.png · PDF 第 8 页](assets/fig5-robustness.png)
![fig6-combination.png · PDF 第 8 页](assets/fig6-combination.png)

<!-- pdf-extraction:end -->
