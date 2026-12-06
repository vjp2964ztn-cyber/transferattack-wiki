---
type: Input transformation-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Admix: Enhancing the Transferability of Adversarial Attacks'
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
Deep neural networks are known to be extremely vul-
nerable to adversarial examples under white-box setting.
Moreover, the malicious adversaries crafted on the surro-
gate (source) model often exhibit black-box transferabil-
ity on other models with the same learning task but hav-
ing different architectures. Recently, various methods are
proposed to boost the adversarial transferability, among
which the input transformation is one of the most effec-
tive approaches. We investigate in this direction and ob-
serve that existing transformations are all applied on a sin-
gle image, which might limit the adversarial transferabil-
ity. To this end, we propose a new input transformation
based attack method called Admix that considers the input
image and a set of images randomly sampled from other
categories. Instead of directly calculating the gradient on
the original input, Admix calculates the gradient on the
input image admixed with a small portion of each add-in
image while using the original label of the input to craft
more transferable adversaries. Empirical evaluations on
standard ImageNet dataset demonstrate that Admix could
achieve significantly better transferability than existing in-
put transformation methods under both single model set-
ting and ensemble-model setting. By incorporating with
existing input transformations, our method could further
improve the transferability and outperforms the state-of-
the-art combination of input transformations by a clear
margin when attacking nine advanced defense models un-
der ensemble-model setting. Code is available at https:
//github.com/JHL-HUST/Admix.
```

<!-- pdf-extraction:end -->
