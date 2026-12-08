---
type: Gradient-based
title: Conclusion
description: Conclusion 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-08T14:00:38+00:00'
paper_title: Boosting the transferability of adversarial attacks with global momentum initialization
section: conclusion
resource: paper.pdf#page=9
sources:
- id: pdf
  resource: paper.pdf#page=9
  title: 原始 PDF
related:
- acknowledge.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=9)

<!-- pdf-extraction:start -->

## 原文

```text
5. Conclusion
In this paper, we present an analysis of the limitations of existing
optimization methods from the viewpoint of gradient consistency. We
identify the issue of gradient elimination, which may hinder the ef-
fectiveness of forward attack attempts. Additionally, we observe that
traditional iterative attacks rely on smaller steps that restrict the attack
within a limited data distribution, leading to a higher probability of
being trapped in a local optimum. Our proposal is to address these
issues by global momentum initialization in the form of high-step size
pre-convergence, which provides high-quality momentum knowledge
for the attack during the initial stage, suppressing gradient elimina-
tion and enhancing its performance significantly. Our approach can
be combined with almost all gradient-based optimization methods.
Empirical experiments demonstrate that our method achieves an av-
erage success rate of 95.4% with the nine existing advanced defense
methods, significantly exceeding the previous state-of-the-art success
rate of 89.0%. Further, our method also shows impressive performance
in video attacks. We hope our method can serve as a new baseline to
validate the effectiveness of existing defense methods in the future.
Limitation. Most of the current transfer attack methods suffer from
a significant drop in performance when under cross-model structure,
and our method does not address this issue well. On the other hand,
the current proposed method has only been validated in classification
tasks, and its performance should be explored under more tasks.
Future Work. Although GI-FGSM has been shown to be very effective
in improving transferability, we believe there are still several aspects
that deserve further exploration in the future. From a task perspective,
GI-FGSM is currently only applicable to classification tasks, and the
performance of the method under other tasks can be explored. From
the attack process of the algorithm, further optimization of the algo-
rithm can be considered by adding the pre-convergence process to the
iterative attack to reduce the time cost. From a theoretical point of
view, gradient consistency can be utilized to explore the generation of
generalized perturbations.
CRediT authorship contribution statement
Jiafeng Wang: Conceptualization, Investigation, Experimentation,
Visualization, Writing – original draft, Writing – review & editing.
Zhaoyu Chen: Supervision, Experimentation, Writing – original draft,
Writing – review & editing. Kaixun Jiang: Investigation, Experimen-
tation, Writing – review & editing. Dingkang Yang: Investigation,
Writing – review & editing. Lingyi Hong: Investigation, Writing – re-
view & editing. Pinxue Guo: Writing – review & editing. Haijing Guo:
Writing – review & editing. Wenqiang Zhang: Supervision, Writing –
review & editing, Funding acquisition.
Declaration of competing interest
The authors declare the following financial interests/personal rela-
tionships which may be considered as potential competing interests:
Wenqiang Zhang reports financial support was provided by National
Natural Science Foundation of China.
Expert Systems With Applications 255 (2024) 124757
9
J. Wang et al.
```

<!-- pdf-extraction:end -->
