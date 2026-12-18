---
type: Input transformation-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Foolmix: Strengthen the Transferability of Adversarial Examples by Dual-Blending and Direction
  Update Strategy'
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
, Member, IEEE
Abstract— Adversarial example attacks are deemed to be a
serious threat to deep neural network (DNN) models. Generating
adversarial examples in white-box settings has been well-studied,
however, it remains challenging to generate transferable adver-
sarial examples that successfully attack black-box models. This
work proposes Foolmix, a novel method for generating transfer-
able adversarial examples for black-box attacks. The design of
Foolmix is inspired by our observation that adversarial examples
with high transferability usually carry multi-class features in the
latent space of DNN models. Thus, we propose a dual-blending
strategy that blends the image with a set of random pixel-blocks
and blends the gradient by calculating the loss of the blended
image for both the ground-truth label and a set of random
labels. The dual-blending strategy pressures the example to
penetrate multiple class regions and gain multi-class features
in the latent space, greatly enhancing the transferability of the
generated adversarial example. However, the randomness in the
blending process might also pressure the example to approach
the boundary of the original class region, which lowers the
robustness of the example. To mitigate this problem, we further
propose an update method in the starting forward direction
to guide the generated adversarial example to go deep into
multi-class adversarial regions while being globally far away
from the original class region. Compared to state-of-the-art
transformation-based attacks, Foolmix significantly enhances the
transferability of generated adversarial examples, boosting the
average transferable attack success rate by 13.2% and 16.9% on
mainstream CNNs and ViTs respectively, while achieving better
defense breakthrough ability.
Index Terms— Adversarial machine learning, blending strat-
egy, cross-architecture attack, transferable adversarial examples.
Manuscript received 8 August 2023; revised 28 January 2024 and 13 March
2024; accepted 17 April 2024. Date of publication 25 April 2024; date
of current version 10 May 2024. This work was supported in part by the
National Key Research and Development Program of China under Grant
2023YFB3106900; in part by the National Science Foundation of China under
Grant 62272486, Grant 62372473, and Grant 92270204; in part by Hunan
Provincial Natural Science Foundation of China under Grant 2023JJ30702;
and in part by Changsha Municipal Natural Science Foundation under Grant
kq2208283. The work of Kai Chen was supported in part by the Youth
Innovation Promotion Association Chinese Academy of Sciences (CAS). The
associate editor coordinating the review of this manuscript and approving it for
publication was Prof. Haijun Zhang. (Corresponding authors: Weiping Wang;
Shigeng Zhang.)
Zhankai Li, Weiping Wang, and Jie Li are with the School of Computer
Science and Engineering, Central South University, Changsha 410083, China
(e-mail: janlzk@csu.edu.cn; wpwang@csu.edu.cn; lijie55@csu.edu.cn).
Kai Chen is with the State Key Laboratory of Information Security, Institute
of Information Engineering, Chinese Academy of Sciences, Beijing 100093,
China (e-mail: chenkai@iie.ac.cn).
Shigeng Zhang is with the School of Computer Science and Engineering,
Central South University, Changsha 410083, China, and also with the Science
and Technology on Parallel and Distributed Processing Laboratory (PDL),
Changsha 410073, China (e-mail: sgzhang@csu.edu.cn).
```

<!-- pdf-extraction:end -->
