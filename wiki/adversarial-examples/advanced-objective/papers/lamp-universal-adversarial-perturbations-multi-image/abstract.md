---
type: Advanced objective
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained
  Models'
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2601.21220
  title: 'LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained Models'
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
Multimodal Large Language Models (MLLMs) have
achieved remarkable performance across vision-language
tasks. Recent advancements allow these models to process
multiple images as inputs. However, the vulnerabilities of
multi-image MLLMs remain unexplored. Existing adversar-
ial attacks focus on single-image settings and often assume
a white-box threat model, which is impractical in many
real-world scenarios. This paper introduces LAMP, a black-
box method for learning Universal Adversarial Perturbations
(UAPs) targeting multi-image MLLMs. LAMP applies an
attention-based constraint that prevents the model from ef-
fectively aggregating information across images. LAMP also
introduces a novel cross-image contagious constraint that
forces perturbed tokens to influence clean tokens, spreading
adversarial effects without requiring all inputs to be modified.
Additionally, an index-attention suppression loss enables a
robust position-invariant attack. Experimental results show
that LAMP outperforms SOTA baselines and achieves the
highest attack success rates across multiple vision-language
tasks and models.
```

<!-- pdf-extraction:end -->
