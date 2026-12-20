---
type: Gradient-based
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-20T09:41:00+00:00'
paper_title: Transferable Adversarial Attack based on Integrated Gradients
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2205.13152v1
  title: Transferable Adversarial Attack based on Integrated Gradients
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
1 INTRODUCTION
Adversarial example, which can mislead deep networks is one of the major obstacles for applying
deep learning on security-sensitive applications (Szegedy et al., 2014). Researchers found that some
adversarial examples co-exist in models with different architectures and parameters (Papernot et al.,
2016b; 2017). By exploiting this property, an adversary can derive adversarial examples through a
surrogate model and attack other models (Liu et al., 2017). Seeking these co-existing adversarial
examples would beneﬁt many aspects, including evaluating network robustness, developing defense
schemes, and understanding deep learning (Goodfellow et al., 2015).
Adversarial examples are commonly studied under two threat models, white-box and black-box
attacks (Kurakin et al., 2018). In the white-box setting, adversaries have full knowledge of victim
models, including model structures, weights of the parameters, and loss functions used to train
the models. Accordingly, they can directly obtain the gradients of the victim models and seek
adversarial examples (Goodfellow et al., 2015; Madry et al., 2018; Carlini & Wagner, 2017). White-
box attacks are important for evaluating and developing robust models (Goodfellow et al., 2015). In
the black-box setting, adversaries have no knowledge of victim models. Two types of approaches,
query-based approach and transfer-based approach, are commonly studied for black-box attacks.
The query-based approach estimates the gradients of victim models through the outputs of query
images (Guo et al., 2019; Ilyas et al., 2018; 2019; Tu et al., 2019). Due to the huge number of
queries, it can be easily defended. The transfer-based approach, using surrogate models to estimate
the gradients, is a more practical way in black-box attacks. Some researchers have joined these two
approaches together to reduce the number of queries (Cheng et al., 2019; Guo et al., 2019; Huang &
Zhang, 2020). This paper focuses on the transfer-based approach because of its practicality and its
use in the combined methods.
1The code will available at https://github.com/yihuang2016/TAIG.
1
arXiv:2205.13152v1  [cs.LG]  26 May 2022
Published as a conference paper at ICLR 2022
There are three approaches, standard objective optimization, attention modiﬁcation, and smoothing
to craft adversarial examples. In general, combining methods based on different approaches together
yields stronger black-box attacks. Along this line, we propose a new and simple algorithm named
Transferable Attack based on Integrated Gradients (TAIG) to generate highly transferable adversar-
ial examples in this paper. The fundamental difference from the previous methods is that TAIG uses
one single term to carry out all the three approaches simultaneously. Two versions of TAIG, TAIG-S
and TAIG-R are studied. TAIG-S uses the original integrated gradients (Sundararajan et al., 2017)
computed on a straight-line path, while TAIG-R calculates the integrated gradients on a random
piecewise linear path. TAIG can also be applied with other methods together to further increase its
transferability.
The rest of the paper is organized as follows. Section 2 summarizes the related works. Section
3 describes TAIG and discusses it from the three perspectives. Section 4 reports the experimental
results and comparisons. Section 5 gives some conclusive remarks.
```

<!-- pdf-extraction:end -->
