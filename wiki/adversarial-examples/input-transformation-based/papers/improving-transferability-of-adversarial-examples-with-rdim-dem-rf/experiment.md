---
type: Input transformation-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving the Transferability of Adversarial Examples with Resized-Diverse-Inputs, Diversity-Ensemble
  and Region Fitting
section: experiment
resource: paper.pdf#page=9
sources:
- id: pdf
  resource: paper.pdf#page=9
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2112.06011v1
  title: Improving the Transferability of Adversarial Examples with Resized-Diverse-Inputs, Diversity-Ensemble
    and Region Fitting
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=9)

<!-- pdf-extraction:start -->

## 原文

```text
4 Experiments
To validate the eﬀectiveness of our methods, we present extensive experiments
on ImageNet dataset. Table 1 introduces the abbreviations used in the paper.
We ﬁrst provide experimental settings in Sec. 4.1. Then we report the inter-
nal relationship between RDIM and TIM with the opposite results of diﬀerent
combinations of attack methods in Sec. 4.2. Finally, we compare the results of
our methods with the baseline methods in Sec. 4.3 and Sec. 4.4.
4.1 Experimental Settings
Dataset. We utilize an ImageNet-compatible dataset3 [24] used in the NIPS
2017 adversarial competition to comprehensively compare the results of our
methods with the baseline methods. The image size is 299 × 299 × 3.
Models. We consider six defense models—Inc-v3ens3, Inc-v3ens4, IncRes-
v2ens [29], high-level representation guided denoiser (HGD) [16], input trans-
formation through random resizing and padding (R&P) [31], and rank-3 sub-
mission4 in the NIPS 2017 adversarial competition, as the robust black-box
defense models. To attack these models mentioned above, we also consider four
3 https://github.com/tensorflow/cleverhans/tree/master/examples/nips17_
adversarial_competition/dataset
4 https://github.com/anlthms/nips-2017/tree/master/mmd
10 J. Zou et al.
Table 1. Abbreviations used in the paper
Abbreviation Explanation
RDI-FGSM The combination of RDIM and FGSM
RDI-MI-FGSM The combination of RDIM and MI-FGSM
TI-RDIM The combination of RDIM, TIM and MI-FGSM
TI-DIM The combination of DIM, TIM and MI-FGSM
NI-TI-RDIM The combination of RDIM, TIM and NI-FGSM
NI-TI-DIM The combination of DIM, TIM and NI-FGSM
DE-TIM The combination of RDIM, DEM, TIM and MI-FGSM
SI-TIM The combination of SIM, DIM, TIM and MI-FGSM
DE-NI-TIM The combination of RDIM, DEM, TIM and NI-FGSM
SI-NI-TIM The combination of SIM, DIM, TIM and NI-FGSM
RF-TI-RDIM The combination of region ﬁtting, RDIM, TIM and MI-FGSM
RF-DE-TIM The combination of region ﬁtting, RDIM, DEM, TIM and MI-FGSM
normally trained models—Inception v3 (Inc-v3) [27], Inception v4 (Inc-v4), In-
ception ResNet v2 (IncRes-v2) [26] and ResNet v2-152 (Res-v2-152) [13], as the
white-box models to craft adversarial examples. It should be noted that adver-
sarial examples crafted for four normally trained models are unaware of any
defense strategies and will be used to attack six defense models, including top-3
defense solutions of NIPS 2017 adversarial competition.
Baselines. In our experiments, we ﬁrst explore the internal relationship
between attack methods by RDI-FGSM, RDI-MI-FGSM, and TI-RDIM . Then
in single-scale attack manner, we respectively compare TI-RDIM and NI-TI-
RDIM with two baseline methods, TI-DIM and NI-TI-DIM. In the multi-scale
attack manner, we respectively compare DE-TIM and DE-NI-TIM with two
baseline methods, SI-TIM and SI-NI-TIM. We also include RF-DE-TIM, SI-NI-
TIM and SI-NI-TI-DIM [17] in ensemble-based attacks for comparison.
Hyper-parameters. We follow the settings in TIM [9] with the number of
iteration as T = 10, the maximum perturbation as ε = 16, the decay factor
as µ = 1.0. For TIM, We set the kernel size to 15 × 15. For SI-NI-FGSM, we
follow the settings in NIM [17] with the number of the scale copies as m = 5.
For DEM, we set the diversity list to [340, 380, 420, 460, 500]. Please note that
the hyper-parameters settings for all attacks are the same.
4.2 The Internal Relationship
In this subsection, we attack the Inc-v3 model by RDI-FGSM, RDI-MI-FGSM,
and TI-RDIM with diﬀerent diversity scales and show the success rates against
six black-box models in Fig. 5. It can be seen that the success rates of RDI-
FGSM and RDI-MI-FGSM decrease as diversity scale increasing, while success
rates of TI-RDIM continue increasing at ﬁrst and slightly dropping after the
diversity scale exceeds 520.
Based on Fig. 5, we further explore the internal relationship between RDIM
and TIM. We ﬁnd that images with vertical and horizontal stripes are more
Improving the Transferability with RDIM, DEM and RF 11
(a) RDI-FGSM
 (b) RDI-MI-FGSM
 (c) TI-RDIM
Fig. 5. The success rates (%) of black-box attacks against six black-box models—Inc-
v4, IncRes-v2, Res-v2-152,Inc-v3ens3, Inc-v3ens4 and IncRes-v2ens. The adversarial
examples are crafted for Inc-v3 respectively using RDI-FGSM, RDI-MI-FGSM and
TI-RDIM with the diversity scale ranging from 320 to 500
likely to fail when attacking DNNs even if they are perturbed by the translation-
invariant method. We present two sets of perturbed images in Fig. 2. Addition-
ally, we show gradients of diverse inputs (here we visualize the gradients as
images) which have many vertical and horizontal stripes in Fig. 3. These three
ﬁgures indicate that DIM can reduce the eﬀect of stripes on TIM, and thus
make adversarial examples generated by the combination of these two methods
more transferable. However, without noticing that a certain number of stripes
beneﬁt TIM, DIM sets up the transformation probability p and limits the max-
imum diversity scale to 330 to avoid success rates dropping. Hence, we propose
a resized-diverse-inputs method (RDIM) by removing the transformation
probability p, setting a much larger diversity size and resizing the diverse inputs
to their original size at each iteration. These three groups of interesting results
of Fig. 2, Fig. 3 and Fig. 5 show that RDIM can reduce the eﬀect of stripes
on TIM, and thus make adversarial examples generated by the combination of
RDIM and TIM more transferable. The experimental results validate the ﬁrst
three analyses of Sec. 3.2.
4.3 Single-Model Attacks
In this subsection, we categorize the experiments of single-model attacks into two
types—single-scale attacks and multi-scale attacks based on time eﬃciency, e.g.,
all methods of single-scale attacks have similar runtime in generating adversarial
examples. We compare the black-box success rates of the resized-diverse-inputs
based methods with single-scale attacks and multi-scale attacks, respectively. In
single-scale attacks, we generate adversarial examples for four normally trained
models respectively using TI-DIM, TI-RDIM, NI-TI-DIM and NI-TI-RDIM. We
then use six defense models to defense the crafted adversarial examples. We
present the success rates in Table 2 for the comparison of TI-DIM and TI-RDIM,
and Table 3 for the comparison of NI-TI-DIM and NI-TI-RDIM.
It can be observed from the tables that our method RDIM can further boost
the success rates against these six defense models by a large margin when in-
12 J. Zou et al.
Table 2. The success rates (%) of black-box attacks against six defense models under
single-model setting. The adversarial examples are generated for Inc-v3, Inc-v4, IncRes-
v2, Res-v2-152 respectively using TI-DIM and TI-RDIM
Attack Inc-v3ens3 Inc-v3ens4 IncRes-v2ens HGD R&P NIPS-r3
Inc-v3 TI-DIM TI-RDIM 46.6 59.1 47.6 59.0 38.1 46.1 38.1 48.3 37.4 47.5 42.8 52.1
Inc-v4 TI-DIM TI-RDIM 48.2 61.7 48.3 62.0 39.3 50.8 41.2 53.2 40.7 51.5 42.5 55.7
IncRes-v2 TI-DIM TI-RDIM 61.3 69.5 60.8 69.0 59.3 67.1 59.7 66.8 60.9 67.7 62.1 69.7
Res-v2-152 TI-DIM TI-RDIM 56.2 61.5 54.9 64.1 50.1 53.8 52.6 53.4 51.1 52.7 53.1 59.0
Table 3. The success rates (%) of black-box attacks against six defense models under
single-model setting. The adversarial examples are generated for Inc-v3, Inc-v4, IncRes-
v2, Res-v2-152 respectively using NI-TI-DIM and NI-TI-RDIM
Attack Inc-v3ens3 Inc-v3ens4 IncRes-v2ens HGD R&P NIPS-r3
Inc-v3 NI-TI-DIM NI-TI-RDIM 50.0 53.4 48.7 52.6 36.7 39.8 37.5 42.3 36.5 41.0 42.6 46.3
Inc-v4 NI-TI-DIM NI-TI-RDIM 52.5 57.9 52.7 56.5 40.1 45.3 43.2 48.9 40.7 47.6 42.5 50.7
IncRes-v2 NI-TI-DIM NI-TI-RDIM 61.1 66.1 60.2 65.5 60.3 62.8 60.7 65.8 61.2 64.3 62.7 66.0
Res-v2-152 NI-TI-DIM NI-TI-RDIM 56.1 60.1 55.9 60.4 51.2 59.9 50.1 52.4 49.1 51.4 53.7 57.6
tegrated into the state-of-the-art attacks. In general, the resized-diverse-inputs
based methods outperform the baseline methods by 2% ∼ 14%. It demonstrates
that our method RDIM is better than DIM, and can serve as a powerful method
to improve the transferability of adversarial examples.
In multi-scale attacks, we also generate adversarial examples for four nor-
mally trained models respectively using SI-TIM, DE-TIM, SI-NI-TIM and DE-
NI-TIM. We then evaluate the crafted adversarial examples by attacking six
defense models. We present the success rates in Table 4 for the comparison of
SI-TIM and DE-TIM. Table 5 presents the comparison of SI-NI-TIM and DE-
NI-TIM.
We can observe from the tables that our method DEM can further improve
the success rates against these six defense models by a large margin when in-
tegrated into the state-of-the-art attacks. In general, methods combined with
DEM outperform the baseline methods by 11% ∼ 24%. In particular, when
using DE-TIM, the combination of our method and TIM, to attack IncRes-v2
model, the adversarial examples achieve no less than 78% success rates against
all six defense models. In Table 2, Table 3, Table 4 and Table 5, it should be
noted that the adversarial examples crafted for a non-defense model can fool six
defense models with no less than 78% success rates. The results not only validate
Improving the Transferability with RDIM, DEM and RF 13
Table 4. The success rates (%) of black-box attacks against six defense models under
single-model setting. The adversarial examples are generated for Inc-v3, Inc-v4, IncRes-
v2, Res-v2-152 respectively using SI-TIM and DE-TIM
Attack Inc-v3ens3 Inc-v3ens4 IncRes-v2ens HGD R&P NIPS-r3
Inc-v3 SI-TIM DE-TIM 48.4 70.1 51.2 70.3 37.5 58.0 36.3 61.2 34.6 59.3 40.0 64.2
Inc-v4 SI-TIM DE-TIM 51.2 71.1 50.9 69.2 42.9 59.6 41.9 64.2 39.5 63.4 42.5 65.1
IncRes-v2 SI-TIM DE-TIM 68.8 79.8 66.1 79.5 65.4 78.2 60.6 80.0 59.4 79.3 62.7 80.1
Res-v2-152 SI-TIM DE-TIM 54.7 77.5 55.3 75.8 48.0 69.4 45.2 73.9 43.4 71.8 48.4 75.0
Table 5. The success rates (%) of black-box attacks against six defense models under
single-model setting. The adversarial examples are generated for Inc-v3, Inc-v4, IncRes-
v2, Res-v2-152 respectively using SI-NI-TIM and DE-NI-TIM
Attack Inc-v3ens3 Inc-v3ens4 IncRes-v2ens HGD R&P NIPS-r3
Inc-v3 SI-NI-TIM DE-NI-TIM 52.1 66.4 52.8 66.8 40.7 52.7 39.5 56.2 37.3 55.4 44.4 59.2
Inc-v4 SI-NI-TIM DE-NI-TIM 55.6 67.3 54.1 65.2 44.7 56.4 43.1 60.9 41.4 59.2 46.3 62.7
IncRes-v2 SI-NI-TIM DE-NI-TIM 68.6 77.5 66.5 75.5 64.1 74.2 57.9 75.1 58.4 76.2 61.9 77.9
Res-v2-152 SI-NI-TIM DE-NI-TIM 57.6 74.5 55.8 74.8 48.7 67.5 47.9 69.3 46.2 68.6 53.3 73.0
the eﬀectiveness of RDIM and DEM, but also indicate that the current defenses
fail to meet the demand of practical security.
4.4 Ensemble-based Attacks
In the subsection, we further show the performance of adversarial examples
crafted for an ensemble of models. Similar to Sec. 4.3, we categorize the ex-
periments of Ensemble-based attacks into single-scale attacks and multi-scale
attacks. We generate adversarial examples for the ensemble of Inc-v3, Inc-v4,
IncRes-v2 and Res-v2-152 with equal ensemble weights.
In single-scale attacks, we generate adversarial examples respectively using
TI-DIM, TI-RDIM, NI-TI-DIM and RF-TI-RDIM, and evaluate the eﬀective-
ness of crafted adversarial examples by attacking six defenses. Table 6 shows
the results of black-box attacks against six defenses. The results indicate that
the proposed method RDIM can also boost the success rates over the baselines
attacks in ensemble-based attacks.
In multi-scale attacks, we further present adversarial examples respectively
using SI-NI-TIM, SI-NI-TI-DIM, DE-NI-TIM, DE-TIM and RF-DE-TIM, and
then employ six defense models to defense the generated adversarial examples.
14 J. Zou et al.
Table 6. The success rates (%) of black-box attacks against six defense models under
multi-model setting. The adversarial examples are generated for the ensemble of Inc-v3,
Inc-v4, IncRes-v2, Res-v2-152 using TI-DIM, TI-RDIM, NI-TI-DIM and RF-TI-RDIM
Attack Inc-v3ens3 Inc-v3ens4 IncRes-v2ens HGD R&P NIPS-r3
TI-DIM 83.8 83.1 78.5 83.0 81.7 83.7
TI-RDIM 85.0 84.9 79.1 82.1 81.2 83.9
NI-TI-DIM 86.4 84.9 79.4 82.3 81.0 84.2
RF-TI-RDIM 91.3 90.1 82.0 87.9 86.1 90.7
Table 7. The success rates (%) of black-box attacks against six defense models under
multi-model setting. The adversarial examples are generated for the ensemble of Inc-v3,
Inc-v4, IncRes-v2, Res-v2-152 using SI-NI-TIM, SI-NI-TI-DIM, DE-NI-TIM, DE-TIM
and RF-DE-TIM
Attack Inc-v3ens3 Inc-v3ens4 IncRes-v2ens HGD R&P NIPS-r3
SI-NI-TIM 79.5 79.1 70.3 73.4 71.5 77.2
SI-NI-TI-DIM 87.2 85.6 77.7 82.3 81.6 84.5
DE-NI-TIM 81.5 79.6 69.8 76.1 74.8 78.6
DE-TIM 91.2 90.7 88.2 90.5 90.1 91.1
RF-DE-TIM 94.7 94.5 89.1 93.2 92.7 93.9
Table 7 shows that our method DEM and region ﬁtting can be easily integrated
into state-of-the-art attack methods and improve the transferability of adver-
sarial examples. The experimental results prove the fourth analysis in Sec. 3.2.
In particular, our best attack RF-DE-TIM fools six defense models with a 93%
success rate on average. Such high success rates mean that there is an urgent
need to develop more defensive methods to resist adversarial examples.
```

## 原文图表

![page-11-image-01.png · PDF 第 11 页](assets/page-11-image-01.png)
![page-11-image-02.png · PDF 第 11 页](assets/page-11-image-02.png)
![page-11-image-03.png · PDF 第 11 页](assets/page-11-image-03.png)

<!-- pdf-extraction:end -->
