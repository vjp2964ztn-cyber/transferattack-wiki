---
type: AttackMethod
title: MI-FGSM
description: 在 I-FGSM 的梯度上累积动量并做 L1 归一化，稳定更新方向；迁移攻击的事实基线。
resource: repo://transferattack/attack/gradient_method/mi_fgsm.py
tags: [gradient-based, momentum, untargeted, baseline]
coverage: partial
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:30:00+08:00
verified:
  - by: workbuddy/agent
    at: 2026-12-02T11:30:00+08:00
status: draft
stale_after: 2027-06-02T00:00:00+08:00
sources:
  - id: dong2018
    resource: https://arxiv.org/abs/1710.06081
    title: Boosting Adversarial Attacks with Momentum
    author: Dong et al.
    last_modified: 2018-03-15T00:00:00+00:00
  - id: impl
    resource: repo://transferattack/attack/gradient_method/mi_fgsm.py
    title: MI-FGSM 实现
    author: Trustworthy-AI-Group
---

# MI-FGSM

## 一句话

在 I-FGSM 的梯度上加动量项，并对梯度做 **L1 归一化**，使更新方向在迭代中稳定[^dong2018]。是迁移攻击的事实基线——绝大多数后续方法都以它为分母做对比。

## 做法

```
g_0 = 0
g_{t+1} = μ · g_t  +  ∇_x J(x_t, y) / ||∇_x J(x_t, y)||_1
x_{t+1} = Clip_{x,ε}( x_t + α · sign(g_{t+1}) )
```

两个细节决定复现是否一致：

1. **L1 归一化而不是 L2**。换成 L2 后各次迭代的权重分布变了，结果不同但代码不报错。
2. **`g_0` 初始化为 0**。若初始化成第一次的梯度，前几步方向会有差异，T 小时影响明显。

代码对应：`step()` 里维护 `self.momentum`，每步先 `grad / grad.abs().sum()` 再累积[^impl]。

## 关键参数

| 参数 | 论文值 | 代码默认值 | 影响 |
|---|---|---|---|
| ε | 16/255 | 待核对 | 预算 |
| α | 1.6/255 | 待核对 | 步长 |
| T | 10 | 待核对 | 迭代数 |
| μ (decay) | 1.0 | 待核对 | 动量系数，1.0 表示等权累积不衰减 |

`μ = 1.0` 意味着历史梯度等权累加。T 很大时惯性很强，遇到方向切换会滞后——这是 MI-FGSM 在大 T 下收益饱和的原因之一。

## 迁移性证据

- CNN → CNN 迁移上稳定优于 I-FGSM 与 FGSM，是最常被引用的基线提升。
- 迁移到 ViT 的绝对数值低得多，但仍保持相对基线的优势。
- 与输入变换（DIM / TIM / SIM）叠加时收益接近可加，仓库里的组合脚本正是为此存在。

数值待填：

| 代理 → 受害 | 本方法 | 基线 I-FGSM | Δ | 出处 |
|---|---|---|---|---|
| ResNet-50 → ResNet-101 | 待补 | 待补 | — | — |
| ResNet-50 → ViT-B/16 | 待补 | 待补 | — | — |

## 已知失效场景

- **受害模型经对抗训练且精度较高**（如 HGD、RS 保护的模型）：迁移率掉到接近 0。此时问题不在 MI-FGSM，而在这类模型本来就不接受这类扰动——不要为刷数字调参。
- **μ=1.0 + 大 T**：方向惯性与实际梯度冲突，扰动结构性震荡。
- **α·T 远大于 ε**：大部分迭代浪费在 clip 上，等效步数远小于 T。

## 与相邻方法的差异

- vs **I-FGSM**：唯一差别是动量。最干净的消融对。
- vs **NI-FGSM**：NI-FGSM 把当前点梯度换成前瞻点梯度，与动量正交，增益可分开度量。
- vs **VMI-FGSM**：VMI 在动量之外再加一项邻域方差梯度，是以本方法为基线的叠加式改进。
- vs **TIM**：正交维度。TIM 改梯度的空间滤波，本方法改梯度的时间累积，工程上直接叠加（MI-TIM）。

[^dong2018]: Dong et al., CVPR 2018, Eq.(5)-(6)。
[^impl]: 实现细节（momentum 初值、归一化范数）需在 `mi_fgsm.py` 里确认，未核对前不作为复现依据。
