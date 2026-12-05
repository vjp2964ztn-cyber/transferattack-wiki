---
type: Digest
title: 速览：Disrupting Semantic and Abstract Features for Better Adversarial Transferability
description: SAFER 用 BlockMix 加频谱 Self-Mix 估权重矩阵，在 N=30 同预算下对 NAA 的领先幅度、两表基线数字不一致与平均口径待核。
status: draft
coverage: partial
paper_title: Disrupting Semantic and Abstract Features for Better Adversarial Transferability
generated:
  by: workbuddy/agent
  at: 2026-12-03T22:16:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-01T00:00:00+08:00
---

# 速览：Disrupting Semantic and Abstract Features for Better Adversarial Transferability

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 1000 张、ε=16、T=10、Inc-v3 单代理下，SAFER 先 BlockMix 再对频谱 Self-Mix，用这 30 个变换副本估 FIA 式权重矩阵，7 个黑箱平均比 NAA 高 3.1%（`[作者]`，我按 Table 1 相减得 3.4%），白箱从 100.0 降到 97.8。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | Inc-v3 主表；Inc-v4 / Res-152 / VGG-16 见附录 | §4.1、Table 1、Table 6 |
| 评测模型 | 4 个常规 CNN + 3 个对抗训练集成；5 个 ViT；8 种防御 | Table 1–3 |
| 数据集 | ImageNet 兼容集 1000 张，299×299×3 | §4.1 |
| ε / 步数 / 步长 | 16、T=10、α=1.6、decay μ=1.0 | §4.1 |
| 基线 | 统一 MIM 作 backbone，叠 FIA / RPA / NAA | §4.1 |
| 计算预算是否对齐 | 对齐：feature-level 方法一律 N=30 | §4.1 |

`[我的]` 这次算力是干净的，不像 SID 那样混着 20 倍查询差。代价在单次变换的开销：SAFER 每轮要 BlockMix 加 Self-Mix 加一次反传，FIA 只做一次 dropout，N 相同但单步成本更高，论文未折算成实际耗时。

## 方法

- BlockMix：切成 5×5 块，以 1−p 的概率把块换成异类图像的块，破坏语义 —— [Method](method.md)
- Self-Mix：DCT 后随机旋转 β∈[−π/4,π/4]，与原谱相加再 IDCT，`D⁻¹[D(x)+μ·R(D(x),β)]` —— [Method](method.md)
- 权重矩阵：对 N=30 个变换副本求 f_k 梯度平均、L2 归一化，取 k=Mix5b（沿用 FIA）—— [Method](method.md)
- 目标与更新：`L=Σ(Δ⊙f_k(x_adv))`，仍用 MIM 更新 —— [Method](method.md)
- 超参：p=0.9、μ=0.4、β 每步重采样 —— §4.1、Fig. 5

`[我的]` 真正的新东西只有权重矩阵怎么估，优化器、目标形式、层选择全部照搬 FIA。论文自己写「use the same strategy as FIA」，所以收益归因只能落在变换上。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| 超 NAA（7 黑箱平均，Inc-v3） | +3.1%（我算 3.4%） | Table 1、§4.2 | 单次，未报种子 | 同 N=30 |
| 五个 ViT 上最低值 | 43.8%，超最佳基线 2.6–5.9% | Table 2 | 单次 | 同 N=30 |
| 八种防御上全面超 RPA/NAA | JPEG 76.4、Bit-Red 49.7、HGD 24.1 | Table 3 | 单次 | 同 N=30 |
| 消融：只加 BlockMix | 黑箱平均 +16.3% | Table 5、§4.3 | 单次 | 口径待核 |
| 消融：只加 Self-Mix | 黑箱平均 +32.6% | Table 5、§4.3 | 单次 | 口径待核 |
| 与 DIM / Admix / SSA 组合 | +3.9% / +3.0% / +2.8% | Fig. 3 | 单次 | 组合方式不同 |
| 对 SSA 的领先 | +11.1% | 附录 B | 单次 | 无对应表，数值只在图里 |

## 局限

- `[作者]` 承认 feature-level 攻击会略降白箱：MIM 100.0、SAFER 97.8，换取黑箱大幅提升。
- `[作者]` 正文无局限节，结论只讲 superior transferability。
- `[我的]` 层选择 k=Mix5b 直接沿用 FIA，Fig. 6 只给层深曲线，没有「同层、换方法」的交叉对照。按方向 R2 第 2 条，特征目标与代理本就耦合，这里的公平性靠所有基线用同一层撑着，而不是靠对照证明。
- `[我的]` 单独 BlockMix 到 77.5、单独 Self-Mix 到 70.9（VGG-16），合并 77.5，不是两项收益相加。说明两者作用在同一处，即权重矩阵，而不是互补。论文把这解释成「平衡」，但没有给出破坏比例的直接度量。
- `[我的]` 单数据集、单 ε、单 T，β 与 μ 的最优值只在 Inc-v3 上调过，换代理模型或 ViT 是否仍最优未测。

## 待核

- 平均口径：7 个黑箱 (463.1−439.3)/7=3.4，论文写 3.1，差 0.3。
- **两表基线打架**：Table 1 的 MIM 是 VGG-16 39.6 / Inc-v4 42.4 / Res-152 33.0，Table 5 的同一行是 38.9 / 41.8 / 32.6。论文未说明是否重跑。
- 消融的 +16.3% 与 +32.6% 对不上我按 7 黑箱算的 +21.5% 与 +33.8%，分母是哪些模型不明。
- 附录 B 的「对 SSA +11.1%」找不到对应表格，SSA 单独数字只存在于 Fig. 3 的柱子里。
- 种子数与重复次数：全文未报，所有表应为单次运行。
- Table 8 与 EMI/GMI/VMI 组合的平均提升写在正文，逐模型差值需自行相减。

## 覆盖

本文 8 节、34 张图表，覆盖第 1–14 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 9 页）、[Reference](reference.md)（第 9 页）、[Appendix](appendix.md)（第 11 页）。
图表：[assets/index.md](assets/index.md)（34 个文件）。
