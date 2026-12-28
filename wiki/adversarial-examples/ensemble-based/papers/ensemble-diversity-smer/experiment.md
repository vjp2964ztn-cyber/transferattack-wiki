---
type: Ensemble-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Ensemble Diversity Facilitates Adversarial Transferability
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://openaccess.thecvf.com/content/CVPR2024/html/Tang_Ensemble_Diversity_Facilitates_Adversarial_Transferability_CVPR_2024_paper.html
  title: Ensemble Diversity Facilitates Adversarial Transferability
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
4. Experiments
In this section, we validate the performance of SMER under
settings of both homogeneous and heterogeneous attacks,
as well as against defensive methods. Additionally, we in-
vestigate feature attention alteration, iterative discrepancy,
average attack loss performance, and ensemble types.
4.1. Experimental Setup
Datasets. Experiments are conducted on ImageNet-
compatible datasets [30] which is deliberately built and uti-
lized in recently related attack works [9, 45].
Models. We select abundant CNNs including Inception
v3 (Inc-v3) [33], Inception ResNet v2 (IncRes-v2) [13],
ResNet v2-101 (Res-101) [34], ResNet v2-152 (Res-152)
[34], Inception v4 (Inc-v4) [34], ResNet-18 (Res-18) [14],
ResNet-50 (Res-50) [14], WideResNet-50 (WRN50) [48],
WideResNet-101 (WRN101) [48], BiT-M-R50×1 (BiT-50)
[19] and BiT-M-R101 (BiT-101) [19]. In addition, three
adversarial-trained models, Inc-v3ens3 [36], Inc-v3ens4 [36]
and IncRes-v2ens [36] are chosen for evaluation. Moreover,
a group of ViTs including ViT-Base (ViT-B) [3], ViT-Tiny
(ViT-T) [3], ViT-Small (ViT-S) [3], DeiT-Base (DeiT-B)
[35], DeiT-Tiny (DeiT-T) [35], DeiT-Small (DeiT-S) [35],
Swin-Base (Swin-B) [24], Swin-Tiny (Swin-T) [24], Swin-
Small (Swin-S) [24] are selected in our experiments. The
speciﬁc conﬁgurations are shown below the tables.
Defenses. To evaluate the versatility of SMER, we choose
defensive methods including R&P [43], NIPS-r3 [2], Bit-R
[46], JPEG [12], FD [23], ComDefend [15]. Besides, an-
other three robust vision transformers, RVT-S* [28], Drvit
[26] and Vit+Dat [27] are employed for evaluation.
Baselines and comparisons. Following the latest works
[6, 45], we also integrate our SMER method into four at-
tack baselines, including i.e. I-FGSM [11], MI-FGSM [8],
TIM [9] and TI-DIM [9]. At the same time, we also share
identical implementations with ensemble attack (Ens) [8],
SVRE [45], and AdaEA [6].
Parameters. We implement experiments on the same struc-
tural sets. The perturbation bound ε = 16/255, the iterative
number T is set to 10, and the step size α = ε/10. For
methods with momentum, the decay factor is 1.0. For meth-
ods equipping with translation kernel, the size is 5 × 5. The
diverse and scale-invariant operation refer to [21]. The in-
ternal loops K are four times of model number. The internal
24381
Base Attack CNN ViT
Res-50 WRN101 Inc-v4 BiT-50 BiT-101 Average ViT-B ViT-S DeiT-B DeiT-S Swin-B Swin-S Average
I-FGSM
Ens [8] 57.5 66.0 64.7 65.4 54.7 61.7 46.1 70.2 64.4 84.3 27.8 42.2 55.8
SVRE [45] 63.9 72.1 71.2 69.8 58.6 67.1 38.9 58.2 55.1 71.3 27.6 44.7 49.3
AdaEA [6] 74.0 80.3 74.7 78.3 69.4 75.3 68.0 90.8 85.1 95.1 46.9 66.6 75.4
SMER 77.8 83.1 79.0 81.7 73.5 79.0 69.1 91.0 85.8 97.3 47.0 63.5 75.6
MI-FGSM
Ens [8] 80.6 84.1 82.4 83.8 77.9 81.8 73.0 90.2 88.2 96.0 53.7 69.9 78.5
SVRE [45] 85.3 87.8 87.2 87.2 79.5 85.4 67.5 85.6 81.8 91.1 52.1 70.7 74.8
AdaEA [6] 83.5 84.4 81.4 85.3 77.5 82.4 77.5 94.5 89.5 97.9 60.5 74.4 82.4
SMER 91.6 92.3 91.3 91.7 87.0 90.8 88.0 97.8 95.6 99.6 66.7 82.5 88.4
TIM
Ens [8] 51.4 67.6 71.4 75.5 63.5 65.9 40.5 62.8 52.9 73.6 17.0 29.5 46.1
SVRE [45] 62.3 78.3 80.6 79.7 68.5 73.9 42.0 66.4 57.5 75.5 21.8 36.3 49.9
AdaEA [6] 60.9 75.0 77.7 80.5 71.4 73.1 53.8 81.3 69.6 88.0 24.5 41.8 59.8
SMER 79.5 87.8 87.4 89.7 82.2 85.3 72.9 91.3 84.6 96.2 37.1 59.2 73.6
TI-DIM
Ens [8] 60.2 74.7 77.5 80.8 71.9 73.0 39.2 63.0 50.2 71.5 18.1 32.1 45.7
SVRE [45] 69.5 83.2 90.0 87.7 79.8 82.0 48.0 73.8 62.6 81.3 24.7 43.7 55.7
AdaEA [6] 63.5 77.4 79.2 83.4 73.5 75.4 48.1 74.8 63.2 82.5 24.2 40.9 55.6
SMER 90.8 95.5 96.9 97.8 95.7 95.3 86.5 97.0 94.3 98.5 53.4 77.6 84.6
Table 2. The ASR (%) of Ens, SVRE, AdaEA and SMER attacking CNNs and ViTs. The adversarial examples are generated on four
ensemble surrogates: Res-18, Inc-v3, ViT-T and DeiT-T, with four attack baselines respectively.
Base Attack Inc-v3ens3 Inc-v3ens4 IncRes-v2ens Average
TIM
Ens [8] 1.6 1.7 1.8 1.7
SVRE [45] 4.4 4.7 3.0 4.0
AdaEA [6] 1.3 0.8 0.8 1.0
SMER 19.8 15.2 12.4 15.8
TI-DIM
Ens [8] 2.4 2.4 2.0 2.3
SVRE [45] 5.0 5.3 5.1 5.1
AdaEA [6] 3.3 2.4 2.1 2.6
SMER 31.2 26.6 24.1 27.3
Table 3. The ASR (%) of targeted attack of Ens, SVRE, AdaEA
and SMER. The adversarial examples are generated on four en-
semble surrogates: Inc-v3, IncRes-v2, Res-101 and Inc-v4, with
four attack baselines respectively.
step size β and the internal decay factor are both the same
as the outer step size and decay factor respectively. SGD
optimizer with learning rate lr = 0.02 is employed for the
optimization of ensemble weights.
4.2. Attacks based on Homogeneous CNN Ensemble
The vulnerability of conventional recognition systems to
adversarial attacks is well-documented, hence we evaluate
the effectiveness of our SMER on various defensive meth-
ods. There are two groups of homogeneous tests, i.e. adver-
sarial training and transformation-based method, and one
group of heterogeneous tests, i.e. robust vision transform-
ers in this section. All adversarial examples are crafted on
four commonly trained surrogates, i.e., Inc-v3, IncRes-v2,
Res-101 and Inc-v4. Additionally, we present the results of
the homogeneous ViT ensemble in Section 4.5.
Adversarial Training. The adversarial examples gener-
ated by SMER from commonly trained surrogates against
adversarial-trained victims outperform those from the other
three methods for each basic attack, as shown in Table 1.
Particularly noteworthy is the signiﬁcant ASR increment
observed with I-FGSM, averaging about 26.8%, 15.2%, and
20.6% compared to Ens, SVRE, and AdaEA, respectively.
Transformation-based Method. Input transformation
aims to mitigate the impact of adversarial artifacts and pre-
serve the original features. It is evident that SMER exhibits
similar superiority when attacking transformation-based de-
fenses, as shown in Table 1. Despite ﬂuctuations across
different evaluations, SMER achieves the largest average
increment, reaching 27.8% on I-FGSM compared to Ens,
while 16.1% and 17.6% increments are observed on MI-
FGSM compared to SVRE and AdaEA, respectively. No-
tably, the most aggressive attack occurs with TI-DIM, con-
sistent with previous experiments, indicating that SMER is
capable of leveraging advanced attacks rather than compro-
mising them.
Robust ViT. ViT has emerged as the new generation for
classiﬁcation, with robust vision transformers enhancing
their corresponding robustness. In this section, we employ
robust ViTs [26–28] to evaluate the transferability of het-
erogeneous attacks. It is observed that when integrated with
TI-DIM, our approach achieves superior competitive ASR
averages (up to 83.3%) compared to the other three methods
in Table 1. SMER still outperforms other approaches on less
advanced baselines by a remarkable margin. This suggests
that SMER is capable of generating adversarial examples
with higher transferability from CNNs to ViTs.
From the results above, it is evident that our SMER
achieves superior performance in both homogeneous and
heterogeneous attacks compared to other methods. This
is primarily attributed to our approach leveraging diverse
24382
Ensemble
Type
Ensemble
Models Attack CNN ViT Res-50 WRN50-2 Bit-101 Average ViT-B DeiT-B Swin-B Average
Only
CNNs
Res-18
Inc-v3, BiT-50
AdaEA 81.4 68.0 80.9 76.8 35.0 45.0 36.7 38.9
SMER 90.6 79.8 92.1 87.5 43.4 49.4 39.3 44.0
Res-18, Inc-v3
BiT-50, Inc-v4
AdaEA 83.1 74.6 79.0 78.9 40.5 51.6 36.7 42.9
SMER 93.6 86.8 93.9 91.4 48.9 56.2 49.8 51.6
Only
ViTs
ViT-T
DeiT-T, Swin-T
AdaEA 62.0 47.7 66.3 58.7 78.2 92.5 71.4 80.7
SMER 77.5 60.1 75.1 70.9 89.9 97.1 93.7 93.6
ViT-T, Swin-T
DeiT-T, ViT-S
AdaEA 66.3 50.0 69.4 61.9 93.6 94.5 75.8 88.0
SMER 84.5 70.9 84.5 80.0 98.8 99.2 96.9 98.3
Mix
Res-18
ViT-T, Inc-v3
AdaEA 80.2 63.2 75.5 73.0 62.1 72.1 46.4 60.2
SMER 88.5 75.0 82.1 81.9 75.3 80.1 52.0 69.1
Inc-v3
ViT-T, Swin-T
AdaEA 69.6 55.5 67.7 64.3 65.9 77.7 71.6 71.7
SMER 77.2 63.7 73.0 71.3 79.0 86.7 91.3 85.7
Res-18, Inc-v3
ViT-T, DeiT-T
AdaEA 79.8 64.0 78.7 74.2 74.8 85.6 54.4 71.6
SMER 91.6 78.8 87.0 85.8 88.0 95.6 66.7 83.4
Table 4. The ASR (%) of AdaEA and SMER on three ensemble types, i.e. only CNNs, only ViTs and Mixed. The adversarial examples
are generated on MI-FGSM baselines to achieve black-box attacks.
strengths from each surrogate, which facilitates optimal di-
rection search. Additionally, the reweighing operation is
delegated to the surrogates themselves, enabling accurate
weight adjustments.
4.3. Attacks based on Heterogeneous Ensemble
The back-propagated gradients of CNNs and ViTs differ
[6, 45], and we incorporate ViTs to assess adversarial gen-
eration in a heterogeneous ensemble, i.e. the Mix ensemble,
to further evaluate the ability of our SMER.
The performance clearly demonstrates that the ASR of
our algorithm surpasses the other three approaches on both
CNNs and ViTs, as shown in Table 2. This contribution
mainly stems from the unconstrained diversity in perturba-
tions, which circumvents the challenges of mitigating dis-
crepancies and maximizes the attack effectiveness for the
current model at each perturbation step. Consequently,
SMER is capable of generating highly transferable pertur-
bations under a mixed ensemble.
4.4. Targeted Attacks
The evaluation for targeted attacks can also demonstrate
versatility to some extent, though the three compared meth-
ods were not initially designed for this purpose. Targeted
attacks are typically described as follows: ˆxt+1 = ˆxt −α·
sign(∇xJ(f (ˆxt), ˆy)), where ˆy denotes the targeted label.
SMER exhibits remarkable performance on the advanced
baseline TI-DIM, surpassing the other three counterparts by
25.0%, 22.2%, and 24.7%, as shown in Table 3. These re-
sults indicate that SMER can generate highly transferable
perturbations for the targeted label without additional mod-
iﬁcation. It also suggests that mitigating diversity is incom-
patible with targeted attacks.
4.5. Further Analysis
Ensemble types. We further demonstrate our superior per-
formance of attacks on different ensemble types. SMER
outperforms counterparts on both homogeneous ensembles,
i.e., only CNNs and only ViTs, and heterogeneous ensem-
bles, i.e., the Mix, as shown in Table 4. Speciﬁcally, SMER
integrated with only CNNs achieves the highest average
ASR of 91.4%, which is 12.5% higher than AdaEA on CNN
victims. Meanwhile, SMER achieves an average ASR of
98.3% against ViT victims when integrated with only ViTs,
which is 10.3% higher than AdaEA. Additionally, SMER
outperforms AdaEA by up to 12.5%, 18.1%, and 13.9%
across the three ensemble types, respectively. The advan-
tage of SMER lies in its emphasis on perturbation diversity,
which avoids the challenges of constrained convergence.
Interestingly, the general trend indicates that as the ensem-
ble number increases, the ASR increment of SMER com-
pared to AdaEA is higher. This is likely because more en-
semble surrogates imply greater diversity, which positively
impacts the black-box transferability of SMER.
Attention alteration. We introduce feature attention region
alteration [32], quantiﬁed by the Structural Similarity Index
Measure (SSIM), to assess the ability of attacks to impact
the classiﬁers, as shown in Figure 3. A larger SSIM gap be-
tween the ﬁrst and the last attention map indicates a larger
difference. The numerical results show that the ﬁrst iter-
atively generated examples share similar attention regions
compared to the original attention maps in almost every
24383
Only
CNNs
Mix
SMER
First
SVRE
First
SMER
Last
SVRE
Last
SMER
Last
SVRE
Last
SMER
First
SVRE
First
SMER
First
SVRE
First
SMER
Last
SVRE
Last
SMER
Last
SVRE
Last
SMER
First
SVRE
First
Org Org
0.9221 0.8575
0.7601 0.4422
0.9299 0.8575
0.8231 0.4756
0.9090 0.9394
0.8201 0.4274
0.9234 0.9636
0.7112 0.5151
Figure 3. The hot maps of feature attention altering from the
ﬁrst perturbed images to the last perturbed images for SMER and
SVRE with SSIM comparison. The redder region indicates more
attention. Larger SSIM change indicates larger alteration in nu-
merical value.
comparison, while the last output examples exhibit signif-
icant variation. The SSIM gaps of SMER exceed those of
SVRE, indicating larger map alterations.
Discrepancy. We quantify the discrepancy by computing
the reciprocal of the cosine similarity between the gradients
generated by each method at each iteration and the average
gradients from the entire ensemble for adversarial examples
obtained at the same iteration, where a larger discrepancy
indicates a larger difference from the ensemble average in
Figure 4 (a). SMER witnesses a striking increase compared
with the other two methods despite the initial decline. Inter-
estingly, the discrepancy of the compared algorithms con-
tinuously rises while they propose to decrease it. It could be
ascribed to the toughness of convergence under the bound
and the limited steps.
Average loss. While ASR typically indicates attack perfor-
mance, the average loss can also reﬂect the transferability of
adversarial examples. In Figure 4 (b), SMER consistently
shows a higher average loss compared to other approaches
in each comparison, suggesting its ability to produce highly
transferable adversaries.
Ablation study. To elucidate the effectiveness of each com-
ponent in SMER, we conduct corresponding studies using
adversarial examples from the ensemble employed in sec-
tion 4.2. The results are averaged from Inc-v3ens3, Inc-
v3ens4, and IncRes-v2ens. In Figure 5 (a), we observe that
Discrepancy
(a) Iteration
0
5
10
15
20
I-FGSM MI-FGSM TIM TI-DIM
Average loss
(b) Loss comparison
0
2
4
6
8
10
12
1 2 3 4 5 6 7 8 9 10
SMER
SVRE
AdaEA
IncRes-v2ens
Inc-v3ens4
Inc-v3ens3
SVRE AdaEA SMER
Figure 4. (a) The discrepancy between iterative perturbations and
the corresponding ensemble average perturbations. (b) The aver-
age loss of three methods against three adversarial-trained models.
0
25
50
75
100
I-FGSM MI-FGSM TIM
(b) Components ablations
Base
Base + RE
Base + RE + MB (SMER)
Attack success rate (%)
Attack success rate (%)
(a) Selected patterns
40
60
80
100
I-FGSM MI-FGSM TIM
Seq
Rand
Figure 5. (a) The ASR of SMER with different selected patterns.
(b) The ablation study of two components in SMER.
the efﬁcacy of the random pattern (Rand) in SMER leads to
about a 5% improvement compared to the sequential pattern
(Seq). Figure 5 (b) demonstrates that the collaboration of
reweighing (RE) and mini-batch (MB) operations can grad-
ually increase the ASR. The base is the typical attack of the
ensemble on logits. It is notable that the reweighing oper-
ation substitutes constant weights, which formerly compro-
mised the diversity of ensemble surrogates contributing to
the perturbation, and instead allows the surrogates to cus-
tomize individual weights. Meanwhile, the mini-batch op-
eration avoids fusing the devised customized outputs from
the diverse ensemble, instead promoting individual inﬂu-
ence, which further enhances customization.
```

<!-- pdf-extraction:end -->
