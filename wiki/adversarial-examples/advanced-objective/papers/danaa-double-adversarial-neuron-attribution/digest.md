---
type: Digest
title: '速览：DANAA: Towards transferable attacks with double adversarial neuron attribution'
description: DANAA 用带高斯噪声的非线性梯度路径替代 NAA 的线性路径来归因中间层神经元，把归因当损失；对抗训练模型上比 NAA 高 8–9 点，正常模型上 3–6 点。归因路径步数 τ 未报告，算力无法核对。
status: draft
coverage: partial
paper_title: 'DANAA: Towards transferable attacks with double adversarial neuron attribution'
generated:
  by: workbuddy/agent
  at: 2026-12-06T15:21:48+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-04T00:00:00+08:00
---

# 速览：DANAA: Towards transferable attacks with double adversarial neuron attribution

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ILSVRC 2012 验证集随机 1000 张（MRS）、ε=16（0–255 尺度，即 16/255）、T=15、步长 1.07、lr=0.0025、高斯噪声 σ=0.25、μ=1 的无目标设定下，DANAA 用 Inc-v3 作代理对对抗训练模型 Inc-v3-adv / IncRes-v2-adv / Inc-v3-adv-3 / Inc-v3-adv-4 的迁移率为 64.4 / 68.4 / 55.4 / 56.5%，比 NAA 的 56.2 / 59.4 / 49.5 / 50.4% 高 **+8.2 / +9.0 / +5.9 / +6.1 点**；正常模型上 Inc-v4 / IncRes-v2 / Res152-v2 为 86.8 / 84.8 / 80.3%，比 NAA 高 +3.8 / +4.2 / +5.6 点。`[作者]` 把收益归因于「用非线性梯度路径做神经元归因，得到更准确的特征重要性估计」。`[我的]` 对抗训练列 +8–9 点远超 [sample-size-noise](../../../thoughts/notes/sample-size-noise.md) 的 ±3 点噪声带，是本库收录的归因类论文里最扎实的一组；但**归因路径步数 τ 在实验参数节完全没报**，而 Algorithm 1 明确要这一步，算力口径因此无法核对。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 四个正常模型：Inc-v3、Inc-v4、IncRes-v2、Res152-v2；代码中另有对抗训练代理 | [§4.2，PDF 第 8 页](experiment.md) |
| 评测模型 | 上述四个 + 对抗训练 Inc-v3-adv、IncRes-v2-adv + 三个集成 Inc-v3-adv-3/4、IncRes-v2-adv-3，共 9 列 | [§4.2，PDF 第 8 页](experiment.md)；[Table 1，PDF 第 10 页](experiment.md) |
| 数据集 | ILSVRC 2012 验证集随机 1000 张（不同类），沿用 NAA 的多重随机采样（MRS）数据集 | [§4.1，PDF 第 7 页](experiment.md) |
| ε / T / 步长 | 原文 ε=16、迭代 15、步长 1.07（0–255 尺度，按本库口径即 **ε=16/255、T=15、α=1.07/255**）；作者称 15×1.07≈16 | [§4.5，PDF 第 8 页](experiment.md) |
| 基线 | MIM、NRDM、FDA、FIA、NAA；组合实验加 DIM+PIM（后缀 -PD），共 12 个方法列 | [§4.4，PDF 第 8 页](experiment.md) |
| 计算预算是否对齐 | **无法核对**。§4.5 报了 lr、σ、T、ε、batch、μ，但 Algorithm 1 需要的归因路径步数 τ（`for t=0←τ`）**完全未报**。DANAA 的非线性归因是多一步的额外前向+反传，若不报 τ 就无法判断它是否与 NAA 的积分步数对齐 | [Algorithm 1，PDF 第 6 页](method.md)；[§4.5，PDF 第 8 页](experiment.md) |
| 方法特有参数 | lr=0.0025（消融扫 0.25 / 0.025 / 0.0025 / 0.00025）；高斯噪声 σ=0.25（消融扫 0.2–0.4）；batch=10；μ=1；DIM p=0.7、PIM 放大 2.5 / kernel 3 | [§4.5、§4.7，PDF 第 8–9 页](experiment.md) |
| 目标层 | **与 NAA 完全相同**：Inc-v3 `Mixed_5b/concat`、Inc-v4 `Mixed_5e/concat`、IncRes-v2 `Conv2d_4a_3x3/Relu`、Res152-v2 `block2/unit_8/bottleneck_v2/add` | [§4.5，PDF 第 8 页](experiment.md) |
| 硬件与源码 | RTX 2080Ti；`https://github.com/Davidjinzb/DANAA` | [§4.6，PDF 第 9 页](experiment.md) |

