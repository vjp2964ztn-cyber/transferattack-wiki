---
type: Digest
title: 速览：Boost Adversarial Transferability by Uniform Scale and Mix Mask Method
description: Boost Adversarial Transferability by Uniform Scale and Mix Mask Method 的主张、设定、关键数字与可信边界。翻章节页之前先读这一页。
status: draft
coverage: partial
paper_title: Boost Adversarial Transferability by Uniform Scale and Mix Mask Method
generated:
  by: workbuddy/agent
  at: 2026-12-17T09:24:58+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-15T00:00:00+08:00
---

# 速览：Boost Adversarial Transferability by Uniform Scale and Mix Mask Method

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ε=16、T=10、单模型 Inc-v3 代理、1000 张 ImageNet 验证图的迁移设定下，US-MM 的黑盒迁移成功率均值（93.48%）比最强基线 Admix（86.47%）高 7.01 点；若逐个黑盒单元各取最佳基线，平均只高 5.56 点。→ [Experiment](experiment.md)

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 单个模型，六个源各跑一轮（Inc-v3 / VGG16 / Res50 / Dense121 / Inc-v4 / IncRes-v2） | [Experiment §5.1](experiment.md)，PDF 第 6 页 |
| 评测模型 | 同上五个（每张表排除源模型自身的白盒列） | [Table 1](experiment.md)，PDF 第 7 页 |
| 数据集 | ILSVRC 2012 验证集 1000 张，取自 Lin et al. 的设定 | [Experiment §5.1](experiment.md)，PDF 第 6 页 |
| ε / 步数 / 步长 | ε=16（原文未写 /255，按上下文为像素和）、T=10、α=ε/T=1.6、MI 动量 μ=1.0 | [Algorithm 1](method.md)、[§5.1](experiment.md) |
| 基线 | DIM、TIM、SIM、SIT、Admix，全部套 MI-FGSM；US 与 MM 也各自嵌进 MI-FGSM | [§5.1](experiment.md)，PDF 第 6 页 |
| 计算预算是否对齐 | 部分对齐：US-MM 用 m_us=5、m_mix=3（15 次变换/迭代）对齐 Admix（m1·m2=5·3）与 SIT（s=3,N=15）；SIM 基线 m=5 即 5 次变换，未对齐 | [§5.1 / §5.3](experiment.md) |

## 方法

- `[作者]` Uniform Scale（US）用 `[L, H]` 区间等距采样尺度副本 `U_i=(L + i·(H−L)/(m_us−1))·x`，替代 SIM 的指数衰减 `x/2^i`，避免 i 增大时副本趋近黑图、平均梯度偏向 `g_L`。默认 L=0.1、H=0.75。→ [Method §4.2](method.md)（式 6–7，PDF 第 4 页）
- `[作者]` Mix Mask（MM）不再线性相加 `x̃=γ(x+ηx′)`，而是从异类图构造掩码 `M_mix=(1−r)·1+2r·x′`（元素落在 `[1−r,1+r]`），再逐元素乘回源图 `x_m=M_mix⊙x`，使每个像素获得围绕原值的对称双向扰动，且幅度随源图像素值缩放。默认 r=0.5。→ [Method §4.3](method.md)（式 8–9，PDF 第 5 页）
- `[作者]` 两者可拆分复用：US 能在任何用 SIM 的位置替换，MM 能嵌进其它迁移攻击（文中演示 SIM-MM）。→ [Method §4.4](method.md)
- `[我的]` 真正改变更新方向的机制有二：US 改变尺度副本的**采样分布**（均匀 vs 指数），MM 把混合从**加法改成乘法并引入负向**；二者都作用在每次迭代前向的输入上，符合 input-transformation-based 归属。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 比最佳基线平均高 7%（贡献点写 7.3%） | US-MM 黑盒均值 93.48% − Admix 86.47% = 7.01 点 | [Table 1](experiment.md)，PDF 第 7 页 | 单次，未报种子/方差 | 30 个黑盒单元对同一 Admix 口径，预算对齐 |
| `[我的]` 逐单元对各自最佳基线的提升 | 平均 5.56 点（30 个黑盒单元，范围 0.2–11.5） | [Table 1](experiment.md) 复算 | 单次 | 每个单元的最佳基线不同（多为 SIT/Admix） |
| `[作者]` US-MM 在几乎所有情形最佳 | 复算 30/30 黑盒单元均为最佳 | [Table 1](experiment.md) | 单次 | 白盒对角 6 个单元有 3 个并非 100%（Admix/SIT/DIM 源），作者说的「两个例外」指 W 白盒外的个别列，需对照原文 |
| `[作者]` m 增大时 USM 仍升、SIM 下降 | 见 Figure 6 | [fig-usm-vs-sim](assets/fig-usm-vs-sim.png)，PDF 第 8 页 | 单次曲线，无误差条 | 同为 5 个目标均值，m 是唯一变量 |
| `[作者]` MM 优于 Admix | SIM-MM 五个目标均高于 Admix | [fig-simm-vs-admix](assets/fig-simm-vs-admix.png)，PDF 第 8 页 | 单次柱状图 | m=5、m_mix=3 对齐 Admix 的 m1·m2 |

