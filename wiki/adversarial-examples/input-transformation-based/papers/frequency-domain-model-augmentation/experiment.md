---
type: Input transformation-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-07T07:44:22+00:00'
paper_title: Frequency Domain Model Augmentation for Adversarial Attack
section: experiment
resource: paper.pdf#page=8
sources:
- id: pdf
  resource: paper.pdf#page=8
  title: 原始 PDF
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=8)

<!-- pdf-extraction:start -->

## 原文

```text
4 Experiments
4.1 Experiment Setup
Dataset. Following previous works [4,5,9,10], we conduct our experiments on
the ImageNet-compatible dataset5, which contains 1000 images with resolution
299 × 299 × 3.
Models. We choose six popular normally trained models, including Inception-
v3 (Inc-v3) [38], Inception-v4 (Inc-v4) [37], Inception-Resnet-v2 (IncRes-v2) [37],
Resnet-v2-50 (Res-50), Resnet-v2-101 (Res-101) and Resnet-v2-152 (Res-152)
[15]. For defenses, we consider nine defense models (i.e., Inc-v3ens3, Inc-v3ens4,
5https://github.com/cleverhans-lab/cleverhans/tree/master/cleverhans_
v3.1.0/examples/nips17_adversarial_competition/dataset
Frequency Domain Model Augmentation for Adversarial Attack 9
Clean
I-FGSM
SI-FGSM
S
2
I-FGSM
European gallinule
otter
 miniature schnauzer
water ouzel
American coot
European gallinule
 red breasted merganser
 drake
sundial
American coot
European gallinule
water ouzel
 otter
water ouzel
American coot
European gallinule
sea lion
 grey whale
otter
American coot
weasel
sea lion
mink
flat coated retriever
otter
American coot
weasel
mink
black footed ferret
otter
American coot
weasel
European gallinule
mink
otter
European gallinule
American coot
otter
sea lion
weasel
English springer
Brittany spaniel
clumber
English setter
Welsh springer spaniel American coot
otter
weasel
 red breasted merganser
mink
American coot
otter
European gallinule
sea lion
water ouzel
sea lion
American coot
otter
weasel
mink
Labrador retriever
otter
sea lion
flat coated retriever
weasel
flat coated retriever
otter
weasel
mink
sea lion
grey whale
otter
weasel
mink
sea lion
tusker
otter
African elephant
Weimaraner
sea lion
Inc-v3 Inc-v4 IncRes-v2 Res-152
Fig. 2: The comparisons of attacks on Inc-v3 [38], Inc-v4 [37], IncRes-v2 [37]
and Res152 [15]. The true label of clean image is American coot and marked
as orange in the top-5 confidence distribution plots. The adversarial examples
are crafted via Inc-v3 [38] by I-FGSM [18], SI-FGSM [22] and our proposed S2I-
FGSM, respectively. Remarkably, our method can attack the white-box model
and all black-box models successfully.
IncRes-v2ens [42], HGD [21], R&P [51], NIPS-r3 [41], JPEG [14], RS [17] and
NRP [29]) that are robust against black-box attacks.
Competitor. To show the effectiveness of our proposed spectrum simulation
attack, we compare it with diverse state-of-the-art attack methods, including
MI-FGSM [4], DI-FGSM [53], TI-FGSM [5], PI-FGSM [10], SI-NI-FGSM [22],
VT-FGSM [45], FI-FGSM [47] and Admix [46]. Besides, we also compare the
combined version of these methods, e.g., TI-DIM (combined version of TI-FGSM,
MI-FGSM and DI-FGSM) and SI-NI-TI-DIM.
Parameter Settings. In all experiments, the maximum perturbation ϵ =
16, the iteration T = 10, and the step size α = ϵ/T = 1.6. For MI-FGSM, we set
the decay factor µ = 1.0. For DI-FGSM, we set the transformation probability
p = 0.5. For TI-FGSM, we set the kernel length k = 7. For PI-FGSM, we set the
amplification factor β = 10, project factor γ = 16 and the kernel length kw =
3 for normally trained models, kw = 7 for defense models. For SI-NI-FGSM, we
set the number of copies m1 = 5. For VT-FGSM, we set the hyper-parameter β
= 1.5, number of sampling examples is 20. For FI-FGSM, the drop probability
pd = 0.3 for normally trained models and pd = 0.1 for defense models, and the
10 Y.Long et al.
Table 1: The attack success rates (%) on six normally trained models. The ad-
versarial examples are crafted via Inc-v3, Inc-v4, IncRes-v2 and Res-152, respec-
tively. “*” indicates white-box attacks.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-152 Res-50 Res-101 AVG.
Inc-v3
MI-FGSM 100.0* 50.6 47.2 40.6 46.9 41.7 54.5
DI-FGSM 99.7* 48.3 38.2 31.8 39.0 33.8 48.5
PI-FGSM 100.0* 56.5 49.6 45.0 50.1 44.7 57.7
S2I-FGSM(ours) 99.7* 65.0 58.9 50.3 56.2 53.3 63.9
SI-NI-FGSM 100.0* 76.0 75.8 67.7 73.0 69.4 77.0
VT-MI-FGSM 100.0* 75.0 69.6 62.7 67.1 63.1 72.9
FI-MI-FGSM 98.8* 83.6 80.0 72.7 80.2 74.9 81.7
S2I-MI-FGSM(ours) 99.6* 88.2 85.8 81.0 83.4 81.3 86.6
Inc-v4
MI-FGSM 62.0 100.0* 46.2 41.4 47.7 42.8 56.7
DI-FGSM 54.1 99.1* 36.3 31.4 33.7 30.4 47.5
PI-FGSM 60.3 100.0* 45.9 44.1 50.3 42.7 57.2
S2I-FGSM(ours) 70.2 99.6* 57.1 48.1 56.5 47.7 63.2
SI-NI-FGSM 83.8 99.9* 78.2 73.3 77.0 73.9 81.0
VT-MI-FGSM 77.8 99.8* 71.5 64.1 65.7 64.4 73.9
FI-MI-FGSM 84.9 94.7* 78.0 75.4 78.0 75.7 81.1
S2I-MI-FGSM(ours) 90.3 99.6* 86.5 83.1 83.3 81.0 87.3
IncRes-v2
MI-FGSM 60.4 52.8 99.4* 45.9 49.1 46.3 59.0
DI-FGSM 56.5 49.1 97.8* 35.6 38.3 37.1 52.4
PI-FGSM 62.6 57.9 99.5* 47.0 51.4 47.9 61.1
S2I-FGSM(ours) 76.0 67.7 98.3* 56.2 59.8 58.4 69.4
SI-NI-FGSM 86.4 82.3 99.8* 76.8 79.6 76.4 83.4
VT-MI-FGSM 79.3 75.6 99.5* 66.8 69.5 69.5 76.7
FI-MI-FGSM 81.9 77.9 89.2* 72.3 75.2 75.0 78.6
S2I-MI-FGSM(ours) 89.8 89.0 98.4* 84.9 86.0 84.3 88.7
Res-152
MI-FGSM 54.7 50.1 45.5 99.4* 84.0 86.5 70.0
DI-FGSM 57.3 51.5 47.2 99.3* 83.1 85.1 70.6
PI-FGSM 63.2 55.1 47.8 99.7* 82.8 84.8 72.2
S2I-FGSM(ours) 66.8 62.8 57.4 99.7* 92.8 94.4 79.0
SI-NI-FGSM 75.3 72.9 70.2 99.7* 94.5 94.9 84.6
VT-MI-FGSM 73.7 69.4 66.4 99.5* 93.1 93.8 82.7
FI-MI-FGSM 83.7 82.1 78.6 99.4* 93.6 94.2 88.6
S2I-MI-FGSM(ours) 88.1 86.9 86.3 99.7* 97.5 97.6 92.7
ensemble number is 30. For Admix, we set number of copies m1 = 56 , sample
number m2 = 3 and the admix ratio η = 0.2. For our proposed S2I-FGSM, we set
the tuning factor ρ = 0.5 for M , the standard deviation σ of ξ is simply set to
the value of ϵ, and the number of spectrum transformations N = 20 (discussions
about ρ, σ and N can be found in supplementary Sec. B). The parameter settings
for the combined version are the same.
4.2 Attack Normally Trained Models
In this section, we investigate the vulnerability of normally trained models. We
first compare S2I-FGSM with MI-FGSM [4], DI-FGSM [53], PI-FGSM [10] to
verify the effectiveness of our method in Table 1. A first glance shows that
S2I-FGSM consistently surpasses well-known baseline attacks on all black-box
models. For example, when attacking against Inc-v3, MI-FGSM, DI-FGSM and
PI-FGSM only successfully transfer 47.2%, 38.2% and 49.6% adversarial exam-
ples to IncRes-v2, while our S2I-FGSM can achieve a much higher success rate
6Note that Admix is equipped with SI-FGSM by default.
Frequency Domain Model Augmentation for Adversarial Attack 11
Table 2: The attack success rates (%) on nine defenses. The adversarial examples
are crafted via Inc-v3, Inc-v4, IncRes-v2 and Res-152, respectively.
Model Attack Inc-v3ens3 Inc-v3ens4
IncRes-
v2ens
HGD R&P NIPS-r3 JPEG RS NRP AVG.
Inc-v3
TI-DIM 43.2 42.1 27.9 36.0 30.2 37.4 56.7 55.8 22.0 39.0
PI-TI-DI-FGSM 43.5 46.3 35.3 33.9 35.2 39.9 47.6 74.9 37.0 43.7
SI-NI-TI-DIM 55.0 53.0 36.5 37.0 37.9 48.5 72.3 55.2 32.7 47.6
VT-TI-DIM 61.3 60.4 46.6 53.9 47.8 53.3 68.3 62.4 36.1 54.5
FI-TI-DIM 61.8 59.6 49.2 51.7 48.3 55.0 71.3 64.5 38.0 55.5
Admix-TI-DIM 75.3 72.1 56.7 65.8 59.8 66.0 83.7 70.5 45.3 66.1
S2I-TI-DIM (ours) 81.5 81.2 69.8 77.8 70.1 77.2 86.7 71.8 56.0 74.7
S2I-SI-DIM (ours) 83.8 81.8 64.8 71.1 68.9 77.4 91.8 72.6 52.3 73.8
S2I-SI-TI-DIM (ours) 88.6 87.8 77.9 81.1 77.6 83.3 91.3 71.0 55.1 79.3
Inc-v4
TI-DIM 38.4 38.1 27.7 33.7 29.5 33.0 51.2 55.0 19.0 36.2
PI-TI-DI-FGSM 42.3 43.8 32.5 33.0 33.9 36.7 46.0 74.8 32.3 41.7
SI-NI-TI-DIM 60.2 56.9 43.8 46.0 46.5 52.7 73.7 56.3 32.5 52.1
VT-TI-DIM 57.7 57.2 46.9 55.1 48.9 50.4 63.3 59.1 34.9 52.6
FI-TI-DIM 61.0 58.4 50.6 53.6 51.7 55.1 67.7 62.6 38.6 55.5
Admix-TI-DIM 77.3 74.1 63.8 73.4 67.1 71.4 82.6 67.2 48.0 69.4
S2I-TI-DIM (ours) 78.7 78.0 69.9 76.6 71.9 77.1 83.5 73.4 55.0 73.8
S2I-SI-DIM (ours) 86.0 83.7 72.4 78.4 76.8 81.7 91.2 73.9 60.9 78.3
S2I-SI-TI-DIM (ours) 88.7 87.7 81.7 86.1 83.5 86.3 90.8 75.0 59.6 82.2
IncRes-v2
TI-DIM 48.0 43.6 38.9 43.9 40.5 43.2 57.3 57.3 24.7 44.2
PI-TI-DI-FGSM 49.7 51.1 46.0 40.1 45.9 47.8 50.6 78.0 41.0 50.0
SI-NI-TI-DIM 71.8 62.8 55.6 53.2 59.6 64.7 82.0 60.6 41.0 61.3
VT-TI-DIM 65.9 60.1 58.2 60.3 57.6 60.1 70.1 61.2 36.9 58.9
FI-TI-DIM 58.1 54.4 53.5 52.6 52.2 56.8 64.2 64.4 39.8 55.1
Admix-TI-DIM 85.3 82.0 79.5 82.4 79.6 82.4 85.9 74.2 59.7 79.0
S2I-TI-DIM (ours) 82.6 79.9 79.2 79.5 79.3 81.2 86.1 74.2 61.6 78.2
S2I-SI-DIM (ours) 90.3 88.6 83.7 86.6 84.1 86.9 92.0 75.5 69.0 84.1
S2I-SI-TI-DIM (ours) 92.1 91.0 90.6 90.8 89.2 90.9 93.3 79.2 73.4 87.8
Res-152
TI-DIM 55.1 52.3 42.5 55.6 46.5 52.3 64.9 61.2 32.2 51.4
PI-TI-DI-FGSM 54.3 56.2 45.3 43.7 46.2 48.9 55.2 78.1 47.7 52.8
SI-NI-TI-DIM 68.6 64.0 52.4 58.9 56.8 64.2 80.1 67.5 42.3 61.6
VT-TI-DIM 64.3 61.4 54.9 60.7 54.8 59.4 69.3 67.9 41.2 59.3
FI-TI-DIM 70.1 66.0 59.5 63.9 60.8 66.0 77.5 71.0 47.2 64.7
Admix-TI-DIM 83.7 81.4 73.7 81.2 77.0 80.1 87.8 75.0 59.5 77.7
S2I-TI-DIM (ours) 86.6 83.9 79.0 85.3 81.8 85.5 90.6 80.9 66.1 82.2
S2I-SI-DIM (ours) 89.3 84.4 77.9 86.6 82.7 86.3 92.8 76.4 65.9 82.5
S2I-SI-TI-DIM (ours) 92.5 88.6 85.3 88.6 87.8 89.8 92.4 83.6 72.0 86.7
of 58.9%. This convincingly validates the high effectiveness of our proposed
method against normally trained models.
Besides, we also report the results for methods with the momentum term [4].
As displayed in Table 1, the performance gap between our proposed method and
state-of-the-art approaches is still large. Notably, adversarial examples crafted
by our proposed S2I-MI-FGSM are capable of getting 88.8% success rate on
average, which outperforms SI-NI-FGSM, VT-MI-FGSM and FI-MI-FGSM by
7.3%, 12.2% and 6.3%, respectively. This also demonstrates that the combination
of our method and existing attacks can significantly enhance the transferability
of adversarial examples.
4.3 Attack Defense Models
Although many attack methods can easily fool normally trained models, they
may fail in attacking models with the defense mechanism. To further verify the
superiority of our method, we conduct a series of experiments against defense
models. Given that the vanilla versions of attacks are less effective for defense
12 Y.Long et al.
Table 3: The attack success rates (%) on nine defenses. The adversarial examples
are crafted via an ensemble of Inc-v3, Inc-v4, IncRes-v2 and Res-152 and the
weight for each model is 1/4.
Attack Inc-v3ens3 Inc-v3ens4
IncRes-
v2ens
HGD R&P NIPS-r3 JPEG RS NRP AVG.
TI-DIM 79.2 75.3 69.3 80.4 73.9 76.7 87.5 68.3 43.1 72.6
PI-TI-DI-FGSM 75.0 76.0 67.7 69.5 68.0 72.6 77.8 83.4 60.8 72.3
SI-NI-TI-DIM 90.2 87.9 80.0 83.2 83.5 87.8 94.3 81.4 59.2 83.1
VT-TI-DIM 85.0 82.3 78.3 83.9 79.4 81.9 88.5 74.5 59.7 79.3
FI-TI-DIM 83.1 83.6 74.6 84.9 76.5 78.6 90.2 72.2 61.2 78.3
Admix-TI-DIM 93.9 92.9 90.3 94.0 91.3 92.0 95.6 82.4 76.0 89.8
S2I-TI-DIM (ours) 94.6 94.3 92.5 94.3 93.1 94.3 95.8 87.4 83.5 92.2
S2I-SI-DIM (ours) 96.5 96.3 94.2 95.8 94.9 96.0 97.4 88.2 87.3 94.1
S2I-SI-TI-DIM (ours) 96.7 96.7 95.2 96.3 95.7 96.5 96.9 92.2 92.2 95.4
models, we consider the stronger DIM, TI-DIM, PI-TI-DI-FGSM, SI-NI-TI-DIM,
VT-TI-DIM, FI-TI-DIM and Admix-TI-DIM as competitors to our proposed
S2I-TI-DIM, S2I-SI-DIM and S2I-SI-TI-DIM.
Single-Model Attacks. We first investigate the transferability of adversar-
ial examples crafted via a single substitute model. From the results of Table 2,
we can observe that our algorithm can significantly boost existing attacks. For
example, suppose we generate adversarial examples via Inc-v3, TI-DIM only
achieves an average success rate of 39.0% on the nine defense models, while our
proposed S2I-TI-DIM can yield about 2× transferability, i.e., outperforms TI-
DIM by 35.7%. This demonstrates the remarkable effectiveness of our proposed
method against defense models.
Ensemble-based Attacks. We also report the results for attacking an en-
semble of models simultaneously [23] to demonstrate the effectiveness of our
proposed method. In particular, the adversarial examples are crafted via an en-
semble of Inc-v3, Inc-v4, IncRes-v2 and Res-152. Similar to the results of Table 2,
our S2I-SI-TI-DIM displayed in Table 3 still consistently surpass state-of-the-art
approaches. Remarkably, S2I-SI-TI-DIM is capable of obtaining 95.4% success
rate on average, which outperforms SI-NI-TI-DIM, VT-TI-DIM, FI-TI-DIM and
Admix-TI-DIM by 23.1%, 12.4%, 16.1%, 17.1% and 5.6%, respectively. This also
reveals that current defense mechanisms are still vulnerable to well-design ad-
versarial examples and far from the need of real security.
4.4 Ablation Study
In this section, we analyze the impact of different aspects of our method:
Frequency domain vs. Spatial domain. For our proposed S2I-FGSM,
transformation is applied in the frequency domain. To verify that frequency do-
main transformation (i.e., our spectrum transformation) is more potent in nar-
rowing the gap between models than spatial domain transformation (i.e., remove
the DCT/IDCT in spectrum transformation), we conduction an ablation study.
As depicted in Figure 3 (left), regardless of what substitute models are attacked,
the transferability of adversarial examples crafted based on frequency domain
transformation is consistently higher than that of spatial domain transformation.
Frequency Domain Model Augmentation for Adversarial Attack 13
,QFY ,QFY ,QF5HVY5HV







$YHUDJH6XFFHVV$WWDFN5DWHV


6SDWLDOGRPDLQ
)UHTXHQF\GRPDLQ
,QFY ,QFY ,QF5HVY 5HV




$YHUDJH6XFFHVV$WWDFN5DWHV


,)*60
62,)* 60 Z RM
62,)* 60 Z R
62,)* 60
Fig. 3: The average attack success rates (%) on six normally trained models (in-
troduced in Sec. 4.1). The adversarial examples are crafted via Inc-v3, Inc-v4,
IncRes-v2 and Res-152, respectively. Left: Effect of frequency domain transfor-
mation. Right: Effect of ξ and M .
Notably, when attacking against Inc-v3, the attack based on frequency domain
transformation (i.e., S2I-FGSM) outperforms the attack based on spatial do-
main transformation by a large margin of 15.0%. This convincingly validates
that frequency domain can capture more essential differences among models,
thus yielding more diverse substitute models than spatial domain.
Effect of ξ and M . To analyze the effect of each random variant (i.e., ξ
and M ) in our spectrum transformation, we conduct the experiment in Figure 3
(right). From this result, we observe that both ξ and M are useful for enhanc-
ing the transferability of adversarial examples. It is because both of them can
manipulate the spectrum saliency map to a certain extent, albeit from differ-
ent aspects of implementation. Therefore, by leveraging them simultaneously,
our proposed spectrum transformation can simulate a more diverse substitute
model, thus significantly boosting attacks.
On the block size of DCT/IDCT. Previous works [6,19] usually started
by splitting images into small blocks with size n×n and then apply DCT/IDCT.
However, it is not clear that this paradigm is appropriate for our approach.
Therefore, in this part, we investigate the impact of block size on the transfer-
ability. Specifically, we tune the block size from 8×8 to 299×299 (full image size)
and report the attack success rates of S2I-FGSM in Figure 4. From this result,
we observe that larger blocks are more suited to our approach. Particularly, the
attack success rates reach peak when the size of the block is the same as the full
image size. Therefore, in our experiment, we do not split the image beforehand
and directly apply DCT/IDCT on the full image to get its spectrum (we also
provide time analysis of DCT/IDCT in supplementary Sec. C).
Attention shift. To better understand the effectiveness of our attack, we
apply Grad-CAM [35] to compare attention maps of clean images with those
of adversarial examples. As illustrated in Figure 5, our proposed method can
effectively shift the model’s attention from the key object to other mismatched
regions. Consequently, the victim model inevitably captures other irrelevant fea-
tures, thus leading to misclassification.
14 Y.Long et al.
× × × × × 

×


%ORFNVL]H




$WWDFN6XFFHVV5DWHV


,QFY
5HV
5HV
,QF5HVY
5HV
× × × × × 

×


%ORFNVL]H








$WWDFN6XFFHVV5DWHV


,QFYens3
,QFYens4
,QF5 HVYens
+*'
53
1,36U
56
153
Fig. 4: The attack success rates (%) of S2I-FGSM on normally trained models
(Left) and defense models (Right) w.r.t. the block size of DCT/IDCT. Adver-
sarial examples are generated via Inc-v3.
mountain tent
barbershop
volleyball pole
space shuttle
sarong
soccer ball shoji
shower curtainsafety pin
vacuum
maypole
pineapple
cricket
Fig. 5: Visualization for attention shift. We apply Grad-CAM [35] for Res-152 [15]
to visualize attention maps of clean (1st row) and adversarial images (2nd row).
Adversarial examples are crafted via Inc-v3 by our S2I-FGSM. The result demon-
strates that our adversarial examples are capable of shifting model’s attention.
```

## 原文图表

![page-09-image-01.png · PDF 第 9 页](assets/page-09-image-01.png)
![page-09-image-02.png · PDF 第 9 页](assets/page-09-image-02.png)
![page-09-image-03.png · PDF 第 9 页](assets/page-09-image-03.png)
![page-09-image-04.png · PDF 第 9 页](assets/page-09-image-04.png)

<!-- pdf-extraction:end -->
