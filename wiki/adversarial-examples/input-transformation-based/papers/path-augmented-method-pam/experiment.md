---
type: Input transformation-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving the Transferability of Adversarial Samples by Path-Augmented Method
section: experiment
resource: paper.pdf#page=6
sources:
- id: pdf
  resource: paper.pdf#page=6
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2303.15735v1
  title: Improving the Transferability of Adversarial Samples by Path-Augmented Method
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=6)

<!-- pdf-extraction:start -->

## 原文

```text
4. Experiments
In this section, we conduct experiments to validate the
effectiveness of our proposed approach. We ﬁrst specify
the setup of the experiments. Then, we present the attack-
ing results of our approach against both state-of-the-art un-
defended and defended models. Finally, we present the ab-
lation study on the number of augmentation paths and the
Semantic Predictor.
4.1. Experimental Setup
We focus on attacking image classiﬁcation models
trained on ImageNet [28], which is the most widely recog-
nized benchmark task for transfer-based attacks [5, 17, 41]
and is a more challenging dataset compared to MNIST and
CIFAR-10. We follow the protocol of the baseline method
[20] to set up the experiments, whose details are shown as
follows.
Dataset. We randomly sample 1000 images of different
categories from the ILSVRC 2012 validation set [28]. We
ensure that nearly all selected test images can be correctly
classiﬁed by all of the models deployed in this paper. We
also randomly sample another 1000 images as the develop-
ment set to train Semantics Predictor and rank representa-
tive augmentation paths.
Target Model. We consider both undefended (normally
trained) models and defended models as the target models.
For undefended models, we choose four top-performance
models with different architectures, containing Inception-
v3 (Inc-v3) [30], Inception-v4 (Inc-v4) [29], Inception-
Resnet-v2 (IncRes-v2) [29], and Resnet-v2-101 (Res-v2)
[13, 14]. For defended models, we consider three adver-
sarially trained models, because adversarial training is the
most simple but effective way to defend attacks [25, 45].
The selected defended models include Inception v3 trained
with adversarial samples from an ensemble of three models
(Inc-v3ens3), and four models (Inc-v3ens4), and adversarially
trained Inception-Resnet-v2 (IncRes-v2adv). Furthermore,
we include six advanced defense models that are robust
against black-box attacks on the ImageNet dataset. These
defenses cover high-level representation guided denoiser
(HGD) [19], random resizing and padding (R&P) [43],
NIPS-r31, feature distillation (FD) [22], compression de-
fense (ComDefend) [16], and randomized smoothing (RS)
[8].
Baseline. We take an advanced optimizer-based attack:
MI-FGSM [9] as our baseline because it exhibits better
transferability than white-box attacks [11,18]. Furthermore,
SIM [20] and Admix [35] can be viewed as special cases of
our proposed PAM, so we select them as baselines. In or-
der to show that our approaches achieve state-of-the-art per-
formance, we select Variance Tuning Method [34] (VMI)
because Admix and VMI are the current state-of-the-art
transfer-based attack methods. In addition, we integrate
all the methods with other augmentation-based methods:
DIM [44] and TIM [10] for further comparison. We denote
the approaches with DT extension as the method combined
with DIM and TIM.
Metric. We evaluate the performance of attack methods
via the attack success rate against the target model. The at-
tack success rate is the percentage of adversarial samples
that successfully mislead the target model over the total
number of the generated adversarial sample.
Parameter. Following [9], we set the maximum per-
turbation budget ϵ = 16, the number of attack iterations
T = 10, and the step length ϵ′ = 1.6. We set the decay
factor µ = 1.0 for all the methods. We follow the source
code of SIM [20] and Admix [35] to change the number of
scale copies to 32 and 8 for a fair comparison with the same
computation complexity as PAM. For DIM, we set the trans-
formation probability to 0.5. We deploy the 7 × 7 Gaussian
kernels for TIM. We take n = 8 and m = 4 for PAM.
4.2. Attack Transferability
First, we study the performance of our attack method
PAM against both undefended and defended models. We
ﬁx a source model and produce adversarial samples with
different attack methods. The generated samples are then
fed into the target models to compute the attack success
rates. Our attack achieves nearly 100% success rates un-
der the white-box scenarios in Table 1. More importantly,
on the evaluation of transferability, our technique can dras-
tically outperform VMI over 10% and Admix about 4.8%
under the black-box setting on average. In addition, PAM
improves the transferability to adversarially trained models,
largely showing a high threat to adversarial training. Be-
sides, our attack consistently outperforms other baselines
by a signiﬁcant margin under the black-box setting, which
conﬁrms the superiority of our strategies on transferable ad-
versarial sample generation.
Then, we combine all the baselines with augmentation-
based methods: DIM and TIM to further enhance the trans-
1https://github.com/anlthms/nips-2017/tree/master/mmd
6
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-v2 Inc-v3ens3 Inc-v3ens4 IncRes-v2adv
Inc-v3
MI-FGSM 100.0 44.1 43.1 35.1 13.2 13.2 6.2
SIM 100.0 69.9 67.7 63.2 36.7 31.4 17.5
VMI 100.0 71.7 67.1 59.9 36.3 31.0 17.8
Admix 100.0 80.1 79.1 70.1 36.9 34.8 19.0
PAM 100.0 83.7 81.2 77.5 44.8 43.4 22.4
Inc-v4
MI-FGSM 55.1 99.6 46.7 41.6 16.1 15.0 7.8
SIM 81.2 99.5 73.8 68.7 47.2 44.6 29.1
VMI 77.9 99.7 71.1 61.8 38.4 36.5 24.0
Admix 87.0 99.7 82.9 78.2 50.6 47.5 31.3
PAM 89.5 100.0 84.5 80.5 57.3 54.5 34.7
IncRes-v2
MI-FGSM 60.1 51.2 97.9 46.7 21.0 16.0 10.9
SIM 84.4 80.7 99.0 76.0 56.1 48.6 41.9
VMI 78.6 73.4 98.2 67.6 48.4 39.9 33.5
Admix 87.7 85.3 99.1 80.4 61.4 54.6 47.3
PAM 91.8 89.4 99.6 84.7 69.8 62.7 55.2
Res-v2
MI-FGSM 57.2 51.4 48.7 99.2 24.2 22.4 12.7
SIM 74.2 70.4 68.9 99.8 42.9 38.6 25.2
VMI 75.0 68.8 69.4 99.3 45.6 41.0 29.6
Admix 80.3 75.6 76.1 99.8 45.5 40.8 27.5
PAM 81.8 77.4 76.9 100.0 53.1 47.0 33.2
Table 1. The attack success rates (%) against seven models by various transfer-based attacks. The best results are marked in bold.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-v2 Inc-v3ens3 Inc-v3ens4 IncRes-v2adv
Inc-v3
SIM-DT 99.0 85.7 80.3 75.1 67.6 63.1 46.0
VMI-DT 99.2 78.4 75.2 67.9 58.1 57.4 44.5
Admix-DT 99.6 88.1 85.6 79.1 69.2 66.1 48.9
PAM-DT 99.4 93.4 91.5 88.4 80.5 78.6 59.8
Inc-v4
SIM-DT 86.4 98.4 84.2 77.9 69.9 67.1 56.1
VMI-DT 81.4 98.4 76.4 67.0 58.8 56.7 49.8
Admix-DT 88.8 99.4 85.8 80.2 72.4 69.0 57.6
PAM-DT 93.9 99.7 91.5 87.2 80.1 78.1 65.2
IncRes-v2
SIM-DT 88.2 85.6 97.4 82.2 77.6 73.2 72.7
VMI-DT 78.8 77.2 94.8 71.8 63.9 59.9 59.3
Admix-DT 88.2 87.4 98.2 84.0 80.0 75.4 71.8
PAM-DT 95.3 93.2 99.3 90.8 88.8 85.4 81.8
Res-v2
SIM-DT 85.8 80.9 84.8 98.5 76.2 70.3 62.0
VMI-DT 81.0 78.8 78.3 98.1 69.5 65.7 57.2
Admix-DT 89.0 85.5 86.2 99.9 78.2 73.1 64.5
PAM-DT 90.0 86.8 88.0 99.5 84.4 80.6 71.8
Table 2. The attack success rates (%) on eight models by various transfer-based attacks combined with augmentation-based strategies. The
best results are marked in bold.
ferability. As shown in Table 2, the attack success rates
against black-box models are promoted by a large margin
with our approaches. In general, our attacks consistently
outperform the state-of-the-art baselines by about 7.2%,
which further corroborates the effectiveness of our method.
In addition, we also evaluate the performance of differ-
ent attacks against advanced defenses. Table 3 shows the
results when adopting Inc-v3 as the source model to attack
other advanced defense models. Our attacks reduce the ac-
curacy of defended models to 52.7% on average, defeating
all baseline attacks. It validates the effectiveness of our at-
tack against advanced defense models, raising security con-
cerns for developing more robust defenses.
4.3. Ablation Study
We conduct ablation studies to examine two designs in
our proposed PAM: the number of augmentation paths n
and the Semantics Predictor. Adversarial samples are gen-
erated by attacking the Inc-v3 model without employing
augmentation-based methods.
Number of Augmentation Paths. We investigate the
effect of different augmentation path numbers on attack
performance. We employ PAM with top-n augmentation
paths for generating adversarial samples based on the Inc-
v3 model. The result is shown in Figure 2. With the in-
crease of the number of augmentation paths, transferabil-
7
Attack HGD R&P NIPS-r3 FD ComDefend RS Average
SIM 15.1 28.1 36.6 59.5 55.1 22.3 36.1
VMI 15.8 27.0 33.3 54.8 52.0 22.5 34.2
Admix 32.4 30.5 41.3 64.4 60.8 23.7 42.2
PAM 41.0 40.3 48.1 66.0 63.8 24.3 47.3
Table 3. The attack success rates (%) of six advanced defense mechanisms on adversarial samples. The adversarial samples are generated
on the Inc-v3 model by various transfer-based attacks. The best results are marked in bold.
Figure 2. The attack success rates (%) of PAM with different num-
ber of augmentation paths n.
ity improves. However, the computation cost also rises as
the number of augmentation paths increases. Therefore, we
choose n = 8 to balance the performance and computation
cost. Besides, we ﬁnd an intriguing observation that the se-
lected augmentation path is not the same as SIM or Admix
when n = 1. Our top-1 augmentation path improves the
transferability of SIM with more than 1% on average with-
out introducing additional computation complexity. This
means the augmentation path of SIM is not optimal.
Semantics Predictor. We study the inﬂuence of Seman-
tics Predictor on attack performance for PAM and the per-
formance improvement for SIM. As shown in Table 4, the
transferability of SIM can be improved by 1% on average
by utilizing the Semantics Predictor because some of the
augmented images are semantics-inconsistent with the tar-
get image as shown in Figure 3. We cannot recognize the
object in the augmented image of SIM. However, the aug-
mented image of SIM+SP demonstrates consistency with
the target image, which shows the effectiveness of the Se-
mantic Predictor. In addition, SIM+path+SP outperforms
SIM+path by more than 1.6%, showing Semantics Predic-
tor improves transferability when we combine multiple aug-
mentation paths together. Besides, SIM + path surpasses
SIM by a large margin, which also demonstrates the effec-
tiveness of exploring more augmentation paths.
```

<!-- pdf-extraction:end -->
