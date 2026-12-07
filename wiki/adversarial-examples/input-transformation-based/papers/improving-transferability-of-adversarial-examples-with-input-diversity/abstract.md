---
type: Input transformation-based
title: Abstract
description: Abstract 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-07T06:46:30+00:00'
paper_title: Improving Transferability of Adversarial Examples with Input Diversity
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
Abstract
Though CNNs have achieved the state-of-the-art perfor-
mance on various vision tasks, they are vulnerable to adver-
sarial examples — crafted by adding human-imperceptible
perturbations to clean images. However, most of the ex-
isting adversarial attacks only achieve relatively low suc-
cess rates under the challenging black-box setting, where
the attackers have no knowledge of the model structure and
parameters. To this end, we propose to improve the trans-
ferability of adversarial examples by creating diverse in-
put patterns. Instead of only using the original images to
generate adversarial examples, our method applies random
transformations to the input images at each iteration. Ex-
tensive experiments on ImageNet show that the proposed at-
tack method can generate adversarial examples that trans-
fer much better to different networks than existing base-
lines. By evaluating our method against top defense so-
lutions and ofﬁcial baselines from NIPS 2017 adversarial
competition, the enhanced attack reaches an average suc-
cess rate of 73.0%, which outperforms the top-1 attack sub-
mission in the NIPS competition by a large margin of 6.6%.
We hope that our proposed attack strategy can serve as a
strong benchmark baseline for evaluating the robustness of
networks to adversaries and the effectiveness of different de-
fense methods in the future. Code is available at https:
//github.com/cihangxie/DI-2-FGSM .
```

<!-- pdf-extraction:end -->
