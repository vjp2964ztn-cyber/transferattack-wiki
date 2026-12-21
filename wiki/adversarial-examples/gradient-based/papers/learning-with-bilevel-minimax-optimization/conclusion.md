---
type: Gradient-based
title: Conclusion
description: 结论与附录：图 5/6 超参与收敛曲线、表 10 运行时间、局限（额外适配与超梯度计算）与更轻量一阶变体的未来方向。

status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-21T07:23:46+00:00'
paper_title: Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks
section: conclusion
resource: paper.pdf#page=15
sources:
- id: pdf
  resource: paper.pdf#page=15
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2608.11815v1
  title: Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks
related:
- experiment.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=15)

<!-- pdf-extraction:start -->

## 原文

```text
Bilevel-Minimax Adversarial Transfer 15
)&1
83HU1HW 36$1HW
,6$1HW5'/9536353635
9LFWLP0RGHOV





P ,R8
8 OHYHO,WHUDWLRQT
T  T  T  T  T 
)&1
83HU1HW 36$1HW
,6$1HW5'/9536353635
9LFWLP0RGHOV




P ,R8
0 D[$ WWDFN,WHUDWLRQK
K  K  K  K  K 
)&1 83HU1HW 36$1HW,6$1HW5'/9536353635
9LFWLP0RGHOV





P ,R8
& OHDQ& RHIILFLHQW
= 0.0
 = 0.1
 = 0.3
 = 0.5
 = 0.7
Fig.5: Ablation results of 3 key hyperparameters across 7 CNN-based victim models
on the semantic segmentation task. We adopt DLV3-R50 as the surrogate.
        

$ WWDFN,WHUDWLRQk



/RVV
8 SSHUOHYHO,WHUDWLRQT
MI T = 1 T = 3 T = 5 T = 7
Fig.6: Illustrating the loss convergence behav-
ior. We employ MI as the base attacker.
Convergence Behavior. In
Fig. 6, we further analyze the
optimization dynamics as T and
K increase. Even a single IGA
step (T = 1) already leads to a
clear loss decrease. Increasing T
from 1 to 3 brings the most no-
ticeable improvements, consistent
with the hyperparameter trends
as shown in Fig. 5.
Table 10: Runtime analysis as T or ˜K in-
creases. Note that VTA is implemented as PGD
when (T, ˜K) = 0.
˜K / T 0 (PGD) 1 2 3 4 5
0 (PGD) 6.82 N/A N/A N/A N/A N/A
1 N/A 8.78 8.81 8.90 8.86 8.88
2 N/A 9.06 9.13 9.20 9.23 9.30
3 N/A 9.37 9.48 9.73 9.70 10.11
4 N/A 9.67 9.73 10.24 10.04 10.16
5 N/A 10.00 10.21 10.19 10.36 10.57
Computational Efficiency.
In Tab. 10, when (T, ˜K) increase
up to 3, the average ASR gain
over 10 victims rises from 21.2%
to 21.54% and 35.27%, while the
average runtime only grows from
1.96s to 2.31s and 2.91s. Overall,
the extra overhead introduced by
BMAT optimization remains mod-
erate and practically acceptable.
We further verify in Tab. 8 that
simply increasing PGD iterations
(K = 40) leads to overfitting and performance degradation, whereas BMAT
achieves a principled 41.45% gain under a comparable budget.
5 Conclusion
We propose BMAT, a bilevel-minimax transfer attack framework that explicitly
encodes the ternary coupling among IP, perturbation, and surrogate adaptation,
and solves it via SWM and IGA with stability-oriented optimization dynamics.
Limitation. BMAT incurs extra adaptation and hypergradient computation, sug-
gesting future exploration of more lightweight first-order variants.
16 Y. Liu et al.
```

<!-- pdf-extraction:end -->
