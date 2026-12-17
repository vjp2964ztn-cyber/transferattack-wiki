---
type: Advanced objective
title: Conclusion
description: Conclusion 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Enhancing the Transferability via Feature-Momentum Adversarial Attack
section: conclusion
resource: paper.pdf#page=6
sources:
- id: pdf
  resource: paper.pdf#page=6
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2204.10606v1
  title: Enhancing the Transferability via Feature-Momentum Adversarial Attack
related:
- experiment.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=6)

<!-- pdf-extraction:start -->

## 原文

```text
5 Conclusion
This paper describes a new method called feature-momentum
adversarial attack to improve transferability. Speciﬁcally, our
method estimates a dynamic guidance map for feature dis-
turbance using momentum, which considers the knowledge
from previous iterations, leading to a notable enhancement
Table 3: Success rate (%) of different methods using ensemble
model (Res-v1-50, Res-v1-152, Vgg-16, and Vgg-19) to attack dif-
ferent defense models.
Attack Adv- Adv- Ens3- Ens4- Ens- Inc-v3 IncRes-v2 Inc-v3 Inc-v3 IncRes-v2
MIM 84.9 81.0 84.3 84.3 75.0
DIM 94.2 91.8 93.4 92.9 89.0
TIM 73.7 67.8 74.2 76.3 66.2
PIM 88.8 83.8 86.8 86.2 76.7
TIDIM 80.5 74.2 80.5 82.8 74.5
PITIDIM 85.6 81.6 86.2 89.2 80.3
FIA 93.5 89.8 90.4 90.4 82.5
VIM 93.7 90.1 91.8 92.9 87.0
FMAA 97.1 96.3 96.9 96.0 93.2
Conv_2b Conv_4a Mixed5b Mixd6a Mixed7a
Layer Name
20
40
60
80
100Attack Success Rate
Source Model: Inc-v3
Inc-v3
IncRes-v2
Res-v1-152
Vgg-16
Adv-Inc-v3
Ens4-Inc-v3
Ens-IncRes-v2
Conv1_2 Conv2_2 Conv3_3 Conv4_3 Conv5_3
Layer Name
70
75
80
85
90
95
100Attack Success Rate
Source Model: Vgg-16
Inc-v3
IncRes-v2
Res-v1-152
Vgg-16
Adv-Inc-v3
Ens4-Inc-v3
Ens-IncRes-v2
a b c d e f g
Layer Combination
12
20
28
36
44
52
60
68
76
84
92
100Attack Success Rate
Source Model: Inc-v3
Inc-v3
IncRes-v2
Res-v1-152
Vgg-16
Adv-Inc-v3
Ens4-Inc-v3
Ens-IncRes-v2
a b c d e f g
Layer Combination
88
92
96
100Attack Success Rate
Source Model: Vgg-16
Inc-v3
IncRes-v2
Res-v1-152
Vgg-16
Adv-Inc-v3
Ens4-Inc-v3
Ens-IncRes-v2
Figure 4: The Effect of various layers on attack success rate. The
top ﬁgures show the effect of using different single layers, while the
bottom ones show the effect of using different layer combinations.
0.1
0.2
0.3
0.4
0.1 0.2 0.3 0.4 0.5 0.5
Attack Success Rate
80
85
Target Model: IncRes-v2
p_2
p_2
0.10.2
0.3
0.40.5
0.1 0.2 0.3 0.4 0.5
Attack Success Rate
74
76
78
80
Target Model: Vgg-16
p_2
2
0.10.20.3
0.4
0.50.1 0.2 0.3 0.4 0.5
p_1
Attack Success Rate
55
60
65
p_1
Target Model: Adv-Inc-v3
p_2
0.10.20.30.4
0.5 0.1 0.2  0.4 0.5 0.3
Attack Success Rate
35
40
45
50
p_1
Target Model: Ens4-Inc-v3
p_1
Figure 5: Effect of the drop probabilities on attack success rate.
on transferability. Our method is evaluated on several origi-
nal and defense models with comparison to several state-of-
the-art methods, which demonstrates the superiority of our
method.
```

<!-- pdf-extraction:end -->
