---
type: Input transformation-based
title: Abstract
description: ICCV 2025 论文。提出 SID（Spatial Invariance Diversity），在优化循环内做多尺度下采样、随机位置扰动与局部空间-频谱融合，比较其对输入变换类攻击迁移性的提升。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-03T11:56:33+00:00'
paper_title: Leveraging Spatial Invariance to Boost Adversarial Transferability
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://openaccess.thecvf.com/content/ICCV2025/papers/Zhou_Leveraging_Spatial_Invariance_to_Boost_Adversarial_Transferability_ICCV_2025_paper.pdf
  title: Leveraging Spatial Invariance to Boost Adversarial Transferability
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
Adversarial examples, crafted with imperceptible perturba-
tions, reveal a significant vulnerability of Deep Neural Net-
works (DNNs). More critically, the transferability of ad-
versarial examples allows attackers to induce unreasonable
predictions without requiring knowledge about the target
model. DNNs exhibit spatial invariance, meaning that the
position of an object does not affect the classification result.
However, existing input transformation-based adversarial
attacks solely focus on behavioral patterns at a singular po-
sition, failing to fully exploit the spatial invariance exhibited
by DNNs across multiple positions, thus constraining the
transferability of adversarial examples. To address this, we
propose a multi-scale, multi-position input transformation-
based attack called Spatial Invariance Diversity (SID).
Specifically, SID uses hybrid spatial-spectral fusion mecha-
nisms within localized receptive fields, followed by multi-
scale spatial downsampling and positional perturbations
via random transformations, thereby crafting an ensemble
of inputs to activate diverse behavioral patterns of DNNs
for effective adversarial perturbations. Extensive experi-
ments on the ImageNet dataset demonstrate that SID could
achieve better transferability than the current state-of-the-
art input transformation-based attacks. Additionally, SID
can be flexibly integrated with other input transformation-
based or gradient-based attacks, further enhancing the
transferability of adversarial examples. The code is avail-
able at https://github.com/TheMoss7/SID.
```

<!-- pdf-extraction:end -->
