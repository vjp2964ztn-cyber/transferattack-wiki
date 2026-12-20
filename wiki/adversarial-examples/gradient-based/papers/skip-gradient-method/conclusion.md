---
type: Gradient-based
title: Conclusion
description: Conclusion 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-20T10:19:53+00:00'
paper_title: 'Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets'
section: conclusion
resource: paper.pdf#page=10
sources:
- id: pdf
  resource: paper.pdf#page=10
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2002.05990v1
  title: 'Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets'
related:
- acknowledge.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=10)

<!-- pdf-extraction:start -->

## 原文

```text
5 CONCLUSION
In this paper, we have identiﬁed a surprising property of the skip connections used by many state-of-
the-art ResNet-like neural networks, that is, they can be easily used to generate highly transferable
adversarial examples. To demonstrate this architectural “weakness”, we proposed the Skip Gradient
Method (SGM) to craft adversarial examples using more gradients from the skip connections rather
than the residual ones, via a decay factor on gradients. We conducted a series of transfer attack
experiments with 8 source models and 10 target models including 7 unsecured and 3 secured models,
and showed that attacks crafted by SGM have signiﬁcantly better transferability than those crafted
by existing methods. When combined with existing techniques, SGM can also boost state-of-the-art
transferability by a huge margin. We believe the high adversarial transferability of skip connections
is due to the fact that they expose extra low-level information which is more transferable across
different DNNs. Our ﬁndings in this paper not only remind researchers in adversarial research to
pay attention to the architectural vulnerability of DNNs, but also raise new challenges for secure
DNN architecture design.
```

<!-- pdf-extraction:end -->
