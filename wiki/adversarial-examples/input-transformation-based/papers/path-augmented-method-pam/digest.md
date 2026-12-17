---
type: Digest
title: 速览 · Path-Augmented Method (PAM)
description: PAM 的主张、设定、关键数字、局限与待核；作者声称与我的判断分开。
status: draft
coverage: partial
paper_title: Improving the Transferability of Adversarial Samples by Path-Augmented Method
generated:
  by: workbuddy/agent
  at: 2026-12-17T09:49:27+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2303.15735v1
  title: arXiv:2303.15735v1
stale_after: 2027-06-15T00:00:00+08:00
---

# 速览：Improving the Transferability of Adversarial Samples by Path-Augmented Method

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet、ε=16、T=10 的迁移设定下，PAM（27 条候选增强路径贪心取 top-n=8 + 语义预测器约束路径长度）在 24 个黑盒单元上的平均攻击成功率比最强基线 Admix 高 **4.88 点**（65.71 vs 60.83）；与 DIM+TIM 组合后比 Admix-DT 高 **7.13 点**。作者摘要报「over 4.8%」与前者吻合，引言另报「over 3.7%」与「about 7.2%」，口径见待核。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | Inc-v3 / Inc-v4 / IncRes-v2 / Res-v2（逐一作源） | [Experiment](experiment.md) §4.1，PDF 第 6 页 |
| 评测模型 | 4 个未防御（上四）+ Inc-v3ens3 / Inc-v3ens4 / IncRes-v2adv + 6 个高级防御（HGD/R&P/NIPS-r3/FD/ComDefend/RS） | [Experiment](experiment.md) §4.1，第 6 页 |
| 数据集 | ILSVRC 2012 val 随机 1000 张（测试），另 1000 张开发集（训 SP + 排路径） | [Experiment](experiment.md) §4.1，第 6 页 |
| ε / 步数 / 步长 | ε=16（0–255 尺度，文中未写 /255）、T=10、步长 α=1.6、μ=1.0（MI） | [Experiment](experiment.md) §4.1，第 6 页 |
| 基线 | MI-FGSM、SIM、VMI、Admix；DT 变体 = 各方法 + DIM + TIM | [Experiment](experiment.md) §4.1，第 6 页 |
| 计算预算是否对齐 | `[作者]` 称同复杂度：PAM n=8×m=4=32 次梯度/迭代；SIM 改 32 尺度副本、Admix 改 8 副本。`[我的]` SIM 32 对齐，Admix 8 与 PAM 32 数字不等，是否真同预算需按各自 m1×m2 复核 | [Experiment](experiment.md) §4.1，第 6 页 |

## 方法

只写改变梯度估计的机制：

- **多条增强路径**：把 SIM/Admix 的「目标图→原点」单条线性路径，推广到从目标图到 27 条纯色基线（RGB 每通道取 −1/0/1，3³=27）的路径，每张增强图 = 2^(-i)·x_adv + (1−2^(-i))·r_j·x'_j。→ [Method](method.md) §3.3.1，第 4–5 页
- **贪心选路径**：27 条候选在开发集上逐条测迁移率排名，取 top-n（默认 n=8），把各路径增强图的梯度直接求和。→ [Method](method.md) §3.3.1，第 5 页
- **语义预测器 SP**：轻量 5 层网络（2 Conv + 2 AvgPool + 1 FC+Sigmoid），对每条路径输出语义比例 r_j∈[0,1] 乘在基线上以截短路径，避免增强出与目标语义不一致的图。→ [Method](method.md) §3.3.2，第 5 页
- **统一形式**：SIM（单条到原点、r=1）与 Admix（起点换混合图、单条到原点）是 PAM 的特例。→ [Method](method.md) §3.3.3，第 5–6 页

## 结果