## 方法

只写改变被优化对象的机制：

- `[作者]` **非线性路径归因**：NAA 沿线性路径 $x_t=x_0+\sum_{k<t}\Delta x_k$ 归因，DANAA 改成带 sign 与高斯噪声的更新路径 $x_{t+1}=\mathrm{clip}_\epsilon\{x_t+\mathrm{lr}\cdot\mathrm{sign}(\partial N/\partial x_t)+\mathcal N(0,\sigma)\}$，让梯度沿「模型自己抵抗攻击」的路径积分。→ [§3.2 式 (2)，PDF 第 5 页](method.md)
- `[作者]` **把归因分解到中间层神经元**：$A_{y_j}=\Delta y_j^t\cdot\gamma(y_j)$，其中 $\gamma(y_j)=\int\partial N/\partial y_j\,dt$ 是沿非线性路径对第 j 个神经元的梯度积分；层归因 $A_y=\Delta y^t\cdot\gamma(y)$。→ [§3.2–3.3 式 (3)–(8)，PDF 第 5–6 页](method.md)
- `[作者]` **用归因当优化目标**：把 $A_y$ 作为损失，MIM 累积其 L1 归一化梯度来更新扰动（Algorithm 1 第 8 步，原文未给这一步编号）。→ [Algorithm 1，PDF 第 6 页](method.md)
- `[我的]` 归属 advanced-objective：改动落在**归因量的构造**（非线性路径替代线性路径）与**目标函数形式**（$A_y$ 当损失），优化器和输入变换都不是主要改动；目标层与 NAA 相同，因此排除了「换层等于换代理」的混淆，符合方向 R2.2。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 对 NAA 的最大提升 9.0%、对抗训练模型平均 7.1% | Inc-v3 代理 → Inc-v3-adv 64.4 vs 56.2（+8.2）、IncRes-v2-adv 68.4 vs 59.4（+9.0）、Inc-v3-adv-3 55.4 vs 49.5（+5.9）、Inc-v3-adv-4 56.5 vs 50.4（+6.1） | [§4.6、Table 1，PDF 第 9–10 页](experiment.md) | 单次，未报种子；1000 张 | `[我的]` 9.0 点与正文一致，四列除 5.9 外都出 ±3 点噪声带；但 τ 未报，算力不可比 |
| `[作者]` 正常模型上也领先 | Inc-v3 代理 → Inc-v4 86.8 vs 83.0（+3.8）、IncRes-v2 84.8 vs 80.6（+4.2）、Res152-v2 80.3 vs 74.7（+5.6） | [Table 1，PDF 第 10 页](experiment.md) | 单次 | 同 ε、T、目标层；+3.8/+4.2/+5.6 中只有 +5.6 明显出噪声带 |
| `[作者]` 组合输入变换后平均领先 7.3% | DANAA-PD vs NAA-PD：Inc-v3 代理 → Inc-v3-adv 70.6 vs 64.9（+5.7）、IncRes-v2-adv 72.3 vs 65.8（+6.5）、Inc-v3-adv-3 61.7 vs 53.4（+8.3）、Inc-v3-adv-4 60.9 vs 51.6（+9.3） | [§4.6、Table 1，PDF 第 9–10 页](experiment.md) | 单次 | 组合方法额外引入 DIM p=0.7 与 PIM ×2.5，算力增量按方向 R2.1 需另算 |
| `[作者]` 消融：学习率与噪声尺度 | lr 扫 0.25/0.025/0.0025/0.00025，0.0025 在几乎所有模型上最优；σ 扫 0.2–0.4，大 σ 在正常模型上更好、小 σ 在对抗训练模型上更好，取 0.25 | [§4.7、Fig 2–5，PDF 第 9–10 页](experiment.md) | 单次，曲线值只在图里 | `[我的]` 两项消融符合方向 R2.1 的「项本身」检查；但 σ 的权衡说明 0.25 不是普适最优，而是两类模型的折中 |

