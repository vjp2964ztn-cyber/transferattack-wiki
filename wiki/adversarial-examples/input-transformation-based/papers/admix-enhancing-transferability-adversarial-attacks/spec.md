---
type: Spec
title: 论文收录 · Admix
description: Admix 论文目录的收录判据；继承方向层规则，补本论文特有的归属、图表重抽与证据边界。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-06T18:25:00+08:00
review_after: 2027-06-04
---

# 论文收录 · Admix

全库通用规则见 [知识库宪法](../../../../spec.md)；领域门槛见 [对抗样本层](../../../spec.md)；归属见 [方向层](../../spec.md)；论文收录门槛见 [论文层](../spec.md)。

## R4 归属

Admix 归 `input-transformation-based`：混合发生在**每次迭代的前向里**，式 (3) 直接改写梯度估计点 `∇J(γ_i·(x^adv+η·x′), y; θ)`，动量与符号更新沿用 MI-FGSM，不引入新损失项。论文同期对比的 mixup/Cutmix 只作讨论与消融，不是主方法。

与 `advanced-objective` 的边界：不改损失、不改目标，标签始终用原图 `y`，因此不进目标层。与 `generation-based` 的边界：无独立生成器。

## R9 完成度（本论文三项）

1. `paper.pdf` 已归档，可由 `wiki.py extract` 重抽；8 节原文块对应第 1–10 页；
2. 图表为矢量绘制，`page.images` 抽不到，靠 `--figure` 手工裁切并登记在 `extraction.json` 的 `figure_requests`：`fig1-mixup-admix`、`fig2-num-sampled`、`fig3-admix-strength`、`fig4-mixup-variants`、`fig5-cutmix`（第 4、8 页）。重抽时必须带齐这 5 个 `--figure`，否则图表回退为 0；
3. 实验章节记录本方向额外必录项：混合参数 `γ_i=1/2^i`、`η=0.2`、`m1=5`、`m2=3`，采样来自其他类别；无变换基线由 `m2=0`/`η=0` 退化为 SIM 提供。

## R2 不算证据（本论文）

- 单次结果、未报种子数与方差：Table 1–5 与 Figure 2–5 均无重复运行，落在噪声带内的领先不作"SOTA"证据。
- 算力不对等：Admix 每次迭代算 `m1·m2=15` 个梯度，SIM 是 `m=5`、DIM/TIM 各 1 个。Table 2 对 SIM 是 3 倍、对 DIM/TIM 是 15 倍梯度查询，按方向 R2.1 只能作趋势参考。
- 防御模型未报 clean accuracy：Table 5 的九个高级防御无干净精度，按领域 R2.1 不能把 ASR 变化单独归给攻击。

## R5 禁止

- 把 mixup（等权混合且混标签）与 admix（主从混合且不混标签）写成同一种操作；两者在 Figure 1、§3.3、Figure 4 被明确区分。
