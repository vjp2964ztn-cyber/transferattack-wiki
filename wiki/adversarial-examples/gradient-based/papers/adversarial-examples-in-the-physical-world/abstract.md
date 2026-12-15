---
type: Gradient-based
title: Abstract
description: ICLR 2017 Workshop 论文。把打印出来的对抗图像用手机拍下来再喂给 ImageNet 分类器，验证对抗样本在物理世界里仍然有效；方法侧给出 basic iterative method（I-FGSM）与 least-likely class 迭代。
status: draft
coverage: partial
tags:
- paper
generated:
  by: deepseek-v4.1-flash/agent
  at: '2026-12-07T13:28:56+00:00'
paper_title: Adversarial Examples in the Physical World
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
bengio@google.com
ABSTRACT
Most existing machine learning classiﬁers are highly vulnerable to adversarial
examples. An adversarial example is a sample of input data which has been mod-
iﬁed very slightly in a way that is intended to cause a machine learning classiﬁer
to misclassify it. In many cases, these modiﬁcations can be so subtle that a human
observer does not even notice the modiﬁcation at all, yet the classiﬁer still makes
a mistake. Adversarial examples pose security concerns because they could be
used to perform an attack on machine learning systems, even if the adversary has
no access to the underlying model. Up to now, all previous work has assumed a
threat model in which the adversary can feed data directly into the machine learn-
ing classiﬁer. This is not always the case for systems operating in the physical
world, for example those which are using signals from cameras and other sensors
as input. This paper shows that even in such physical world scenarios, machine
learning systems are vulnerable to adversarial examples. We demonstrate this by
feeding adversarial images obtained from a cell-phone camera to an ImageNet In-
ception classiﬁer and measuring the classiﬁcation accuracy of the system. We ﬁnd
that a large fraction of adversarial examples are classiﬁed incorrectly even when
```

<!-- pdf-extraction:end -->
