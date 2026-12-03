---
type: Advanced objective
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Disrupting Semantic and Abstract Features for Better Adversarial Transferability
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
in Algorithm 1.
4 EXPERIMENTS
4.1 Experiment Setup
Dataset. We adopt the ImageNet-compatible dataset for our exper-
iments, which is widely used in previous works [49, 62]. It contains
1,000 images with the size of 299 × 299 × 3.
Models. To validate the effectiveness of SAFER, we adopt five
widely adopted CNNs, namely, Inception-v3 (Inc-v3) [33], Inception-
v4 (Inc-v4), Inception-Resnet-v2 (IncRes-v2) [32], Resnet-v2-152
(Res-152) [15], VGG-16 [31] and five vision transformers (ViT),
i.e., PiT-B [16], CaiT-S [36], DeiT-B [35], Visformer-S [3], Swin-
T [24]. To further verify its attack performance, we consider three
ensemble adversarially trained models [37], i.e., Inc-v3ens3, Inc-
v3ens4, IncRes-v2ens and eight advanced defenses, i.e., HGD [21],
R&P [55], NIPS-r3, JPEG [7], Bit-Red [57], FD [25], RS [4], NRP [28].
Baselines. We adopt three feature-level attacks as our baselines
with MIM [5] as the backbone attack, namely FIA [49], RPA [63],
and NAA [62]. We also integrate the baselines with three input
transformation-based attacks (i.e., DIM [56], Admix [45], SSA [26])
and three architecture-related attacks (i.e., SGM [51], LinBP [13],
BPA [47]) to further validate the superiority of our method.
Hyper-parameters. We select the target layer in the source
models same as in FIA [49] and NAA [62]. We use a maximum
perturbation of 𝜖 = 16, iterations 𝑇 = 10, and step size 𝛼 = 1.6.
For fairness, all feature-level attacks have a decay factor 𝜇 = 1.0
and ensemble number 𝑁 = 30. The drop probability 𝑝𝑑 in FIA
and modification probability 𝑝𝑚 in RPA are set to 0.3 for standard
models and adjusted to 𝑝𝑑 = 0.1 and 𝑝𝑚 = 0.2 for defense models
and vision transformers. In RPA, the patch size is alternated as
𝑛 = 1, 3, 5, 7. For NAA, 𝛾 = 1. DIM uses a transform probability of
0.7. Admix sets admixed copies 𝑚1 = 5, sampled images 𝑚2 = 3, and
admix strength 𝜂 = 0.2. SSA adopts tuning factor 𝜌 = 0.5, standard
deviation 𝜎 = 16, and the number of spectrum transformations 20.
For architecture-related attacks, SGM has a decay factor of 0.5. We
follow LinBP and BPA settings, modifying ReLU in the last eight
residual blocks of ResNet-50. For our method, we set 𝑛𝑏 = 5, keep
probability 𝑝 = 0.9, mixing strength coefficient 𝜇 = 0.4, and rotation
angle 𝛽 ∈[−𝜋/4,𝜋/4].
4.2 Evaluations
We evaluate the effectiveness of the proposed SAFER attack method
with attack success rate, which denotes the ratio of all generated
adversarial examples that can successfully mislead the target model.
Evaluation on feature-level attacks. We first compare SAFER
with various feature-level attacks and summarize the results in
Tab. 1. We can observe that feature-level attacks can significantly
boost the adversarial transferability of MIM, and SAFER consis-
tently outperforms the baselines on the black-box models. Com-
pared with NAA which achieves the best attack performance among
the baselines, SAFER outperforms NAA with an average margin
of 3.1% when generating the adversarial examples on Inc-v3. To
further validate the effectiveness of our SAFER method, we also
evaluate the attack success rates on five recently proposed vision
transformer-based models. The adversarial examples are generated
on Inc-v3 and the results are summarized in Tab. 2. SAFER main-
tains exceptional transferability, even when applied across vastly
different architectural frameworks. In particular, SAFER attains
the attack success rate of at least 43.8% on five models, which out-
performs the best baseline with a clear margin 2.6% ∼ 5.9%. This
notable enhancement in performance on CNNs and ViTs affirms
the outstanding effectiveness of our proposed method SAFER.
Evaluation on input transformation-based attacks. Among
various types of transfer-based attacks, input transformation-based
methods have gained significant attention. Our proposed method
can be combined with these to improve adversarial example trans-
ferability. To validate SAFER’s compatibility, we combined feature-
level attacks with three input transformations, i.e., DIM, Admix, and
SSA, using Inc-v3 as the source model, as shown in Fig. 3. The results
show that while feature-level attacks may slightly reduce white-
box performance, SAFER consistently achieves superior success
rates compared to baselines. Regarding black-box transferability,
SAFER outperforms existing feature-level attacks, surpassing the
best baseline by margins of 3.9%, 3.0%, and 2.8% for DIM, Admix,
and SSA, respectively. These results underscore SAFER’s superior
compatibility with input transformation-based attacks.
Evaluation on architecture-related attacks. Recent studies
have shown that modifying architecture-specific calculations in
surrogate models can significantly enhance adversarial transfer-
ability. We further validate SAFER’s compatibility with various
architecture-related attacks in Fig. 4. Surprisingly, NAA, despite
its prior superior performance, exhibits lower effectiveness when
combined with these attacks, highlighting the need for compre-
hensive evaluations. In most cases, SAFER consistently achieves
the best attack performance, outperforming the best baseline by
an average margin of 2.1%, 0.7%, and 2.4% for SGM, LinBP, and
BPA, respectively. These results confirm the broad applicability and
robust generality of SAFER across various attacks.
Evaluation on ensemble models. Liu et al. [23] showed that
attacking multiple models simultaneously enhances adversarial
transferability. Building on this insight, we evaluate our proposed
method under an ensemble-based attack setting to assess its effec-
tiveness. For MIM, we followed the same ensemble scheme in its
paper to fuse the logits. For feature-level attack methods, we took
another ensemble scheme, which averaged the loss of each model.
We mainly include three models in our study, which are Inc-v3,
Inc-v4, and Res-152. In the experiments, we keep one model as the
hold-out black-box model and attack an ensemble of the other two
models. We also test the success rate of the attack on the normally
and adversarially trained black-box models. The results are shown
in Tab. 4. The adversarial examples generated by our proposed
SAFER have higher attack success rates compared to other baseline
methods. SAFER can outperform the baseline method by an aver-
age of 3.2%, 3.5%, 2.5%, and 3.4% for ensembling all three models
or holding out one of them, respectively. The results suggest that
SAFER can generate more transferable adversarial examples under
the ensemble setting, which further validates its superiority.
Evaluation on advanced defense methods. To further vali-
date the effectiveness of SAFER, we evaluated adversarial examples
MM ’25, October 27–31, 2025, Dublin, Ireland Luo et al.
Table 1: Attack success rates (%) of feature-level attacks in the single model setting. Adversarial examples are generated on
Inc-v3, Inc-v4, Res-152, and VGG-16, respectively. * indicates the white-box model. The best results are in bold.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-152 VGG-16 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
Inc-v3
MIM 100.0* 42.4 39.8 33.0 39.6 15.4 15.9 7.7
FIA 98.3* 83.3 80.1 72.4 71.4 43.3 43.6 23.5
RPA 97.9* 84.1 82.4 77.7 75.7 44.8 45.0 25.7
NAA 97.0* 82.9 81.3 74.7 70.1 49.9 50.2 30.2
SAFER 97.8* 87.2 85.9 78.6 78.2 50.5 51.2 31.5
Inc-v4
MIM 59.7 100.0* 45.3 38.8 47.7 18.5 18.3 9.2
FIA 75.0 90.2* 70.4 65.2 65.5 39.4 39.2 23.8
RPA 79.1 92.8* 75.2 69.0 70.2 44.2 43.5 25.7
NAA 81.8 96.1* 76.1 71.4 70.2 47.2 45.7 31.2
SAFER 85.7 96.3* 81.4 78.8 76.8 51.3 49.0 31.4
Res-152
MIM 52.6 47.8 44.9 99.5* 50.3 24.5 24.3 12.0
FIA 80.6 78.6 77.6 98.2* 75.9 52.9 48.6 34.0
RPA 81.4 80.1 80.2 98.0* 76.4 56.4 50.8 37.6
NAA 83.9 82.2 80.4 97.5* 78.7 59.5 56.3 43.5
SAFER 87.1 86.0 84.5 98.8* 83.3 61.5 58.6 44.9
VGG-16
MIM 83.0 81.6 76.4 79.5 100.0* 76.6 73.2 62.2
FIA 95.7 96.7 94.3 94.2 100.0* 91.8 92.3 86.6
RPA 96.2 96.3 93.4 94.1 100.0* 92.5 93.2 88.3
NAA 94.5 93.4 91.1 92.3 98.3* 91.1 90.3 82.6
SAFER 97.2 97.5 95.5 94.7 99.9* 93.5 93.4 90.0
Vanilla +FIA +RPA +NAA +SAFER
VGG-16Inc-v3 Inc-v4IncRes-v2Res-152Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens
50
100Attack success rates (%)
(a) DIM
VGG-16Inc-v3 Inc-v4IncRes-v2Res-152Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens
20
40
60
80
100Attack success rates (%)
(b) Admix
VGG-16Inc-v3 Inc-v4IncRes-v2Res-152Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens
20
40
60
80
100Attack success rates (%)
(c) SSA
Figure 3: Attack success rates (%) of various attacks when combined with three input transformation-based attacks, i.e., DIM,
Admix and SSA, respectively. The adversarial examples are generated on Inc-v3.
Table 2: Attack success rates (%) on five ViTs. The adversarial
examples are generated on Inc-v3.
Attack PiT-B CaiT-S DeiT-B Visformer-S Swin-T
MIM 17.0 13.9 13.0 20.1 20.4
FIA 37.4 37.8 34.6 50.4 50.9
RPA 40.0 41.0 35.8 52.2 54.0
NAA 44.2 42.1 39.4 53.6 54.3
SAFER 46.8 46.0 43.8 59.5 59.0
generated on Inc-v3 against eight powerful defense mechanisms.
As shown in Tab. 3, the attack performance significantly decays,
Table 3: Attack success rates (%) on eight advanced defense
methods. The adversarial examples are generated on Inc-v3.
Attack HGD R&P NIPS-r3 JPEG Bit-Red FD RS NRP
MIM 5.1 7.9 10.7 29.6 23.4 39.5 28.9 2.5
FIA 10.5 19.3 28.0 68.0 41.9 62.3 32.7 2.8
RPA 16.6 26.6 37.2 72.5 46.0 62.4 33.1 5.3
NAA 22.0 33.6 43.0 70.6 44.2 58.8 33.6 5.9
SAFER 24.1 34.5 44.8 76.4 49.7 64.2 35.3 6.8
validating the effectiveness of these defense methods. Among the
baselines, RPA performs best on JPEG, Bit-Red, and FD, while NAA
excels on the other five defenses. In contrast, SAFER consistently
Disrupting Semantic and Abstract Features for Better Adversarial Transferability MM ’25, October 27–31, 2025, Dublin, Ireland
Vanilla +FIA +RPA +NAA +SAFER
VGG-16Inc-v3 Inc-v4IncRes-v2Res-152Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens
20
40
60
80
100Attack success rates (%)
(a) SGM
VGG-16Inc-v3 Inc-v4IncRes-v2Res-152Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens
20
40
60
80
100Attack success rates (%)
(b) LinBP
VGG-16Inc-v3 Inc-v4IncRes-v2Res-152Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens
20
40
60
80
100Attack success rates (%)
(c) BPA
Figure 4: Attack success rates (%) of various attacks when combined with architecture-related attacks, i.e., SGM, LinBP and BPA,
respectively. The adversarial examples are generated on Res-50.
Table 4: Attack success rates (%) of various feature-level attacks in the ensemble model setting. The adversarial examples are
generated on the ensemble models by combining Inc-v3, Inc-v4, and Res-152 individually. * indicates the white-box model. The
best results are in bold.
Attack Inc-v3 Inc-v4 IncRes-v2 Res-152 VGG-16 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
MIM 99.9* 95.3* 69.8 95.4* 60.7 32.0 31.8 18.6
FIA 94.6* 88.8* 83.7 97.8* 79.4 60.9 57.5 42.1
RPA 96.3* 92.6* 86.8 98.0* 81.2 60.6 57.9 45.4
NAA 96.0* 94.7* 87.6 97.8* 82.0 66.0 65.2 51.2
SAFER 97.4* 95.7* 90.5 98.9* 88.6 71.8 69.7 53.8
MIM 100.0* 95.5* 58.4 44.4 50.3 20.4 23.0 11.5
FIA 95.7* 89.1* 78.9 74.5 71.9 48.3 48.5 29.3
RPA 96.4* 92.0* 81.6 75.3 75.9 52.0 50.6 30.3
NAA 97.0* 95.1* 84.6 78.5 77.6 56.3 58.0 39.3
SAFER 97.8* 96.0* 89.6 83.8 84.4 58.6 60.1 39.5
MIM 99.9* 61.3 59.5 95.2* 53.5 26.6 26.8 14.3
FIA 95.4* 83.1 83.6 97.8* 78.9 57.7 55.0 39.1
RPA 96.1* 84.9 85.2 98.4* 80.3 58.5 56.3 40.7
NAA 95.8* 86.4 86.1 97.1* 81.8 63.1 61.5 48.0
SAFER 97.8* 88.6 88.1 98.9* 86.4 67.0 64.1 49.4
MIM 70.9 99.3* 60.6 96.2* 57.6 31.3 29.9 17.0
FIA 83.2 89.1* 79.9 97.9* 77.5 53.4 51.8 36.8
RPA 85.7 92.6* 82.3 98.0* 79.4 57.4 54.6 41.5
NAA 86.5 94.3* 84.1 97.7* 80.6 62.1 60.1 46.4
SAFER 89.9 95.9* 87.6 99.0* 87.0 67.1 63.6 50.0
outperforms both RPA and NAA across all eight defenses. This
superior performance underscores its versatility and effectiveness
in overcoming diverse advanced defenses.
In summary, SAFER demonstrates superior performance over
existing feature-level attack methods across both CNNs and ViTs. It
exhibits strong compatibility with a variety of input transformation-
based and architecture-specific attack strategies, and consistently
achieves higher attack success rates compared to baseline methods,
even in the presence of advanced defense mechanisms. Further-
more, SAFER achieves notably strong results under ensemble attack
settings, highlighting its effectiveness and generalizability in real-
world adversarial scenarios.
4.3 Ablation Study
We conduct ablation and parameter studies to thoroughly under-
stand SAFER, using Inc-v3 with MIM as the backbone method for
generating adversarial examples.
MM ’25, October 27–31, 2025, Dublin, Ireland Luo et al.
Table 5: Attack success rates (%) of adversarial examples generated on Inc-v3 w/wo BlockMix or Self-Mix or both. * indicates
the white-box model. The best results are in bold.
BlockMix Self-Mix VGG-16 Inc-v3 Inc-v4 IncRes-v2 Res-152 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
✗ ✗ 38.9 100.0* 41.8 38.3 32.6 14.8 15.3 7.6
✓ ✗ 61.6 96.2* 69.7 67.6 59.5 32.6 31.7 17.2
✗ ✓ 70.9 96.0* 78.9 77.7 72.0 47.9 48.5 30.0
✓ ✓ 77.5 98.5* 86.5 85.0 78.2 52.5 52.1 31.2
VGG-16 Inc-v3 Inc-v4 IncRes-v2
Res-152 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1
20
40
60
80
100
𝜇
Attack success rates (%)
(a) Attack success rates (%) with
various mixing strength 𝜇.
0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1
20
40
60
80
100
𝑝
Attack success rates (%)
(b) Attack success rates (%) with
various keep probability 𝑝.
Figure 5: Hyper-parameter studies of SAFER on the mixing
strength 𝜇 and keep probability 𝑝. The adversarial examples
are generated on Inc-v3
Abstract vs. semantic feature disruption. We conducted ab-
lation experiments to validate the importance of balancing disrup-
tions to semantic and abstract features, summarized in Tab. 5. When
applying only BlockMix or Self-Mix, the white-box attack success
rate decreases slightly compared to the baseline. However, under
the black-box setting, transferability significantly improves, with
increases of 16.3% and 32.6% respectively over MIM. This validates
that each transformation method effectively identifies and perturbs
critical features, resulting in enhancing adversarial transferability.
Moreover, the substantial improvement from perturbing both high
and low-frequency components underscores the effectiveness of
disrupting both abstract and semantic features to uncover crucial
characteristics in our approach. Integrating both BlockMix and
Self-Mix results in optimal attack performance, highlighting that
uniform-intensity perturbations across the frequency spectrum dis-
proportionately emphasize semantic features. It also highlights the
significance and effectiveness of our balanced methodology, which
disrupts both abstract and semantic features to calculate the weight
matrix for better adversarial transferability.
The mixing strength 𝜇. A critical aspect of implementing Self-
Mix in the frequency spectrum is regulating the mixing strength
to ensure the original frequency spectrum remains predominant.
Parameter studies on mixing strength, shown in Fig. 5 (a), indicate
that increasing the mixing strength enhances transferability, with
VGG-16 Inc-v3 Inc-v4 IncRes-v2
Res-152 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
Conv1a Conv2b Conv3b Conv4a Mix5b Mix6a Mix7a
50
100
𝑘
Attack success rates (%)
Figure 6: Hyper-parameter studies of SAFER on the different
target layer 𝑘. The adversarial examples are generated on
Inc-v3
an optimum at 𝜇 = 0.4 for ensemble adversarially trained models.
While higher 𝜇 values improve performance on normally trained
models, balancing performance across both normally and adversar-
ially trained models is essential. Therefore, we adopt 𝜇 = 0.4.
The keep probability 𝑝. The keep probability plays a crucial
role as it determines the degree to which semantic information in
an image is preserved or altered. Fig. 5 (b) illustrates the effect of
altering the probability. We can observe that with the increase of
the keep probability, the attack success rate on both normally or
adversarially trained models increases. When continually increas-
ing 𝑝, the attack success rates begin to slightly decrease when the
probability is around 0.8 or 0.9. To ensure high attack performance,
we set the probability 𝑝 = 0.9.
The target layer 𝑘. The selection of the target layer has a very
strong impact on feature-level attacks. Therefore, we conduct ab-
lation experiments to investigate the impact of the target layer
selection on the attack success rate. We choose the Inc-v3 as the
source model. Fig. 6 displays the effect of feature layer selection on
the attack success rate from shallow to deep. We can see that as
the depth of the selected intermediate layer gradually deepens, the
attack success rates of the attack on both the normally and the ad-
versarially trained models increase. However, when the target layer
becomes deeper and exceeds the Conv4a layer, the attack success
rates on the adversarially trained models start to decrease but only
marginally. When the target layer 𝑘 is deeper than the Mix6a layer,
the attack success rates on both the normally and adversarially
trained models show a significant decrease. In order to balance the
Disrupting Semantic and Abstract Features for Better Adversarial Transferability MM ’25, October 27–31, 2025, Dublin, Ireland
performance on both types of models, we selected Mix5b as the
```

<!-- pdf-extraction:end -->
