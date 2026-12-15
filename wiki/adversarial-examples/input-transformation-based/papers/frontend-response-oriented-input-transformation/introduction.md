---
type: Input transformation-based
title: Introduction
description: 引言指出既有解释都停在图像级多样性或较高层响应，忽略了「变换与模型前端（早期特征编码）的交互」；据此提出把变换看作模型前置算子、把多视图视为对同一代理的隐式集成。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T06:08:12+00:00'
paper_title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2511.17688v2
  title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
1 Introduction
Deep Neural Networks (DNNs) have achieved re-
markable performance in visual tasks such as image
classification [18], object detection [37], and seman-
tic segmentation [39]. However, DNNs remain vul-
nerable to adversarial examples [11, 19], where small
and often imperceptible perturbations can mislead
well-trained models. This vulnerability raises secu-
rity concerns in safety-critical applications, including
autonomous driving [58], medical image analysis [30],
and identity verification [38]. Studying adversarial
examples is therefore important for evaluating and
improving model robustness.
Adversarial attacks are broadly divided into white-
box and black-box attacks. In white-box settings,
attackers have full access to the target model and
can directly optimize perturbations using model gra-
dients. Representative methods include FGSM [11],
MI-FGSM [7], and C&W [1]. In black-box settings,
attackers have limited or no access to the target
model, which better reflects practical attack scenar-
ios [35, 53]. A common black-box strategy is to ex-
ploit adversarial transferability, whereby adversarial
examples crafted on an accessible source model can
also fool unseen target models [27, 31]. Since stan-
dard white-box attacks often exhibit limited trans-
1
arXiv:2511.17688v2  [cs.LG]  13 Jul 2026
ferability [34], improving cross-model transferability
remains an important problem.
Following the taxonomy of a recent comprehen-
sive survey [49], existing transfer-based attacks can
be broadly categorized into gradient-based attacks
[20], input transformation-based attacks [51, 12],
advanced-objective-function attacks [26], generation-
based attacks [2], model-related attacks [25], and
ensemble-based attacks [43]. Among these ap-
proaches, input transformation-based attacks are
particularly attractive because of their simplicity,
flexibility, and compatibility with standard gradient-
based attacks. They construct multiple transformed
versions of the current adversarial input and aggre-
gate the gradients calculated from these transformed
views, thereby reducing over-reliance on a single in-
put representation of the source surrogate model.
Existing studies mainly explain input transforma-
tions from the perspectives of transformed-image di-
versity, attention-response diversity, or hypothesis-
space augmentation [48, 23]. These explanations
provide useful insights, but they primarily focus on
image-level diversity or relatively high-level model re-
sponses. The interaction between an input transfor-
mation and the model frontend, where early feature
encoding first occurs, remains insufficiently explored.
Visually different transformed inputs do not neces-
sarily induce useful or transferable differences after
frontend encoding.
We revisit input transformation-based attacks
from an implicit ensemble perspective. A transfor-
mation can be regarded as a pre-model operator, and
multiple transformed views of the same adversarial
input form an implicit ensemble for gradient calcula-
tion. Unlike a conventional model ensemble that ag-
gregates gradients from multiple source models, this
implicit ensemble applies different pre-model opera-
tors to the same source model and aggregates the gra-
dients obtained from the corresponding transformed
views.
The effectiveness of such an implicit ensemble de-
pends not only on the visual differences produced by
transformations, but also on the frontend responses
induced by these differences. If multiple transformed
views produce nearly identical frontend responses,
their gradients may remain redundant even when the
images appear visually different. Conversely, trans-
formations that induce complementary frontend re-
sponses can provide more diverse optimization infor-
mation during gradient aggregation.
In transfer-based attacks, adversarial gradients
are calculated only through an accessible source
model, while the generated adversarial examples
are evaluated on unseen target models. Therefore,
transformation-induced differences that are highly
specific to the source-model frontend may still lead to
source overfitting. In contrast, response variations as-
sociated with more general visual structures are more
likely to provide useful optimization directions across
different architectures. This motivates us to analyze
and design input transformations from a frontend re-
sponse perspective.
Based on this motivation, we propose FRO, a
Frontend Response-Oriented input transformation
method for transferable adversarial attacks. From an
implicit ensemble perspective, different transformed
views correspond to composite members fs ◦ Ti, and
their differences are first encoded by the source-model
frontend. FRO aims to perturb frontend factors that
are not only diverse in the source model but also par-
tially shared by heterogeneous target architectures.
Specifically, FRO combines a Local Scaling Oper-
ator and a Projection Operator. The Local Scaling
Operator changes local scale, texture density, bound-
ary positions, and receptive-field or patch-level con-
tents, while the Projection Operator modifies global
geometry, object shape, and spatial layout through
coherent perspective deformation. At each iteration,
the two operators are sequentially sampled to gen-
erate N transformed views of x + δt, and the cor-
responding source-model gradients are aggregated to
update the adversarial perturbation.
We further define N as the unified implicit ensem-
ble size. Since different transformation-based attacks
may use different numbers of transformed views, their
performance differences may arise from either trans-
formation design or ensemble scale. Controlling N
enables a fairer comparison under the same number
of transformed views and gradient evaluations.
Our contributions are summarized as follows.
• We formulate input transformation-based at-
2
tacks as a transformed-input implicit ensemble
and introduce a frontend response perspective
for understanding adversarial transferability.
• We propose FRO, which combines local scaling
and globally coherent projection to induce com-
plementary local and global frontend response
variations.
• We introduce a unified implicit ensemble size N
to distinguish the effect of transformation design
from that of ensemble scale and to support fairer
comparisons among input transformation-based
attacks.
```

<!-- pdf-extraction:end -->
