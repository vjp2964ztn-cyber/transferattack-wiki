---
type: Input transformation-based
title: Experiment
description: 实验在五个源块 × 11 个受害模型上比较 5 个变换基线（N=21），另报 9 列防御、N 扫描与参数消融；正文的「31 个最优格」实为 38、「Swin 只低 0.8%」实为 0.2，表 2 标题的「eight」与表体 9 列冲突。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T06:08:12+00:00'
paper_title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
section: experiment
resource: paper.pdf#page=12
sources:
- id: pdf
  resource: paper.pdf#page=12
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2511.17688v2
  title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=12)

<!-- pdf-extraction:start -->

## 原文

```text
4 Experiments
4.1 Experimental Setup
Hardware and attack settings: All experiments
are conducted on an NVIDIA RTX 3090 GPU with
24 GB VRAM. Unless otherwise specified, we use
random seed 42, attack iterations T = 10, batch
size B = 1, perturbation budget ∥δ∥∞ ≤ ϵ with
ϵ = 16/255, and step size η = ϵ/T = 1.6/255. MI-
FGSM with momentum decay factor µ = 1 is used
as the base optimizer. All attacks are untargeted.
Adversarial examples are generated on a white-box
surrogate model and evaluated on held-out black-box
target models.
Models: We use ResNet-18 [13], ResNet-101 [13],
DenseNet-121 [16], Inception-v3 [41], and ViT-
B/16 [9] as source models. Target models include six
CNNs, namely ResNet-18, ResNet-50, ResNeXt-50,
DenseNet-121, Inception-v3, and Inception-v4 [40],
and five Transformer-based models, namely ViT-
B/16, PiT [14], Visformer [4], Swin [29], and
CaiT [44]. When the source model also appears in
the target-model set, its white-box result is excluded
from black-box averages.
Baselines: We compare FRO with representative
input transformation-based attacks, including De-
CoWA, CWT, SIA, SID, and OPS. All methods are
integrated into MI-FGSM with identical attack hy-
perparameters. CWT is evaluated using the official
implementation, while DeCoWA, SIA, SID, and OPS
are adopted from the TransferAttack library with-
out modification. Additional implementation details
are provided in Appendix A.
Defended models: Defense experiments are con-
ducted using Inception-v3 as the white-box source
model. The generated adversarial examples are eval-
uated on three ensemble adversarially trained models,
namely ens3 adv Inception-v3, ens4 adv Inception-
v3, and ens2 adv Inception-ResNet [45], as well as
representative defense methods including AT [31],
HGD [21], NRP [32], and DiffPure [33].
4.2 Effect of the Number of Trans-
formed Views
We study how the number of transformed views N af-
fects the performance of input transformation-based
attacks. In our frontend-response ensemble formu-
lation, N controls both the number of transformed
inputs used for gradient aggregation and the num-
ber of induced frontend-response members. There-
fore, varying N directly changes the implicit ensem-
ble scale of an attack.
Following the unified implicit ensemble size defined
in Sec. 3.7, we evaluate N ∈ {10, 17, 21, 26, 37, 101}.
To avoid using a large table in the main text, we visu-
alize the attack success rates under different number
12
scales in Fig. 4. The complete numerical results are
provided in Appendix B.
As shown in Fig. 4, increasing N gener-
ally improves the attack success rates of input
transformation-based attacks, indicating that a
larger implicit ensemble can provide more stable and
transferable update directions. However, the perfor-
mance gain differs across methods and target archi-
tectures. Some methods benefit more from large N ,
while others show limited improvement when addi-
tional transformed views become redundant or less
informative.
Across different number scales, FRO consistently
shows strong transferability. In particular, FRO re-
mains competitive under relatively small ensemble
scales such as N = 10, 17, 21, 26, and 37, and
maintains strong performance when N increases to
101. This indicates that the Local Scaling Opera-
tor and Projection Operator can induce effective and
complementary frontend-response variations without
relying only on a large number of sampled views.
These observations also justify using a unified N in
the main comparison, so that performance differences
can be more fairly attributed to transformation de-
sign rather than ensemble scale.
4.3 Transferability under Different
Source Models
Table 1 reports the transferability of different attacks
under five source-model settings. We use ResNet-18,
Inception-v3, ViT-B/16, ResNet-101, and DenseNet-
121 as white-box source models, and evaluate the
generated adversarial examples on six CNN and five
Transformer-based black-box target models. For all
input transformation-based attacks, the implicit en-
semble size is fixed to N = 21.
FRO achieves stable transferability across different
source models. In the block-wise comparison, FRO
obtains 31 best black-box results, more than SID,
OPS, CWT, SIA, and DeCoWA. This suggests that
FRO is not tailored to a specific surrogate architec-
ture, but remains effective when the white-box source
model changes.
The results also reveal that using a deeper or more
complex source model does not always lead to bet-
ter transferability. For example, using ResNet-18 as
the source model gives higher FRO results than us-
ing ResNet-101 on several target models, including
ResNet-50, ResNeXt-50, DenseNet-121, Inception-
v3, Inception-v4, Visformer, and Swin. This is con-
sistent with our motivation: in input transformation-
based attacks, transferability depends not only on
source-model capacity, but also on whether the source
frontend preserves transformation-induced response
differences that contribute to gradient aggregation.
We also report the global black-box best result for
each target model. This metric selects the highest
black-box success rate across different source-model
settings while excluding the white-box case, reflect-
ing a practical scenario where an attacker may choose
among multiple surrogate models. Under this cri-
terion, FRO achieves the best result on 6 out of
11 target models, including ResNet-50, ResNeXt-50,
DenseNet-121, Inception-v3, Inception-v4, and Vis-
former.
Even when FRO is not the best in a target column,
its gap to the best result is often small. For example,
the best result on ResNet-18 is 99.0%, while FRO
reaches 98.8%. On PiT and Swin, FRO is only 0.4%
and 0.8% lower than the best results, respectively.
Overall, these results show that FRO is robust to
source-model selection and achieves the best overall
balance across block-wise best results, global black-
box best results, and average black-box success rate.
4.4 Defense Experiments
Following the transferability experiments, we fur-
ther evaluate FRO against defended models, includ-
ing three ensemble adversarially trained models, RS,
HGD, NRP-based settings, AT, and DiffPure. All
adversarial examples are generated on Inception-v3
using MI-FGSM as the base attack, with the trans-
formation sampling budget fixed at N = 21. The
results are reported in Table 2.
FRO achieves the best attack success rate in eight
of the nine defended settings, demonstrating strong
transferability across substantially different defense
strategies. In particular, FRO obtains success rates
of 96.2%, 93.3%, and 89.7% against the three en-
semble adversarially trained models, outperforming
13
SIA DeCoWA OPS CWT SID FRO
10 17 21 26 37 101
99
99.5
100
Number Scale N
ASR (%)
(a) RN-18
10 17 21 26 37 101
75
85
95
Number Scale N
ASR (%)
(b) RN-50
10 17 21 26 37 101
70
80
90
100
Number Scale N
ASR (%)
(c) RN-101
10 17 21 26 37 101
90
95
100
Number Scale N
ASR (%)
(d) VGG-16
10 17 21 26 37 101
75
85
95
Number Scale N
ASR (%)
(e) ResNeXt-50
10 17 21 26 37 101
85
90
95
100
Number Scale N
ASR (%)
(f) Inception-v3
10 17 21 26 37 101
85
90
95
100
Number Scale N
ASR (%)
(g) Inception-v4
10 17 21 26 37 101
35
50
65
80
Number Scale N
ASR (%)
(h) ViT
10 17 21 26 37 101
45
60
75
Number Scale N
ASR (%)
(i) PiT
10 17 21 26 37 101
75
90
Number Scale N
ASR (%)
(j) Visformer
10 17 21 26 37 101
65
80
95
Number Scale N
ASR (%)
(k) Swin
10 17 21 26 37 101
45
60
75
90
Number Scale N
ASR (%)
(l) CaiT
Figure 4: Attack success rates (%) of different input transformation-based attacks under different number
scales N , using ResNet-18 as the white-box source model. The results are evaluated on twelve black-box
target models, including both CNN and Transformer-based architectures.
all competing transformation-based attacks. It also
achieves the highest success rates against HGD, both
NRP-based settings, AT, and DiffPure. Against RS,
FRO reaches 35.8%, only 0.2 percentage points below
the best result of 36.0% achieved by OPS.
Averaged over all nine defended settings, FRO
achieves an attack success rate of 69.0%, compared
with 64.92% for the second-best method, SID. The
14
Table 1: Attack success rates (%) of different attack methods on six CNNs and five ViT-based models under
five source-model settings. For each source-model block, the best result in each target-model column is
highlighted in bold. ∗ denotes the white-box attack result, where the source model and target model are
the same. † denotes the best black-box result in each target-model column across all source-model blocks,
excluding white-box results.
Attack ResNet-18 ⇒ ResNet-18 ResNet-50 ResNext-50 DenseNet-121 Inception-v3 Inception-v4 ViT PiT Visformer Swin CaiT
SIA 100∗ 92.3 90.7 99.1 90.8 93.3 47 58.7 76.5 77.1 59.8
DeCoWA 99.9∗ 85.8 84.9 97.7 90.6 91.4 53.7 60 75 76.5 64.1
OPS 99.9∗ 87.5 87.6 98.5 94.7 94.8 58.3 62.1 75.9 79 67.4
CWT 100∗ 93.2 93 99.2 96.2 96.9 62.2 68.2 83.7 83.8 72
SID 100∗ 89 87.3 99.1 90.2 92.3 46.4 59.4 74.9 76.9 56.4
FRO 100∗ 95.6 94.1 99.6† 96.3 96.8 69.1 76.4 89.9 90 78.9
Attack Inception-v3 ⇒ ResNet-18 ResNet-50 ResNext-50 DenseNet-121 Inception-v3 Inception-v4 ViT PiT Visformer Swin CaiT
SIA 93 85.5 85.3 95 99.8∗ 94.8 48 63.8 75.9 76.7 62
DeCoWA 87.7 75.4 74.7 90.6 99.3∗ 91.5 43.7 51.2 63.3 67.2 52.6
OPS 88.5 73.2 75.3 89.9 99.2∗ 93.5 42.8 48.7 62 63.9 52.5
CWT 89.8 82.2 83 93.6 100∗ 94.4 48.6 58.7 72.6 73 59.1
SID 91 78.9 80.2 93.6 99.7∗ 94.8 48.4 56.2 70.1 72.5 58.4
FRO 94.4 87.6 88.7 95.9 99.5∗ 96.4 61 71.4 82.1 83.1 73.2
Attack ViT ⇒ ResNet-18 ResNet-50 ResNext-50 DenseNet-121 Inception-v3 Inception-v4 ViT PiT Visformer Swin CaiT
SIA 81.8 79.4 78.8 83.4 78.1 79.4 99.7∗ 85.8 87.4 90.2† 92.8†
DeCoWA 82.6 71.7 73 83.7 76.3 80.2 95.9∗ 79.9 79.9 80.8 79
OPS 85 77.9 78.4 85.1 84.9 85.3 93.9∗ 81.1 82.6 84.1 85
CWT 84.2 81.3 82.8 86 83 84.5 99.1∗ 89.7† 87.7 88.9 90.2
SID 85.7 82.4 82.1 88 84.5 86.3 98.8∗ 89.6 88.9 89 90.3
FRO 85.1 80.4 80.9 88.4 84 86.3 98.6∗ 89.3 87.8 89.2 87.5
Attack ResNet-101 ⇒ ResNet-18 ResNet-50 ResNext-50 DenseNet-121 Inception-v3 Inception-v4 ViT PiT Visformer Swin CaiT
SIA 87.1 89.9 89.5 89.2 79.5 82.4 51.9 71.8 78.6 76.2 66.1
DeCoWA 91.2 90.3 89.3 93.9 87.3 89.6 62.1 74.4 82.3 80.6 72.9
OPS 91.7 89.5 90.1 92.8 90.5 90.9 72.9† 79.4 85.2 83.8 80.8
CWT 87.6 91.1 91.1 91.8 85.7 88 64.6 77.9 85.1 83.2 76.4
SID 91.2 90.8 91.2 92.3 89.1 90.2 71.3 81.2 86.7 85.7 80.6
FRO 92.9 92.0 91.5 94.2 90.2 91.8 71.6 81.6 87.3 86.5 80.7
Attack DenseNet-121 ⇒ ResNet-18 ResNet-50 ResNext-50 DenseNet-121 Inception-v3 Inception-v4 ViT PiT Visformer Swin CaiT
SIA 98.9 96 95.6 100∗ 93 94.2 53.3 67 84.6 82.6 66.3
DeCoWA 97.4 89.3 88.3 99.9∗ 91 93.9 55.7 64.1 78.3 78.8 66.8
OPS 98.3 92.4 92.2 99.7∗ 96 96.7 64.1 70 83 82.6 73.4
CWT 98.4 94 94.6 100∗ 94.6 95.6 59.8 69.8 86.6 83.7 70.3
SID 99† 95.5 95.8 100∗ 96.3 97 65.2 73.6 88.8 85.8 75.6
FRO 98.8 96.3† 96.6† 100∗ 96.6† 97.2† 70.1 79.8 90.3† 89.4 80.8
consistent improvements across adversarial training,
reconstruction-based preprocessing, purification, and
randomized defense settings indicate that the adver-
sarial examples generated by FRO are not special-
ized to a particular defense mechanism. Instead,
they maintain strong cross-model and cross-defense
transferability, further supporting the effectiveness
of constructing transformations that induce trans-
ferable frontend-response variations across heteroge-
neous architectures.
4.5 Ablation Experiments
We analyze the hyperparameters of FRO using
ResNet-18 as the source model. All ablation ex-
periments follow the same attack settings, with the
15
Table 2: Attack success rates (%) of different attack methods on eight image classifiers with different
defenses, using Inception-v3 as the white-box model and setting the number scale to 21. The best results
are highlighted in bold.
Attack Inception-v3 ⇒ Inception-v3
(ens3)
Inception-v3
(ens4)
Inception-ResNet-v2
(ens2) RS HGD NRP (→ResNet18) NRP (→ViT) AT DiffPure
SIA 90.9 89.4 80.4 27.4 89.4 76.1 30.1 37.8 28.6
DeCoWA 85.5 85.1 76.1 32.6 79.3 74.9 29.9 40.2 39.6
OPS 86.5 88.1 79.7 36 82.5 78.9 33.7 41.6 31.6
CWT 92.6 89.8 84.2 29.5 89.4 76.1 31 39.1 39.5
SID 91.7 91.6 82.9 32.80 85.9 79.2 34.3 40 45.9
FRO 96.2 93.3 89.7 35.8 92.3 81.7 41.4 43.0 47.6
number of transformed views fixed to N = 30 to re-
duce the variance caused by stochastic transforma-
tion sampling. After parameter selection, the se-
lected values are fixed for subsequent experiments,
while the main comparison follows the unified ensem-
ble size of N = 21.
Local Scaling Operator. We first tune the Local
Scaling Operator, including the minimum boundary
distance db, the minimum distance between segmen-
tation points dp, the range-to-center ratio r, and the
number of segmentation points M . The results in
Figs. 5a to 5d show that db = 35, dp = 40, r = 1, and
M = 2 provide the best overall transfer performance.
These values are therefore used as the default Local
Scaling parameters.
Projection Operator. We then tune the Projec-
tion Operator, which is controlled by the virtual fo-
cal length fp and the maximum tilt angle Amax. As
shown in Fig. 6a, fp = 1.5 achieves the best over-
all performance and is selected as the default focal
length. For the tilt angle, Amax = 30 performs fa-
vorably when the Projection Operator is evaluated
alone. However, in the final FRO setting, Projection
is combined with Local Scaling, and an overly large
projection angle may introduce excessive geometric
distortion. Therefore, we further evaluate the com-
bined setting and select Amax = 15 as the default
value.
```

<!-- pdf-extraction:end -->
