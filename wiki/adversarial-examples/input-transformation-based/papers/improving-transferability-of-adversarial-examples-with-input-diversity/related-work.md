---
type: Input transformation-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-07T06:46:30+00:00'
paper_title: Improving Transferability of Adversarial Examples with Input Diversity
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2. Related Work
2.1. Generating Adversarial Examples
Traditional machine learning algorithms are known to
be vulnerable to adversarial examples [7, 14, 3]. Recently,
Szegedy et al. [36] pointed out that CNNs are also fragile
to adversarial examples, and proposed a box-constrained L-
BFGS method to ﬁnd adversarial examples reliably. Due to
the expensive computation in [36], Goodfellow et al. [11]
proposed the fast gradient sign method to generate adver-
sarial examples efﬁciently by performing a single gradient
step. This method was extended by Kurakin et al. [16] to an
iterative version, and showed that the generated adversarial
examples can exist in the physical world. Dong et al. [9]
proposed a broad class of momentum-based iterative algo-
rithms to boost the transferability of adversarial examples.
The transferability can also be improved by attacking an
ensemble of networks simultaneously [21]. Besides image
classiﬁcation, adversarial examples also exist in object de-
tection [39], semantic segmentation [39, 6], speech recog-
nition [6], deep reinforcement learning [20], etc.. Unlike
adversarial examples which can be recognized by human,
Nguyen et al. [25] generated fooling images that are dif-
ferent from natural images and difﬁcult for human to recog-
nize, but CNNs classify these images with high conﬁdences.
Our proposed input diversity is also related to EOT [2].
These two works differ in several aspects: (1) we mainly fo-
cus on the challenging black-box setting while [2] focuses
on the white-box setting; (2) our work aims at alleviating
overﬁtting in adversarial attacks, while [2] aims at making
adversarial examples robust to transformations, without any
discussion of overﬁtting; and (3) we do not apply expecta-
tion step in each attack iteration, while “expectation” is the
core idea in [2].
2.2. Defending Against Adversarial Examples
Conversely, many methods have been proposed recently
to defend against adversarial examples. [11, 17] proposed to
inject adversarial examples into the training data to increase
the network robustness. Tram`er et al. [37] pointed out that
such adversarially trained models still remain vulnerable to
adversarial examples, and proposed ensemble adversarial
training, which augments training data with perturbations
transferred from other models, in order to improve the net-
work robustness further. [38, 12] utilized randomized im-
age transformations to inputs at inference time to mitigate
adversarial effects. Dhillon et al. [8] pruned a random sub-
set of activations according to their magnitude to enhance
network robustness. Prakash et al. [27] proposed a frame-
work which combines pixel deﬂection with soft wavelet de-
noising to defend against adversarial examples. [24, 33, 29]
leveraged generative models to purify adversarial images by
moving them back towards the distribution of clean images.
```

<!-- pdf-extraction:end -->
