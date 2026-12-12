---
type: Gradient-based
title: Conclusion
description: 总结 FPA 通过特征多样性改善 CNN 间迁移、通过模拟全局建模改善 CNN 到 ViT/MLP 的迁移，强调零参数零 FLOP 与即插即用；末句声称对「稳健防御机制」也有效，但全文没有防御实验。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-12T13:35:52+00:00'
paper_title: Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks
section: conclusion
resource: paper.pdf#page=10
sources:
- id: pdf
  resource: paper.pdf#page=10
  title: 原始 PDF
related:
- experiment.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=10)

<!-- pdf-extraction:start -->

## 原文

```text
5 Conclusion
This paper tackles the critical challenge of adversarial transferability across heteroge-
neous architectures of surrogate and target models. To address this issue, we propose
Feature Permutation Attack (FPA)—a simple, efficient, and highly effective solution.
FPA strengthens long-range feature dependencies by strategically permuting pixel val-
ues within selected feature maps, all without introducing additional parameters or
FLOPs.
FPA improves adversarial transferability in two key ways: (1) by increasing fea-
ture diversity, it enhances transferability across CNN-based target models, and (2) by
emulating the global feature modeling behavior of ViTs and MLPs, it facilitates bet-
ter transferability from CNNs to these architectures. Extensive experiments confirm
FPA’s effectiveness, demonstrating substantial gains in attack success rates against
state-of-the-art deep neural networks and robust defense mechanisms.
With its resource-efficient, architecture-agnostic, and plug-and-play design, FPA
stands out as a versatile enhancement to existing transfer-based attack strategies, of-
fering a promising direction for future adversarial research.
```

<!-- pdf-extraction:end -->
