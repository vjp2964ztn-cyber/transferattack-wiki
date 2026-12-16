---
type: Advanced objective
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Frame the adversary: a structure-aware attack methodology'
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2609.31128
  title: 'Frame the adversary: a structure-aware attack methodology'
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
Frequency-based adversarial attacks have recently grown popular by exploiting
spectral sensitivities shared across neural architectures. Unlike spatial perturbations,
frequency-based attacks expose deeper vulnerabilities, making them especially
valuable for robust evaluation of safety-critical and security-sensitive applications.
Yet, existing approaches are typically not derived as solutions to an optimization
problem that explicitly captures transform-domain structure. In this paper, we
propose a methodology for crafting principled frequency-based adversarial attacks,
via a dedicated optimization framework. A cornerstone of our method hinges
on the introduction of a perturbation constraint set, tied to highly structured non-
orthogonal transforms, well-known for their flexible, non-predefined frequency
handling. We prove that the attacks emerge as weighted ℓ2-projections onto this
set, yielding a general and controlled attack generation mechanism. By this, we
provide a clear geometric attack characterization, ensuring alignment between the
optimization objective and the perturbation constraint. We assess our framework on
standardized datasets, for pretrained and adversarially robust models. Results high-
light that our attacks, being solutions to an optimization problem, over a structured
perturbation set, are highly effective, even across different, unseen architectures.
Our methodology could serve as a theoretical baseline for designing and analyzing
transformed-based attacks, targeting fundamental model vulnerabilities, instead of
mere architecture-specific artifacts typically studied in the robustness literature.
```

<!-- pdf-extraction:end -->
