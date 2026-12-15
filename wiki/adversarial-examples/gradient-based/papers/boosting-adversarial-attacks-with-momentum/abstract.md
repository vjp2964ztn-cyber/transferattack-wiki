---
type: Gradient-based
title: Abstract
description: CVPR 2018。给迭代攻击加动量项与 L1 归一化梯度，在 ε=16/255、T=10 下把四个代理模型的黑盒成功率均值抬到 I-FGSM 的 2.15–2.36 倍，白盒仍近 100%；集成后打 Inc-v3_ens4 达 40.3%。是全库「MI-FGSM 设定」的出处。
status: draft
coverage: full
tags:
- paper
paper_title: Boosting Adversarial Attacks with Momentum
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1710.06081v3
  title: Boosting Adversarial Attacks with Momentum
related:
- introduction.md
- /adversarial-examples/thoughts/notes/dim-confound.md
- method.md
- experiment.md
- conclusion.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
Deep neural networks are vulnerable to adversarial ex-
amples, which poses security concerns on these algorithms
due to the potentially severe consequences. Adversarial at-
tacks serve as an important surrogate to evaluate the ro-
bustness of deep learning models before they are deployed.
However, most of existing adversarial attacks can only fool
a black-box model with a low success rate. To address
this issue, we propose a broad class of momentum-based
iterative algorithms to boost adversarial attacks. By inte-
grating the momentum term into the iterative process for
attacks, our methods can stabilize update directions and
escape from poor local maxima during the iterations, re-
sulting in more transferable adversarial examples. To fur-
ther improve the success rates for black-box attacks, we ap-
ply momentum iterative algorithms to an ensemble of mod-
els, and show that the adversarially trained models with a
strong defense ability are also vulnerable to our black-box
attacks. We hope that the proposed methods will serve as
a benchmark for evaluating the robustness of various deep
models and defense methods. With this method, we won the
ﬁrst places in NIPS 2017 Non-targeted Adversarial Attack
and Targeted Adversarial Attack competitions.
```

<!-- pdf-extraction:end -->
