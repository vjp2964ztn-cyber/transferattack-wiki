---
type: Input transformation-based
title: Appendix
description: Appendix 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving the Transferability of Adversarial Samples by Path-Augmented Method
section: appendix
resource: paper.pdf#page=11
sources:
- id: pdf
  resource: paper.pdf#page=11
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2303.15735v1
  title: Improving the Transferability of Adversarial Samples by Path-Augmented Method
related:
- reference.md
---

# Appendix

[查看原始 PDF](paper.pdf#page=11)

<!-- pdf-extraction:start -->

## 原文

```text
A. PAM Algorithm
This section illustrates the PAM algorithm in detail. The
algorithm is shown in Algorithm 1. PAM ﬁrst deploys the
Semantic Predictor to predict the semantic ratio for each
augmentation path selected from the augmentation path
pool to constrain the length. Then, PAM combines the
augmented images along all the constrained augmentation
paths together to craft adversarial samples.
Algorithm 1 Path-Augmented Method (PAM)
Require: A classiﬁer f with parameter θ, loss function J
Require: A clean example x with ground-truth label y
Require: Perturbation budget ϵ, iteration number T
Require: Augmentation path pools X′
Require: Semantic Predictor SP (·)
Require: augmentation path number n and scale copies m
α = ϵ T
xadv 0 = x
r = SP (x)
for t = 0 to T − 1 do
Grad = 0
for j = 1 to n do
for i = 1 to m do
xi,j t = 1 2i ·xadv t + (1 − 1 2i )rj ·x′ j
Grad = Grad + ∇xJ(xi,j t ,y; θ)
end for
end for
xadv t+1 = xadv t + α·sign(Grad)
end for
11
```

<!-- pdf-extraction:end -->
