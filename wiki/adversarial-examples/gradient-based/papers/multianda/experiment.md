---
type: Gradient-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Strong Transferable Adversarial Attacks via Ensembled Asymptotically Normal Distribution
  Learning
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://openaccess.thecvf.com/content/CVPR2024/html/Fang_Strong_Transferable_Adversarial_Attacks_via_Ensembled_Asymptotically_Normal_Distribution_Learning_CVPR_2024_paper.html
  title: Strong Transferable Adversarial Attacks via Ensembled Asymptotically Normal Distribution Learning
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
4. Experiments
In this section, we present the results of an extensive em-
pirical study to validate the performance of the proposed
methods. We first specify the experimental settings in Sec-
tion 4.1. Then, the results of ANDA and MultiANDA com-
pared with the state-of-the-art approaches on various types
of DNNs with or without defenses are presented in Sec-
tion 4.2 and 4.3. Section 4.4 shows the attacking effective-
ness of the multiple adversarial examples generated from
each input via the proposed methods. Due to page limi-
tations, more detailed experiment settings, results and the
ablation study are presented in Appendix.
24845
Attack Inc-v3 =⇒ ResNet-50 =⇒ Inc-v3 ResNet-50 ResNet-152 IncRes-v2 VGG-19 Avg. Inc-v3 ResNet-50 ResNet-152 IncRes-v2 VGG-19 Avg.
BIM 100.0* 20.3 15.7 15.6 34.3 21.5 33.2 99.7* 63.9 20.9 43.4 40.4
TIM 64.3* 35.9 30.6 25.4 70.4 45.3 47.3 77.0* 47.6 30.8 68.8 54.3
SIM 100.0* 38.2 31.1 35.9 42.2 36.9 48.6 100.0* 83.7 35.3 50.9 54.6
DIM 100.0* 31.7 25.5 31.4 45.5 33.5 61.9 99.9* 83.6 47.5 61.1 63.5
FIA 98.3* 78.4 75.3 81.2 83.5 79.6 86.2 99.6* 94.5 80.4 88.3 87.4
TAIG 99.7* 53.3 45.9 56.7 54.2 52.5 62.4 100.0* 86.1 51.9 58.7 64.8
NI-FGSM 100.0* 40.0 35.2 39.9 56.9 43.0 59.6 99.7* 85.4 48.1 67.0 65.0
MI-FGSM 100.0* 40.2 35.1 40.3 57.1 43.2 58.5 99.7* 85.9 48.6 67.4 65.1
VMI-FGSM 100.0* 63.0 59.3 68.6 70.3 65.3 75.3 99.9* 93.4 68.3 76.4 78.4
VNI-FGSM 100.0* 62.4 58.7 67.7 69.7 64.6 75.4 99.8* 92.9 67.9 75.6 78.0
ANDA 100.0* 76.1 72.8 82.3 77.0 77.1 95.6 100.0* 98.9 94.0 89.5 94.5
MultiANDA 100.0* 79.2 76.0 84.5 78.8 79.6 96.5 100.0* 99.2 95.0 90.1 95.2
Attack IncRes-v2 =⇒ VGG-19 =⇒ Inc-v3 ResNet-50 ResNet-152 IncRes-v2 VGG-19 Avg. Inc-v3 ResNet-50 ResNet-152 IncRes-v2 VGG-19 Avg.
BIM 36.3 25.6 20.6 99.3* 37.8 30.1 23.5 18.7 13.7 9.9 99.9* 16.5
TIM 43.4 36.5 32.0 36.0* 66.2 42.8 41.5 34.8 30.2 23.6 100.0* 46.0
SIM 58.9 47.8 41.4 99.6* 49.8 49.5 37.7 34.4 25.2 23.6 100.0* 30.2
DIM 54.6 41.4 36.6 98.2* 50.0 45.7 31.7 26.4 19.2 16.4 99.9* 23.4
FIA 82.2 75.3 72.4 89.2* 80.7 77.7 57.4 50.7 40.9 42.7 100.0* 47.9
TAIG 73.9 63.4 58.4 95.0* 57.4 63.3 48.8 43.6 34.7 33.9 100.0* 40.3
NI-FGSM 61.9 49.5 44.7 99.2* 64.7 55.2 43.6 39.5 29.2 30.4 99.9* 35.7
MI-FGSM 60.3 49.3 43.0 98.8* 64.6 54.3 44.7 39.4 28.9 30.8 99.9* 36.0
VMI-FGSM 81.1 69.6 66.4 99.3* 73.5 72.7 62.7 56.7 46.5 48.6 100.0* 53.6
VNI-FGSM 80.9 70.0 65.8 99.4* 73.8 72.6 63.2 56.7 46.6 48.8 100.0* 53.8
ANDA 93.0 86.4 83.7 99.8* 82.8 86.5 74.4 64.1 56.4 61.5 100.0* 64.1
MultiANDA 93.9 87.1 85.6 99.8* 84.3 87.7 75.4 66.1 58.6 63.5 100.0* 65.9
Table 1. The success rates (%) of the proposed and baseline attacks on five normally trained models. Sign * indicates the results on
white-box source models. The best/second results are shown in bold/underlined. Due to the space limit, performance on five target models
are presented here. See full results on seven targets in Appendix.
4.1. Experimental Setup
The datasets, models, and baseline methods employed in
our experiments are detailed below.
Datasets: Following the prior work [8, 13, 46], we
implemented our experiments on ImageNet1k dataset [33]
containing 1000 images, which are randomly drawn from
the ImageNet dataset [37].
Models: We considered two categories of target mod-
els for evaluation: seven normally trained models and
seven advanced defense models. The first category in-
cludes Inception-v3 (Inc-v3) [40], Resnet-v2-50 (ResNet-
50), Resnet-v2-101 (ResNet-101), Resnet-v2-152 (ResNet-
152) [15], Inception-v4 (Inc-v4), Inception-ResNet-v2
(IncRes-v2) [41] and VGG-19 [38], where Inc-v3, ResNet-
50, IncRes-v2 and VGG-19 are also used as the white-box
source models to generate adversarial examples. The de-
fense models contain three adversarially trained models:
Inc-v3ens3, Inc-v3ens4 and IncRes-v2ens [42]; the High-
level representation Guided Denoiser (HGD) [24]; the Neu-
ral Representation Purifier (NRP) [32]; the Randomized
Smoothing (RS) [6]; and the ‘Rand-3’ submission in the
NIPS 2017 defense competition (NIPS-r3).
Baselines: Three streams of transfer-based attack meth-
ods are used as baseline methods. The first stream focuses
on the data augmentations including DIM [49], TIM [9],
SIM [45] and a recent work Transferable Attack based on
Integrated Gradients (TAIG) [17]. For the second group,
we choose the feature importance-aware (FIA)[46], which
considers the middle-layer information of the source model
and achieves the competitive performance. The last stream
focuses on the optimization enhanced methods, includ-
ing BIM [20], its accelerated version: MI-FGSM [8], NI-
FGSM [25], and the approaches using variance reduction
strategy, VMI-FGSM, VNI-FGSM [45].
4.2. Attack Normally Trained Models
We cross-validated our method by generating and testing
the adversarial examples on the selected source (on rows)
and target (on columns) networks (shown in Table 1). To
be a fair comparison, our proposed methods generated one
adversarial example for each input, aligned with the first
output option of Algorithm 1, in the following experiments
if not specified. From the Table 1, we observe that ANDA
and MultiANDA significantly outperforms other methods
in almost all cases, no matter in white-box or black-box
settings. As the numerical results demonstrate, they con-
sistently defeat all other methods when taking IncRes-v2,
24846
ResNet-50 and VGG-19 as source models, and for Inc-v3,
ANDA is competitive with the current SOTA methods, and
MultiANDA always keep higher success rate.
We further investigated the adversarial examples gener-
ated with ResNet-50, shown in Figure 3. The other six mod-
els were used as black-box targets for evaluating the perfor-
mance of these examples. A higher number of successfully
deceived target models implies more capable adversaries
and therefore stronger attacks. The rightmost bars shows
that ANDA, MultiANDA generated 840, 863/1000 adver-
saries that fooled all six targeted models, respectively, while
517/1000 are for VMI-FGSM. Naturally, the remaining sets
of bars for this baseline method are higher, meaning that
it deceived fewer targeted models. Moreover, we visual-
ized the generated examples and the perturbations by these
three methods (see Figure 1). The results show that the per-
turbations crafted by ANDA and MultiANDA focus more
on the semantic areas of objects than VMI-FGSM, which
dominates the decision of the prediction model. More visu-
alization results are provided in Appendix.
0 1 2 3 4 5 6
Number of Successfully Deceived Target Models
0
200
400
600
800Number of Transferable Examples
VMI-FGSM
ANDA
MultiANDA
Figure 3. Most examples crafted by our proposed methods suc-
cessfully deceived all 6 black-box models.
4.3. Attack Defense Models
We evaluate our proposed method targeting on the selected
advanced defenses models. As shown in Table 2, the suc-
cess rates of our proposed methods consistently improve
over these various defense models in most cases. They pro-
vides a significant performance increase in general com-
pared with the other attacks, especially reaches the over-
all optimal success rates with the source model ResNet-50.
An intriguing finding is that using ResNet-50 as the source
model always yields the best attacking performance. This
aligns with the conclusion drawn by Wu et al. [48] that the
skip connections in ResNet-like neural networks enhance
black-box attack transferability.
Notably, the fluctuating performance and the generally
reduced effectiveness of all baseline methods can be ob-
served with the source model VGG-19. The average maxi-
mum attack success rate in this context is only 28.3%, sug-
gesting that the feature extraction capabilities of VGG-19
are not optimal, thereby leading to diminished transferabil-
ity for black-box attacks. This observation highlights the
critical role of source model selection in maximizing the
transferability of adversarial attacks. Hence, the choice of
source models and enhancing their capability for general-
ized feature extraction become promising directions for the
future research.
Similarly, we visualized the generated examples and the
perturbations by VMI-FGSM, ANDA and MultiANDA that
fool the defense models. The perturbed area by our pro-
posed methods concentrates more on the informative region
of images than the baseline method. Details are illustrated
in Appendix. These compelling results of ANDA and Mul-
tiANDA on defenses valid their overall generalization abil-
ity in generating transferable and diverse adversaries.
ResNet-50*
Inc-v3 Inc-v4
ResNet-101ResNet-152IncRes-v2VGG-19 Inc-v3
ens3
Inc-v3
ens4
IncRes-v2
ens HGD NRP RS NIPS-r3
30
40
50
60
70
80
90
100Attack Success Rate (%)
δ¯ (ANDA)
δ¯ (MultiANDA)
{δm}20 m=1
{δm}20 m=1
 (ANDA)
 (MultiANDA)
