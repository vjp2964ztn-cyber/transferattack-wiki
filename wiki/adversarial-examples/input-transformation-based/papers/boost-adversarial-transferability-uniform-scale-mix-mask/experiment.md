---
type: Input transformation-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Boost Adversarial Transferability by Uniform Scale and Mix Mask Method
section: experiment
resource: paper.pdf#page=6
sources:
- id: pdf
  resource: paper.pdf#page=6
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2311.12051v1
  title: Boost Adversarial Transferability by Uniform Scale and Mix Mask Method
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=6)

<!-- pdf-extraction:start -->

## 原文

```text
5. Experiments
In this secion, we conduct experiments to verify the ef-
fectiveness of our proposed approach. We first specify the
setup of the experiments. Then, we do ablation study to
explore the role of different scale lower bound L, scale up-
per bound H and mix range size r. We also display the
effectiveness of our two methods. Finally, we report the
results about attacking several pretrained models with base-
line methods and US-MM.
5.1. Experiment Setup
Dataset. We evaluate all methods on 1000 images from
ILSVRC 2012 validation set[23] provided by Lin et al.[16].
Models. We study six pretrained models based on
ImageNet, i.e. Inception-v3 (Inc-v3)[28], VGG16[26],
ResNet50 (Res50)[9] , DenseNet121 (Dense121)[10],
Inception-v4 (Inc-v4) and Inception-ResNet-v2 (IncRes-
v2)[29]. All these models can be found in 1.
Baselines. We choose five transformation-based attack
methods as the baselines, i.e. DIM[35], TIM[4], SIM[16],
SIT[33] and Admix[31]. SIT is the latest method. All at-
tacks are integrated into MI-FGSM[3], which is the most
classic method to improve transferability.
Attack setting. We follow the most settings in [31]. We
set the maximum perturbation ϵ to 16 and number of iter-
ation T to 10. For MI-FGSM, we make momentum delay
factor µ = 1.0. We set the probability of input transforma-
tion p = 0.7 in DIM and use Gaussian kernel with size of
7 × 7 in TIM. Based on our study about SIM, we set scale
copies m = 5 to achieve the best performance. For Admix,
except for the same setting as SIM, we set the number of
mix images to 3 and mix ratio η = 0.2. To keep the same
computational complexity with Admix, we set the splitting
number s = 3 and change the number of transformed im-
ages for gradient calculation N to 15 in SIT.
5.2. Ablation Studies
In this section, we study the attack performance with dif-
ferent value of hyper-parameters and verify the effective-
ness of our two methods. To deducing the impact of ran-
domness about MM, we set r = 0 to degenerate US-MM
into USM when we conduct experiments about scale lower
bound L and scale upper bound H. All experiments only
treat Inc-v3 as the victim model and attack methods are re-
alized based on MI-FGSM.
5.2.1 Uniform Scale Method
Lower bound of scale. Considering scale copies are
usually not too closed to the source image, we set upper
1https : / / github . com / Cadene / pretrained - models .
pytorch
      
1 XP EHURIVFDOHORZ HUERXQGLLQ8 6 0






$WWDFN6XFFHVV5DWH


9**
5HV
'HQVH
,QFY
,QF5HVY
Figure 4. Attack success rates (%) of USM when attacking other
five pretrained models for different scale lower bound L.


1 XP EHURIVFDOHXSSSHUERXQGHLQ8 6 0







$WWDFN6XFFHVV5DWH


9**
5HV
'HQVH
,QFY
,QF5HVY
Figure 5. Attack success rates (%) of USM when attacking other
five pretrained models for different scale upper bound H.
bound to 0.75, which is H = 0.75. We test different lower
bound values from 0 to 0.3. Experimental results are shown
in Figure 4. It can be observed from Figure 4 that USM
achieves the obviously max attack success rate when L is
set to 0.1 under the condition of H = 0.75.
Upper bound of scale. Following the study for the lower
bound, experiment exploring upper bound set the lower
bound to 0.1, which refers to L = 0.1. We test different
upper bound values from 0.5 to 1. Experimental results are
shown in Figure 5. It can be observed from Figure 5 that
most curves are relate even, which means H might not have
great influence on adversarial transferability in a certain ex-
tent. It seems that there is not an obviously outperformed
upper bound value according to Figure 5. However, H = 1
seems not a good choice because the attack success rate is
lower compared with other values. H = 1 means USM cal-
culate the gradient of raw adversarial examples and it seems
to occur the overfitting problem. This might be the reason
why adversarial transferability is not good enough when
H = 1. Based on these results, it seems that H = 0.75
is a good choice when L = 0.05.
USM vs. SIM. To validate the effect of USM, we com-
pare USM with SIM in the setting of different m, which
6
Model Attack Inc-v3 VGG16 Res50 Dense121 Inc-v4 IncRes-v2
Inc-v3
DIM 94.5∗ 48.4 40.3 42.7 39.1 34.4
TIM 99.8∗ 56.2 43.4 48.9 36.4 30.1
SIM 100.0∗ 69.3 64.6 68.5 67.3 64.5
SIT 100.0∗ 88.1 81.8 80.8 82.3 74.8
Admix 99.9∗ 80.1 75.3 81.3 81.6 81.9
US-MM 100.0∗ 91.9 89.8 91.5 92.8 93.0
VGG16
DIM 43.4 99.9∗ 59.1 59.5 42.8 30.3
TIM 45.5 99.6∗ 66.4 68.8 43.8 31.0
SIM 78.9 100.0∗ 83.2 84.9 78.6 65.5
SIT 60.1 100.0∗ 87.6 84.9 62.0 41.5
Admix 85.1 100.0∗ 89.7 92.2 88.1 76.9
US-MM 92.4 100.0∗ 94.4 95.1 92.4 83.1
Res50
DIM 45.5 71.1 99.0∗ 71.9 41.2 37.7
TIM 48.6 79.0 100.0∗ 79.9 42.8 37.3
SIM 82.0 89.5 100.0∗ 94.3 76.7 73.9
SIT 76.3 96.7 100.0∗ 98.4 71.7 62.1
Admix 91.0 94.6 100.0∗ 97.6 87.4 85.3
US-MM 96.5 98.4 100.0∗ 99.5 92.9 91.4
Dense121
DIM 50.2 73.8 74.5 99.6∗ 46.7 41.0
TIM 50.9 81.8 77.3 100.0∗ 48.3 40.8
SIM 82.1 91.2 92.9 100.0∗ 79.0 75.5
SIT 81.3 97.9 99.2 100.0∗ 78.5 68.2
Admix 90.3 95.8 96.4 100.0∗ 89.4 86.6
US-MM 96.2 99.2 99.4 100.0∗ 94.6 92.9
Inc-v4
DIM 45.5 56.5 39.3 44.1 90.5∗ 37.3
TIM 42.9 59.1 44.5 51.3 96.6∗ 34.6
SIM 79.0 78.4 68.2 76.6 99.7∗ 76.2
SIT 83.2 90.8 78.7 80.3 99.8∗ 70.4
Admix 88.1 84.9 78.5 84.8 99.9∗ 85.8
US-MM 95.8 95.1 90.2 93.7 99.8∗ 93.4
IncRes-v2
DIM 45.3 52.3 41.4 43.2 43.5 82.7∗
TIM 47.4 59.9 50.3 53.4 44.2 89.8∗
SIM 80.1 73.4 70.4 73.3 77.9 99.9∗
SIT 90.6 88.4 84.9 85.4 86.5 99.5∗
Admix 87.2 79.5 80.0 83.0 85.6 99.8∗
US-MM 95.0 90.1 89.3 90.9 93.5 99.7∗
Table 1. The attack success rates (%) against six models by baseline attacks and our method. The best results are marked in bold and *
represent it is white-box attack setting.
denotes the number of scale copies. We set L = 0.1 and
H = 0.75 for USM in the comparative experiment based
on the performance found in the above two ablation experi-
ments. In Figure 6, it can be observed that USM has the sim-
ilar attack performance with SIM when m increases from 1
to 5. However, when m keeps increasing, SIM achieves a
reduced attack success rate while our USM still has an in-
creasing attack success rate.
5.2.2 Mix Mask Method
Mix range size. To investigate the relationship between
attack success rate and mix range size r, we conduct ex-
periments with getting r from 0 to 0.8. We set L = 0.1 and
7
       

1 XP EHURIVFDOHFRSLHVmLQ6 ,0 DQG8 6 0






$YHUDJH$WWDFN6XFFHVV5DWH


6,0 860
Figure 6. Average attack success rates (%) of USM and SIM when
attacking five pretrained models.
        
1 XP EHURIP L[UDQJHVL]HrLQ8 6 0 0





$WWDFN6XFFHVV5DWH


9**
5HV
'HQVH
,QFY
,QF5HVY
Figure 7. Attack success rates (%) of US-MM when attacking
other five pretrained models for different mix range size r.
YJJ UHV GHQVH ,QFY ,QFUHVY
$WWDFN0RGHO





$WWDFN6XFFHVV5DWH


$GPL[ 6,000
Figure 8. Attack success rates (%) of SIM-MM and Admix when
attacking five pretrained models.
H = 0.75 as above studies. As shown in Figure 7, the attack
success rate increases rapidly when r is set from 0 to 0.5.
Then the transferability seems have a little decrease when r
becomes bigger than 0.5. It seems that a smaller r value re-
sults in a smaller transformation magnitude, which leads to
a crafted image with a similar gradient as the original image.
On the other hand, a larger r value can destroy the features
of the original image and introduce harmful gradient infor-
mation. This highlights the importance of finding a balance
between the two for optimal adversarial transferability.
SIM-MM vs. Admix. For demonstrating the advantage
of MM, we integrate MM to SIM as SIM-MM and conduct
the comparison between SIM-MM and Admix. For Admix,
m1 and m2 are set to 5 and 3 respectively. To maintain the
same computational complexity with Admix, SIM-MM is
done in the setting of m = 5 and mmix = 3. Experimental
results are shown in figure 8. It can be observed that with the
same scale strategy, SIM-MM shows a much better attack
performance than Admix on five test models.
5.3. Attack Transferability
In this section, we apply our baseline and proposed at-
tack methods on six target models. To ensure the same com-
putational complexity as Admix and SIT, we set the number
of uniform scale copies to mus = 5 and the number of mix
images to mmix = 3 in US-MM. For our ablation experi-
ment, we set the scale lower bound L = 0.1, scale upper
bound H = 0.75, and mix range size r = 0.5. We then
collect the results of the model outputs for the generated
adversarial examples and count the number of images that
are incorrectly classified. The attack success rate is defined
as the proportion of these images to the entire dataset. The
experimental results are shown in Table 1.
It can be observed that our proposed method, US-MM,
achieves the best performance in almost all situations. In the
two cases where it does not have the highest attack success
rate, it is very close to the best. Additionally, when thor-
oughly examining the results, it can be seen that US-MM
has a significant improvement compared to the second-best
attack success rate, with an average increase of 7%. Overall,
the comparison and ablation experiment demonstrate that
the combination of USM and MM in US-MM leads to a
further improvement in adversarial transferability.
```

## 原文图表

![fig-usm-lower-bound.png · PDF 第 6 页](assets/fig-usm-lower-bound.png)
![fig-usm-upper-bound.png · PDF 第 6 页](assets/fig-usm-upper-bound.png)
![fig-usm-vs-sim.png · PDF 第 8 页](assets/fig-usm-vs-sim.png)
![fig-mix-range.png · PDF 第 8 页](assets/fig-mix-range.png)
![fig-simm-vs-admix.png · PDF 第 8 页](assets/fig-simm-vs-admix.png)

<!-- pdf-extraction:end -->
