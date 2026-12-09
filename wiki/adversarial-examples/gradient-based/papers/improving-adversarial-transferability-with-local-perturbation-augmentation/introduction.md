---
type: Gradient-based
title: Introduction
description: Introduction 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-09T13:09:46+00:00'
paper_title: Improving Adversarial Transferability with Local Perturbation Augmentation
section: introduction
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
related:
- abstract.md
- related-work.md
---

# Introduction

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
1. Introduction
Deep neural networks (DNNs) have achieved remarkable
performance across many tasks [9, 16, 29] but remain
vulnerable to adversarial examples, where small, human-
imperceptible perturbations can lead to incorrect predic-
tions [14, 19]. This vulnerability poses serious risks in
*Corresponding author. Email: mijianxun@gmail.com
LPAAGRA PGN PGN + LPAAGRA + LPAAOriginal
Figure 1. Attention maps [32] on DenseNet-121 [18] for clean im-
ages and adversarial examples produced by GRA [52], PGN [13],
their combinations with LPAA (GRA + LPAA, PGN + LPAA),
and LPAA alone. The adversarial examples were generated on
ResNet-50 [16]. Despite their high visual similarity, only GRA +
LPAA, PGN + LPAA, and LPAA cause misclassification.
safety-critical applications such as autonomous driving [5]
and facial recognition [2, 53], making it essential to study
adversarial examples to enhance the reliability and robust-
ness of DNNs.
Adversarial example generation methods can be catego-
rized into white-box and black-box attacks based on the
adversary’s knowledge of the target model. In the white-
box setting, the adversary has full access to the model’s ar-
chitecture, parameters, and training data, making it easier
to craft adversarial examples [4, 19]. In contrast, in the
black-box setting, the adversary has only limited knowl-
edge, making the attack more challenging. Black-box at-
tacks are typically divided into query-based and transfer-
based approaches. Query-based attacks [1, 3] require nu-
merous queries to the target model, whereas transfer-based
attacks [7, 10, 13] generate adversarial examples on a surro-
gate model and transfer them to the target. Since extensive
querying is often infeasible in practice, transfer-based at-
tacks have received greater attention.
Much research has aimed to improve the transferability
of adversarial examples. The iterative version of FGSM
[14], I-FGSM [19], employs multi-step loss maximization.
Although this enhances the performance in the white-box
setting, it reduces transferability, indicating that naive it-
erative optimization can overfit the surrogate model [7].
This CVPR paper is the Open Access version, provided by the Computer Vision Foundation.
Except for this watermark, it is identical to the accepted version;
the final published version of the proceedings is available on IEEE Xplore.
20639
To mitigate this, later works incorporate auxiliary strate-
gies, such as stabilizing update directions with neighbor-
hood information [39, 52], flattening the loss landscape
[11, 13], applying input transformations for diverse gradi-
ents [22, 46], or ensembling multiple models [48]. How-
ever, these approaches still optimize in the global perturba-
tion space and are constrained by the surrogate model’s gra-
dients, making it difficult to escape local optima and further
improve transferability.
In this paper, we propose the Local Perturbation Aug-
mentation Attack (LPAA) to mitigate the overfitting of ad-
versarial examples to the surrogate model. Instead of rely-
ing on global perturbations, our approach constructs multi-
ple subspaces via local perturbations. This design prevents
the optimization from being trapped in local optima caused
by following a single gradient path in the global space. To
facilitate effective exploration within these subspaces and to
escape local optima, we introduce an augmentation coeffi-
cient to dynamically expand the perturbation search range.
Furthermore, to enhance initial performance and alleviate
sensitivity to the initial perturbation, we incorporate a ded-
icated perturbation initialization strategy, which supplies a
highly transferable starting direction for the subsequent at-
tack process. Compared with existing random neighbor-
hood sampling strategies [13, 52], LPAA can be viewed as a
perturbation-based neighborhood sampling strategy. Its dis-
tinctive advantage lies in its ability to strategically leverage
both the direction and magnitude of perturbations, as op-
posed to existing methods that often rely on random neigh-
borhood sampling. An example demonstrating the misclas-
sification capability of LPAA is shown in Figure 1. Ex-
tensive experiments on both CNNs and ViTs demonstrate
the high transferability of adversarial examples generated
by LPAA, where it consistently outperforms current state-
of-the-art methods.
In summary, our contributions are as follows:
• We demonstrate that naive iterative optimization of per-
turbations may result in overfitting to the surrogate model.
To address this issue, we propose a local perturbation
augmentation strategy that leverages multiple augmented
subspaces of the perturbation to mitigate overfitting and
enhance transferability.
• We propose a novel perturbation initialization strategy
to enhance initial performance and mitigate the sensi-
tivity of iterative updates to initial perturbations. This
strategy provides a highly transferable starting direction,
thereby improving the overall transferability of adversar-
ial attacks.
• We propose the Local Perturbation Augmentation Attack
(LPAA) framework. Extensive experiments demonstrate
that LPAA significantly improves transferability com-
pared to existing baselines. Moreover, it is compatible
with input transformation-based methods, further improv-
ing transferability.
• LPAA can be regarded as a perturbation-based neighbor-
hood sampling strategy that leverages both the directional
and magnitude characteristics of perturbations, leading to
notable improvements over existing attack methods.
```

<!-- pdf-extraction:end -->
