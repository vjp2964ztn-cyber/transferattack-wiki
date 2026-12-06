---
type: Digest
title: 速览：Improving Adversarial Transferability via Neuron Attribution-based Attacks
description: NAA 用神经元归因近似 Δy_j·IA(y_j) 重写特征层目标，ImageNet 1000 张 ε=16 T=10 下对五个对抗训练模型均值 54.8%（FIA 44.2%）；零协方差假设未单独消融，白盒 93.0–98.2% 被写成 nearly 100%，Table 2 的 10.7% 增益复算不出来。
status: draft
coverage: partial
paper_title: Improving Adversarial Transferability via Neuron Attribution-based Attacks
generated:
  by: workbuddy/agent
  at: 2026-12-06T17:04:50+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-04T00:00:00+08:00
---

# 速览：Improving Adversarial Transferability via Neuron Attribution-based Attacks

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ILSVRC 2012 验证集 1000 张、ε=16、T=10、单代理下，NAA 用神经元归因近似 `A_yj ≈ Δy_j · IA(y_j)` 构造加权归因目标 `W^A_y`；对五个对抗训练目标的均值是 54.8%，比 FIA 的 44.2% 高 10.6 点，但零协方差假设没有单独消融，白盒成功率实际为 93.0–98.2%。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | Inc-v3、Inc-v4、IncRes-v2、Res-v2（Resnet-v2-152）单代理 | §4.1 |
| 评测模型 | 4 个常规训练模型；5 个对抗训练（Inc-v3_adv、IncRes-v2_adv、Inc-v3_ens3/ens4、IncRes-v2_ens3）；7 个高级防御（R&P、NIPS-r3、FD、ComDefend、RS、PGD、Fast） | §4.1、Table 1–3 |
| 数据集 | ILSVRC 2012 验证集随机 1000 张，各类别混合 | §4.1 |
| ε / 步数 / 步长 | ε=16、T=10、α=ε/T=1.6、动量 μ=1；原文未写 /255 | §4.1、Algorithm 1 |
| 方法参数 | 积分步数 n=30；γ=1；f_p、f_n 退化为线性；目标层 Inc-v3=Mixed 5b、Inc-v4=Mixed 5e、IncRes-v2=Conv2d 4a 3x3、Res-v2=block2 末层 | §4.1、§4.3 |
| 基线 | MIM（也是 NAA 的优化器）、NRDM、FDA、FIA；叠加输入的版本记 MIM-PD、NRDM-PD、FDA-PD、FIA-PD、NAA-PD，PD=PIM+DIM | §4.1 |
| 输入变换参数 | DIM 变换概率 0.7；PIM 放大系数 2.5、核 3×3 | §4.1 |
| 计算预算是否对齐 | 单一攻击 T=10、ε=16 对齐；NAA 另需 n=30 次沿基线的路径积分求 IA（Algorithm 1 在 T 循环外算一次 IA）与每步 W^A 梯度，论文只给「每神经元 O(1) vs O(H·W·C)」，不报墙钟或与 FIA 的 N 对齐 | §3、Algorithm 1、§4.1 |
| 种子 / 重复 | 未报告 | 全文 |

`[我的]` 方向必录项：目标是目标层 y 的加权归因 `min_{x_adv} W^A_y s.t. ‖x−x_adv‖_∞<ε`，其中 `A_y = (y−y′)·IA(y) = ∑_{y_j∈y} Δy_j·IA(y_j)`，`IA(y_j)=1/n·∑_{m=1}^{n} ∂F/∂y_j(y(x_m))`，`x_m=x′+m/n·(x−x′)`、`x′=0`，`Δy_j=y_j−y′_j`；`W^A_y=∑_{A_yj≥0} f_p(A_yj) − γ·∑_{A_yj<0} f_n(−A_yj)`。主实验 γ=1、f_p/f_n 线性、n=30，权重取值来自 Fig. 3–5 的单代理扫描，不是网格搜索后的跨模型最优。目标层按模型手选；约束 L∞，无 mask，无语义约束。优化器 MIM 与 FIA 相同。

## 方法

- 完整归因：把输出 F(x) 沿黑图基线 x′=0 到 x 的直线做路径积分，`A=Σ_i(x_i−x′_i)∫_0^1 ∂F/∂x_i(x′+α(x−x′)) dα`，F(x′)≈0 时 A≈F(x) —— [Method §3，PDF 第 3 页](method.md)
- 神经元归因：把 A 分摊到目标层每个神经元，`∑_{y_j∈y} A_yj=A` 对任意层成立；据此同时读取极性与量级 —— [Method §3，PDF 第 3–4 页](method.md)
- 近似：假设 ∂F/∂y_j（后层梯度）与 `Σ_i(x_i−x′_i)∂y_j/∂x_i`（前层梯度）零协方差，得 `A_yj≈Δy_j·IA(y_j)`；每神经元计算从 O(H·W·C) 降到 O(1) —— [Method §3，PDF 第 4 页](method.md)
- 攻击目标：`W^A_y` 分别处理正、负归因，最小化时压低正归因、放大负归因；γ 平衡两类，f_p/f_n 控制量级权重 —— [Method §3，PDF 第 4 页](method.md)
- 目标层与流程：从中间层取特征，n=30 条虚拟图像先算 IA，再在 T=10 内用 MIM 更新并 Clip_ε —— [Method Algorithm 1，PDF 第 4 页](method.md)

