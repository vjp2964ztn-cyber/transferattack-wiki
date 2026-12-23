---
type: Digest
title: 速览：Exploring Transferable and Robust Adversarial Perturbation Generation from the Perspective of Network Hierarchy
description: TRAP 用动态更新的中间层特征引导目标加多形式仿射变换，在 ImageNet 1000 张、ε=16、T=300 下比 DI-MI-FGSM 高 12.6 点；无种子、防御无 clean accuracy、两阶段重启未消融。
status: draft
coverage: full
paper_title: Exploring Transferable and Robust Adversarial Perturbation Generation from the Perspective of Network Hierarchy
generated:
  by: workbuddy/agent
  at: 2026-12-23T20:57:24+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-21T00:00:00+08:00
---

# 速览：Exploring Transferable and Robust Adversarial Perturbation Generation from the Perspective of Network Hierarchy

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ILSVRC2012 验证集 1000 张、ε=16、T=300、Inc-v3 单代理下，TRAP（DGM 动态特征引导 + AIM 多形式仿射变换）对 4 个常规黑盒目标平均 94.30%，比 DI-MI-FGSM 的 81.70% 高 12.60 点、比 ILA++ 的 83.30% 高 11.00 点；对 3 个防御模型平均仅 3.80%（DI-MI-FGSM 2.77%）。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 单代理：Inc-v3、Inc-v4、IncRes-v2、Res-101、Res-152（Table 1/2 各跑 5 源；Table 3 报 Inc-v3 与 Res-101 两源） | §4.1、Table 1–3 |
| 评测模型 | 5 个常规训练（Inc-v3、Inc-v4、IncRes-v2、Res-101、Res-152）+ 3 个对抗训练防御（adv-Res152B、adv-Res152D、adv-ResNeXtDA） | §4.1、§4.4、Table 3 |
| 数据集 | ILSVRC2012 验证集随机抽 1000 张、覆盖 1000 类；缩放到 299×299；指标 ASR | §4.1 |
| ε / 步数 / 步长 | ε=16、α=ε/T；Table 1/2 与图 2/4/6 用 T=10（基线相 t1=4 后 α=ε/(T−t1)）；Table 3 全局对比用 T=300 | §4.1、§4.4、Algorithm 1 |
| 基线 | MI-FGSM、DI-MI-FGSM、TI-MI-FGSM、TAP、ILA、ILA++；DGM 消融另含作者复现的单层 TAP*；AIM 消融含单形式 A1–A4 | §4.2–4.4、Table 1–3 |
| 计算预算是否对齐 | 同表内 T 一致，但 DGM 需两阶段、AIM 每步串联 4 个可微仿射变换，作者未报墙钟/FLOPs；Table 3 只对齐 T=300， ε、代理、输入尺寸一致 | §4.1、§4.4 |

`[我的]` 关键超参：动量 µ=1.0、DG-ILA 的 β=0.8、ILA 系 γ=0.8、t1=4、变换概率 p=0.9；AIM 每次从 t_x,t_y∈[−0.1,0.1]、θ∈[−90,90]、s_x,s_y∈[0.5,1.5]、d_x,d_y∈[−30,30] 采样。DGM 的中间层按源模型逐一选定：Inc-v3 用 `Mixed6c`、Inc-v4 用 `feature-9`、IncRes-v2 用 `mixed6a`、Res-101 用 `layer3`、Res-152 用 `layer2`。

## 方法

- **DGM 动态引导（中间层，主归属依据）**：基线阶段 t<t1 用交叉熵 L1 得 X_adv_{t1}，初始化引导 h*_t1 = flatten(F_l(X_adv_{t1}))；增强阶段每步按 `h*_t = (1−β)·h_adv_{t−1} + β·h*_{t−1}` 把当前对抗样本的隐特征并入引导，替代 ILA/ILA++ 的固定引导 —— [Method](method.md)
- **L2 特征层目标**：`L2 = <h*_t−h_x, h_adv_t−h_x>/(‖h*_t−h_x‖₂‖h_adv_t−h_x‖₂) + γ·‖h_adv_t−h_x‖₂/‖h*_t−h_x‖₂`，既要求方向一致又要求幅度更大；γ 权衡两项 —— [Method](method.md)
- **两阶段重启**：t==t1 时把 X_adv_t 重置为干净图 X、动量 g_m 清零、α 改取 ε/(T−t1)，此处同时改变步长基线与动量历史 —— [Method](method.md)（Algorithm 1）
- **AIM 多形式仿射变换（输入侧伴随机制）**：用坐标变换矩阵串联平移 A1、旋转 A2、缩放 A3、剪切 A4 得 `A1◦A2◦A3◦A4`，以概率 p 施加在每次迭代的前向输入上，一次前向内完成四合一，不额外做 N 次独立查询 —— [Method](method.md)
- **组合**：TRAP = DGM + AIM，更新式仍为 `X_adv_{t+1} = Clip_ε(X_adv_t + α·sign(g_{t+1}))`，优化器 Momentum-SGD 与 MI-FGSM 相同 —— [Method](method.md)

