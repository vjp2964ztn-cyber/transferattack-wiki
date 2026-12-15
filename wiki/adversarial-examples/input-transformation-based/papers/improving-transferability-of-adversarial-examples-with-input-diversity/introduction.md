---
type: Input transformation-based
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-07T06:46:30+00:00'
paper_title: Improving Transferability of Adversarial Examples with Input Diversity
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
1. Introduction
Recent success of Convolutional Neural Networks
(CNNs) leads to a dramatic performance improvement on
various vision tasks, including image classiﬁcation [15, 32,
13], object detection [10, 28, 40] and semantic segmen-
tation [22, 5]. However, CNNs are extremely vulnerable
to small perturbations to the input images, i.e., human-
imperceptible additive perturbations can result in failure
predictions of CNNs. These intentionally crafted images
are known as adversarial examples [36]. Learning how to
generate adversarial examples can help us investigate the
Inception-v4Inception-v3
FGSMI-FGSMDI2-FGSM Clean
Inception-Resnet-v2 Resnet-v2-152
nipple
snow leopard
screwdriver
running shoe
Egyptian cat
bullfrog
mud turtle
terrapin
water snake
American alligator
vine snake
green lizard
European gallinule
pot
walking stick
green mamba
mantis
pot
vine snake
walking stick
green lizard
three-toed sloth
armadillo
yellow lady-slipper
walking stick
little blue heron
capuchin
rapeseed
mantis
walking stick
vine snake
green lizard
pot
mantis
walking stick
picket fence
mantis
pot
vine snake
walking stick
diamondback rattlesnake
snow leopard
cheetah
jaguar
leopard
bullfrog
leopard
cat bear
Komodo dragon
American alligator
armadillo
cat bear
red fox
pot
walking stick
proboscis monkey
cat bear
American alligator
red fox
pot
leopard
cheetah
running shoe
snow leopard
Egyptian cat
snow leopard
tiger cat
Egyptian cat
jaguar
leopard
cheetah
jaguar
tiger cat
leopard
lynx
black bear
snow leopard
cheetah
jaguar
leopard
Figure 1. The comparison of success rates using three different
attacks. The ground-truth “walking stick” is marked as pink in the
top-5 conﬁdence distribution plots. The adversarial examples are
crafted on Inception-v3 with the maximum perturbation ϵ = 15.
From the ﬁrst row to the the third row, we plot the top-5 conﬁdence
distributions of clean images, FGSM and I-FGSM, respectively.
The fourth row shows the result of the proposed Diverse Inputs
Iterative Fast Gradient Sign Method (DI2-FGSM), which attacks
the white-box model and all black-box models successfully.
robustness of different models [1] and understand the insuf-
ﬁciency of current training algorithms [11, 17, 37].
Several methods [11, 36, 16] have been proposed re-
cently to ﬁnd adversarial examples. In general, these at-
tacks can be categorized into two types according to the
number of steps of gradient computation, i.e., single-step
attacks [11] and iterative attacks [36, 16]. Generally, itera-
tive attacks can achieve higher success rates than single-step
attacks in the white-box setting, where the attackers have
a perfect knowledge of the network structure and weights.
However, if these adversarial examples are tested on a dif-
ferent network (either in terms of network structure, weights
or both), i.e., the black-box setting, single-step attacks per-
form better. This trade-off is due to the fact that iterative
attacks tend to overﬁt the speciﬁc network parameters (i.e.,
have high white-box success rates) and thus making gener-
ated adversarial examples rarely transfer to other networks
(i.e., have low black-box success rates), while single-step
attacks usually underﬁt to the network parameters (i.e., have
arXiv:1803.06978v4  [cs.CV]  1 Jun 2019
low white-box success rates) thus producing adversarial ex-
amples with slightly better transferability. Observing the
phenomenon, one interesting question is whether we can
generate adversarial examples with high success rates un-
der both white-box and black-box settings.
In this work, we propose to improve the transferability of
adversarial examples by creating diverse input patterns. Our
work is inspired by the data augmentation [15, 32, 13] strat-
egy, which has been proven effective to prevent networks
from overﬁtting by applying a set of label-preserving trans-
formations (e.g., resizing, cropping and rotating) to training
images. Meanwhile, [38, 12] showed that image transfor-
mations can defend against adversarial examples under cer-
tain situations, which indicates adversarial examples can-
not generalize well under different transformations. These
transformed adversarial examples are known as hard exam-
ples [30, 31] for attackers, which can then be served as good
samples to produce more transferable adversarial examples.
We incorporate the proposed input diversity strategy
with iterative attacks, e.g., I-FGSM [17] and MI-FGSM [9].
At each iteration, unlike the traditional methods which max-
imize the loss function directly w.r.t. the original inputs, we
apply random and differentiable transformations (e.g., ran-
dom resizing, random padding) to the input images with
probability p and maximize the loss function w.r.t. these
transformed inputs. Note that these randomized operations
were previously used to defend against adversarial exam-
ples [38], while here we incorporate them into the attack
process to create hard and diverse input patterns. Fig. 1
shows an adversarial example generated by our method and
compares the success rates to other attack methods under
both white-box and black-box settings.
We test the proposed input diversity on several network
under both white-box and black-box settings, and single-
model and multi-model settings. Compared with traditional
iterative attacks, the results on ImageNet (see Sec. 4.2)
show that our method gets signiﬁcantly higher success rates
for black-box models and maintains similar success rates
for white-box models. By evaluating our attack method
w.r.t. the top defense solutions and ofﬁcial baselines from
NIPS 2017 adversarial competition [18], this enhanced at-
tack reaches an average success rate of 73.0%, which out-
performs the top-1 attack submission in the NIPS competi-
tion by a large margin of 6.6%. We hope that our proposed
attack strategy can serve as a benchmark for evaluating the
robustness of networks to adversaries and the effectiveness
of different defense methods in future.
```

<!-- pdf-extraction:end -->
