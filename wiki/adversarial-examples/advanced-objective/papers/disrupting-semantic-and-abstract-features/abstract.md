---
type: Advanced objective
title: Abstract
description: 摘要提出 SAFER：用 BlockMix 破坏语义特征、用频谱 Self-Mix 破坏抽象特征，据 30 个变换副本估 FIA 式权重矩阵；声称在 CNN、ViT、八种防御与集成设定上全面超过 FIA/RPA/NAA。
status: draft
coverage: full
tags:
- paper
paper_title: Disrupting Semantic and Abstract Features for Better Adversarial Transferability
section: abstract
resource: paper.pdf#page=1
sources:
- id: pdf
  resource: paper.pdf#page=1
  title: 原始 PDF
related:
- introduction.md
---

# Abstract

[查看原始 PDF](paper.pdf#page=1)

<!-- pdf-extraction:start -->

## 原文

```text
ABSTRACT
Adversarial examples pose significant threats to deep neural net-
works (DNNs), and their property of transferability in the black-box
setting has led to the emergence of transfer-based attacks, mak-
ing it feasible to target real-world applications employing DNNs.
Among them, feature-level attacks, where intermediate features are
perturbed based on feature importance weight matrix computed
from transformed images, have gained popularity. In this work,
we find that existing feature-level attacks primarily manipulate
the semantic information to derive the weight matrix. Inspired by
several works that find CNNs tend to focus more on high-frequency
components (a.k.a. abstract features, e.g., texture, edge, etc.), we
validate that transforming images in the high-frequency space also
improves transferability. Based on this finding, we propose a bal-
anced approach called Semantic and Abstract FEatures disRuption
(SAFER). Specifically, SAFER conducts BlockMix on the input im-
age and Self-Mix on the frequency spectrum when computing
the weight matrix to highlight crucial features. By using such a
weight matrix, we can direct the attacker to disrupt both semantic
and abstract features, leading to improved transferability. Exten-
sive experiments on the ImageNet dataset also demonstrate the
effectiveness of our method in boosting adversarial transferability.
CCS CONCEPTS
• Computing methodologies → Image processing.
KEYWORDS
Adversarial attack, Adversarial transferability, Black-box attack
ACM Reference Format:
Yuyang Luo, Xiaosen Wang, Zhijin Ge, and Yingzhe He. 2025. Disrupting
Semantic and Abstract Features for Better Adversarial Transferability. In
Proceedings of 33rd ACM International Conference on Multimedia (MM ’25).
ACM, New York, NY, USA, 14 pages. https://doi.org/XXXXXXX.XXXXXXX
Permission to make digital or hard copies of all or part of this work for personal or
classroom use is granted without fee provided that copies are not made or distributed
for profit or commercial advantage and that copies bear this notice and the full citation
on the first page. Copyrights for components of this work owned by others than the
author(s) must be honored. Abstracting with credit is permitted. To copy otherwise, or
republish, to post on servers or to redistribute to lists, requires prior specific permission
and/or a fee. Request permissions from permissions@acm.org.
MM ’25, October 27–31, 2025, Dublin, Ireland
© 2025 Copyright held by the owner/author(s). Publication rights licensed to ACM.
ACM ISBN 978-1-4503-XXXX-X/2018/06. . . $15.00
https://doi.org/XXXXXXX.XXXXXXX
Raw
 FIA
 RPA
 NAA
 SAFER
Figure 1: The raw image and the transformed images for
weight matrix calculation (not adversarial examples) in FIA,
```

<!-- pdf-extraction:end -->