`[我的]` 改的是被优化的量：优化器、动量、裁剪与 MIM/FIA 相同，换回朴素梯度上升后 `W^A_y` 仍是方法核心，归 advanced-objective 正确。IA 是攻击权重，不是解释工具。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 常规训练模型黑盒迁移 | 四源模型、三目标列的均值：NAA 81.4%、FIA 78.4%、MIM 46.3%（`[我的]` 按 Table 1 非对角线复算） | Table 1、§4.2 | 单次，未报种子 | 同 ε/T/目标集；白盒对角线不参与 |
| `[作者]` 对抗训练模型「large margin of 10.5%」 | 五目标列 20 格均值：NAA 54.8%、FIA 44.2%、MIM 20.1%，差 10.6 点（`[我的]` 复算，与作者口径相符） | Table 1、§4.2 | 单次 | 同代理、同 T；NAA 白盒 98.1/96.5/93.0/98.2 |
| `[作者]` 叠加 PIM+DIM 后黑盒「10.7%」 | NAA-PD 61.6%、FIA-PD 49.5%（防御列均值，`[我的]` 复算差 12.2 点）；黑盒全目标均值 71.3% vs 63.0%，差 8.3 点 | Table 2、§4.2 | 单次 | **作者 10.7% 的口径复算不出来**，见待核 |
| `[作者]` 七种高级防御平均 | NAA-PD 57.9%、FIA-PD 52.0%、MIM-PD 40.1%，+5.9 点与作者一致 | Table 3、§4.2 | 单次，Inc-v3 单代理 | 七防御同表；PGD/Fast 是对抗训练，R&P 等是预处理 |
| `[作者]` 目标层消融 | 深层 Mix6a/Mix7a 白盒最好；中层 Mix4a/Mix5b 迁移最好 | Fig. 2、§4.3 | 单次，图读数 | Inc-v3 单代理，无精确数值 |
| `[作者]` 积分步数 n | 迁移率随 n 上升，n=30 平衡开销 | Fig. 3、§4.3 | 图读数 | 未给 n>30 的精确值 |
| `[作者]` γ 与变换函数 | γ=1 最好；f_p/f_n 线性组合最好 | Fig. 4/5、§4.3 | 图读数 | Inc-v3 单代理；Fig. 5 是两张热力图分面 |

## 局限

- `[作者]` 结论只写「超过 SOTA」，没有写适用范围、失败情形或局限章节。
- `[我的]` 核心近似依赖前后两层梯度序列零协方差；论文把它当作「多数传统 DNN 成立」的前提，没有实测协方差，也没有把「完整归因」与「近似归因」单独对照。按方向 R2.1，新增项与假设同时变、缺分项消融，不能把收益归给近似本身。
- `[我的]` 「nearly 100 percent attack accuracy under the white-box setting」与 Table 1 不符：NAA 白盒是 98.1/96.5/93.0/98.2，IncRes-v2 上仅 93.0，且四列都低于 MIM 的 100.0/99.7/99.2/99.4。
- `[我的]` 作者称与 FIA 白盒相近，但 IncRes-v2 上 FIA 88.7、NAA 93.0；白盒本来也不参与方向 R2 的迁移判据。
- `[我的]` 消融只扫 n、目标层、γ、f_p/f_n，没有报损失轨迹、梯度范数或收敛迭代数；按方向 R2.3，无法判断 `W^A_y` 是否更平坦。
- `[我的]` 目标层按四个模型手选，γ=1/线性函数/n=30 只在 Inc-v3 上扫；换代理、数据集或 ε 是否仍最优未测。
- `[我的]` 单数据集、单 ε、单 T、未报种子；Table 2 里 Inc-v4 源→IncRes-v2_adv 的 NAA-PD=87.9% 比同列 FIA-PD=60.7% 高 27.2 点，也高于该行其他防御列，文中无解释。
- `[我的]` 复杂度只比较每神经元的 O(1) 与 O(H·W·C)，没有计入 n=30 次路径积分求 IA 与每步 W^A 的反向传播，也没有墙钟数字；与 FIA 的随机丢弃副本数没有对齐口径。

## 待核

- Table 2 的「10.7% on average under the black-box setting」：按防御列均值复算为 +12.2 点，按黑盒全目标均值复算为 +8.3 点；作者未给平均范围，未替作者选定。
- 消融正文写「Equation 3」指加权归因式，但抽取稿中该式没有编号；需回 PDF 原页确认是 Eq.(3) 还是编号错位。
- Table 2 中 Inc-v4→IncRes-v2_adv 的 87.9% 是否为排版或录入错误；按原文照录。
- 种子数、重复次数、方差全文未报，所有表按单次运行处理。
- Fig. 2–5 只有曲线/热力图，PDF 文本层无逐点数值，只作图读数，不作精确数字证据。
- ε=16、α=1.6 原文未写 /255，本库按 16/255、1.6/255 记录并注明原文写法。
- 代码仓库 `github.com/jpzhang1810/NAA` 在摘要中给出，本次未检查代码版本、默认参数或与论文设置的一致性。
- NAA 的 n=30 与 FIA 的随机丢弃副本数是否同口径，论文未说明；无法核算两者算力是否对齐。

## 覆盖

本文 8 节、11 张图表，覆盖第 1–10 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 8 页）、[Acknowledge](acknowledge.md)（第 8 页）、[Reference](reference.md)（第 9 页）。
图表：[assets/index.md](assets/index.md)（11 个文件，Fig. 1–5）。
