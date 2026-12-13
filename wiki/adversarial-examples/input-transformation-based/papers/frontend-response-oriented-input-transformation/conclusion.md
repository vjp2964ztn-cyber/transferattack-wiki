---
type: Input transformation-based
title: Conclusion
description: 结论重述「从前端响应与隐式集成的角度重看输入变换」，并称对抗训练、重建式预处理、净化与随机化防御下均有稳定提升；没有独立的局限节，未写适用边界与失败情形。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T06:08:12+00:00'
paper_title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
section: conclusion
resource: paper.pdf#page=16
sources:
- id: pdf
  resource: paper.pdf#page=16
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2511.17688v2
  title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
related:
- experiment.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=16)

<!-- pdf-extraction:start -->

## 原文

```text
5 Summary
This paper revisits input transformation-based trans-
fer attacks from the perspective of implicit ensemble
construction and frontend response relations. By de-
composing the source model into a frontend feature
extractor and a backend classifier, input transforma-
tions are interpreted as a way to construct an im-
plicit ensemble over transformation-induced frontend
responses. This perspective clarifies how transformed
views contribute to transferable adversarial perturba-
tions.
Based on this perspective, we propose FRO, a
Frontend Response-oriented input transformation
attack. FRO combines a Local Scaling Operator and
a Projection Operator to generate diverse yet seman-
tically consistent transformed views. Experiments
across different source models, target architectures,
and defended models show that FRO achieves
strong transferability and robustness. The fron-
tend response relation analysis further shows that
FRO reduces cross-architecture response-relation
discrepancy between CNN and ViT frontends,
supporting the effectiveness of designing input trans-
formations from the frontend response perspective.
```

<!-- pdf-extraction:end -->
