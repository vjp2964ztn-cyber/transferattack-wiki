---
type: Reflection
title: 五篇的迭代步数全部取 10，等反传预算下换一种分配没人测过
description: 把五篇的 T 与 N 摊在一张预算表上，指出等反传预算下「多步少副本」与「少步多副本」的对角线是空的，并解释 T 为何被冻结。
tags: [note, budget, iteration, sampling]
generated:
  by: workbuddy/agent
  at: 2026-12-04T15:08:00+08:00
status: draft
stale_after: 2027-12-04T00:00:00+08:00
sources:
  - id: mifgsm-exp
    resource: ../../gradient-based/papers/boosting-adversarial-attacks-with-momentum/experiment.md
    title: MI-FGSM 实验章节
  - id: nifgsm-method
    resource: ../../gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/method.md
    title: NI-FGSM 方法章节
  - id: sid-exp
    resource: ../../input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/experiment.md
    title: SID 实验章节
  - id: liboost-exp
    resource: ../../input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/experiment.md
    title: LI-Boost 实验章节
  - id: safer-exp
    resource: ../../advanced-objective/papers/disrupting-semantic-and-abstract-features/experiment.md
    title: SAFER 实验章节
related:
  - /adversarial-examples/thoughts/evaluation-protocol.md
  - /adversarial-examples/thoughts/notes/sample-size-noise.md
  - /adversarial-examples/thoughts/hypotheses/H-0002-budget-split.md
---

# 等反传预算下换一种分配没人测过

## 论断

本库这五篇的迭代步数无一例外取 T=10，推进全发生在每步的变换副本数 N 上（1 → 5 → 20 → 30）。于是「等反传预算下，把预算花在更多步还是更多副本上」这条对角线是空的：BP=300 上只有两个点，`(T=10, N=30)` 与 `(T=300, N=1)`，而它们从未在同一方法、同一采样器下被直接比过。

写成可反驳的形式：若存在一篇论文在固定 BP 下扫过 `(T, N)` 的多个分配，且用的是同一采样器与同一代理，则本论断不成立。

## 依据

**摊平后的表**（BP = T × N，按 [评测协议](../evaluation-protocol.md) 的口径）：

| 论文 | T | N | BP | 定位 |
|---|---|---|---|---|
| MI-FGSM | 10 | 1 | 10 | §4.2，无变换 |
| NI-FGSM（SI） | 10 | 5 | 50 | §3.2，m1=5 |
| SID | 10 | 20 | 200 | §4.1 |
| LI-Boost | 10 | 30 | 300 | §IV-A |
| SAFER | 10 | 30 | 300 | §4.1 |
| LI-Boost 等算力对照 | 300 | 1 | 300 | §IV-K |

六行里五行落在 T=10 这条竖线上；唯一离开它的是 LI-Boost 的等算力对照，而那一行同时把 N 压回 1。

**机制：为什么 T 被冻住**。T=10 与 α=ε/T 是 MI-FGSM 立下的惯例，后续工作把它当基线设定继承。改 T 必然连带改步长（否则总位移超过 ε），于是「改 T」永远同时改两件事，谁都不想在自己的论文里背这个混淆。N 则是每个方法自己的自由参数，改它不影响基线骨架——所以所有进展都发生在 N 这条轴上。

**直接后果**。LI-Boost 的等算力对照是本库唯一接近这个问题的证据：MI 从 10 步加到 300 步，ASR 从 34.5 降到 30.4，作者据此说「不是算力不够，是过拟合」。但那次同时把步长从 1.6/255 缩到 1/300，**步数与步长一起动了**，所以它排除的是「多算梯度」这一种解释，不能排除「步长失配」这一种。要拆开，必须让一对格子只在分配上不同、BP 相同——也就是那条空着的对角线。

## 我有多确定

**中**。五篇的 T 与 N 都逐个核对过设定表，表本身是确定的；「对角线是空的」在库内成立。不确定的是库外：这个方向迭代很快，可能在别的论文里扫过而我未查新。按宪法的查新口径，这条目前只能记「未查新」，不能写「没人做过」。

另有一处口径需要读者自己判断：SAFER 的 N=30 是「30 个变换副本」，LI-Boost 的 N=30 是「30 次平移采样」，两者同为 30 但不是同一种采样器，跨方法比较时不能只对数字。

## 什么会推翻它

- 找到任一篇在固定 BP 下扫 `(T, N)` 分配、且用同一采样器的论文——本论断直接失效，改成引用它。
- 发现 T=10 之外的设定会让方法不可比（例如某些方法的目标函数只在 T=10、α=ε/T 下定义），那么这条对角线本身没有意义，论断退化为「不可测」而非「没人测」。

## 影响

两条，都是要改别人的结论，不是补充：

- [LI-Boost 速览](../../input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/digest.md)把 `T=300, N=1` 的对照读成「不是算力不够，是过拟合」。但那次步长从 1.6/255 缩到 1/300，**步数与步长一起动了**，所以它排除掉的只是「多算梯度」，排除不了「步长失配」。那句因果应当降级为「等算力下效果下降，原因未分离」。
- [评测口径](../evaluation-protocol.md)的「算力对齐」要从定性改成 N×T 分档表：现在这一栏五篇有五种写法，谁都能自称对齐。对齐的确切含义应是「同一 BP」，而不是「同一个 T」。

## 下一步

已升级为假设：[H-0002](../hypotheses/H-0002-budget-split.md)。本页保留作为来路，含那张摊平表。
