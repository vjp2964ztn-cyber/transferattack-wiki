---
type: Advanced objective
title: Conclusion
description: Conclusion 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving Adversarial Transferability via Intermediate-level Perturbation Decay
section: conclusion
resource: paper.pdf#page=9
sources:
- id: pdf
  resource: paper.pdf#page=9
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2304.13410v3
  title: Improving Adversarial Transferability via Intermediate-level Perturbation Decay
related:
- acknowledge.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=9)

<!-- pdf-extraction:start -->

## 原文

```text
6 Conclusion
In this paper, we have revisited some intermediate-level attacks and shown that, limited by their two-
stage training scheme, the obtained intermediate-level perturbations will deviate from the directional
guides and such a deviation largely impairs the attack performance of the crafted adversarial examples.
In order to overcome this limitation, we have developed a method that performs attacks through a
single stage of optimization and guarantees the obtained intermediate-level perturbation possesses a
larger magnitude when compared with a directional guide and exactly follows its direction that can
effectively increase the prediction loss of the model. The developed method is formed as adopting
intermediate-level perturbation decay when computing gradients. Extensive experimental results on
ImageNet and CIFAR-10 have shown that our method outperforms state-of-the-arts by large margins
in attacking various victim models, including convolutional models, multi-layer perceptron model,
vision transformers, and robust models. Moreover, we have shown that our method can be easily
combined with prior methods to craft more transferable adversarial examples.
9
```

<!-- pdf-extraction:end -->
