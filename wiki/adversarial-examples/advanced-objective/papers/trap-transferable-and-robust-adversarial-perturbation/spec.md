---
type: Spec
title: trap-transferable-and-robust-adversarial-perturbation · 本层规则
description: TRAP 的 DGM 动态特征引导目标归本方向；AIM 输入变换与两阶段重启需分别归因，不得混记。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-23T20:57:24+08:00
review_after: 2027-06-21
---

# trap-transferable-and-robust-adversarial-perturbation · 本层规则

全库通用规则见 [spec](../spec.md)，方向判据见 [advanced-objective 规则](../../spec.md)。

## R4 归属

**进本层**：DGM 的中间层目标构造与动态引导更新。具体是 `L2` 的方向一致性项与幅度比项、权重 γ、以及 `h*_t = (1−β)h_adv_{t−1} + βh*_{t−1}` 的引导修订——改动落在特征层目标与权重上，优化器仍是 Momentum-SGD。把优化器换成朴素梯度上升、保留 L2 与动态 h*，论文主张仍成立，因此归 `advanced-objective`，与库内 ILA/FIA/ILA++ 家族同向。

**不进本层（只在本篇记录）**：
- AIM 的多形式仿射变换（A1–A4 串联）属于优化循环内输入变换，归 `input-transformation-based` 的问题域；因论文主主张是动态引导，按 R4 目录层面只归属一个目录，不复制文件。
- 两阶段重启（干净图重置、动量清零、步长改为 ε/(T−t1)）属于求解过程改动，归 `gradient-based` 的问题域。
- 图 5 的高斯噪声/模糊 destruction rate 属于抗扰动鲁棒性评测，不是迁移性目标。

## R2 不算证据

1. **DGM 增益与重启效应混算**：Algorithm 1 在 t==t1 同时改引导、重置 X、清零动量、重算 α，而 Table 1 的 DG-ILA vs ILA 除「动态引导」外还带着重启差异；+2.39 点（20 格黑盒均值）不能单独归给动态引导。没有「仅重启不动态引导」的对照，不算 DGM 的独立证据。
2. **图 2/3/4/5/6 的曲线读数**：五张图只给折线，数值未入文本层，也未按方向 R2.3 报目标函数轨迹或收敛迭代数；只能作趋势参考，不得写成精确增益。
3. **单次 ASR 与防御侧低绝对值**：全文未报种子与方差；Table 3 防御三模型平均最高 3.80%（Inc-v3 源），且未报 clean accuracy，按领域 R2.1 防御侧不构成迁移证据。
4. **T=10 与 T=300 跨表横比**：Table 1/2 用 T=10，Table 3 用 T=300，同一方法在不同表数值不可直接相减或串成一条曲线。
5. **无「四变换全关」的 AIM 同码对照**：Table 2 只有 MI-FGSM、DI-MI-FGSM 与 AI(A1..A4)，AIM 收益无法与「多算几次可微变换」的开销效应拆开。

## R5 禁止

1. **禁止把 TRAP 在 Table 3 的领先全部归给 DGM**：Table 3 只报组合结果，未给 T=300 下 DGM 与 AIM 的分项消融；Inc-v3 源 +12.60 点（对 DI-MI-FGSM）是组合收益。
2. **禁止把「常规模型 +12.60 点」外推到防御模型或抗扰动鲁棒性**：防御侧绝对 ASR 仅 3.80%，鲁棒性只有曲线读数且无数值表。
3. **禁止把作者自实现的单层 TAP* 当 TAP 原文结果**：TAP* 仅约束单层，与 TAP 原文全层约束不同，引用须标明是作者复现变体。
