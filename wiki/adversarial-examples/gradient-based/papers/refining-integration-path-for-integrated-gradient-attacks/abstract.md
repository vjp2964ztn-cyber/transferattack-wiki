---
type: Gradient-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-18T10:34:35+00:00'
paper_title: Improving Integrated Gradient-based Transferable Adversarial Examples by Refining the Integration
  Path
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2412.18844v1
  title: Improving Integrated Gradient-based Transferable Adversarial Examples by Refining the Integration
    Path
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
Transferable adversarial examples are known to cause threats
in practical, black-box attack scenarios. A notable approach
to improving transferability is using integrated gradients (IG),
originally developed for model interpretability. In this paper,
we find that existing IG-based attacks have limited trans-
ferability due to their naive adoption of IG in model inter-
pretability. To address this limitation, we focus on the IG inte-
gration path and refine it in three aspects: multiplicity, mono-
tonicity, and diversity, supported by theoretical analyses. We
propose the Multiple Monotonic Diversified Integrated Gra-
dients (MuMoDIG) attack, which can generate highly trans-
ferable adversarial examples on different CNN and ViT mod-
els and defenses. Experiments validate that MuMoDIG out-
performs the latest IG-based attack by up to 37.3% and other
state-of-the-art attacks by 8.4%. In general, our study re-
veals that migrating established techniques to improve trans-
ferability may require non-trivial efforts. Code is available at
https://github.com/RYC-98/MuMoDIG.
```

<!-- pdf-extraction:end -->
