---
type: Model-related
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-24T11:20:56+00:00'
paper_title: Generating Adversarial Examples with Better Transferability via Masking Unimportant Parameters
  of Surrogate Model
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2304.06908v1
  title: Generating Adversarial Examples with Better Transferability via Masking Unimportant Parameters
    of Surrogate Model
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract—Deep neural networks (DNNs) have been shown to
be vulnerable to adversarial examples. Moreover, the transfer-
ability of the adversarial examples has received broad attention
in recent years, which means that adversarial examples crafted
by a surrogate model can also attack unknown models. This
phenomenon gave birth to the transfer-based adversarial attacks,
which aim to improve the transferability of the generated
adversarial examples. In this paper, we propose to improve
the transferability of adversarial examples in the transfer-based
attack via masking unimportant parameters (MUP). The key idea
in MUP is to reﬁne the pretrained surrogate models to boost the
transfer-based attack. Based on this idea, a Taylor expansion-
based metric is used to evaluate the parameter importance
score and the unimportant parameters are masked during the
generation of adversarial examples. This process is simple, yet
can be naturally combined with various existing gradient-based
optimizers for generating adversarial examples, thus further im-
proving the transferability of the generated adversarial examples.
Extensive experiments are conducted to validate the effectiveness
of the proposed MUP-based methods.
Index Terms—Adversarial attack, Transfer-based attack, Net-
work pruning.
```

<!-- pdf-extraction:end -->
