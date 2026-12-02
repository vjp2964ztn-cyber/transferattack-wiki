---
type: Gradient-based
title: Conclusion
description: 查阅讨论和结论中的迁移解释、集成评估与留出模型表现，同时区分保留的阅读判断。
status: draft
coverage: partial
tags:
- paper
paper_title: Boosting Adversarial Attacks with Momentum
section: conclusion
resource: paper.pdf#page=8
sources:
- id: pdf
  resource: paper.pdf#page=8
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/1710.06081v3
  title: Boosting Adversarial Attacks with Momentum
related:
- acknowledge.md
- reference.md
- abstract.md
- experiment.md
- ../../../thoughts/notes/dim-confound.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=8)

<!-- pdf-extraction:start -->

## 原文

```text
5. Discussion
Taking a different perspective, we think that ﬁnding an
adversarial example is an analogue to training a model and
the transferability of the adversarial example is also an ana-
logue to the generalizability of the model. By taking a meta
view, we actually “train” an adversarial example given a set
of models as training data. In this way, the improved trans-
ferability obtained by the momentum and ensemble meth-
ods is reasonable because the generalizability of a model
is usually improved by adopting the momentum optimizer
or training on more data. And we think that other tricks
(e.g., SGD) for enhancing the generalizability of a model
could also be incorporated into adversarial attacks for bet-
ter transferability.
6. Conclusion
In this paper, we propose a broad class of momentum-
based iterative methods to boost adversarial attacks, which
can effectively fool white-box models as well as black-
box models. Our methods consistently outperform one-step
gradient-based methods and vanilla iterative methods in the
black-box manner. We conduct extensive experiments to
validate the effectiveness of the proposed methods and ex-
plain why they work in practice. To further improve the
transferability of the generated adversarial examples, we
propose to attack an ensemble of models whose logits are
fused together. We show that the models obtained by en-
semble adversarial training are vulnerable to our black-box
attacks, which raises new security issues for the develop-
ment of more robust deep learning models.
```

<!-- pdf-extraction:end -->

## 旧阅读笔记中的判断

以下是原示例页的阅读判断，待用原文和独立证据核对。

- **说服我的**：把"迁移率下降"归因到梯度抖动，再用动量去治，这个因果链是干净的，而且消融对（I-FGSM vs MI-FGSM）只差一个变量。
- **没说服我的**：μ=1.0 意味着历史梯度完全不衰减。这在 T=10 时没问题，但论文没有解释 T 更大时为什么不会因惯性过强而失效。直觉上应该存在一个随 T 变化的最优 μ。
- **如果这个方法被高估**：最可能的原因是早期实验里 I-FGSM 的基线参数没调好，导致增益被放大。这需要在本仓库统一参数下重测才能排除。