## 局限

- `[作者]` 未在正文明确列出局限；结论只把未来工作指向「从模型空间、样本空间、特征空间做理论分析」。→ [Conclusion](conclusion.md)
- `[我的]` 全部实验只在 ILSVRC 2012 验证集内做（ImageNet 训练、ImageNet 评测），按领域 R2 不构成跨数据集迁移证据。
- `[我的]` 六个目标模型与代理同属 ImageNet 预训练、跨架构（Inception/VGG/ResNet/DenseNet），跨架构成立但同源性存疑，无法排除训练配方相似带来的同源相似度。
- `[我的]` 未给任何随机种子数或方差；MM 依赖随机采样异类图，单次增益可能落在噪声内——直接违反方向 R2.2。
- `[我的]` 「7% / 7.3%」与逐单元最佳基线的 5.56% 口径不一致，文章未说明 7.3% 如何算得；7% 恰好等于对固定 Admix 的黑盒均值差，属选择性参照。
- `[我的]` 消融只在单一源模型 Inc-v3 上做（§5.2 明说），超参 L=0.1/H=0.75/r=0.5 未必对其它源最优。
- `[我的]` 配置为 15 次变换/迭代却未把 T 折算到与单次查询方法可比；与 SIM（5 次）对比时算力不对等，和 Admix/SIT 才对齐。
- `[我的]` 只报 untargeted 攻击成功率，无 targeted、无防御模型、无 clean accuracy。
- `[我的]` 白盒成功率与黑盒迁移率混排在同一张 Table 1（用 * 标白盒），违反领域 R2.3 的分报要求，读者易把 100% 白盒读成迁移率。

## 待核

- `[待核]` 「average improvement of 7.3%」（贡献点，PDF 第 2 页）的确切算法：按 Table 1 复算，对 Admix 黑盒均值差为 7.01 点，逐单元最佳基线差为 5.56 点，均非 7.3。
- `[待核]` ε=16 是否指 16/255：原文写「set the maximum perturbation ϵ to 16」未给分母，需对照代码或 Lin et al. 设定确认。
- `[待核]` Figure 4/5 消融曲线只有线条无误差条，是否为单次运行未说明。
- `[待核]` 作者写「H=0.75 is a good choice when L=0.05」（§5.2.1 末），但前文定 L=0.1；L=0.05 疑为笔误，与主设定 L=0.1 不符。
- `[待核]` Figure 5 上界 H 消融曲线彼此接近，作者称 H 影响不大但 H=1 偏低，未给选择 H=0.75 的统计依据。
- `[待核]` 随机种子数、重复次数、是否多种子取平均——全文未提。
- `[待核]` 「two cases where it does not have the highest attack success rate」（§5.3）与复算 30/30 黑盒单元 US-MM 全为最佳表面矛盾，需确认作者指的是否为白盒列或含对角全 36 单元。

## 覆盖

本文 7 节、32 个图表（26 张 PDF 嵌入图 + 6 张矢量图裁切：fig-sim-scale-m、fig-usm-lower-bound、fig-usm-upper-bound、fig-usm-vs-sim、fig-mix-range、fig-simm-vs-admix），覆盖第 1–10 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 4 页）、[Experiment](experiment.md)（第 6 页）、[Conclusion](conclusion.md)（第 8 页）、[Reference](reference.md)（第 9 页）。
图表：[assets/index.md](assets/index.md)（32 个文件）。
