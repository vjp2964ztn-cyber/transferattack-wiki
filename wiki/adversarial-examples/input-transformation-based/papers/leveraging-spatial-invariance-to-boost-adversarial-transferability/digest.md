---
type: Digest
title: 速览：Leveraging Spatial Invariance to Boost Adversarial Transferability
description: SID 在统一 MI-FGSM 基线下对 SIA/BSR 的领先幅度、N=20 带来的预算不对等，以及单次结果的可信边界。
status: draft
coverage: partial
paper_title: Leveraging Spatial Invariance to Boost Adversarial Transferability
generated:
  by: workbuddy/agent
  at: 2026-12-03T20:12:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-01T00:00:00+08:00
---

# 速览：Leveraging Spatial Invariance to Boost Adversarial Transferability

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 1000 张、T=10、ε=16/255 的统一 MI-FGSM 基线下，SID 相对同为 N=20 的 SIA 平均高 3.5%、相对 BSR 高 4.0%；在三个对抗训练模型上对 SIA 的优势扩大到 16.8%。`[作者]` 据此主张空间不变性的多样性比单一变换更有效。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | IncV3、IncV4、IncResV2、Res50，分别作代理 | §4.1 |
| 评测模型 | 6 个常规模型（含 ViT-B）+ 3 个对抗训练集成（IncV3ens3/4、IncResV2ens） | Table 1 |
| 数据集 | ImageNet 兼容集 1000 张 | §4.1 |
| ε / 步数 / 步长 | 16/255、T=10、α=ε/T=1.6/255、μ=1 | §4.1 |
| 基线 | 全部方法统一叠在 MI-FGSM 上，无变换 MI-FGSM 即基线 | §4.1 |
| 计算预算是否对齐 | 部分对齐：SID/SSA/SIA/BSR 都是 N=20；DIM（p=0.5）、TIM（7×7）未设 N，按默认 1 次 | §4.1 |

`[我的]` 最后一行意味着：SID 对 DIM、TIM 的领先里混着约 20 倍的梯度查询量，按本方向 R2.1 属算力不对等。真正同预算可比的是 SID 对 SSA、SIA、BSR。

## 方法

- 多尺度下采样：缩放比例随迭代递减 `1−β·n/N`，β=0.1 —— [Method](method.md)
- 随机位置扰动：pad 后水平翻转再随机裁剪，位置每步重采样 —— [Method](method.md)
- 局部块融合：切 k=2 块，线性与频域两种融合，概率 p=0.5、线性权重 ω=0.5 —— [Method](method.md)
- 每步对 N=20 个变换副本求梯度平均，再走 MI-FGSM 更新 —— [Method](method.md)

`[我的]` 四种变换同时施加，不单独消融，收益无法归给其中任一项。这是它和 SSA/SIA 的结构差异：那两个把单一变换做到极致。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| SID 优于 SIA（常规模型平均） | +3.5% | Table 1、§4.2 | 单次，未报种子 | 同 N=20 |
| SID 优于 BSR（常规模型平均） | +4.0% | Table 1、§4.2 | 单次，未报种子 | 同 N=20 |
| SID 优于 SIA（对抗训练模型） | +16.8% | §4.2 | 单次，未报种子 | 同 N=20，但只有 3 个同族集成 |
| ViT-B、IncV3 代理 | SID 58.1 / SIA 46.4 / BSR 47.0 | Table 1 | 单次 | 同 N=20 |
| 组合后平均 ASR | SID-SI-TIM 89.2 / SIA-TI-DIM 82.9 | Table 2 | 单次 | 组合方式不同，非单变量对比 |

## 局限

- `[作者]` 正文未单列局限节。结论把「对抗训练模型上的大幅领先」当主要卖点，未讨论它依赖什么。
- `[我的]` 幅度与口径不匹配：3.5%、4.0% 是 1000 张图上的点估计，没有方差，按本方向 R2.2 不足以称稳健，摘要却写成「显著提升」。
- `[我的]` 对抗训练模型只有 IncV3ens3/4 与 IncResV2ens，三者同族同训练流程，+16.8% 分不清是「对对抗训练通用有效」还是「对这类集成有效」。
- `[我的]` 四种变换捆绑施加，缺单项消融。若只有频域融合起作用，多尺度与位置扰动的 20 倍查询就是纯成本。
- `[我的]` 下采样比例随迭代递减，把「尺度覆盖」和「后期精细调整」耦进一个公式，判断不了收益来自哪一半。

## 待核

- 种子数与重复次数：全文未报，Table 1 应为单次运行。
- 计算开销：N=20 的耗时与显存未与其他方法并列给出。
- 与 BSR 在 ViT-B 上的悬殊差距（58.4 对 34.7，IncV4 代理）原文未做分析。
- §4.2 只给平均提升，逐模型差值需从 Table 1 自行相减，原文无差值表。

## 覆盖

本文 8 节、14 张图表，覆盖第 1–10 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 8 页）、[Acknowledge](acknowledge.md)（第 9 页）、[Reference](reference.md)（第 9 页）。
图表：[assets/index.md](assets/index.md)（14 个文件）。
