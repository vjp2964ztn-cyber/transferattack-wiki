---
type: AttackMethod
title: I-FGSM (BIM)
description: 把 FGSM 的一步拆成 T 步，每步走 α 并在 ε 球内投影；白盒更强但迁移率可能下降。
resource: repo://transferattack/attack/gradient_method/i_fgsm.py
tags: [gradient-based, iterative, untargeted]
coverage: partial
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:27:00+08:00
verified:
  - by: workbuddy/agent
    at: 2026-12-02T11:27:00+08:00
status: draft
stale_after: 2027-06-02T00:00:00+08:00
sources:
  - id: kurakin2016
    resource: https://arxiv.org/abs/1607.02533
    title: Adversarial Examples in the Physical World
    author: Kurakin, Goodfellow, Bengio
    last_modified: 2017-02-11T00:00:00+00:00
  - id: impl
    resource: repo://transferattack/attack/gradient_method/i_fgsm.py
    title: I-FGSM 实现
    author: Trustworthy-AI-Group
---

# I-FGSM / BIM

## 一句话

把 FGSM 的一步拆成 T 步，每步走 α 并投影回 ε 球。白盒成功率大幅提升，**迁移率却可能下降**。

## 做法

```
x_0 = x
x_{t+1} = Clip_{x,ε}( x_t + α · sign(∇_x J(x_t, y)) )
```

`Clip_{x,ε}` 是逐元素裁到 `[x-ε, x+ε]` 且不越出 `[0,1]`，代码里是两次 `clamp`：先按 ε 相对裁剪，再按像素范围裁剪。**顺序不能反**——反了会让扰动预算被静默放大。

典型取 `α = ε / T`[^kurakin2016]。

## 关键参数

| 参数 | 论文值 | 代码默认值 | 影响 |
|---|---|---|---|
| ε | 16/255 | 待核对 | 预算上限 |
| α | ε/T | 待核对 | 过大会震荡，过小白盒强度不够 |
| T | 10（常用） | 待核对 | ↑ 白盒更强、迁移更差 |

## 迁移性证据

- 白盒 ASR 随 T 单调上升，收敛快。
- **黑盒迁移率随 T 上升可能下降**：迭代越充分，扰动越贴合代理的决策边界，特征越"专有"。
- 无目标场景下，迁移率常常接近甚至低于 FGSM。这正是设计 MI-FGSM 的直接动机。

数值待填：

| 代理 → 受害 | 本方法 | 基线 FGSM | Δ | 出处 |
|---|---|---|---|---|
| ResNet-50 → ViT-B/16 | 待补 | 待补 | — | — |

## 已知失效场景

- **当迁移攻击方法直接用**：不推荐。它是"高白盒、低迁移"的一端。
- **T 大（>20）且无动量**：扰动序列周期性震荡，最终方向退化。
- **α 与 ε 不匹配**：例如 α = ε 但 T = 10，第一步就走满预算，后续全被 clip 掉，实际退化成 FGSM，而日志里仍写着 T=10。这是最容易出现的静默错误。

## 与相邻方法的差异

- vs **FGSM**：只多了迭代。两者是"迭代"这个变量的上下界。
- vs **MI-FGSM**：I-FGSM 看当前点梯度，MI-FGSM 累积历史梯度。前者收敛快但方向抖动，后者方向稳但响应慢；T 越大差距越明显。
- vs **NI-FGSM**：NI-FGSM 在前瞻点 `x_t + α·μ·g_t` 取梯度，属于"看下一步再决定这一步"。

[^kurakin2016]: Kurakin et al., ICLR 2017 workshop, Sec 2.3 给出迭代版本与投影方式。