## 局限

- `[作者]` 论文没有独立局限节；§5 Conclusion 只重述「非线性路径归因 + 双对抗神经元」并报增益，未写失败情形或适用边界。→ [§5，PDF 第 12 页](conclusion.md)
- `[我的]` **归因路径步数 τ 未报告，是本篇最大的证据缺口**。Algorithm 1 第 2 步 `for t=0←τ` 明确需要这一步，§4.5 的参数清单却完全没有 τ。DANAA 的「双归因」比 NAA 多一段带噪声的积分路径，不报 τ 就无法判断 +8–9 点里有多少来自额外算力。
- `[我的]` **正常模型与对抗训练模型的增益结构不同**：对抗训练列普遍 +6–9 点出界，正常模型列只有 +3.8/+4.2/+5.6，其中两个贴着噪声带。正文「strong and robust performance across all models」的概括应分开写。
- `[我的]` **σ=0.25 是折中而非最优**：§4.7 自己说大 σ 对正常模型更好、小 σ 对对抗训练模型更好，取 0.25 是在两类之间取平衡；按方向 R2.1，这个取值不是普适最优，引用时应带条件。
- `[我的]` **缺目标函数行为的直接观测**：方向 R2.3 要求报损失值轨迹、梯度范数或收敛迭代数；本篇只有 ASR 曲线（Fig 2–5），「归因更准确」是由迁移率反推的，不是直接测到的。
- `[我的]` **文本层质量差**：§4.1–4.5 的正文在 PDF 里被压成无空格英文串（如 `Followingotherliteraturemethods`），且术语表提示词抽出 `QF`、`DGY`、`QF5HV` 等乱码（应为符号字体编码问题）。本页的关键设定已按可读的章节原文与 PDF 交叉核对，但逐字引用原文前须回看 PDF 渲染页。

## 待核

- `[待核]` **τ（归因路径步数）取值**：Algorithm 1 需要、§4.5 未报。这是算力对齐与复现的第一缺口。
- `[待核]` 种子数与重复次数完全未报；Table 1 的 12 个方法列都是单次 1000 张结果，对抗训练列 +8–9 点虽出噪声带，正常模型列 +3.8/+4.2 不能判显著。
- `[待核]` ε=16、步长 1.07 原文均无 `/255`；按 0–255 尺度理解（15×1.07≈16 自洽），本库记 16/255、1.07/255，引用原文数值时须注明两套写法。
- `[待核]` Table 1 的 9 个受害列中，白盒格（代理自身）与黑盒格混排且未标 `*`；本库若自行计算 Mean 须先剔除白盒列，按 [评测协议](../../../thoughts/evaluation-protocol.md) 执行。
- `[待核]` Fig 2–5 的学习率与噪声尺度曲线数值只在图里，文本层拿不到逐点数据；要引精确百分点须回看 PDF 第 9–10 页原图。
- `[待核]` 论文称数据集为「multiple random sampling (MRS) dataset」，但 §4.1 只说随机 1000 张、未说明是否每类一张或是否被模型正确分类；与库内 [评测协议](../../../thoughts/evaluation-protocol.md) 的 NIPS 2017 1000 张口径是否一致，需作者确认。
- `[待核]` 源码在 `https://github.com/Davidjinzb/DANAA`，本库只登记地址、未核对默认参数与注册名；这与 [P-0002](../../../thoughts/problems/P-0002-code-mapping-missing.md) 的代码映射缺口同类，未改动该问题页。

## 覆盖

本文 5 节，覆盖第 1–15 页（正文 p1–12、参考文献 p13–15）。正文有 Fig 1–5，但归档只抽到 Fig 1 一张嵌入图（见 assets/index.md）；Fig 2–5 只有图注与文本层图形，按页码引用。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 3 页）、[Method](method.md)（第 5 页）、[Experiment](experiment.md)（第 7 页）、[Conclusion](conclusion.md)（第 12 页）、[Reference](reference.md)（第 13 页）。§4.7 消融归入 Experiment。

图表：[assets/index.md](assets/index.md)（1 个文件，为 PDF 内嵌图；Fig 1–5 多为矢量或文本层图形，按页码引用）。