Suc.{δm}20 m=1
Suc.{δm}20 m=1
 (ANDA)
 (MultiANDA)
Figure 4. Attack success rates of sampled adversaries with single
{¯δ}, multiple {δm}20 m=1 and the succeeded Suc.{δm}20 m=1 gener-
ated by ANDA and MultiANDA. {δm}20 m=1 means the 20 adver-
sarial examples sampled from the learned perturbation distribution
for each input image; whereas Suc.{δm}20 m=1 are the 20 sampled
adversarial examples for the input image whose corresponding sin-
gle adversarial example has succeeded in the attack.
4.4. Attack Performance of Sampled Adversaries
The analysis presented above shows the effectiveness of
the single optimum adversarial example per input gener-
ated, denoted as ¯δ, referring to Step 6 (a) shown in Al-
gorithm 1. Besides, MultiANDA/ANDA allows learning
the distribution of the perturbations N
(¯δ, σ ) via Step 6 (b),
and generate any number of adversarial examples for each
input by sampling M adversaries, denoted as {δm}M m=1.
To verify the attack performance of these sampled adver-
saries, we drawn 20 (M = 20) adversarial examples for
each input image, i.e., {δm}20 m=1. Meanwhile, we analyzed
the adversaries sampled for the input images whose corre-
sponding adversaries ¯δ succeeded in the attack, denoted as
Suc.{δm}20 m=1. Experiment results show in Figure 4 that
the sampled adversaries have competitive attack success
rates compared with the single adversary generated with ¯δ,
24847
Attack Inc-v3 =⇒ ResNet-50 =⇒ Inc-v3ens3 IncRes-v2ens HGD NRP NIPS-r3 Avg. Inc-v3ens3 IncRes-v2ens HGD NRP NIPS-r3 Avg.
BIM 11.1 4.6 3.7 13.4 4.8 7.5 12.3 7.1 7.4 13.7 8.1 9.7
TIM 27.5 21.3 16.9 22.8 21.1 21.9 34.0 27.4 24.2 31.1 30.6 29.5
SIM 18.1 8.4 8.6 15.2 10.8 12.2 21.4 13.1 15.2 16.1 15.1 16.2
DIM 13.1 6.7 5.8 12.8 8.6 9.4 20.8 12.0 16.9 15.7 15.3 16.1
FIA 37.4 21.3 11.6 23.5 29.2 24.6 44.4 27.2 30.0 25.9 35.3 32.6
TAIG 38.0 23.9 22.8 29.6 28.5 28.6 39.2 30.4 29.7 29.6 34.4 32.7
MI-FGSM 18.3 9.0 5.5 15.7 12.0 12.1 26.3 15.5 17.3 18.0 20.2 19.5
NI-FGSM 18.6 8.6 6.2 15.3 12.2 12.2 26.2 15.7 17.5 18.9 19.8 19.6
VMI-FGSM 36.9 21.2 19.1 24.7 27.7 25.9 47.4 31.3 37.7 27.1 38.7 36.4
VNI-FGSM 36.4 22.0 18.9 25.3 27.4 27.1 46.5 30.4 37.4 27.1 38.7 36.4
ANDA 44.4 25.9 36.5 23.2 37.0 20.3 71.4 50.7 72.4 32.9 67.4 41.6
MultiANDA 54.4 36.7 52.8 24.3 46.9 29.9 79.7 64.8 82.3 34.4 76.3 50.1
Attack IncRes-v2 =⇒ VGG-19 =⇒ Inc-v3ens3 IncRes-v2ens HGD NRP NIPS-r3 Avg. Inc-v3ens3 IncRes-v2ens HGD NRP NIPS-r3 Avg.
BIM 11.1 7.0 5.1 13.0 6.0 8.4 9.6 4.4 3.9 13.4 4.6 7.2
TIM 27.9 21.4 18.4 23.9 23.8 23.1 23.0 27.4 15.0 31.1 30.6 25.4
SIM 23.8 16.4 15.9 18.3 18.1 18.5 11.4 5.6 8.7 13.4 7.4 9.3
DIM 16.2 10.1 11.7 14.9 12.3 13.0 10.7 4.7 5.6 13.6 5.9 8.1
FIA 48.9 34.7 24.2 30.8 42.8 36.3 13.3 8.3 7.1 14.6 9.8 10.6
TAIG 49.0 41.2 12.2 16.5 13.3 26.4 17.7 10.2 36.9 34.1 41.9 28.2
MI-FGSM 22.0 13.3 13.4 16.4 17.0 16.4 13.0 6.9 7.2 15.5 8.9 10.3
NI-FGSM 21.6 13.8 13.4 15.5 16.6 16.2 13.9 6.8 7.2 14.6 9.3 10.4
VMI-FGSM 49.2 38.8 36.0 25.2 39.2 37.7 21.9 11.6 15.9 18.4 15.9 16.7
VNI-FGSM 49.9 37.7 35.4 25.6 39.3 38.4 21.6 11.9 16.8 18.6 15.7 22.9
ANDA 63.3 47.3 57.8 28.5 57.9 32.6 20.9 10.8 22.2 15.4 16.2 3.7
MultiANDA 70.3 61.9 69.9 31.2 67.8 41.8 24.6 13.7 31.2 16.2 21.3 7.9
Table 2. The success rates (%) of the proposed and baseline attacks on five defense models. The best/second results are shown in
bold/underlined. Due to the space limit, performance on five target models are presented here. See full results on seven targets in Appendix.
even on the defense models. This confirms the well ap-
proximation of the perturbation distributions and the great
potential of our method for adversarial training or defense
model designing.
```

<!-- pdf-extraction:end -->
