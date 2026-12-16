---
type: Input transformation-based
title: Conclusion
description: Conclusion 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving the Transferability of Adversarial Examples with Arbitrary Style Transfer
section: conclusion
resource: paper.pdf#page=8
sources:
- id: pdf
  resource: paper.pdf#page=8
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2308.10601
  title: Improving the Transferability of Adversarial Examples with Arbitrary Style Transfer
related:
- acknowledge.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=8)

<!-- pdf-extraction:start -->

## 原文

```text
5 CONCLUSION
Inspired by the fact that the domain bias issue affects the general-
ization ability of the normally trained models, we postulate that
it might also impact the transferability of the adversarial exam-
ples. However, we find that existing input transformation-based
methods mainly adopt the transformed data in the same source
domain, which might limit the adversarial transferability. Based
on this finding, we propose a novel attack method named Style
Transfer Method (STM), which transforms the data into different
domains using an arbitrary style transfer network to enhance the
adversarial transferability. To maintain semantic consistency and
avoid stylized images misleading the surrogate model and leading
to imprecise gradients during iterative process, we fine-tune the
style transfer network and mix up the content of the original im-
age with its style-transformed images. Our method can be well
integrated with existing input transformation-based methods to
further improve adversarial transferability. Empirical results on
the ImageNet-compatible dataset demonstrated that our STM can
achieve higher attack success rates in both normally trained models
and adversarially trained models, with excellent performance on
both non-target and targeted attacks than state-of-the-art input
transformation-based attacks.
```

<!-- pdf-extraction:end -->
