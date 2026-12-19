---
type: Advanced objective
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-19T13:19:35+00:00'
paper_title: Boosting the Transferability of Adversarial Samples via Attention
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
The widespread deployment of deep models necessitates
the assessment of model vulnerability in practice, espe-
cially for safety- and security-sensitive domains such as au-
tonomous driving and medical diagnosis. Transfer-based
attacks against image classiﬁers thus elicit mounting inter-
est, where attackers are required to craft adversarial im-
ages based on local proxy models without the feedback in-
formation from remote target ones. However, under such a
challenging but practical setup, the synthesized adversar-
ial samples often achieve limited success due to overﬁtting
to the local model employed. In this work, we propose a
novel mechanism to alleviate the overﬁtting issue. It com-
putes model attention over extracted features to regularize
the search of adversarial examples, which prioritizes the
corruption of critical features that are likely to be adopted
by diverse architectures. Consequently, it can promote the
transferability of resultant adversarial instances. Extensive
experiments on ImageNet classiﬁers conﬁrm the effective-
ness of our strategy and its superiority to state-of-the-art
benchmarks in both white-box and black-box settings.
```

<!-- pdf-extraction:end -->
