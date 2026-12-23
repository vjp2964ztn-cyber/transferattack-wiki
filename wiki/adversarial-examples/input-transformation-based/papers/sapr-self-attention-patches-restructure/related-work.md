---
type: Input transformation-based
title: Related Work
description: Related Work 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-20T10:33:14+00:00'
paper_title: Improving the Transferability of Adversarial Examples with Restructure Embedded Patches
section: related-work
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2204.12680v1
  title: Improving the Transferability of Adversarial Examples with Restructure Embedded Patches
related:
- introduction.md
- method.md
---

# Related Work

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
2 Related Work
Vision Transformers.The Vision Transformers (ViTs)
was ﬁrst proposed by [Dosovitskiy et al., 2021]. ViT takes
the image patches as input and pre-trains them using a huge
dataset. To overcome the factor of model pre-training ViTs,
the massive dataset-based DeiT [Touvron et al., 2021] in-
troduced a transformer-speciﬁc teacher-student strategy that
uses a new distillation token to learn knowledge from CNNs.
T2T- vit [Yuan et al., 2021] introduced the T2T module to
model the local structure of an image and uses the deep-
narrow structure as the backbone of the transformer. Swin
[Liu et al., 2021] allows the model to learn information across
the window by introducing a sliding window mechanism.
Black-box attack.Transferability-based attacks on CNNs
have been well studied and have achieved satisfactory attack
success rates. The momentum iteration (MI) attack [Dong
et al., 2018] is designed to stabilize the update direction by
integrating momentum terms and avoiding local optima. The
diversity input (DI) attack [Xie et al., 2019] randomly re-
sizes and ﬁlls the input with a ﬁxed probability at each iter-
ation. The scale-invariant method (SIM) [Lin et al., 2020]
optimizes the ingestion of the scaled image ensemble at each
iteration.
Compared to transfer-based attacks on CNNs, less effort
has been made to investigate the transferability of adversar-
ial examples between white-box ViTs and different structural
black-box models. A related work [Naseer et al., 2021]
proposes a self-Ensemble (SE) method, which uses class la-
belling at each layer and a shared classiﬁcation head to con-
struct a model ensemble. The transferability of adversarial
examples is improved by optimizing the perturbations on the
model ensemble. In addition, [Naseer et al., 2021] intro-
duces a token reﬁne (TR) module to ﬁne-tune the class tokens
to enhance transferability. Although this method can improve
the transferability of adversarial examples generated on ViTs,
the improvement is not signiﬁcant. It does not consider the
different structures of black-box models and the unique self-
attention mechanism of ViTs. In addition, TR requires access
to the ImageNet training set during ﬁne-tuning, which is very
costly and timely. In contrast, our approach can be general-
ized to different ViTs models without any external auxiliary
conditions and is easy to implement.
```

<!-- pdf-extraction:end -->
