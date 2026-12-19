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
  at: '2026-12-19T13:19:35+00:00'
paper_title: Boosting the Transferability of Adversarial Samples via Attention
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
5. Experiments
In this section, we ﬁrst elucidate the experimental setup
in Section 5.1. Then we report the results of our attack
against diverse top-performance models and make compar-
isons with numerous state-of-the-art benchmark approaches
in Section 5.2. Subsequently, we investigate the effect of
hyper-parameters on our attack success rates in Section 5.3.
Finally, we verify the complementing effect of our strategy
on compatible algorithms in Section 5.4.
5.1. Experimental Setup
We focus on attacking image classiﬁers trained on Im-
ageNet [29], which is the most broadly recognized bench-
mark task for transfer-based black-box attacks [20, 4]. We
follow the protocol of the baseline method [41] to curate ex-
perimental datasets and target models for fair comparisons.
Dataset. We need two sorts of datasets to develop and
assess our attacks, respectively. The development dataset is
the ILSVRC 2012 validation dataset [29], where we ﬁne-
tune our hyper-parameters. The test data adopted to assess
our technique is the ImageNet-compatible dataset released
by the NeurIPS 2017 adversarial competition [20]. This test
set contains 1000 images that are not included in the orig-
inal ImageNet dataset. Therefore, it satisﬁes the require-
ment of evaluating the generalization capability of attack
algorithms in practice.
Target model. We examine our technique with both un-
defended and defended models. As for undefended mod-
els, we employ numerous top-performance models with di-
verse architectures, including ResNet V2 [12, 13], Inception
V3 [35], Inception V4 [34], and Inception-ResNet V2 [34]2.
2These pre-trained models are all publicly available at https://
github.com/Cadene/pretrained-models.pytorch.
1165
Attack ResNet V2 Inception V3 Inception V4 Inception-ResNet V2 Ensemble
No Perturbation 89.6% 96.4% 97.6% 100% 99.8%
Random Noise 84.5% 91.7% 94.6% 97.8% 98.1%
ResNet V2
FGSM 14.6% 56.3% 64.8% 66.8% 63.1%
BIM 4.4% 53.2% 62.0% 63.8% 54.3%
C&W 37.7% 94.5% 96.4% 98.5% 98.5%
JSMA 27.2% 59.3% 65.2% 62.1% 64.4%
TAP 9.5% 51.2% 60.1% 55.5% 50.3%
ATA 8.7% 52.9% 58.3% 55.1% 49.4%
Inception V3
FGSM 65.7% 27.2% 70.2% 72.9% 76.2%
BIM 76.8% 0.01% 67.7% 70.2% 73.6%
C&W 86.9% 24.5% 93.5% 96.2% 96.0%
JSMA 66.4% 22.4% 57.2% 60.3% 68.9%
TAP 48.2% 0.1% 24.5% 26.3% 34.2%
ATA 47.2% 0.1% 22.1% 25.7% 31.9%
Inception V4
FGSM 68.3% 67.1% 50.3% 72.8% 76.4%
BIM 62.1% 40.9% 0.9% 69.1% 55.5%
C&W 86.7% 91.7% 49.5% 93.2% 92.9%
JSMA 70.7% 68.9% 30.0% 65.2% 68.9%
TAP 58.4% 27.3% 1.8% 24.2% 51.7%
ATA 59.9% 24.8% 0.9% 22.1% 50.3%
Inception-ResNet V2
FGSM 71.7% 69.0% 76.5% 57.2% 78.7%
BIM 60.4% 41.5% 51.5% 1.2% 54.5%
C&W 85.6% 91.7% 92.4% 49.0% 93.5%
JSMA 55.4% 62.7% 66.8% 50.3% 64.9%
TAP 53.3% 25.9% 33.2% 4.8% 48.2%
ATA 49.8% 22.1% 30.1% 1.2% 45.3%
Table 1: Accuracy of undefended models under attacks. The ﬁrst column shows the source model employed, while the ﬁrst
row states the remote target models.
We also attack the corresponding ensemble model (referred
to as Ensemble), whose prediction is the average probabil-
ity output of all the above models.
When it comes to the defended models, we adopt mul-
tiple state-of-the-art adversarially trained models as remote
targets [37, 19], since adversarial training is arguably the
most promising and effective defense to date [22]. These
adversarially trained models include adversarially trained
Inception V3 (Adv-Inc-v3), adversarially trained Inception-
ResNet V2 (Adv-IncRes-v2), adversarially trained Incep-
tion V3 with deceptive samples from an ensemble of three
models (Ens3-Adv-Inc-v3) and four models (Ens4-Adv-
Inc-v3), respectively3.
Baseline. We compare the performance of our attack
with three kinds of benchmark techniques. As a naive base-
line attack, we attach Gaussian noise under the same norm
constraint to clean images, which is denoted as the Random
Noise attack. More importantly, we compare our strate-
gies with diverse state-of-the-art white-box attacks, includ-
3These models are all publicly available at https://github.
com/tensorflow/models/tree/master/research/adv_
imagenet_models.
ing FGSM [9], BIM [18], C&W [5], and JSMA [25], to
showcase the effectiveness of our algorithm in alleviating
the overﬁtting issue and improving the transferability of
white-box attacks. Since the original C&W implementation
cannot strictly meet the l∞ budget, we employ the modiﬁed
l∞ version of C&W as introduced by [41], which can ex-
plicitly satisfy the l∞ norm constraint. Similar to our strat-
egy, TAP [41] boosts adversarial transferability through two
regularization terms and is the state-of-the-art approach un-
der this category. Therefore, we also include TAP in the
competing benchmarks.
Metric. We compare different attacks via the top-1 ac-
curacy of target models. Accordingly, lower accuracy of
victim models on the synthesized adversarial samples rep-
resents better attack performance.
Parameter. We only include the last convolutional layer
of the source model in our regularization term based on
our preliminary experiments. For fair comparisons, we
adopt default parameters as recommended in benchmark ap-
proaches and Foolbox [41, 28]. The random noise is sam-
pled from a clipped normal distribution with mean 0 and
variance 1.
1166
Attack
Adv- Adv- Ens3- Ens4-
Inc- IncRes- Adv- Adv-
v3 v2 Inc-v3 Inc-v3
FGSM 62.1% 85.7% 77.4% 77.8%
BIM 64.7% 82.6% 72.3% 74.7%
ResNet C&W 94.0% 96.3% 92.8% 90.5%
V2 JSMA 58.2% 80.3% 75.2% 75.9%
TAP 49.2% 66.5% 59.1% 56.0%
ATA 49.2% 60.3% 57.8% 58.2%
FGSM 72.1% 93.6% 85.1% 86.4%
BIM 82.4% 93.9% 88.2% 88.5%
Inception C&W 93.0% 96.4% 92.3% 90.0%
V3 JSMA 81.4% 93.6% 89.5% 87.4%
TAP 55.8% 68.8% 61.3% 60.6%
ATA 54.1% 61.3% 60.2% 60.2%
FGSM 74.8% 93.8% 88.1% 86.9%
BIM 71.9% 92.9% 85.3% 85.3%
Inception C&W 92.8% 94.8% 91.9% 90.0%
V4 JSMA 70.6% 91.7% 87.9% 88.4%
TAP 65.3% 90.4% 83.2% 87.3%
ATA 69.1% 89.8% 80.9% 82.9%
FGSM 73.9% 92.7% 86.9% 87.3%
Inception- BIM 70.8% 92.9% 84.8% 86.9%
ResNet C&W 91.8% 94.9% 91.9% 89.3%
V2 JSMA 72.1% 94.9% 83.3% 84.6%
TAP 60.5% 87.8% 81.2% 84.3%
ATA 58.9% 85.9% 80.9% 81.4%
Table 2: Accuracy of adversarially trained models under at-
tacks. The ﬁrst column shows the source model employed,
while the ﬁrst row states the remote target models.
Following [41], we ﬁx the perturbation budget ǫ to 16 for
all methods. We conduct grid search on the development
dataset to settle the best hyper-parameter for our algorithm.
In all our experiments, the attack iteration number K is set
to 5. The regularization weight λ roughly balances the con-
tribution of each term in the loss function J (Eq. (6)).
5.2. Transferability of Attacks
Here we study the performance of our attack against both
undefended and defended models. Speciﬁcally, we ﬁrst ﬁx
a source model and run our algorithm on the model to pro-
duce adversarial samples. The resultant samples are then di-
rectly fed to the source model and other different models to
simulate the white-box and black-box setups, respectively.
We ﬁrst attack undefended models, and Table 1 reports
the results. We make the following observations. First, all
these models possess impressive clean accuracy and appear
resistant to random noise. Models with higher capacity usu-
ally exhibit better performance. Second, under white-box
setups, BIM is the winning attack. Our algorithm achieves
matching results to BIM and signiﬁcantly outperforms the
others. Third, under black-box settings, our attack sig-
niﬁcantly boosts the transferability of BIM. For example,
(a) Clean
 (b) ATA
