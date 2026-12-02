---
type: Problem
title: NI-FGSM 论文的步长和尺度副本范围存在两套写法
description: 对照 ICLR 2020 论文第 3.3、4.1 节与算法 1、2，记录会影响复现的两处参数差异。
problem_type: P-CONFLICT
problem_state: open
severity: medium
status: draft
tags: [verification]
generated:
  by: process:codex
  at: '2026-12-02T15:07:21+00:00'
sources:
- id: sim-objective
  resource: /adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5
  title: 第 3.3 节，式（9）
- id: experiment-setup
  resource: /adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=6
  title: 算法 1 与第 4.1 节超参数
- id: combined-algorithm
  resource: /adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=12
  title: 附录 A，算法 2
related:
- /adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/method.md
- /adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/experiment.md
- /adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/appendix.md
---

# P-0003 NI-FGSM 论文的步长和尺度副本范围存在两套写法

## 现象

- 第 4.1 节报告最大扰动 `ε=16`、迭代次数 `T=16` 和步长 `α=1.6`。算法 1 和算法 2 的第 1 步定义 `α=ε/T`，代入报告值可得 `α=1`。[^experiment-setup][^combined-algorithm]
- 第 3.3 节把 `m` 定义为尺度副本数，式（9）对 `i=0,…,m` 的损失求和。算法 1 和算法 2 的第 6 步则遍历 `i=0,…,m−1`。[^sim-objective][^experiment-setup][^combined-algorithm]

## 影响

两种步长会改变每轮前瞻和样本更新的幅度。两个求和范围会纳入不同数量的尺度副本。当第 4.1 节的 `m=5` 时，式（9）包含第 6 个副本，算法循环包含 5 个副本。按论文复现或比较表 1–4 时，需要明确具体实验采用的步长和副本范围。[^sim-objective][^experiment-setup]

## 证据

- PDF 第 5 页，第 3.3 节式（9）。[^sim-objective]
- PDF 第 6 页，算法 1 的第 1、6 步及第 4.1 节的超参数段落。[^experiment-setup]
- PDF 第 12 页，算法 2 的第 1、6 步。[^combined-algorithm]

## 关闭条件

取得能对应到论文实验的有版本记录的配置、作者勘误或实验记录，确认每组结果所用的步长和尺度副本索引。记录证据版本和位置，并在关联章节注明适用的实验。

[^sim-objective]: [原始 PDF 第 5 页](../../gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5)
[^experiment-setup]: [原始 PDF 第 6 页](../../gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=6)
[^combined-algorithm]: [原始 PDF 第 12 页](../../gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=12)
