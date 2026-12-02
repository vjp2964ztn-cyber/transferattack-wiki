---
type: Gradient-based
title: Conclusion
description: 查阅作者对迁移性结果的总结，以及对尺度不变性成因提出的批归一化假设。
status: draft
coverage: partial
tags:
- paper
generated:
  by: process:codex
  at: '2026-12-02T14:46:11+00:00'
paper_title: Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks
section: conclusion
resource: paper.pdf#page=9
sources:
- id: pdf
  resource: paper.pdf#page=9
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1908.06281v5
  title: Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks
related:
- acknowledge.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=9)

<!-- pdf-extraction:start -->

## 原文

```text
5 CONCLUSION AND FUTURE WORK
In this work, we propose two new attack methods, namely Nesterov Iterative Fast Gradient Sign
Method (NI-FGSM) and Scale-Invariant attack Method (SIM), to improve the transferability of ad-
versarial examples. NI-FGSM aims to adopt Nesterov accelerated gradient method into the gradient-
based attack, and SIM aims to achieve model augmentation by leveraging the scale-invariant prop-
erty of models. NI-FGSM and SIM can be naturally combined to build a robust attack, namely SI-
NI-FGSM. Moreover, by integrating SI-NI-FGSM with the baseline attacks, we can further improve
the transferability of adversarial examples. Extensive experiments demonstrate that our methods not
only yield higher success rates on adversarially trained models but also break other strong defense
mechanism.
9
Published as a conference paper at ICLR 2020
Our work of NI-FGSM suggests that other momentum methods (e.g. Adam) may also be helpful to
build a strong attack, which will be our future work, and the key is how to migrate the optimization
method to the gradient-based iterative attack. Our work also shows that deep neural networks have
the scale-invariant property, which we utilized to design the SIM to improve the attack transferabil-
ity. However, it is not clear why the scale-invariant property holds. Possibly it is due to the batch
normalization at each convolutional layer, that may mitigate the impact of the scale change. We will
also explore the reason more thoroughly in our future work.
```

<!-- pdf-extraction:end -->
