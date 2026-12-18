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
resource: paper.pdf#page=10
sources:
- id: pdf
  resource: paper.pdf#page=10
  title: 原始 PDF
related:
- acknowledge.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=10)

<!-- pdf-extraction:start -->

## 原文

```text
5. Conclusion
In this paper, we present an analysis of the limitations
of existing optimization methods from the viewpoint of
gradient consistency. We identify the issue of gradient elimi-
nation, which may hinder the effectiveness of forward attack
attempts. Additionally, we observe that traditional iterative
attacks rely on smaller steps that restrict the attack within
a limited data distribution, leading to a higher probability
of being trapped in a local optimum. Our proposal is to
address these issues by global momentum initialization in
the form of high-step size pre-convergence, which provides
high-quality momentum knowledge for the attack during
10
J. Wang et al.
Attack Inc-v3 Inc-v4 IncRes-v2 Res-101 Inc-v3𝑒𝑛𝑠3 Inc-v3𝑒𝑛𝑠4 IncRes-v2𝑒𝑛𝑠 Avg-
MI-CT-FGSM 99.3* 85.8 84.1 87.5 48.0 43.5 28.1 68.1
GI-MI-CT-FGSM 99.4* 93.4 91.8 87.6 74.9 68.8 53.5 81.3
Table 8
Attack success rate (%) of MI-CT-FGSM and the combination with our method. Here the MI-CT-FGSM employs the same
𝑃 +𝑇 attack iterations to guarantee the same attack time as the our GI-MI-CT-FGSM. Adversarial examples are generated
by Inc-v3.
the initial stage, suppressing gradient elimination and en-
hancing its performance significantly. Our approach can be
combined with almost all gradient-based optimization meth-
ods. Empirical experiments demonstrate that our method
achieves an average success rate of 95.4% with the nine
existing advanced defense methods, significantly exceeding
the previous state-of-the-art success rate of 89.0%. Further,
our method also shows impressive performance in video
attacks. We hope our method can serve as a new baseline
to validate the effectiveness of existing defense methods in
the future.
Limitation. Most of the current transfer attack methods
suffer from a significant drop in performance when under
cross-model structure, and our method does not address
this issue well. On the other hand, the current proposed
method has only been validated in classification tasks, and
its performance should be explored under more tasks.
Future Work. Although GI-FGSM has been shown to be
very effective in improving transferability, we believe there
are still several aspects that deserve further exploration in
the future. From a task perspective, GI-FGSM is currently
only applicable to classification tasks, and the performance
of the method under other tasks can be explored. From
the attack process of the algorithm, further optimization
of the algorithm can be considered by adding the pre-
convergence process to the iterative attack to reduce the time
cost. From a theoretical point of view, gradient consistency
can be utilized to explore the generation of generalized
perturbations.
CRediT authorship contribution statement
Jiafeng Wang: Conceptualization, Investigation, Ex-
perimentation, Visualization, Writing-Original Draft, Re-
view & Editing. Zhaoyu Chen: Supervision, Experimen-
tation, Writing-Original Draft, Review & Editing. Kaixun
Jiang: Investigation, Experimentation, Review & Editing.
Dingkang Yang: Investigation, Review & Editing. Lingyi
Hong: Investigation, Review & Editing. Pinxue Guo: Re-
view & Editing. Haijing Guo: Review & Editing. Wenqiang
Zhang: Supervision, Review & Editing, Funding acquisi-
tion.
Declaration of competing interest
The authors declare that they have no known competing
financial interests or personal relationships that could have
appeared to influence the work reported in this paper.
Data availability
Data will be made available on request.
```

<!-- pdf-extraction:end -->
