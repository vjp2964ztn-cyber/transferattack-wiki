---
type: Input transformation-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T06:05:51+00:00'
paper_title: Enhancing Adversarial Transferability via Component-Wise Transformation
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2. Related Work
2.1. Input Transformation-based Attacks
Input transformation-based methods have been widely stud-
ied to enhance adversarial transferability, particularly in
black-box settings. These methods diversify the input sam-
ples used for gradient computation, enabling adversarial ex-
amples to generalize across different model architectures.
We classify these methods into four categories: scale-
based methods, mixed image-based methods, block-based
methods, and adaptive-based methods. Scale-based meth-
ods [20, 50] focus on resizing and transforming input im-
ages to introduce diversity in gradient computation. Mixed
image-based methods [40, 42, 54] enrich input diversity by
incorporating features from other images. However, whole-
image transformations alone may not effectively alter the
model’s attention. To address this, Block-based meth-
ods [7, 39] focus on partitioning input images into blocks
and applying transformations to each block independently.
Furthermore, to better utilize existing transformation meth-
ods, adaptive-based methods [44, 46, 56] introduce learn-
able transformation strategies to optimize adversarial trans-
ferability.
2.2. Adversarial Defense
Various defense approaches have been proposed to miti-
gate the threat of adversarial attacks, including adversar-
ial training [25, 43], feature denoising [49], certified de-
fenses [11, 29] and diffusion purification [45]. Among
these, AT [35] is one of the most effective methods, where
adversarial examples are incorporated during training to en-
hance model robustness. HGD [19] utilizes a denoising au-
toencoder guided by high-level representations to eliminate
adversarial perturbations. Similarly, NRP [26], leverages
a self-supervised adversarial training mechanism to purify
input samples, demonstrating strong effectiveness against
transfer-based attacks. Certified defense methods, such as
RS [3], train robust classifiers by adding noise to the input
and providing provable robustness within a certain radius.
Furthermore, diffusion purification such as Diffure [27] em-
ploys diffusion models to process input samples and re-
duce adversarial perturbations, further enhancing model re-
silience against adversarial threats.
```

<!-- pdf-extraction:end -->
