---
type: Digest
title: 速览：Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks
description: NI-FGSM 用 Nesterov 前瞻 + 多尺度副本提升迁移性；在 Inc-v3 单模型代理下对对抗训练模型最高提升约 28 点，代价是 5 倍的前向开销。
status: draft
coverage: partial
paper_title: Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks
generated:
  by: workbuddy/agent
  at: 2026-12-03T20:18:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-01T00:00:00+08:00
---

# 速览：Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 1000 张、ε=16/255、T=10 下，把 Nesterov 前瞻与 5 个尺度副本叠加到 TIM 上（SI-NI-TIM），Inc-v3 单模型代理对 Inc-v3ens3 的迁移率从 24.0% 提到 51.8%，对 IncRes-v2ens 从 12.9% 到 33.5%。`[作者]` 称扩展方法整体比基线高 10%–35%。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | Inc-v3、Inc-v4、IncRes-v2、Res-101，分别作代理 | §4.3 |
| 评测模型 | 上述四个 + Inc-v3ens3、Inc-v3ens4、IncRes-v2ens，共 7 个 | Table 1 |
| 数据集 | ImageNet，1000 张 | §4.2 |
| ε / 步数 / 步长 | 16/255、T=10、α=ε/T、μ=1 | §4.2 |
| 多尺度副本数 | m1=5，缩放 1/2^i（i=0…4） | §3.2 |
| 基线 | TIM、DIM、TI-DIM，各自单独加 SI+NI | Table 1 (a)(b)(c) |
| 计算预算是否对齐 | 不对齐：SI 把每次梯度估计变成 5 次前向+反向，基线只有 1 次 | §3.2 |

`[我的]` 最后一行是本篇最容易漏掉的一条：所谓「提升 10%–35%」里含着 5 倍的梯度查询量。按本方向 R2.1，与未加 SI 的基线不是同预算比较。

## 方法

- Nesterov 前瞻：在 `x + α·μ·g_t` 处求梯度，而不是在当前点求——先按动量走一步再取梯度 —— [Method](method.md)
- 尺度不变性：把输入缩放到 `1/2^i`（i=0…4），对 5 个副本分别求梯度再平均 —— [Method](method.md)
- 两者正交，可分别或同时叠加到 TIM、DIM、TI-DIM 上 —— [Method](method.md)

`[我的]` 前瞻与 SI 的动机不同：NI 改的是「在哪求梯度」，SI 改的是「对什么求梯度」。论文把它们组合，但没有给出两者贡献的交叉消融（只有各自单独叠加的结果）。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| Inc-v3 代理 → Inc-v3ens3 | TIM 24.0 → SI-NI-TIM 51.8 | Table 1(a) | 单次，未报种子 | 不对齐，SI 多 5 倍查询 |
| Inc-v3 代理 → IncRes-v2ens | TIM 12.9 → SI-NI-TIM 33.5 | Table 1(a) | 单次 | 不对齐 |
| Res-101 代理 → IncRes-v2ens | TI-DIM 37.8 → SI-NI-TI-DIM 56.4 | Table 1(c) | 单次 | 不对齐 |
| 扩展方法整体优于基线 | 「10% ∼ 35%」 | §4.3 | 单次 | 不对齐 |
| SI-NI-TI-DIM 平均迁移率 | 90.3% | Table 3、§4.5 | 单次 | 与多模型设定 |

## 局限

- `[作者]` 未单列局限节。结论强调「几乎在所有设定下提升」，未讨论 5 倍开销的取舍。
- `[我的]` 尺度不变性来自 Fig 1 的 loss-尺度曲线观察，是经验事实而非推导——曲线在 4 个模型上趋势相近，但没有解释为什么模型对缩放不敏感。
- `[我的]` m1=5 与缩放底数 1/2 均未扫。副本越多梯度越稳，但开销线性涨，拐点在哪没给。
- `[我的]` NI 的前瞻步长直接复用 `α·μ`，未单独调；前瞻太远会跳过极小值，论文没有对应实验。
- `[我的]` Table 1 分成 (a)(b)(c) 三组按基线组织，跨组数字不能直接比；误读会把不同基线的提升混成一个结论。
- `[我的]` 白盒列接近 100%，信息全在黑盒列，但正文用「一致提升」概括，掩盖了不同模型对的差异（ViT 类未纳入评测）。

## 待核

- 种子与重复次数：未报告，均为单次运行。
- 计算开销：5 个尺度副本的耗时与显存未与基线并列给出。
- Fig 1 的「平均 loss 随尺度变化」是否在对抗样本上成立，原文只在干净样本上画。
- `[待核]` 多模型设定（Table 2）与单模型设定（Table 1）的提升幅度不同，原文未解释差异来源。

## 覆盖

本文 9 节、13 张图表，覆盖第 1–12 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 4 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 9 页）、[Acknowledge](acknowledge.md)（第 10 页）、[Reference](reference.md)（第 10 页）、[Appendix](appendix.md)（第 12 页）。
图表：[assets/index.md](assets/index.md)（13 个文件）。
