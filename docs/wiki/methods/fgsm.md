---
type: AttackMethod
title: FGSM
description: 沿损失梯度走一步、取符号、乘 ε，L∞ 约束下单步生成的对抗样本。
resource: repo://transferattack/attack/gradient_method/fgsm.py
tags: [gradient-based, single-step, untargeted]
coverage: partial
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:25:00+08:00
verified:
  - by: workbuddy/agent
    at: 2026-12-02T11:25:00+08:00
status: draft
stale_after: 2027-06-02T00:00:00+08:00
sources:
  - id: goodfellow2014
    resource: https://arxiv.org/abs/1412.6572
    title: Explaining and Harnessing Adversarial Examples
    author: Goodfellow, Shlens, Szegedy
    last_modified: 2015-03-20T00:00:00+00:00
  - id: impl
    resource: repo://transferattack/attack/gradient_method/fgsm.py
    title: FGSM 实现
    author: Trustworthy-AI-Group
---

# FGSM

## 一句话

沿损失梯度方向走**一步**、取符号、乘 ε。它是所有迭代类方法的原点，在本库里的角色是基线而不是候选方案。

## 做法

```
x_adv = clip(x + ε · sign(∇_x J(θ, x, y)), 0, 1)
```

这就是"线性假设"的产物：把损失在 x 附近做一阶展开，沿梯度方向走到 L∞ 球的边界[^goodfellow2014]。

代码对应：一次 `loss.backward()` 后取 `grad.sign()`，无循环。单步所以不存在 α，等价于 α = ε。

## 关键参数

| 参数 | 论文值 | 代码默认值 | 影响 |
|---|---|---|---|
| ε | 论文实验多用 8/255、16/255 | 待核对[^impl] | 唯一关键量；ε 越大迁移率越高但越可见 |
| 目标类 | untargeted 用原标签 | 待核对[^impl] | targeted 版本换目标类 |

## 迁移性证据

- 迁移率显著低于迭代类方法。单步 sign 方向粗糙，对代理过拟合小，但对抗强度本身也弱。
- 在 ViT 类受害模型上迁移率极低，实际不可用。

数值待填（本库尚无实验记录）：

| 代理 → 受害 | 本方法 | 基线 | Δ | 出处 |
|---|---|---|---|---|
| ResNet-50 → ViT-B/16 | 待补 | — | — | — |

## 已知失效场景

- **作为迁移攻击主力**：不适用。它的作用是定义下界。
- **ε 很小时的 white-box**：单步会让代理上的成功率本身就不高，此时讨论迁移率没有意义——先看 white-box ASR 够不够。
- **跨架构（CNN → Transformer）**：单步扰动高度依赖代理的局部梯度，跨架构几乎不迁移。

## 与相邻方法的差异

- vs **I-FGSM**：只多了迭代。I-FGSM 的白盒更强，但过拟合代理后迁移率**可能反而下降**——这是迁移攻击里最反直觉的一点，也是 I-FGSM → MI-FGSM 这条改进线的起点。
- vs **MI-FGSM**：MI-FGSM 只把 sign 的梯度换成动量累积梯度，其余不变。所以两者的差异可以干净地归因到"动量"这一个变量，做消融时是最干净的一对。

[^goodfellow2014]: Goodfellow et al., ICLR 2015, Sec 4。
[^impl]: 需要打开 `fgsm.py` 构造函数核对默认值；未核对前本页参数列视为待定。
