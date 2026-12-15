---
type: Input transformation-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-07T07:44:22+00:00'
paper_title: Frequency Domain Model Augmentation for Adversarial Attack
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
Abstract. For black-box attacks, the gap between the substitute model
and the victim model is usually large, which manifests as a weak at-
tack performance. Motivated by the observation that the transferability
of adversarial examples can be improved by attacking diverse models
simultaneously, model augmentation methods which simulate different
models by using transformed images are proposed. However, existing
transformations for spatial domain do not translate to significantly di-
verse augmented models. To tackle this issue, we propose a novel spec-
trum simulation attack to craft more transferable adversarial examples
against both normally trained and defense models. Specifically, we ap-
ply a spectrum transformation to the input and thus perform the model
augmentation in the frequency domain. We theoretically prove that the
transformation derived from frequency domain leads to a diverse spec-
trum saliency map, an indicator we proposed to reflect the diversity
of substitute models. Notably, our method can be generally combined
with existing attacks. Extensive experiments on the ImageNet dataset
demonstrate the effectiveness of our method, e.g., attacking nine state-
of-the-art defense models with an average success rate of 95.4%. Our
code is available in https://github.com/yuyang-long/SSA.
Keywords: Adversarial examples, Model augmentation, Transferability
```

<!-- pdf-extraction:end -->
