---
type: AttackMethod
title: TIM
description: 用高斯核卷积梯度再取符号，等效于对一批平移图像同时求梯度，让扰动不依赖像素位置。
resource: repo://transferattack/attack/input_transformation/tim.py
tags: [input-transformation, gradient-smoothing, untargeted]
coverage: partial
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:33:00+08:00
verified:
  - by: workbuddy/agent
    at: 2026-12-02T11:33:00+08:00
status: draft
stale_after: 2027-06-02T00:00:00+08:00
sources:
  - id: dong2018tim
    resource: https://arxiv.org/abs/1711.11248
    title: Evading Defenses to Transferable Adversarial Examples by Translation-Invariant Attacks
    author: Dong et al.
    last_modified: 2018-08-24T00:00:00+00:00
  - id: impl
    resource: repo://transferattack/attack/input_transformation/tim.py
    title: TIM 实现
    author: Trustworthy-AI-Group
---

# TIM

## 一句话

用高斯核对梯度做卷积再取 sign，等效于对"一批平移过的图像"同时求梯度，让扰动不依赖具体像素位置[^dong2018tim]。

## 做法

```
∇̃ = W ⊗ ∇_x J(x, y)      # W 为高斯核，⊗ 为卷积
x_{t+1} = Clip_{x,ε}( x_t + α · sign(∇̃) )
```

直觉：若扰动对平移不变，受害模型看到"平移后的同一物体"时也会被攻击，迁移到新模型时位置对齐的假设更宽松。

代码对应：`get_gaussian_kernel(kernel_size, sigma)` 生成核，再 `F.conv2d` 对梯度做分组卷积（groups=3）[^impl]。

## 关键参数

| 参数 | 论文值 | 代码默认值 | 影响 |
|---|---|---|---|
| kernel_size | 7 | 待核对 | 平滑范围；越大越平滑，过大会抹掉有效方向 |
| sigma | 1.0 | 待核对 | 高斯宽度；与 kernel_size 需匹配（经验上 σ ≈ k/7） |
| ε | 16/255 | 待核对 | 预算 |
| T | 10 | 待核对 | 迭代数 |

⚠️ `kernel_size` 与 `sigma` 不匹配时（如 15 的核配 σ=1.0），权重几乎全集中在中心三像素，效果接近不做平滑——代码不报错，只会"看起来没用"。这是 TIM 最常见的复现陷阱。

## 迁移性证据

- CNN → CNN 迁移有稳定增益，与 DIM 叠加时增益最大。
- **对 ViT 的增益不稳定**。ViT 的 patch embedding 是 stride=p 的卷积，本身不具平移不变性，TIM 的核心假设被削弱。
- 增益随 ε 增大而放大；ε 很小时平滑反而模糊了有效梯度。

数值待填：

| 代理 → 受害 | 本方法 | 基线 MI-FGSM | Δ | 出处 |
|---|---|---|---|---|
| ResNet-50 → ResNet-101 | 待补 | 待补 | — | — |

## 已知失效场景

- **受害模型是 ViT 系**且未配合其他变换：增益可能为负。
- **输入分辨率很小**（如 64×64）：7×7 核已覆盖约 1/9 画面，过度平滑。
- **与 DIM 同时开启**：两者都在扩充等效样本集，参数相互耦合。按单方法最优参数直接叠加，通常不是联合最优。

## 与相邻方法的差异

- vs **DIM**：DIM 在**输入空间**做随机 resize+pad（数据增强）；TIM 在**梯度空间**做卷积（平滑）。可叠加且互补。
- vs **SIM**：SIM 在多个尺度上求梯度求和，是"多尺度"；TIM 是"单尺度内的平移平均"。目标相近，路径不同。
- vs **MI-FGSM**：完全不同维度（空间 vs 时间），叠加使用。

[^dong2018tim]: Dong et al., ECCV 2018, Sec 3.2, Eq.(4)。
[^impl]: 卷积实现方式（分组卷积、padding 模式）影响边界行为，核对时一并确认。
