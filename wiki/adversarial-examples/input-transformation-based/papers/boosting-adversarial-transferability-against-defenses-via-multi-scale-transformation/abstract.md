---
type: Input transformation-based
title: Abstract
description: LNCS 版式，2025 年投稿/预印本（无会议名与 DOI）。SGP 用 5×5 高斯核 + 三种奇行奇列采样构造 3m−2 个多尺度样本（m=3 时 7 个），每步对全部样本求梯度取平均。Inc-v3 单代理下七防御均值 32.8%，比 DIM 高 19.8 点但算力是 7 倍；唯一算力更省还赢的是 SSA（+3.7）。
status: draft
coverage: full
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-11T06:59:13+00:00'
paper_title: Boosting Adversarial Transferability Against Defenses via Multi-Scale Transformation
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract. The transferability of adversarial examples poses a significant security
challenge for deep neural networks, which can be attacked without knowing an-
ything about them. In this paper, we propose a new Segmented Gaussian Pyramid
(SGP) attack method to enhance the transferability, particularly against defense
models. Unlike existing methods that generally focus on single-scale images, our
approach employs Gaussian filtering and three types of downsampling to con-
struct a series of multi-scale examples. Then, the gradients of the loss function
with respect to each scale are computed, and their average is used to determine
the adversarial perturbations. The proposed SGP can be considered an input
transformation with high extensibility that is easily integrated into most existing
adversarial attacks. Extensive experiments demonstrate that in contrast to the
state-of-the-art methods, SGP significantly enhances attack success rates against
black-box defense models, with average attack success rates increasing by 2.3%
to 32.6%, based only on transferability.
Keywords: Adversarial examples, Transferability, Multi-scale transformation.
```

<!-- pdf-extraction:end -->
