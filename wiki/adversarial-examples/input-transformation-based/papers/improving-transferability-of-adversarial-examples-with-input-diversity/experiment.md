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
  at: '2026-12-07T06:46:30+00:00'
paper_title: Improving Transferability of Adversarial Examples with Input Diversity
section: experiment
resource: paper.pdf#page=4
sources:
- id: pdf
  resource: paper.pdf#page=4
  title: 原始 PDF
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=4)

<!-- pdf-extraction:start -->

## 原文

```text
4. Experiment
4.1. Experiment Setup
Dataset. It is less meaningful to attack the images that are
already classiﬁed wrongly. Therefore, we randomly choose
5000 images from the ImageNet validation set that are clas-
siﬁed correctly by all the networks which we test on, to form
our test dataset. All these images are resized to 299×299×3
beforehand.
Networks. We consider four normally trained net-
works, i.e., Inception-v3 (Inc-v3) [35], Inception-v4 (Inc-
v4) [34], Resnet-v2-152 (Res-152) [13] and Inception-
Resnet-v2 (IncRes-v2) [34], and three adversarially trained
networks [37], i.e., ens3-adv-Inception-v3 (Inc-v3ens3),
ens4-adv-Inception-v3 (Inc-v3ens4) and ens-adv-Inception-
ResNet-v2 (IncRes-v2ens). All networks are publicly avail-
able2,3.
Implementation details. For the parameters of different
attackers, we follow the default settings in [16] with the
step size α = 1 and the total iteration number N =
min(ϵ + 4, 1.25ϵ). We set the maximum perturbation of
each pixel to be ϵ = 15, which is still imperceptible for hu-
man observers [23]. For the momentum term, decay factor
µ is set to be 1 as in [9]. For the stochastic transformation
function T (X; p), the probability p is set to be 0.5, i.e., at-
tackers put equal attentions on the original inputs and the
transformed inputs. For transformation operations T (·), the
input X is ﬁrst randomly resized to a rnd×rnd× 3 im-
age, with rnd ∈ [299, 330), and then padded to the size
330 × 330 × 3 in a random manner.
4.2. Attacking a Single Network
We ﬁrst perform adversarial attacks on a single network.
We craft adversarial examples only on normally trained net-
works, and test them on all seven networks. The success
rates are shown in Table 1, where the diagonal blocks in-
dicate white-box attacks and off-diagonal blocks indicate
black-box attacks. We list the networks that we attack on in
rows, and networks that we test on in columns.
From Table 1, a ﬁrst glance shows that M-DI2-FGSM
outperforms all other baseline attacks by a large margin on
all black-box models, and maintains high success rates on
all white-box models. For example, if adversarial examples
2https://github.com/tensorflow/models/tree/
master/research/slim
3https://github.com/tensorflow/models/tree/
master/research/adv_imagenet_models
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-152 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
Inc-v3
FGSM 64.6% 23.5% 21.7% 21.7% 8.0% 7.5% 3.6%
I-FGSM 99.9% 14.8% 11.6% 8.9% 3.3% 2.9% 1.5%
DI2-FGSM (Ours) 99.9% 35.5% 27.8% 21.4% 5.5% 5.2% 2.8%
MI-FGSM 99.9% 36.6% 34.5% 27.5% 8.9% 8.4% 4.7%
M-DI2-FGSM (Ours) 99.9% 63.9% 59.4% 47.9% 14.3% 14.0% 7.0%
Inc-v4
FGSM 26.4% 49.6% 19.7% 20.4% 8.4% 7.7% 4.1%
I-FGSM 22.0% 99.9% 13.2% 10.9% 3.2% 3.0% 1.7%
DI2-FGSM (Ours) 43.3% 99.7% 28.9% 23.1% 5.9% 5.5% 3.2%
MI-FGSM 51.1% 99.9% 39.4% 33.7% 11.2% 10.7% 5.3%
M-DI2-FGSM (Ours) 72.4% 99.5% 62.2% 52.1% 17.6% 15.6% 8.8%
IncRes-v2
FGSM 24.3% 19.3% 39.6% 19.4% 8.5% 7.3% 4.8%
I-FGSM 22.2% 17.7% 97.9% 12.6% 4.6% 3.7% 2.5%
DI2-FGSM (Ours) 46.5% 40.5% 95.8% 28.6% 8.2% 6.6% 4.8%
MI-FGSM 53.5% 45.9% 98.4% 37.8% 15.3% 13.0% 8.8%
M-DI2-FGSM (Ours) 71.2% 67.4% 96.1% 57.4% 25.1% 20.7% 14.9%
Res-152
FGSM 34.4% 28.5% 27.1% 75.2% 12.4% 11.0% 6.0%
I-FGSM 20.8% 17.2% 14.9% 99.1% 5.4% 4.6% 2.8%
DI2-FGSM (Ours) 53.8% 49.0% 44.8% 99.2% 13.0% 11.1% 6.9%
MI-FGSM 50.1% 44.1% 42.2% 99.0% 18.2% 15.2% 9.0%
M-DI2-FGSM (Ours) 78.9% 76.5% 74.8% 99.2% 35.2% 29.4% 19.0%
Table 1. The success rates on seven networks where we attack a single network. The diagonal blocks indicate white-box attacks, while
the off-diagonal blocks indicate black-box attacks which are much more challenging. Experiment results demonstrate that our proposed
input diversity strategy substantially improve the transferability of generated adversarial examples.
cleanadversarial
Figure 3. Visualization of randomly selected clean images and
their corresponding adversarial examples. All these adversarial
examples are generated on Inception-v3 using our proposed DI2-
FGSM with the maximum perturbation of each pixel ϵ = 15.
are crafted on IncRes-v2, M-DI2-FGSM has success rates
of 67.4% on Inc-v4 (normally trained black-box model)
and 25.1% on Inc-v3ens3 (adversarially trained black-box
model), while strong baselines like MI-FGSM only obtains
the corresponding success rates of 45.9% and 15.3%, re-
spectively. This convincingly demonstrates the effective-
ness of the combination of input diversity and momentum
for improving the transferability of adversarial examples.
We then compare the success rates of I-FGSM and
DI2-FGSM to see the effectiveness of diverse input pat-
terns solely. By generating adversarial examples with in-
put diversity, DI2-FGSM signiﬁcantly improves the suc-
cess rates of I-FGSM on challenging black-box models, re-
gardless whether this model is adversarially trained, and
maintains high success rates on white-box models. For
example, if adversarial examples are crafted on Res-152,
DI2-FGSM has success rates of 99.2% on Res-152 (white-
box model), 53.8% on Inc-v3 (normally trained black-
box model) and 11.1% on Inc-v3ens4 (adversarially trained
black-box model), while I-FGSM only obtains the corre-
sponding success rates of 99.1%, 20.8% and 4.6%, respec-
tively. Compared with FGSM, DI2-FGSM also reaches
much higher success rates on the normally trained black-
box models, and comparable performance on the adversari-
ally trained black-box models. Besides, we visualize 5 ran-
domly selected pairs of such generated adversarial images
and their clean counterparts in Figure 3. These visualization
results show that these generated adversarial perturbations
are human imperceptible.
It should be mentioned that the proposed input diver-
sity is not merely applicable to fast gradient sign meth-
ods. To demonstrate the generalization, we also incorpo-
rate C&W attack [4] with input diversity. The experiment is
conducted on 1000 correctly classiﬁed images. For the pa-
rameters of C&W, the maximal iteration is 250, the learning
rate is 0.01 and the conﬁdence is 10. As Table 2 suggests,
our method D-C&W obtains a signiﬁcant performance im-
provement over C&W on black-box models.
4.3. Attacking an Ensemble of Networks
Though the results in Table 1 show that momentum and
input diversity can signiﬁcantly improve the transferability
of adversarial examples, they are still relatively weak at at-
tacking an adversarially trained network under the black-
box setting, e.g., the highest black-box success rate on
IncRes-v2ens is only 19.0%. Therefore, we follow the strat-
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-152 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
Inc-v3 C&W 100.0% 5.7% 5.3% 5.1% 3.0% 2.5% 1.1% D-C&W (Ours) 100.0% 16.8% 13.0% 11.2% 5.8% 3.9% 2.1%
Inc-v4 C&W 15.1% 100.0% 9.2% 7.8% 4.4% 3.5% 1.9% D-C&W (Ours) 29.3% 100.0% 20.1% 15.4% 7.1% 5.3% 3.1%
IncRes-v2 C&W 15.8% 11.2% 99.9% 8.6% 6.3% 3.6% 3.4% D-C&W (Ours) 33.9% 25.6% 100.0% 19.4% 11.2% 7.3% 4.0%
Res-152 C&W 11.4% 6.9% 6.1% 100.0% 4.4% 4.1% 2.3% D-C&W (Ours) 33.0% 27.7% 24.4% 100.0% 13.1% 9.3% 5.7%
Table 2. The success rates on seven networks where we attack a single network using C&W attack. Experiment results demonstrate
that the proposed input diversity strategy can enhance C&W attack for generating more transferable adversarial examples.
Model Attack -Inc-v3 -Inc-v4 -IncRes-v2 -Res-152 -Inc-v3ens3 -Inc-v3ens4 -IncRes-v2ens
Ensemble
I-FGSM 96.6% 96.9% 98.7% 96.2% 97.0% 97.3% 94.3%
DI2-FGSM (Ours) 88.9% 89.6% 93.2% 87.7% 91.7% 91.7% 93.2%
MI-FGSM 96.9% 96.9% 98.8% 96.8% 96.8% 97.0% 94.6%
M-DI2-FGSM (Ours) 90.1% 91.1% 94.0% 89.3% 92.8% 92.7% 94.9%
Hold-out
I-FGSM 43.7% 36.4% 33.3% 25.4% 12.9% 15.1% 8.8%
DI2-FGSM (Ours) 69.9% 67.9% 64.1% 51.7% 36.3% 35.0% 30.4%
MI-FGSM 71.4% 65.9% 64.6% 55.6% 22.8% 26.1% 15.8%
M-DI2-FGSM (Ours) 80.7% 80.6% 80.7% 70.9% 44.6% 44.5% 39.4%
Table 3. The success rates of ensemble attacks. Adversarial examples are generated on an ensemble of six networks, and tested on the
ensembled network (white-box setting) and the hold-out network (black-box setting). The sign “-” indicates the hold-out network. We
observe that the proposed M-DI2-FGSM signiﬁcantly outperforms all other attacks on all black-box models.
egy in [21] to attack multiple networks simultaneously in
order to further improve transferability. We consider all
seven networks here. Adversarial examples are generated
on an ensemble of six networks, and tested on the ensem-
bled network and the hold-out network, using I-FGSM, DI2-
FGSM, MI-FGSM and M-DI2-FGSM, respectively. FGSM
is ignored here due to its low success rates on white-box
models. All ensembled models are assigned with equal
weight, i.e., wk = 1/6.
The results are summarized in Table 3, where the top row
shows the success rates on the ensembled network (white-
box setting), and the bottom row shows the success rates on
the hold-out network (black-box setting). Under the chal-
lenging black-box setting, we observe that M-DI2-FGSM
always generates adversarial examples with better transfer-
ability than other methods on all networks. For example,
by keeping Inc-v3ens3 as a hold-out model, M-DI2-FGSM
can fool Inc-v3ens3 with an success rate of 44.6%, while I-
FGSM, DI2-FGSM and MI-FGSM only have success rates
of 12.9%, 36.3% and 22.8%, respectively. Besides, com-
pared with MI-FGSM, we observe that using diverse input
patterns alone, i.e., DI2-FGSM, can reach a much higher
success rate if the hold-out model is an adversarially trained
network, and a comparable success rate if the hold-out
model is a normally trained network.
Under the white-box setting, we see that DI2-FGSM and
M-DI2-FGSM reach slightly lower (but still very high) suc-
cess rates on ensemble models compared with I-FGSM and
MI-FGSM. This is due to the fact that attacking multiple
networks simultaneously is much harder than attacking a
single model. However, the white-box success rates can be
improved if we assign the transformation probability p with
a smaller value, increase the number of total iteration N or
use a smaller step size α (see Sec. 4.4).
4.4. Ablation Studies
In this section, we conduct a series of ablation experi-
ments to study the impact of different parameters. We only
consider attacking an ensemble of networks here, since it
is much stronger than attacking a single network and can
provide a more accurate evaluation of the network robust-
ness. The max perturbation of each pixel ϵ is set to 15 for
all experiments.
Transformation probability p. We ﬁrst study the inﬂu-
ence of the transformation probability p on the success
rates under both white-box and black-box settings. We
set the step size α = 1 and the total iteration number
N = min(ϵ + 4, 1.25ϵ). The transformation probability p
varies from 0 to 1. Recall the relationships shown in Fig. 2,
M-DI2-FGSM (or DI2-FGSM) degrades to MI-FGSM (or
I-FGSM) if p = 0.
We show the success rates on various networks in Fig. 4.
We observe that both DI2-FGSM and M-DI2-FGSM achieve
a higher black-box success rates but lower white-box suc-
cess rates as p increase. Moreover, for all attacks, if p is
small, i.e., only a small amount of transformed inputs are
utilized, black-box success rates can increase signiﬁcantly,
while white-box success rates only drop a little. This phe-
nomenon reveals the importance of adding transformed in-
puts into the attack process.
0 0.2 0.4 0.6 0.8 1
Probability
0
0.2
0.4
0.6
0.8
1
Success Rate
Inc-v3
Inc-v4
IncRes-v2
Res-152
Inc-v3-ens3
Inc-v3-ens4
IncRes-v2-ens
-Inc-v3
-Inc-v4
-IncRes-v2
-Res-152
-Inc-v3-ens3
-Inc-v3-ens4
-IncRes-v2-ens
(a)
0 0.2 0.4 0.6 0.8 1
Probability
0
0.2
0.4
0.6
0.8
1
Success Rate
Inc-v3
Inc-v4
IncRes-v2
Res-152
Inc-v3-ens3
Inc-v3-ens4
IncRes-v2-ens
-Inc-v3
-Inc-v4
-IncRes-v2
-Res-152
-Inc-v3-ens3
-Inc-v3-ens4
-IncRes-v2-ens (b)
Figure 4. The success rates of DI2-FGSM (a) and M-DI2-FGSM
(b) when varying the transformation probability p. “Ensem-
ble” (white-box setting) is with dashed lines and “Hold-out”
(black-box setting) is with solid lines.
15 19 23 27 31
Iteration Number
0
0.2
0.4
0.6
0.8
1
Success Rate
Inc-v3
Inc-v4
IncRes-v2
Res-152
Inc-v3-ens3
Inc-v3-ens4
IncRes-v2-ens
-Inc-v3
-Inc-v4
-IncRes-v2
-Res-152
-Inc-v3-ens3
-Inc-v3-ens4
-IncRes-v2-ens
(a)
15 19 23 27 31
Iteration Number
0
0.2
0.4
0.6
0.8
1
Success Rate
Inc-v3
Inc-v4
IncRes-v2
Res-152
Inc-v3-ens3
Inc-v3-ens4
IncRes-v2-ens
-Inc-v3
-Inc-v4
-IncRes-v2
-Res-152
-Inc-v3-ens3
-Inc-v3-ens4
-IncRes-v2-ens (b)
Figure 5. The success rates of DI2-FGSM (a) and M-DI2-FGSM
(b) when varying the total iteration number N. “Ensemble”
(white-box setting) is with dashed lines and “Hold-out” (black-
box setting) is with solid lines.
The trends shown in Fig. 4 also provide useful sugges-
tions of constructing strong adversarial attacks in practice.
For example, if you know the black-box model is a new
network that totally different from any existing networks,
you can set p = 1 to reach the maximum transferability. If
the black-box model is a mixture of new networks and ex-
isting networks, you can choose a moderate value of p to
maximize the black-box success rates under a pre-deﬁned
white-box success rates, e.g., white-box success rates must
greater or equal than 90%.
Total iteration number N. We then study the inﬂuence of
the total iteration number N on the success rates under both
white-box and black-box settings. We set the transforma-
tion probability p = 0.5 and the step size α = 1. The total
1/30 1/25 1/20 1/15 1/10 1/5
Step Size
0
0.2
0.4
0.6
0.8
1
Success Rate
Inc-v3
Inc-v4
IncRes-v2
Res-152
Inc-v3-ens3
Inc-v3-ens4
IncRes-v2-ens
-Inc-v3
-Inc-v4
-IncRes-v2
-Res-152
-Inc-v3-ens3
-Inc-v3-ens4
-IncRes-v2-ens
(a)
1/30 1/25 1/20 1/15 1/10 1/5
Step Size
0
0.2
0.4
0.6
0.8
1
Success Rate
Inc-v3
Inc-v4
IncRes-v2
Res-152
Inc-v3-ens3
Inc-v3-ens4
IncRes-v2-ens
-Inc-v3
-Inc-v4
-IncRes-v2
-Res-152
-Inc-v3-ens3
-Inc-v3-ens4
-IncRes-v2-ens (b)
Figure 6. The success rates of DI2-FGSM (a) and M-DI2-FGSM
(b) when varying the step size α. “Ensemble” (white-box setting)
is with dashed lines and “Hold-out” (black-box setting) is with
solid lines.
iteration number N varies from 15 to 31, and the results are
plotted in Fig. 5. For DI2-FGSM, we see that the black-box
success rates and white-box success rates always increase
as the total iteration number N increase. Similar trends can
also be observed for M-DI2-FGSM except for the black-box
success rates on adversarially trained models, i.e., perform-
ing more iterations cannot bring extra transferability on ad-
versarially trained models. Moreover, we observe that the
success rates gap between M-DI2-FGSM and DI2-FGSM is
diminished as N increases.
Step size α. We ﬁnally study the inﬂuence of the step size
α on the success rates under both white-box and black-box
settings. We set the transformation probability p = 0.5.
In order to reach the maximum perturbation ϵ even for a
small step size α, we set the total iteration number be pro-
portional to the step size, i.e., N = ϵ/α. The results are
plotted in Fig. 6. We observe that the white-box success
rates of both DI2-FGSM and M-DI2-FGSM can be boosted
if a smaller step size is provided. Under the black-box set-
ting, the success rates of DI2-FGSM is insensitive to the
step size, while the success rates of M-DI2-FGSM can still
be improved with smaller step size.
4.5. NIPS 2017 Adversarial Competition
In order to verify the effectiveness of our proposed at-
tack methods in practice, we here reproduce the top defense
entries and ofﬁcial baselines from NIPS 2017 adversarial
competition [18] for testing transferability. Due to the re-
source limitation, we only consider the top-3 defense en-
tries, i.e., TsAIL [19], iyswim [38] and Anil Thomas4, as well
3 ofﬁcial baselines, i.e., Inc-v3adv, IncRes-v2ens and Inc-v3.
4https://github.com/anlthms/nips-2017/tree/
master/mmd
Attack TsAIL iyswim Anil Thomas Inc-v3adv IncRes-v2ens Inc-v3 Average
I-FGSM 14.0% 35.6% 30.9% 98.2% 96.4% 99.0% 62.4%
DI2-FGSM (Ours) 22.7% 58.4% 48.0% 91.5% 90.7% 97.3% 68.1%
MI-FGSM 14.9% 45.7% 46.6% 97.3% 95.4% 98.7% 66.4%
MI-FGSM* 13.6% 43.2% 43.9% 94.4% 93.0% 97.3% 64.2%
M-DI2-FGSM (Ours) 20.0% 69.8% 64.4% 93.3% 92.4% 97.9% 73.0%
Table 4. The success rates on top defense solutions and ofﬁcial baselines from NIPS 2017 adversarial competition [18]. * indicates
the ofﬁcial results reported in the competition. Our proposed M-DI2-FGSM reaches an average success rate of 73.0%, which outperforms
the top-1 attack submission in the NIPS competition by a large margin of 6.6%.
We note that the No.1 solution and the No.3 solution apply
signiﬁcantly different image transformations (compared to
random resizing & padding used in our attack method) for
defending against adversarial examples. For example, the
No.1 solution, TsAIL, applies an image denoising network
for removing adversarial perturbations, and the No.3 solu-
tion, Anil Thomas, includes a series of image transforma-
tions, e.g., JPEG compression, rotation, shifting and zoom-
ing, in the defense pipeline. The test dataset contains 5000
images which are all of the size 299 × 299 × 3, and their
corresponding labels are the same as the ImageNet labels.
Generating adversarial examples. When generating ad-
versarial examples, we follow the procedure in [18]: (1)
split the dataset equally into 50 batches; (2) for each batch,
the maximum perturbation ϵ is randomly chosen from the
set { 4 255 , 8 255 , 12 255 , 16 255 }; and (3) generate adversarial exam-
ples for each batch under the corresponding ϵ constraint.
Attacker settings. For the settings of attackers, we fol-
low [9] by attacking an ensemble eight diferent models, i.e.,
Inc-v3, Inc-v4, IncRes-v2, Res-152, Inc-v3ens3, Inc-v3ens4,
IncRes-v2ens and Inc-v3adv [17]. The ensemble weights
are set as 1/7.25 equally for the ﬁrst seven models and
0.25/7.25 for Inc-v3adv. The total iteration number N is
10 and the decay factor µ is 1. This conﬁguration for MI-
FGSM won the 1-st place in the NIPS 2017 adversarial at-
tack competition. For DI2-FGSM and M-DI2-FGSM, we
choose p = 0.4 according to the trends shown in Fig. 4.
Results. The results are summarized in Table 4. We also
report the ofﬁcial results of MI-FGSM (named MI-FGSM*)
as a reference to validate our implementation. The per-
formance difference between MI-FGSM and MI-FGSM*
is due to the randomness of the max perturbation magni-
tude introduced in the attack process. Compared with MI-
FGSM, DI2-FGSM have higher success rates on top de-
fense solutions while slightly lower success rates on base-
line models, which results in these two attack methods hav-
ing similar average success rates. By integrating both di-
verse inputs and momentum term, this enhanced attack,
M-DI2-FGSM, reaches an average success rate of 73.0%,
which is far better than other methods. For example, the
top-1 attack submission, MI-FGSM, in the NIPS competi-
tion only gets an average success rate of 66.4%. We believe
this superior transferability can also be observed on other
defense submissions which we do not evaluate on.
4.6. Discussion
We provide a brief discussion of why the proposed di-
verse input patterns can help to generate adversarial exam-
ples with better transferability. One hypothesis is that the
decision boundaries of different networks share similar in-
herent structures due to the same training dataset, e.g., Im-
ageNet. For example, as shown in Fig 1, different networks
make similar mistakes in the presence of adversarial exam-
ples. By incorporating diverse patterns at each attack iter-
ation, the optimization produces adversarial examples that
are more robust to small transformations. These adversarial
examples are malicious in a certain region at the network
decision boundary, thus increasing the chance to fool other
networks, i.e., they achieve better black-box success rate
than existing methods. In the future, we plan to validate
this hypothesis theoretically or empirically.
```

## 原文图表

![page-05-image-01.png · PDF 第 5 页](assets/page-05-image-01.png)
![page-05-image-02.png · PDF 第 5 页](assets/page-05-image-02.png)
![page-05-image-03.png · PDF 第 5 页](assets/page-05-image-03.png)
![page-05-image-04.png · PDF 第 5 页](assets/page-05-image-04.png)
![page-05-image-05.png · PDF 第 5 页](assets/page-05-image-05.png)
![page-05-image-06.png · PDF 第 5 页](assets/page-05-image-06.png)
![page-05-image-07.png · PDF 第 5 页](assets/page-05-image-07.png)
![page-05-image-08.png · PDF 第 5 页](assets/page-05-image-08.png)
![page-05-image-09.png · PDF 第 5 页](assets/page-05-image-09.png)
![page-05-image-10.png · PDF 第 5 页](assets/page-05-image-10.png)

<!-- pdf-extraction:end -->
