---
type: Gradient-based
title: Appendix
description: 附录 A 给出算法 2，附录 B 用图 3 展示 12 组正常图像与对应的对抗图像。
status: draft
coverage: partial
tags:
- paper
generated:
  by: process:codex
  at: '2026-12-02T14:46:11+00:00'
paper_title: Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks
section: appendix
resource: paper.pdf#page=12
sources:
- id: pdf
  resource: paper.pdf#page=12
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1908.06281v5
  title: Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks
related:
- reference.md
---

# Appendix

[查看原始 PDF](paper.pdf#page=12)

<!-- pdf-extraction:start -->

## 原文

```text
A DETAILS OF THE ALGORITHMS
The algorithm of SI-NI-TI-DIM attack is summarized in Algorithm 2. We can get the SI-NI-DIM
attack algorithm by removing Step 10 of Algorithm 2, and get the SI-NI-TIM attack algorithm by
removing T (·; p) in Step 7 of Algorithm 2.
Algorithm 2 SI-NI-TI-DIM
Input: A clean example x with ground-truth label ytrue; a classiﬁer f with loss function J;
Input: Perturbation size ϵ; maximum iterations T ; number of scale copies m and decay factor µ.
Output: An adversarial example xadv
1: α = ϵ/T
2: g0 = 0; xadv 0 = x
3: for t = 0 to T − 1 do
4: g = 0
5: Get xnes t by Eq.(6) ⊿ make a jump in the direction of previous accumulated gradients
6: for i = 0 to m− 1 do ⊿ sum the gradients over the scale copies of the input image
7: Get the gradients by ∇xJ(T (Si(xnes t ); p),ytrue) ⊿ apply random resizing and padding
to the inputs with the probability p
8: Sum the gradients as g = g + ∇xJ(T (Si(xnes t ); p),ytrue)
9: Get average gradients as g = 1 m ·g
10: Convolve the gradients by g = W ∗g ⊿ convolve gradient with the pre-deﬁned kernel W
11: Update gt+1 by gt+1 = µ·gt + g ‖g‖1
12: Update xadv t+1 by Eq.(8)
13: return xadv = xadv T
B VISUALIZATION OF ADVERSARIAL EXAMPLES
We visualize 12 randomly selected benign images and their corresponding adversarial images in
Figure 3. The adversarial images are crafted on the ensemble models, including Inc-v3, Inc-v4,
IncRes-v2 and Res-101, using the proposed SI-NI-TI-DIM. We see that these generated adversarial
perturbations are human imperceptible.
benignadversarialbenignadversarial
Figure 3: Visualization of randomly picked benign images and their corresponding adversarial im-
ages, crafted on the ensemble models using SI-NI-TI-DIM.
12
```

## 原文图表

![algorithm-2.png · PDF 第 12 页](assets/algorithm-2.png)
![figure-3.png · PDF 第 12 页](assets/figure-3.png)

<!-- pdf-extraction:end -->
