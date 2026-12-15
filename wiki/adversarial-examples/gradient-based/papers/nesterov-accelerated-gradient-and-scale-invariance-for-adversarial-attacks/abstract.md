---
type: Gradient-based
title: Abstract
description: ICLR 2020。NI-FGSM 用 Nesterov 前瞻取代普通动量，零额外反传（BP=10）；SIM 用 5 个缩小尺度副本把 BP 抬到 50。两者叠加后 Inc-v3 单代理打 Inc-v3_ens3 从 24.0 到 51.8，7 模型集成下六防御平均 90.3%（其中 RS 只有 71.4）。
status: draft
coverage: full
tags:
- paper
generated:
  by: process:codex
  at: '2026-12-02T14:46:11+00:00'
paper_title: Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1908.06281v5
  title: Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks
related:
- introduction.md
- /adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum/method.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
ABSTRACT
Deep learning models are vulnerable to adversarial examples crafted by applying
human-imperceptible perturbations on benign inputs. However, under the black-
box setting, most existing adversaries often have a poor transferability to attack
other defense models. In this work, from the perspective of regarding the adversar-
ial example generation as an optimization process, we propose two new methods
to improve the transferability of adversarial examples, namely Nesterov Iterative
Fast Gradient Sign Method (NI-FGSM) and Scale-Invariant attack Method (SIM).
NI-FGSM aims to adapt Nesterov accelerated gradient into the iterative attacks
so as to effectively look ahead and improve the transferability of adversarial ex-
amples. While SIM is based on our discovery on the scale-invariant property
of deep learning models, for which we leverage to optimize the adversarial per-
turbations over the scale copies of the input images so as to avoid “overﬁtting”
on the white-box model being attacked and generate more transferable adversar-
ial examples. NI-FGSM and SIM can be naturally integrated to build a robust
gradient-based attack to generate more transferable adversarial examples against
the defense models. Empirical results on ImageNet dataset demonstrate that our
attack methods exhibit higher transferability and achieve higher attack success
rates than state-of-the-art gradient-based attacks.
```

<!-- pdf-extraction:end -->
