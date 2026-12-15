---
type: Input transformation-based
title: Abstract
description: 摘要提出 FRO：把输入变换视为代理模型前的预处理算子，用分块拉伸-收缩与全局相干透视形变两个算子构造「隐式集成」的前端响应，声称在 CNN 与 ViT 上同时提升黑盒迁移性，并把既有解释归为图像多样性、语义保持、注意力方差与假设空间增广四类。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T06:08:12+00:00'
paper_title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2511.17688v2
  title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
Input transformation-based attacks improve adver-
sarial transferability by aggregating gradients over
transformed inputs. Existing analyses mainly explain
their efficacy from image diversity, semantic preserva-
tion, attention variance or hypothesis space augmen-
tation, yet overlook the critical role of model frontend
responses. In this paper, we revisit transformation-
based attacks from an implicit ensemble perspec-
tive: each transformation can be viewed as a pre-
processing operator before the surrogate model, in-
ducing a distinct frontend response for gradient ag-
gregation. Based on this view, we propose FRO,
a Frontend Response-Oriented input transformation
method that enriches such responses through two
complementary operators. The Local Scaling Op-
erator perturbs local content sampling via block-
wise stretch-and-shrink operations, while the Pro-
jection Operator modifies global spatial organization
through coherent perspective deformation. Together,
they produce structured transformed views to opti-
mize transferable adversarial perturbations. Exper-
iments on an ImageNet subset show that FRO con-
sistently improves black-box transferability across di-
verse CNN and Vision Transformer models. We fur-
ther analyze the effect of implicit ensemble size and
evaluate different transformation-based methods un-
der a unified ensemble scale, demonstrating the su-
periority of designing input transformations from the
perspective of front-end response ensembles.
```

<!-- pdf-extraction:end -->