`[我的]` 归属说明：DGM 的实质是特征层目标 L2 的构造与权重（γ、β），把优化器换成最朴素梯度上升、保留 L2 与动态 h*，主张仍成立，符合 `advanced-objective` R4，也与库内 ILA/FIA/ILA++ 家族同向。AIM 虽在每次前向内改变输入，但论文主主张是「动态引导」，AIM 作为伴随机制在此记录其证据，不复制进 `input-transformation-based`。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` DGM 提升 ILA / ILA++（5 源 × 4 黑盒共 20 格均值，我的复算） | ILA 75.50→DG-ILA 77.89（+2.39）；ILA++ 77.56→DG-ILA++ 79.20（+1.64）；IncRes-v2 源最大 +4.37 均值、单格最大 +5.6 | Table 1、§4.2 | 单次，未报种子 | 同 T=10、ε=16、同层、ILA/ILA++ 用官方代码复现 |
| `[作者]` DGM 随迭代增加保持优势 | 图 2 四个迁移方向 DG-ILA/DG-ILA++ 曲线持续高于 ILA/ILA++，TAP* 较早过拟合 | Fig. 2、§4.2 | 图读数（T=10–300），无数值表 | 同代理 Inc-v3 |
| `[作者]` 跨层稳定 | 图 3(a) 大多数中间层 DG-ILA 优于 ILA；底层/顶层较弱；图 3(b) 中层相对特征差更大 | Fig. 3、§4.2 | 图读数，无数值表 | 同一代理 Inc-v3、同一层对照 |
| `[作者]` 单形式 AIM 优于 DI（5 源 × 4 黑盒均值，我的复算） | MI 52.41、DI-MI 70.09、AI(A1) 74.93、AI(A2) 73.08、AI(A3) 74.47、AI(A4) 74.12 | Table 2、§4.3 | 单次，未报种子 | 同 T=10、ε=16、p=0.9；无「四变换全关」的 AI 基线 |
| `[作者]` 多形式优于单形式 | 图 4 四迁移方向上 A3+A4 等多形式曲线多数迭代高于单形式；图 6 组合后 DG-ILA+多形式在 Res-101 上最佳 | Fig. 4、Fig. 6、§4.3–4.4 | 图读数，无数值表 | 同代理 Inc-v3、T 变化 |
| `[作者]` AIM 抗扰动更鲁棒 | 图 5 高斯噪声/模糊下 AI-MI-FGSM 尤其 A3+A4 的 destruction rate 低于 DI-MI-FGSM 与 MI-FGSM | Fig. 5、§4.3 | 图读数，无数值表 | Inc-v3→Res-101、1000 张 |
| `[作者]` TRAP 全面 SOTA（Inc-v3 代理，4 常规黑盒均值 / 3 防御均值，我的复算） | TRAP 94.30 / 3.80；DI-MI-FGSM 81.70 / 2.77；ILA++ 83.30 / 2.67；MI-FGSM 34.48 / 0.73 | Table 3、§4.4 | 单次，未报种子 | 同 T=300、ε=16；防御模型未报 clean accuracy |
| `[作者]` Res-101 代理下 TRAP | 4 常规黑盒均值 94.10、3 防御均值 3.57；DI-MI-FGSM 93.95 / 3.37，ILA++ 80.08 / 1.90 | Table 3、§4.4 | 单次，未报种子 | 同上；常规黑盒侧与 DI-MI-FGSM 基本持平（+0.15） |

## 局限

- `[作者]` 正文无独立局限节；图 3(a) 承认 DGM 在最底层与最顶层表现不佳，因初始引导迁移性不足，实践中只选中间层。
- `[作者]` 图 4 承认多形式变换在迭代初期低于单形式，原因是增广后的输入空间更大；作者未给收敛步数或方差。
- `[我的]` 防御侧 ASR 绝对值极低（最高 4.6%），且防御模型未报 clean accuracy，按领域 R2.1 这部分的迁移性断言不能成立；Table 3 的「significantly outperforms」主要由常规模型撑起。
- `[我的]` 全部结果按单次运行处理，未报随机种子与方差；DGM 的 h* 更新、AIM 的 6 个采样区间都带随机性，单次领先幅度（尤其 +1~2 点的 DGM 消融）可能落在噪声内。
- `[我的]` 算法 1 在 t==t1 同时做了干净图重启、动量清零、步长从 ε/t1 改为 ε/(T−t1) 三件事，但 DGM 消融只对比「固定引导 vs 动态引导」，没有把「重启」拆出来单测；+2.39 点不能全部归给动态引导。
- `[我的]` AIM 的消融表 2 没有「AI 全关、仅 MI-FGSM + 同 p 零变换」的同码对照，且 Table 3 只报 TRAP 组合，无法把 DGM 与 AIM 在 T=300 下的贡献分开。
- `[我的]` 中间层逐模型手挑（5 个模型 5 个层），图 3(a) 只给同一代理换层曲线，没有「同层换方法」的交叉对照，符合 advanced-objective R2.2 所列的层与代理耦合风险。

## 待核

- 表 1/2 的 T=10 与表 3 的 T=300 是两套独立设置，作者未在 Table 3 重跑 ILA/ILA++ 的 DGM 版本；跨表数字不可直接横比。
- 图 2/3/4/5/6 的曲线值未入文本层，只能作趋势读数，无法核对精确幅度与波动。
- Table 1 的 TAP* 是作者自己实现「仅约束单层」的版本，与 TAP 原文（全层，参考文献 [49]）不同，需对照原始设定确认。
- ε=16 未写是否 /255；按 ILSVRC 对抗攻击惯例应为 16/255，但原文未明示。
- AIM 的 4 个可微变换串联在一次前向里，计算开销（延迟/FLOPs）未报；与单次查询的 MI-FGSM 是否同算力档无法判定。
- 防御模型 adv-Res152B/D、adv-ResNeXtDA 的 clean accuracy 未报，无法判断 3.80% 的低 ASR 是攻击弱还是防御本身已大幅降精度。
- 随机种子数、重复次数全文未报。

## 覆盖

本文 7 节、33 张图表，覆盖 第 1–11 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 3 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 9 页）、[Reference](reference.md)（第 9 页）。
图表：[assets/index.md](assets/index.md)（33 个文件）。
