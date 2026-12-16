---
type: Input transformation-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving the Transferability of Adversarial Examples with Arbitrary Style Transfer
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2308.10601
  title: Improving the Transferability of Adversarial Examples with Arbitrary Style Transfer
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
ABSTRACT
Deep neural networks are vulnerable to adversarial examples crafted
by applying human-imperceptible perturbations on clean inputs.
Although many attack methods can achieve high success rates
in the white-box setting, they also exhibit weak transferability in
the black-box setting. Recently, various methods have been pro-
posed to improve adversarial transferability, in which the input
transformation is one of the most effective methods. In this work,
we notice that existing input transformation-based works mainly
adopt the transformed data in the same domain for augmentation.
Inspired by domain generalization, we aim to further improve the
transferability using the data augmented from different domains.
Specifically, a style transfer network can alter the distribution of
low-level visual features in an image while preserving semantic
content for humans. Hence, we propose a novel attack method
named Style Transfer Method (STM) that utilizes a proposed arbi-
trary style transfer network to transform the images into different
domains. To avoid inconsistent semantic information of stylized
images for the classification network, we fine-tune the style trans-
fer network and mix up the generated images added by random
noise with the original images to maintain semantic consistency
and boost input diversity. Extensive experimental results on the
ImageNet-compatible dataset show that our proposed method can
significantly improve the adversarial transferability on either nor-
mally trained models or adversarially trained models than state-
of-the-art input transformation-based attacks. Code is available at:
https://github.com/Zhijin-Ge/STM.
∗Corresponding author
Permission to make digital or hard copies of all or part of this work for personal or
classroom use is granted without fee provided that copies are not made or distributed
for profit or commercial advantage and that copies bear this notice and the full citation
on the first page. Copyrights for components of this work owned by others than the
author(s) must be honored. Abstracting with credit is permitted. To copy otherwise, or
republish, to post on servers or to redistribute to lists, requires prior specific permission
and/or a fee. Request permissions from permissions@acm.org.
MM ’23, October 29–November 3, 2023, Ottawa, ON, Canada.
© 2023 Copyright held by the owner/author(s). Publication rights licensed to ACM.
ACM ISBN 979-8-4007-0108-5/23/10. . . $15.00
https://doi.org/10.1145/3581783.3612070
CCS CONCEPTS
• Computing methodologies → Image processing.
KEYWORDS
Adversarial attack, Adversarial transferability, Black-box attack
ACM Reference Format:
Zhijin Ge, Fanhua Shang, Hongying Liu, Yuanyuan Liu, Liang Wan, Wei
Feng, and Xiaosen Wang. 2023. Improving the Transferability of Adversarial
Examples with Arbitrary Style Transfer. In Proceedings of the 31st ACM
International Conference on Multimedia (MM ’23), October 29–November
3, 2023, Ottawa, ON, Canada. ACM, New York, NY, USA, 10 pages. https:
//doi.org/10.1145/3581783.3612070
```

<!-- pdf-extraction:end -->
