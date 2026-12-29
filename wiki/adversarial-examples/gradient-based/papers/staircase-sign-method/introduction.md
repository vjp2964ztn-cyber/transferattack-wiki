---
type: Gradient-based
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Staircase Sign Method for Boosting Adversarial Attacks
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2104.09722v2
  title: Staircase Sign Method for Boosting Adversarial Attacks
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
With the remarkable performance of deep neural net-
works (DNNs) in various tasks, the robustness of DNNs
are becoming a hot spot of the current research. However,
DNNs are vulnerable to the adversarial examples [2, 12, 37,
40, 51] which are only added with relatively small pertur-
bations but can fool state-of-the-art DNNs [14, 15, 38, 39]
successfully. To make the matter worse, attacking in the
physical world [20, 36, 50, 52, 53] is also practicable, which
Brake:95% Brake:42% Water bottle: 25%
Electriclocomotive: 87% Electriclocomotive: 34% Megalith: 19%
Clean I-FGSM I-FGS!M（Ours）
Figure 1. We generate adversarial examples by I-FGSM and our
proposed I-FGS2M. Our method can successfully fool the victim
model to classify resultant adversarial examples as the pre-set tar-
get label.
inevitably raises concerns in real-world applications such as
self-driving cars.
To better evaluate the robustness of DNNs, various
works have been proposed to seek the vulnerability of
DNNs. Speciﬁcally, white-box attacks such as Deep-
fool [29], Carlini & Wagner’s (C&W) method [3] and
Adaptive Auto Attack (A3) [26] can achieve impressive per-
formance with the complete knowledge of the victim model
(a.k.a. black-box model), e.g., gradient and structure. How-
ever, deployed DNNs are usually transparent to unautho-
rized users for security, and thus the adversary cannot base
on any knowledge of the victim model. Therefore, resort-
ing to cross-model transferability [9, 28, 30, 32, 40, 44, 45]
of adversarial examples is a common practice. That is to
say, the adversarial examples crafted via known white-box
models (a.k.a. substitute model) are also dangerous for
other unknown black-box models, which makes the black-
box transfer-based attack possible. In this ﬁeld, Goodfel-
low et al. [12] hypothesize that the vulnerability of DNNs
is their linear nature. Since raw gradient magnitude is ex-
1
arXiv:2104.09722v2  [cs.CV]  12 Apr 2022
tremely small (e.g. the minimal unit in gradient ≈ 10−9)
and digital images usually use 8 bits per pixel, they pro-
pose Fast Gradient Sign Method (FGSM) [12] so that each
pixel can be fully perturbed with only a single step. Conven-
tionally, the following transfer-based iterative attack meth-
ods [5, 10, 24, 46, 49] are all based on Sign Method (SM) to
boost adversarial attack.
However, there is a limitation in SM, i.e., ignores the
difference among each unit in the gradient vector. As illus-
trated in Figure 2(a), the update direction obtained by the
sign function is that whether the partial derivative of loss
function at each pixel is positive, negative or zero. Since
the transferability phenomenon is mainly due to the fact that
decision boundaries around the same data point of differ-
ent models are similar, a naive application of SM results
in a poor gradient estimation (as depicted in Figure 2(c)).
Consequently, the adversarial examples especially for tar-
geted ones may deviate from the global optimal attack re-
gion where both the substitute model and the victim model
can be fooled, thus decreasing the transferability.
Motivated by this, we propose a Staircase Sign Method
(S2M) to effectively utilize the gradient for the substitute
model, thus more closely approximating the gradients of
both the black-box and white-box models. Technically, our
proposed method ﬁrst utilizes the sign function to roughly
get the gradient direction for the substitute model, then
heuristically assigns different weights for each pixel by our
staircase sign function. In short, we merely manipulate the
sign perturbation added on the image. Thus, S2M can be
generally integrated into the family of FGSM algorithms.
Based on I-FGSM [21], we propose its variant I-FGS2M
(Algorithm 1) which can also serve as an iterative attack
baseline to be combined with existing approaches, e.g., In-
put diversity [49], Poincar´e space loss [22], and Patch-
wise++ method [11]. To sum up, our main contributions
are as follows:
• To the best of our knowledge, we are the ﬁrst to empir-
ically and experimentally point out the poor gradient
estimation limitation of Sign Method (SM) in transfer-
based attacks, which causes the adversarial examples
to deviate from the global optimal attack region.
• We propose a novel Staircase Sign Method (S2M) to
alleviate this problem. Notably, our method is simple
but effective, and can be integrated into the family of
FGSM algorithms.
• Extensive experiments on the ImageNet dataset [34]
demonstrate the effectiveness of our proposed attacks
which consistently outperform vanilla FGSM-based
non-targeted & targeted ones in both black-box and
white-box manner.
```

<!-- pdf-extraction:end -->
