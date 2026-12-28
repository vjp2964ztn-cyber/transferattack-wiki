---
type: Ensemble-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Ensemble Diversity Facilitates Adversarial Transferability
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
- id: original
  resource: https://openaccess.thecvf.com/content/CVPR2024/html/Tang_Ensemble_Diversity_Facilitates_Adversarial_Transferability_CVPR_2024_paper.html
  title: Ensemble Diversity Facilitates Adversarial Transferability
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
Abstract
With the advent of ensemble-based attacks, the transfer-
ability of generated adversarial examples is elevated by a
noticeable margin despite many methods only employing
superﬁcial integration yet ignoring the diversity between
ensemble models. However, most of them compromise the
latent value of the diversity between generated perturbation
from distinct models which we argue is also able to increase
the adversarial transferability, especially heterogeneous at-
tacks. To address the issues, we propose a novel method
of Stochastic Mini-batch black-box attack with Ensemble
Reweighing using reinforcement learning (SMER) to pro-
duce highly transferable adversarial examples. We empha-
size the diversity between surrogate models achieving indi-
vidual perturbation iteratively. In order to customize the
individual effect between surrogates, ensemble reweighing
is introduced to reﬁne ensemble weights by maximizing at-
tack loss based on reinforcement learning which functions
on the ultimate transferability elevation. Extensive exper-
iments demonstrate our superiority to recent ensemble at-
tacks with a signiﬁcant margin across different black-box
attack scenarios, especially on heterogeneous conditions.
https://github.com/tangbwb/SMER
```

<!-- pdf-extraction:end -->
