---
type: Digest
title: 速览：Boosting the Local Invariance for Better Adversarial Transferability
description: LI-Boost 作为通用插件对五类迁移攻击的提升幅度、N=30 采样带来的算力代价，以及作者用等算力对照排除「多算梯度」解释的效果与边界。
status: draft
coverage: partial
paper_title: Boosting the Local Invariance for Better Adversarial Transferability
generated:
  by: workbuddy/agent
  at: 2026-12-03T20:40:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-01T00:00:00+08:00
---

# 速览：Boosting the Local Invariance for Better Adversarial Transferability

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 5000 张、ε=16/255、T=10、RN-50 作代理的设定下，LI-Boost 作为插件把四类梯度基线的平均 ASR 拉高 **4.7–12.2 点**（MI +9.7、VMI +11.9、PGN +4.7、MUMODIG +12.2），代价是每步 30 次梯度采样；作者用 300 次等算力对照说明提升来自目标本身而非多算的梯度。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | RN-50 为主；VDC、FPR 用 ViT；其余代理见补充材料 | §IV-A |
| 评测模型 | 5 CNN（RN-50/Inc-v3/MN-v3/DN-121/FSNet）+ 4 ViT（ViT/PiT/Visformer/Swin）+ 3 对抗训练（Inc-v3ens3/4、IncRes-v2ens）+ 6 防御（AT/HGD/RS/NRP/DiffPure/MIMIR），共 18 个 | Table II–VI |
| 数据集 | ImageNet 验证集 5000 张、1000 类；captioning 任务取其中 1000 张 | §IV-A |
| ε / 步数 / 步长 | 16/255、T=10、α=ε/T=1.6/255、µ=1.0 | §IV-A |
| 基线 | 五类共 20 个：MI/VMI/PGN/MUMODIG、DIM/Admix/SIA/BSR/SID、SGM/Linbp/BPA/VDC/FPR、ILA/FIA/ILPD/BFA、ensemble | Table II–VI |
| 计算预算是否对齐 | **主表不对齐**：LI-Boost 每步 N=30，T=10 → 300 次 BP，基线 10 次；另有独立的等算力对照（§IV-K） | Tab. I、Fig. 9 |

`[我的]` 主表提升里含约 30 倍梯度量，按本方向 R2.1 不能直接归因于方法。这篇与同方向的 SID 差别在于它**自己做了等算力对照**，见下面「结果」最后两行。

## 方法

- 局部不变性定义 I(x,δ,k)：把扰动 δ 平移 (i,j) 后仍骗过代理模型的比例，k 为最大平移像素 —— [Method](method.md)
- 目标先写成 min-max（Eq.4，最坏平移情形），随即自行放弃：连续平移空间不可优化、单最坏点泛化差 —— [Method](method.md)
- 松弛为期望损失（Eq.6），再用 Monte Carlo 采样估计梯度（Eq.7）：每步随机抽 N 个平移求平均 —— [Method](method.md)
- 采样分布用**对数分布**，小位移权重高于大位移；k=6、N=30 由 Fig. 8 消融定 —— [Method](method.md)、[Experiment](experiment.md)
- 更新骨架不变：仍是 momentum（µ=1.0）+ sign + α=ε/T，所以它是插件而非新求解器（算法 1） —— [Method](method.md)

`[我的]` 标题写「Boosting the Local Invariance」，实际优化的是**平移后的期望损失**，局部不变性只是解释它为何有效的中间量。这是两件事：不变性是可测指标，期望损失是优化目标，二者在 Fig. 11 被绑成因果，但只给了相关性。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| MI-FGSM 平均提升 | +9.7%（作者口径） | §IV-B | 单次，未报种子 | 主表不同预算 |
| VMI / PGN / MUMODIG | +11.9 / +4.7 / +12.2 | §IV-B | 单次 | 主表不同预算 |
| SGM 逐模型提升区间最大 | +14.1~24.2% | §IV-D | 单次 | 主表不同预算 |
| SID → LI-Boost-SID | 75.0 → 83.2（Avg 列） | Table III | 单次 | 主表不同预算 |
| 等算力对照 | MI 300 iter 在 Inc-v3 反降到 30.4（原 34.5），LI-Boost-MI 更高 | Fig. 9、§IV-K | 单次 | **同 300 次 BP** |
| 扰动预算 4/255–14/255 | 每个预算均领先；8/255 时相当于 MI 的 10/255 | Fig. 10、§IV-L | 单次 | 逐预算对齐 |

`[我的]` 等算力那组是全文最硬的证据：它把「提升是否来自多算梯度」这个最常见的质疑直接排掉了（MI 加到 300 次迭代反而下降，是过拟合而非算力不足）。但它只对比 MI——基线里最弱的一个。PGN、BPA、SID 在 300 次预算下会被拉到什么水平，原文没给。

## 局限

- `[作者]` 只承认一条：N 次采样带来的计算开销。未来工作写「自适应超参」。
- `[我的]` min-max 被松弛成期望后，最坏情形保证没有了，剩下「期望有效 → 迁移更好」的经验相关性，而这条相关性只由一张图（Fig. 11 局部不变性 vs ASR）支撑。
- `[我的]` 等算力只对比 MI。赢最弱基线不能推出「胜过 PGN/BPA/SID 的同预算版本」。
- `[我的]` 300 次迭代的 MI 用 α=ε/T，T 变 300 则步长缩到 1/30。攻击变弱可能来自步长而非过拟合，原文把两者合在一个解释里。
- `[我的]` k=6、N=30、对数分布三个超参各自有消融，组合最优性与交互未报告；换数据集或 ε 是否仍取这组值未知。
- `[我的]` 商业 API（百度/阿里/腾讯）与 12 个闭源 VLM 无法复现，闭源模型会静默更新，这类数字随时间失效。

## 待核

- **表格跨页错位**：Table II 与 Table III 的逐模型明细没有落在 [Experiment](experiment.md)，而是被切到 [Method](method.md) 末尾（`method.md` 第 271 行起）。引用具体数值时按「TABLE II」「TABLE III」全文搜，或回 PDF 第 5–6 页。
- 平均提升口径：作者写 +9.7 / +11.9 / +4.7 / +12.2，Table II 的 Avg 列相减得 +9.4 / +11.2 / +4.6 / +11.7。差 0.3–0.7，未说明是按 18 个还是 9 个模型平均。
- 种子数与重复次数：全文未见，5000 张图上的一次运行。
- 等算力组里 MI(300) 的步长是否仍按 α=ε/T 取 1/300，原文只说「300 iterations」，未见步长说明。若步长未调，说「同算力」可以，说「同调参」不行。
- 图表附件：`assets/` 的 94 个文件全是嵌入位图，page-19 有 48 个、page-20 有 24 个碎片，条目数不等于论文图表数。引用某张图按页码回 PDF 找，不要靠附件索引。

## 覆盖

本文 8 节、94 张图表，覆盖第 1–20 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 12 页）、[Reference](reference.md)（第 12 页）、[Appendix](appendix.md)（第 16 页）。
图表：[assets/index.md](assets/index.md)（94 个文件，均为嵌入位图）。
