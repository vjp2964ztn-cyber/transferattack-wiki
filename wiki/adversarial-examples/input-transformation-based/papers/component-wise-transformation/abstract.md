---
type: Input transformation-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T06:05:51+00:00'
paper_title: Enhancing Adversarial Transferability via Component-Wise Transformation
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
Abstract
Deep Neural Networks (DNNs) are highly vulnerable to
adversarial examples, which pose significant challenges in
security-sensitive applications. Among various adversarial
attack strategies, input transformation-based attacks have
demonstrated remarkable effectiveness in enhancing adver-
sarial transferability. However, existing methods still per-
form poorly across different architectures, even though they
have achieved promising results within the same architec-
ture. This limitation arises because, while models of the
same architecture may focus on different regions of the ob-
ject, the variation is even more pronounced across different
architectures. Unfortunately, current approaches fail to ef-
fectively guide models to attend to these diverse regions.
To address this issue, this paper proposes a novel input
transformation-based attack method, termed Component-
Wise Transformation (CWT). CWT applies interpolation
and selective rotation to individual image blocks, ensuring
that each transformed image highlights different target re-
gions, thereby improving the transferability of adversarial
examples. Extensive experiments on the standard ImageNet
dataset show that CWT consistently outperforms state-of-
the-art methods in both attack success rates and stability
across CNN- and Transformer-based models.
```

<!-- pdf-extraction:end -->
