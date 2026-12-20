---
type: Gradient-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-20T10:19:53+00:00'
paper_title: 'Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets'
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2002.05990v1
  title: 'Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets'
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
ABSTRACT
Skip connections are an essential component of current state-of-the-art deep neu-
ral networks (DNNs) such as ResNet, WideResNet, DenseNet, and ResNeXt. De-
spite their huge success in building deeper and more powerful DNNs, we identify
a surprising security weakness of skip connections in this paper. Use of skip con-
nections allows easier generation of highly transferable adversarial examples.
Speciﬁcally, in ResNet-like (with skip connections) neural networks, gradients
can backpropagate through either skip connections or residual modules. We ﬁnd
that using more gradients from the skip connections rather than the residual mod-
ules according to a decay factor, allows one to craft adversarial examples with
high transferability. Our method is termed Skip Gradient Method (SGM). We
conduct comprehensive transfer attacks against state-of-the-art DNNs including
ResNets, DenseNets, Inceptions, Inception-ResNet, Squeeze-and-Excitation Net-
work (SENet) and robustly trained DNNs. We show that employing SGM on the
gradient ﬂow can greatly improve the transferability of crafted attacks in almost
all cases. Furthermore, SGM can be easily combined with existing black-box at-
tack techniques, and obtain high improvements over state-of-the-art transferability
methods. Our ﬁndings not only motivate new research into the architectural vul-
nerability of DNNs, but also open up further challenges for the design of secure
DNN architectures.
```

<!-- pdf-extraction:end -->