Figure 3: A clean source image and the corresponding ad-
versarial image crafted with the proposed ATA. The tar-
get model is Inception V3. Although the perturbation
is imperceptible to humans, it can successfully fool top-
performance models.
when employing Inception V3 as the source model, our at-
tack witnesses an average gain of 40.4% on attack success
rates compared to BIM. Moreover, we defeat all the other
benchmark methods with a signiﬁcant margin, except for
two cases, where we only lag a little behind TAP. We note
that TAP employs two regularization terms, one for maxi-
mizing internal feature distances and the other for smooth-
ing resultant perturbations. Contrarily, by applying only one
regularization term to maximize attention-weighed internal
feature distances, our method outperforms TAP in almost
all cases.
We next attack models defended by adversarial training.
For fair comparisons with the baseline approach [41], we
stick to employing undefended models as local source mod-
els. Therefore, we explore a more challenging black-box
scenario where the source and target models possess more
distinct property. We present the results in Table 2. We draw
the following conclusions. First, we consistently improve
the transferability of BIM to a great extent. For example, we
increase the attack success rate of BIM by 29.3% on aver-
age, when applying Inception V3 as the source model. Sec-
ond, our ATA remarkably outperforms all the other bench-
marks except for two cases, where we only slightly lag be-
hind TAP.
Figure 3 displays one generated adversarial image
against Inception V3 with our attack. We note that the de-
duced manipulations to the clean image are hardly visible.
It conﬁrms that our attack is stealthy.
5.3. Effect of Hyper­parameters on Attack Success
Rates
The regularization weight λ is the dominant hyper-
parameter in our algorithm, and here we explore its effect
on our attack success rates. Speciﬁcally, we vary λ while
keeping the other parameters ﬁxed to synthesize adversar-
ial samples. Similar to previous experiments, we report the
top-1 accuracy of target models on the resultant malicious
1167
Attack ResNet Inception Inception Inception- Ensemble Adv- Adv- Ens3-Adv- Ens4-Adv- V2 V3 V4 ResNet V2 Inc-v3 IncRes-v2 Inc-v3 Inc-v3
TAP 58.4% 27.3% 1.8% 24.2% 51.7% 65.3% 90.4% 83.2% 87.3%
TAP+ATA 53.6% 22.7% 0.8% 19.8% 48.1% 57.9% 85.3% 73.2% 72.9%
TI 57.1% 30.9% 2.1% 26.9% 58.3% 62.7% 91.4% 81.9% 83.5%
TI+ATA 56.2% 24.9% 0.7% 24.2% 50.1% 57.9% 88.2% 76.9% 77.6%
Table 3: Accuracy of models under attacks that combine the proposed ATA and compatible algorithms.
10−4 10−3 10−2 10−1 100
0
20
40
60
80
100
λ
Test Accuracy (%)
ResNet V2 Inception V3 Inception V4
Inception-ResNet V2 Ensemble Adv-Inc-v3
Adv-IncRes-v2 Ens3-Adv-Inc-v3 Ens4-Adv-Inc-v3
Figure 4: The effect of hyper-parameter on attack success
Figure 4: The effect of hyper-parameter λ on our attack
success rates.
examples to measure the attack success rates.
Figure 4 illustrates the effect of λ on attack success rates
against all undefended and defended models, where the
source model is Inception V3. We vary λ from 1 × 10−4
to 1 with a step size of 1 in log scale. We observe sim-
ilar trends when employing other source models and thus
omit such results. We note that there is generally a trade-
off between the two terms in J (Eq. (6)). Because under
a restricted perturbation budget, it is crucial to balance the
contribution from each term to alleviate overﬁtting.
5.4. Complementing Effect of the Proposed Strategy
In principle, our strategy is compatible with other
transfer-based black-box attacks. Therefore, we can con-
veniently integrate the proposed technique with such algo-
rithms. We select two sorts of cutting-edge transfer-based
attacks to corroborate the complementing effect introduced
by our strategy. One is the ensemble-based translation-
invariant attack (TI) developed by [8], and the other one
is the regularization-based transferable adversarial pertur-
bation (TAP) proposed by [41]. With the integrated attacks,
we conduct experiments similar to Section 5.2.
Speciﬁcally, the combination of TI and ATA will only
modify the update rule of Algorithm 1 as:
x′ k+1 = clipx,ǫ{x′ k +ǫ′ sign(W∗ ∂J(x, x′k, t, f ) ∂x )}, (9)
where W is a pre-deﬁned kernel, and ∗ signiﬁes convo-
lution operation. The integration of TAP and ATA only
adds the following term into the attack object function J
(Eq. (6)):
η||S ∗ (x′ − x)||1, (10)
where S is a pre-deﬁned convolution ﬁlter. We abandon the
other term in TAP for simplicity because we do not have the
issue of vanishing gradients.
Table 3 shows the results with Inception V4 as the source
model. In black-box settings, our strategy promotes the av-
erage attack success rate of TAP and TI by 6.8% and 4.6%,
respectively. In white-box settings, our strategy can also
further improve their attack success rates. Therefore, it cor-
roborates the complementing effect of our technique to ex-
isting efforts.
```

## 原文图表

![fig3-adversarial-image.png · PDF 第 7 页](assets/fig3-adversarial-image.png)
![fig4-lambda-effect.png · PDF 第 8 页](assets/fig4-lambda-effect.png)
![page-07-image-01.png · PDF 第 7 页](assets/page-07-image-01.png)
![page-07-image-02.png · PDF 第 7 页](assets/page-07-image-02.png)

<!-- pdf-extraction:end -->
