---
type: Gradient-based
title: Abstract
description: ESWA 2024 论文。用 P=5 步、步长放大 S=10 的预收敛动量作为正式攻击的初始动量（GI），只改动量历史状态；表 8 在基线同样跑满 P+T 步后仍领先 13.2 点。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-08T14:00:38+00:00'
paper_title: Boosting the transferability of adversarial attacks with global momentum initialization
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
A B S T R A C T
Deep Neural Networks (DNNs) are vulnerable to adversarial examples, which are crafted by adding human-
imperceptible perturbations to the benign inputs. Simultaneously, adversarial examples exhibit transferability
across models, enabling practical black-box attacks. However, existing methods are still incapable of achieving
the desired transfer attack performance. In this work, focusing on gradient optimization and consistency, we
analyze the gradient elimination phenomenon as well as the local momentum optimum dilemma. To tackle
these challenges, we introduce Global Momentum Initialization (GI), providing global momentum knowledge to
mitigate gradient elimination. Specifically, we perform gradient pre-convergence before the attack and a global
search during this stage. GI seamlessly integrates with existing transfer methods, significantly improving the
success rate of transfer attacks by an average of 6.4% under various advanced defense mechanisms compared to
the state-of-the-art method. Ultimately, GI demonstrates strong transferability in both image and video attack
domains. Particularly, when attacking advanced defense methods in the image domain, it achieves an average
attack success rate of 95.4%. The code is available at https://github.com/Omenzychen/Global-Momentum-
Initialization.
```

<!-- pdf-extraction:end -->
