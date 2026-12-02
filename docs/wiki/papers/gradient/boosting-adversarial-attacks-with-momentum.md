---
type: Paper
title: Boosting Adversarial Attacks with Momentum（MI-FGSM）
description: 用动量累积梯度并做 L1 归一化，把迭代攻击的迁移率提上去；本文的增益主要来自"稳定方向"而非"更强白盒"。
resource: https://arxiv.org/abs/1710.06081
tags: [paper, example, gradient-based]
coverage: stub
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:40:00+08:00
status: draft
stale_after: 2028-12-02T00:00:00+08:00
sources:
  - id: dong2018
    resource: https://arxiv.org/abs/1710.06081
    title: Boosting Adversarial Attacks with Momentum
    author: Dong, Liao, Pang, Su, Zhu, Hu, Li
    last_modified: 2018-03-15T00:00:00+00:00
  - id: impl
    resource: repo://transferattack/attack/gradient_method/mi_fgsm.py
    title: 本仓库实现
---

# Boosting Adversarial Attacks with Momentum（MI-FGSM）

> 示例页。`generated.by` 是 agent 而不是你——请把它删掉，或改成你自己读完后的版本。留着它会拉低 `/papers/` 的可信度。

## 元信息

| 项 | 值 |
|---|---|
| 会议 / 年份 | CVPR 2018 |
| 代码 | 本仓库 `transferattack/attack/gradient_method/mi_fgsm.py` |
| 我读到哪 | 方法与实验部分（示例，非全文精读） |

## 核心主张

I-FGSM 的迁移率随迭代数上升反而下降，原因是每步梯度抖动、扰动方向不稳定。作者在 I-FGSM 上叠加动量项并对梯度做 L1 归一化，让更新方向由历史梯度共同决定，从而在**不削弱白盒强度**的前提下提升迁移率[^dong2018]。

关键点在于"不削弱白盒"——如果只是把攻击变弱换来迁移提升，那没有意义。MI-FGSM 的白盒 ASR 与 I-FGSM 持平或更高，这是它的说服力所在。

## 关键证据

| 主张 | 证据位置 | 数字 | 我信吗 |
|---|---|---|---|
| 迁移率优于 I-FGSM | 论文实验表 | 待填具体表号与数值 | 信（方法逻辑清楚） |
| μ=1.0 最优 | 消融实验 | 待填 | 存疑（见下） |
| 与集成攻击可叠加 | 实验 | 待填 | 信 |

## 我的判断

- **说服我的**：把"迁移率下降"归因到梯度抖动，再用动量去治，这个因果链是干净的，而且消融对（I-FGSM vs MI-FGSM）只差一个变量。
- **没说服我的**：μ=1.0 意味着历史梯度完全不衰减。这在 T=10 时没问题，但论文没有解释 T 更大时为什么不会因惯性过强而失效。直觉上应该存在一个随 T 变化的最优 μ。
- **如果这个方法被高估**：最可能的原因是早期实验里 I-FGSM 的基线参数没调好，导致增益被放大。这需要在本仓库统一参数下重测才能排除。

## 可迁移到本仓库的点

本仓库已有实现。可核对的点：`self.momentum` 是否初始化为 0、归一化用的是 L1 还是 L2、`decay` 默认值是否为 1.0[^impl]。三处任一不符，复现结果就会与论文有偏差。

## 与其他论文的关系

- 改进自：I-FGSM（Kurakin et al., 2017）
- 被改进：NI-FGSM、VMI-FGSM、EMI-FGSM 等一整个系列
- 结论冲突：无明显冲突，但"μ=1.0 普适最优"这一条在其他工作里很少被重新检验

## 没读懂 / 存疑处

- [ ] 动量项与 L1 归一化的顺序：先归一化再累积，还是先累积再归一化？论文公式是前者，但不同复现实现不一致
- [ ] Table 中"平均迁移率"对哪些模型求平均，正文没逐年列出
- [ ] μ=1.0 在 T>10 时是否仍最优，论文未讨论

[^dong2018]: Dong et al., CVPR 2018, Eq.(5)-(6)。
[^impl]: 需打开实现核对，未核对前本条只是待办。
