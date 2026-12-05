---
type: Reflection
title: 在 1000 张评测集上，3 到 4 个点的领先与抽样噪声同量级
description: 按二项抽样算单个 ASR 的区间宽度，检验五篇论文报告的小幅领先是否超出噪声，并指出判定所需但无人报告的那个数。
tags: [note, evaluation, sample-size, noise]
generated:
  by: workbuddy/agent
  at: 2026-12-04T15:05:00+08:00
status: draft
stale_after: 2027-12-04T00:00:00+08:00
sources:
  - id: sid
    resource: ../../input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/experiment.md
    title: SID 实验章节
  - id: safer
    resource: ../../advanced-objective/papers/disrupting-semantic-and-abstract-features/experiment.md
    title: SAFER 实验章节
  - id: liboost
    resource: ../../input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/experiment.md
    title: LI-Boost 实验章节
related:
  - /adversarial-examples/thoughts/evaluation-protocol.md
  - /adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/experiment.md
  - /adversarial-examples/thoughts/hypotheses/H-0002-budget-split.md
---

# 3 到 4 个点的领先与抽样噪声同量级

## 论断

在 1000 张 ImageNet 子集上，单个 ASR 的 95% 抽样区间约 ±3 个百分点。所以 SID 的 +3.5、SAFER 的 +3.1/+3.4 这类幅度，用未配对口径看不出是否超出噪声；LI-Boost 的 +9.7 至 +12.2 才明显出界。

写成可反驳的形式：若存在一篇论文报告了同一方法在 ≥3 个种子下的 ASR，且标准差 < 1 个百分点，使 3 至 4 点的差值稳定复现，则本论断不成立。

## 依据

**现象**。五篇报告的领先幅度分两簇[^sid][^safer][^liboost]：3 至 4 点一簇（SID +3.5/+4.0、SAFER +3.1），9 点以上一簇（LI-Boost +9.7 至 +12.2，同篇 PGN 只有 +4.7）。没有谁报方差。

NI-FGSM 的「10%–35%」没有计入这一比较：它是相对口径，与其余篇的百分点数不能并列，混用会凭空放大两倍。这也是一条独立的引用纪律——相对提升必须先还原成点数再比。

**机制**。ASR 是 1000 张图上成功数的比例，可用二项分布近似，`SE = sqrt(p(1−p)/n)`。取 n=1000、p 在 0.5 至 0.7 之间，SE 为 1.45 至 1.58 个百分点，95% 区间约 ±3 点。于是 3 至 4 点的差距在两个区间仍然重叠的地方。

**但差值不是两个独立估计之差**。两个方法在同一批图上评测，成功/失败是配对的；若它们骗过的图高度重叠，差值的方差远小于各自方差——这时值得看的是不一致对数（McNemar 的分母），而不是各自的分母。**这五篇没有任何一篇报告过判别集合的重叠度**，所以差值的不确定性无法从论文中确定，只能给出未配对的上界。

这就是本论断的边界：它证明的是「按论文给出的信息，3 至 4 点无法判为显著」，不是「这些提升是假的」。

## 我有多确定

**中**。抽样算术是确定的，五篇的幅度是逐篇核对过的。不确定的是配对结构：如果重叠度很高，3 至 4 点完全可能是真实的，本论断就退化成「论文少报了一个数」。这不是小问题——它意味着结论只能停在「无法判断」，而不能推到「不显著」。

## 什么会推翻它

- 任一篇报告多种子结果，且 3 至 4 点的差值在种子间稳定（标准差 < 1 点）。
- 任一篇报告 McNemar 检验或判别集合重叠度，显示 3 至 4 点显著。
- 证明这五篇的 1000 张不是从 ImageNet 抽样的子集，而是固定评测集——那样抽样误差为零，只剩实现随机性。但 NIPS 2017 子集本身是从 ImageNet 抽的，这条反驳不成立。

## 影响

若按这条口径读，库里至少三处结论要改标记，不是改数字：

- [SID 速览](../../input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/digest.md)的 +3.5 与 [SAFER 速览](../../advanced-objective/papers/disrupting-semantic-and-abstract-features/digest.md)的 +3.1 都落在噪声带内，不能作为「方法有效」的证据，只能写成「方向一致但未超噪声」。
- 反过来，LI-Boost 的 +9.7 至 +12.2 出界明显，这一条结论可以留。**同一份评判标准要同时用到有利和不利的两侧**，否则就是挑着用。
- [H-0002](../hypotheses/H-0002-budget-split.md) 的判定下限取 3 点而不是 2 点，直接来自这篇的 ±3；改动这里必须先改那里。

## 下一步

未升级为猜想。它现在的作用是给别处的判定标准定标：任何阈值小于 3 点的判据在这套评测下都读不出来，见 [H-0002](../hypotheses/H-0002-budget-split.md) 的判定标准一节。

要把它变成可执行的研究，需要的是**判别集合重叠度**这个数，而不是更多种子——5 个种子的成本是一个方法的 5 倍，重叠度只需要把已有对抗样本存盘再求交。

[^sid]: 见 [SID 实验章节](../../input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/experiment.md) 的 Table 1 与 §4.2。
[^safer]: 见 [SAFER 实验章节](../../advanced-objective/papers/disrupting-semantic-and-abstract-features/experiment.md) 的 Table 1 与 §4.2。
[^liboost]: 见 [LI-Boost 实验章节](../../input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/experiment.md) 的 §IV-B 与 Table II。