| 声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` Table1 全 24 黑盒单元均值，PAM vs 最强基线 Admix | 65.71 vs 60.83，+4.88 | [Experiment](experiment.md) Table 1，第 7 页 | 单次、未报种子 | 与 Admix/SIM/VMI 同 ε=16,T=10、称同预算 |
| `[作者]` 对 VMI 提升 >10%、对 Admix 约 4.8% | VMI 52.68（+13.03）、Admix 60.83（+4.88） | [Experiment](experiment.md) §4.2，第 6–7 页 | 单次 | 同上；>10% 对 VMI 成立（+13.03） |
| `[作者]` 组合 DT 后超过 SOTA 约 7.2% | PAM-DT 84.38 vs Admix-DT 77.25，+7.13 | [Experiment](experiment.md) Table 2，第 7 页 | 单次 | 同 DT 扩展，称同预算 |
| `[作者]` 对抗训练/高级防御仍有效 | 3 个对抗训练目标均值 48.18（Admix 41.43）；6 个高级防御均值 47.25（Admix 42.18） | [Experiment](experiment.md) Table 1/3，第 7–8 页 | 单次 | 防御模型均未报 clean accuracy（见局限） |
| `[作者]` 消融：paths 与 SP 各自贡献 | SIM 44.95 → +paths 54.50 → +SP(PAM) 56.12；SP 单独 +0.9，paths 单独 +9.55 | [Conclusion](conclusion.md) Table 4（语义属消融），第 8 页 | 单次、4 模型 | 同为 Inc-v3 源、无 DT |

## 局限

- `[作者]` 增强路径从连续图像空间里选 27 条代表，只能近似；更细分通道路径数按立方增长。
- `[作者]` 路径数 n 增大提升迁移率但计算成本同步上升，取 n=8 折中（Fig.2）。
- `[我的]` 无种子数、无重复次数、无方差——所有百分比为单次结果，4.88 / 7.13 点的领先小于常见随机增强波动，不足以判显著（违 R2.1）。
- `[我的]` 只在 ImageNet 内迁移、且测试与开发同为 ILSVRC val 的 1000+1000 张子集，测不出跨数据集影响（违领域 R2）。
- `[我的]` SP 需用额外 1000 张开发集、Adam 15 epoch 预训练，27 条路径排名也要在开发集上逐条跑攻击——不是免训练插件，部署成本与复现门槛高于 SIM/Admix；论文未把这笔开销计入预算对齐。
- `[我的]` 防御评测未给任何防御模型的 clean accuracy，攻击成功率变化无法排除是防御本身降精度造成（违领域 R2.1）。
- `[我的]` ε=16 未写分母（/255 还是 0–1 尺度），与同库其它按 16/255 记录的论文不可直接横比（违领域 R3）。
- `[我的]` Table 1/2 把白盒对角（近 100%）与黑盒混排统计；本文复算按「排除 4 个白盒对角后的 24 黑盒单元」重算，作者正文的多处「average」未明示是否同样排除。

## 待核

- 摘要「over 4.8%」、引言「over 3.7%」、贡献点「over 3.7%」、组合「about 7.2%」四个口径不一致。复算：4.8%≈全 24 黑盒 PAM−Admix（4.88）；7.2%≈Table2 PAM-DT−Admix-DT（7.13）；**3.7% 无法从任何自然口径复现**（全 28 含白盒对 Admix 为 4.21、逐单元对最佳基线为 4.78）——需作者澄清分母与基线。
- 计算预算是否真对齐：Admix 用 8 副本而 PAM 用 32 次梯度，文中「same computation complexity」的折算方式未写；m1/m2 具体取值未报。
- 27 条候选路径的排名表、SP 的结构细节与超参（核大小 5×5、池化 stride 4、lr 1e-4、15 epoch 已报，但输入/输出通道数、batch size 未报）不足以复现 SP。
- 开发集与测试集是否为同一批 1000 张的子采样、有无重叠，未说明；若重叠，SP 与路径排名可能用到测试信息。
- Table 4 与 Figure 3（消融证据）在 PDF 双栏排版中落入 `conclusion.md` 原文块（结论文字之间），中文译本按语义归入实验章节；此为机器按页切分的产物，原文块不手改。
- white-box 对角在 Table 1 里 PAM 多为 100.0，个别非对角（如 IncRes-v2 源 IncRes-v2 99.6、Res-v2→IncRes-v2 76.9）细节以归档 PDF 为准。

## 覆盖

本文 9 节、5 张图表，覆盖 第 1–11 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 3 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 6 页）、[Acknowledge](acknowledge.md)（第 8 页）、[Conclusion](conclusion.md)（第 8 页）、[Reference](reference.md)（第 9 页）、[Appendix](appendix.md)（第 11 页）。
图表：[assets/index.md](assets/index.md)（5 个文件：Fig1 概念图、Fig2 n-曲线、Fig3 三张可视化）。
