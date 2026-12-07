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
  at: '2026-12-07T08:07:51+00:00'
paper_title: Evading Defenses to Transferable Adversarial Examples by Translation-Invariant Attacks
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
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
In this section, we present the experimental results to
demonstrate the effectiveness of the proposed method. We
ﬁrst specify the experimental settings in Sec. 4.1. Then we
validate the translation-invariant property of convolutional
neural networks in Sec. 4.2. We further conduct two exper-
iments to study the effects of different kernels and size of
kernels in Sec. 4.3 and Sec. 4.4. We ﬁnally compare the
results of the proposed method with baseline methods in
Sec. 4.5 and Sec. 4.6.
4.1. Experimental Settings
We use an ImageNet-compatible dataset2 comprised of
1,000 images to conduct experiments. This dataset was used
2https://github.com/tensorflow/cleverhans/tree/
master/examples/nips17_adversarial_competition/
dataset
10
5
x
0
-5
-10
-10
-5
0
y
5
10
0
0.1
0.2
0.3
0.4
0.5Loss
10
5
x
0
-5
-10
-10
-5
0
y
5
10
0
0.1
0.2
0.3
0.4
0.5Loss
10
5
x
0
-5
-10
-10
-5
0
y
5
10
0.5
0.4
0.3
0.2
0.1
0
Loss
10
5
x
0
-5
-10
-10
-5
0
y
5
10
0
0.1
0.2
0.3
0.5
0.4Loss
(a) Inc-v3 (b) Inc-v4
(c) Inc-Res-v2 (d) Res-v2-152
Figure 3. We show the loss surfaces of Inc-v3, Inc-v4, IncRes-v2,
and Res-v2-152 given the translated images at each position.
in the NIPS 2017 adversarial competition. We include eight
defense models which are shown to be robust against black-
box attacks on the ImageNet dataset. These are
• Inc-v3ens3, Inc-v3ens4, IncRes-v2ens [34];
• high-level representation guided denoiser (HGD, rank-
1 submission in the NIPS 2017 defense competi-
tion) [18];
• input transformation through random resizing and
padding (R&P, rank-2 submission in the NIPS 2017
defense competition) [37];
• input transformation through JPEG compression or to-
tal variance minimization (TVM) [11];
• rank-3 submission3 in the NIPS 2017 defense compe-
tition (NIPS-r3).
To attack these defenses based on the transferability, we
also include four normally trained models—Inception v3
(Inc-v3) [32], Inception v4 (Inc-v4), Inception ResNet v2
(IncRes-v2) [31], and ResNet v2-152 (Res-v2-152) [13], as
the white-box models to generate adversarial examples.
In our experiments, we integrate our method into the
fast gradient sign method (FGSM) [10], momentum iter-
ative fast gradient sign method (MI-FGSM) [7], and di-
verse inputs method (DIM) [38]. We do not include the
basic iterative method [15] and C&W’s method [5] since
that they are not good at generating transferable adversarial
examples [7]. We denote the attacks combined with our
translation-invariant method as TI-FGSM, TI-MI-FGSM,
and TI-DIM, respectively.
For the settings of hyper-parameters, we set the maxi-
mum perturbation to be ϵ = 16 among all experiments with
pixel values in [0, 255]. For the iterative attack methods,
we set the number of iteration as 10 and the step size as
α = 1.6. For MI-FGSM and TI-MI-FGSM, we adopt the
default decay factor µ = 1.0. For DIM and TI-DIM, the
3https://github.com/anlthms/nips-2017/tree/
master/mmd
5
Attack Inc-v3ens3 Inc-v3ens4 IncRes-v2ens HGD R&P JPEG TVM NIPS-r3
TI-FGSM
Uniform 25.0 27.9 21.1 15.7 19.1 24.8 32.3 21.9
Linear 30.7 32.4 24.2 20.9 23.3 28.1 34.6 25.8
Gaussian 28.2 28.9 22.3 18.4 19.8 25.5 30.7 24.5
TI-MI-FGSM
Uniform 30.0 32.2 22.8 21.7 22.8 26.4 32.7 25.9
Linear 35.8 35.0 26.8 25.5 23.4 29.0 35.8 27.5
Gaussian 35.8 35.1 25.8 25.7 23.9 28.2 34.9 26.7
TI-DIM
Uniform 32.6 34.6 25.6 24.1 27.2 30.2 34.9 28.8
Linear 45.2 47.0 34.9 35.6 35.2 38.5 43.6 39.7
Gaussian 46.9 47.1 37.4 38.3 36.8 37.0 44.2 41.4
Table 1. The success rates (%) of black-box attacks against eight defenses with different choices of kernels. The adversarial examples are
crafted for Inc-v3 by TI-FGSM, TI-MI-FGSM and TI-DIM with the uniform kernel, the linear kernel, and the Gaussian kernel, respectively.
Kernel Length
1 3 5 7 9111315171921
Success Rate (%)
0
10
20
30
40
50
IncRes-v2-ens
HGD
R&P
TVM
NIPS-r3
Kernel Length
1 3 5 7 9111315171921
Success Rate (%)
0
10
20
30
40
50
IncRes-v2-ens
HGD
R&P
TVM
NIPS-r3
Kernel Length
1 3 5 7 9111315171921
Success Rate (%)
0
10
20
30
40
50
IncRes-v2-ens
HGD
R&P
TVM
NIPS-r3
(a) TI-FGSM (b) TI-MI-FGSM (c) TI-DIM
Figure 4. The success rates (%) of black-box attacks against IncRes-v2ens, HGD, R&P, TVM, and NIPS-r3. The adversarial examples are
generated for Inc-v3 with the kernel length ranging from 1 to 21.
transformation probability is set to 0.7. Please note that the
settings for each attack method and its translation-invariant
version are the same, because our method is not concerned
with the speciﬁc attack procedure.
4.2. Translation-Invariant Property of CNNs
We ﬁrst verify the translation-invariant property of con-
volutional neural networks in this section. We use the orig-
inal 1,000 images from the dataset and shift them by −10
to 10 pixels in each dimension. We input the original im-
ages as well as the translated images into Inc-v3, Inc-v4,
IncRes-v2, and Res-v2-152, respectively. The loss of each
input image is given by the models. We average the loss
over all translated images at each position, and show the
loss surfaces in Fig. 3.
It can be seen that the loss surfaces are generally smooth
with the translations going from −10 to 10 in each dimen-
sion. So we could make the assumption that the translation-
invariant property is almost held within a small range. In
our attacks, the images are shifted by no more than 10 pix-
els along each dimension. The loss values would be very
similar for the original and translated images. Therefore,
we regard that a translated image is almost the same as the
corresponding original image as inputs to the models.
4.3. The Results of Different Kernels
In the section, we show the experimental results of the
proposed translation-invariant attack method with different
choices of kernels. We attack the Inc-v3 model by TI-
FGSM, TI-MI-FGSM, and TI-DIM with three types of ker-
nels, i.e., uniform kernel, linear kernel, and Gaussian ker-
nel, as introduced in Sec. 3.2.2. In Table 1, we report the
success rates of black-box attacks against the eight defense
models we study, where the success rates are the misclassi-
ﬁcation rates of the corresponding defense models with the
generated adversarial images as inputs.
We can see that for TI-FGSM, the linear kernel leads to
better results than the uniform kernel and the Gaussian ker-
nel. And for more powerful attacks such as TI-MI-FGSM
and TI-DIM, the Gaussian kernel achieves similar or even
better results than the linear kernel. However, both of the
linear kernel and the Gaussian kernel are more effective
than the uniform kernel. It indicates that we should design
the kernel that has lower weights for bigger shifts, as dis-
cussed in Sec. 3.2.2. We simply adopt the Gaussian kernel
in the following experiments.
4.4. The Effect of Kernel Size
The size of the kernel W also plays a key role for im-
proving the success rates of black-box attacks. If the kernel
size equals to 1 × 1, the translation-invariant based attacks
degenerate to their vanilla versions. Therefore, we conduct
an ablation study to examine the effect of kernel sizes.
We attack the Inc-v3 model by TI-FGSM, TI-MI-FGSM,
and TI-DIM with the Gaussian kernel, whose length ranges
from 1 to 21 with a granularity 2. In Fig. 4, we show the suc-
6
Attack Inc-v3ens3 Inc-v3ens4 IncRes-v2ens HGD R&P JPEG TVM NIPS-r3
Inc-v3 FGSM 15.6 14.7 7.0 2.1 6.5 19.9 18.8 9.8 TI-FGSM 28.2 28.9 22.3 18.4 19.8 25.5 30.7 24.5
Inc-v4 FGSM 16.2 16.1 9.0 2.6 7.9 21.8 19.9 11.5 TI-FGSM 28.2 28.3 21.4 18.1 21.6 27.9 31.8 24.6
IncRes-v2 FGSM 18.0 17.2 10.2 3.9 9.9 24.7 23.4 13.3 TI-FGSM 32.8 33.6 28.1 25.4 28.1 32.4 38.5 31.4
Res-v2-152 FGSM 20.2 17.7 9.9 3.6 8.6 24.0 22.0 12.5 TI-FGSM 34.6 34.5 27.8 24.4 27.4 32.7 38.1 30.1
Table 2. The success rates (%) of black-box attacks against eight defenses. The adversarial examples are crafted for Inc-v3, Inc-v4,
IncRes-v2, and Res-v2-152 respectively using FGSM and TI-FGSM.
Attack Inc-v3ens3 Inc-v3ens4 IncRes-v2ens HGD R&P JPEG TVM NIPS-r3
Inc-v3 MI-FGSM 20.5 17.4 9.5 6.9 8.7 20.3 19.4 12.9 TI-MI-FGSM 35.8 35.1 25.8 25.7 23.9 28.2 34.9 26.7
Inc-v4 MI-FGSM 22.1 20.1 12.1 9.6 12.1 26.0 24.8 15.6 TI-MI-FGSM 36.7 39.2 28.7 27.8 28.0 31.6 38.4 29.5
IncRes-v2 MI-FGSM 31.3 27.2 19.7 19.6 18.6 31.6 34.4 22.7 TI-MI-FGSM 50.7 51.7 49.3 45.1 45.2 45.9 55.4 46.2
Res-v2-152 MI-FGSM 25.1 23.7 13.3 15.1 14.6 31.2 24.5 18.0 TI-MI-FGSM 39.9 37.7 32.8 31.8 31.1 38.3 41.2 34.4
Table 3. The success rates (%) of black-box attacks against eight defenses. The adversarial examples are crafted for Inc-v3, Inc-v4,
IncRes-v2, and Res-v2-152 respectively using MI-FGSM and TI-MI-FGSM.
Kernel Length=1Kernel Length=3Kernel Length=5Kernel Length=7Kernel Length=9Kernel Length=11Kernel Length=13Kernel Length=15
Figure 5. The adversarial examples generated for Inc-v3 by TI-FGSM with different kernel sizes.
cess rates against ﬁve defense models—IncRes-v2ens, HGD,
R&P, TVM, and NIPS-r3. The success rate continues in-
creasing at ﬁrst, and turns to remain stable after the kernel
size exceeds 15 × 15. Therefore, the size of the kernel is set
to 15 × 15 in the following.
We also show the adversarial images generated for the
Inc-v3 model by TI-FGSM with different kernel sizes in
Fig. 5. Due to the smooth effect given by the kernel, we
can see that the adversarial perturbations are smoother when
using a bigger kernel.
4.5. Single-Model Attacks
In this section, we compare the black-box success rates
of the translation-invariant based attacks with baseline at-
tacks. We ﬁrst perform adversarial attacks for Inc-v3, Inc-
v4, IncRes-v2, and Res-v2-152 respectively using FGSM,
MI-FGSM, DIM, and their extensions by combining with
the translation-invariant attack method as TI-FGSM, TI-MI-
FGSM, and TI-DIM. We adopt the 15 × 15 Gaussian kernel
in this set of experiments. We then use the generated ad-
versarial examples to attack the eight defense models we
consider based only on the transferability. We report the
success rates of black-box attacks in Table 2 for FGSM and
TI-FGSM, Table 3 for MI-FGSM and TI-MI-FGSM, and
Table 4 for DIM and TI-DIM.
From the tables, we observe that the success rates against
the defenses are improved by a large margin when using
the proposed method regardless of the attack algorithms
or the white-box models being attacked. In general, the
translation-invariant based attacks consistently outperform
the baseline attacks by 5% ∼ 30%. In particular, when us-
ing TI-DIM, the combination of our method and DIM, to
attack the IncRes-v2 model, the resultant adversarial exam-
ples have about 60% success rates against the defenses (as
shown in Table 4). It demonstrates the vulnerability of the
current defenses against black-box attacks. The results also
validate the effectiveness of the proposed method. Although
we only compare the results of our attack method with base-
7
Attack Inc-v3ens3 Inc-v3ens4 IncRes-v2ens HGD R&P JPEG TVM NIPS-r3
Inc-v3 DIM 24.2 24.3 13.0 9.7 13.3 30.7 24.4 18.0 TI-DIM 46.9 47.1 37.4 38.3 36.8 37.0 44.2 41.4
Inc-v4 DIM 28.3 27.5 15.6 14.6 17.2 38.6 29.1 14.1 TI-DIM 48.6 47.5 38.7 40.3 39.3 43.5 45.6 41.9
IncRes-v2 DIM 41.2 40.0 27.9 32.4 30.2 47.2 41.7 37.6 TI-DIM 61.3 60.1 59.5 58.7 61.4 55.7 66.2 61.5
Res-v2-152 DIM 40.5 36.0 24.1 32.6 26.4 42.4 36.8 34.4 TI-DIM 56.1 55.5 49.5 51.8 50.4 50.8 55.7 52.9
Table 4. The success rates (%) of black-box attacks against eight defenses. The adversarial examples are crafted for Inc-v3, Inc-v4,
IncRes-v2, and Res-v2-152 respectively using DIM and TI-DIM.
Attack Inc-v3ens3 Inc-v3ens4 IncRes-v2ens HGD R&P JPEG TVM NIPS-r3
FGSM 27.5 23.7 13.4 4.9 13.8 38.1 30.0 19.8
TI-FGSM 39.1 38.8 31.6 29.9 31.2 43.3 39.8 33.9
MI-FGSM 50.5 48.3 32.8 38.6 32.8 67.7 50.1 43.9
TI-MI-FGSM 76.4 74.4 69.6 73.3 68.3 77.2 72.1 71.4
DIM 66.0 63.3 45.9 57.7 51.7 82.5 64.1 63.7
TI-DIM 84.8 82.7 78.0 82.6 81.4 83.4 79.8 83.1
Table 5. The success rates (%) of black-box attacks against eight defenses. The adversarial examples are crafted for the ensemble of Inc-v3,
Inc-v4, IncRes-v2, and Res-v2-152 using FGSM, TI-FGSM, MI-FGSM, TI-MI-FGSM, DIM, and TI-DIM.
line methods against the defense models, our attacks remain
the success rates of baseline attacks in the white-box setting
and the black-box setting against normally trained models,
which will be shown in the Appendix.
We show two adversarial images generated for the Inc-v3
model by FGSM and TI-FGSM in Fig. 1. It can be seen that
by using TI-FGSM, in which the gradients are convolved by
a kernel W before applying to the raw images, the adver-
sarial perturbations are much smoother than those generated
by FGSM. The smooth effect also exists in other translation-
invariant based attacks.
4.6. Ensemble-based Attacks
In this section, we further present the results when adver-
sarial examples are generated for an ensemble of models.
Liu et al. [19] have shown that attacking multiple models
at the same time can improve the transferability of the gen-
erated adversarial examples. It is due to that if an example
remains adversarial for multiple models, it is more likely to
transfer to another black-box model.
We adopt the ensemble method proposed in [7], which
fuses the logit activations of different models. We attack
the ensemble of Inc-v3, Inc-v4, IncRes-v2, and Res-v2-152
with equal ensemble weights using FGSM, TI-FGSM, MI-
FGSM, TI-MI-FGSM, DIM, and TI-DIM respectively. We
also use the 15 × 15 Gaussian kernel in the translation-
invariant based attacks.
In Table 5, we show the results of black-box attacks
against the eight defenses. The proposed method also im-
proves the success rates across all experiments over the
baseline attacks. It should be noted that the adversarial ex-
amples generated by TI-DIM can fool the state-of-the-art
defenses at an 82% success rate on average based on the
transferability. And the adversarial examples are generated
for normally trained models unaware of the defense strate-
gies. The results in the paper demonstrate that the current
defenses are far from real security, and cannot be deployed
in real-world applications.
```

## 原文图表

![page-07-image-01.png · PDF 第 7 页](assets/page-07-image-01.png)
![page-07-image-02.png · PDF 第 7 页](assets/page-07-image-02.png)
![page-07-image-03.png · PDF 第 7 页](assets/page-07-image-03.png)
![page-07-image-04.png · PDF 第 7 页](assets/page-07-image-04.png)
![page-07-image-05.png · PDF 第 7 页](assets/page-07-image-05.png)
![page-07-image-06.png · PDF 第 7 页](assets/page-07-image-06.png)
![page-07-image-07.png · PDF 第 7 页](assets/page-07-image-07.png)
![page-07-image-08.png · PDF 第 7 页](assets/page-07-image-08.png)
![page-07-image-09.png · PDF 第 7 页](assets/page-07-image-09.png)
![page-07-image-10.png · PDF 第 7 页](assets/page-07-image-10.png)
![page-07-image-11.png · PDF 第 7 页](assets/page-07-image-11.png)
![page-07-image-12.png · PDF 第 7 页](assets/page-07-image-12.png)
![page-07-image-13.png · PDF 第 7 页](assets/page-07-image-13.png)
![page-07-image-14.png · PDF 第 7 页](assets/page-07-image-14.png)
![page-07-image-15.png · PDF 第 7 页](assets/page-07-image-15.png)
![page-07-image-16.png · PDF 第 7 页](assets/page-07-image-16.png)

<!-- pdf-extraction:end -->
