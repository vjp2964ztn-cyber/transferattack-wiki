---
type: Input transformation-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Boost Adversarial Transferability by Uniform Scale and Mix Mask Method
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2311.12051v1
  title: Boost Adversarial Transferability by Uniform Scale and Mix Mask Method
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
Adversarial examples generated from surrogate models
often possess the ability to deceive other black-box mod-
els, a property known as transferability. Recent research
has focused on enhancing adversarial transferability, with
input transformation being one of the most effective ap-
proaches. However, existing input transformation methods
suffer from two issues. Firstly, certain methods, such as the
Scale-Invariant Method, employ exponentially decreasing
scale invariant parameters that decrease the adaptability in
generating effective adversarial examples across multiple
scales. Secondly, most mixup methods only linearly com-
bine candidate images with the source image, leading to
reduced features blending effectiveness. To address these
challenges, we propose a framework called Uniform Scale
and Mix Mask Method (US-MM) for adversarial example
generation. The Uniform Scale approach explores the up-
per and lower boundaries of perturbation with a linear fac-
tor, minimizing the negative impact of scale copies. The Mix
Mask method introduces masks into the mixing process in a
nonlinear manner, significantly improving the effectiveness
of mixing strategies. Ablation experiments are conducted to
validate the effectiveness of each component in US-MM and
explore the effect of hyper-parameters. Empirical evalua-
tions on standard ImageNet datasets demonstrate that US-
MM achieves an average of 7% better transfer attack suc-
cess rate compared to state-of-the-art methods.
```

<!-- pdf-extraction:end -->
