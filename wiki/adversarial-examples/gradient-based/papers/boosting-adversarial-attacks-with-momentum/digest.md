---
type: Digest
title: 速览：Boosting Adversarial Attacks with Momentum
description: MI-FGSM 把动量项与 L1 归一化梯度引入迭代攻击，黑盒成功率多数情形超过 I-FGSM 两倍；本文是该方向的基准设定来源。
status: draft
coverage: partial
paper_title: Boosting Adversarial Attacks with Momentum
generated:
  by: workbuddy/agent
  at: 2026-12-03T20:16:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-01T00:00:00+08:00
---

# 速览：Boosting Adversarial Attacks with Momentum

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ILSVRC 2012 验证集 1000 张、ε=16/255、T=10 的 L∞ 无目标设定下，给 I-FGSM 加动量项后，黑盒成功率在多数模型对上超过 I-FGSM 的两倍，白盒仍接近 100%。`[作者]` 把收益归因于动量稳定了更新方向、逃离局部极大。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | Inc-v3、Inc-v4、IncRes-v2、Res-152，分别作代理 | §4.2 |
| 评测模型 | 上述四个 + Inc-v3ens3、Inc-v3ens4、IncRes-v2ens | Table 1 |
| 数据集 | ILSVRC 2012 验证集，1000 类各取 1 张，全部能被模型正确分类 | §4.1 |
| ε / 步数 / 步长 | 16/255、T=10、α=ε/T、μ=1.0 | §4.2 |
| 基线 | FGSM、I-FGSM，同 ε 同迭代数 | Table 1 |
| 计算预算是否对齐 | 对齐：比较对象同为 T=10、同 ε | §4.2 |

`[我的]` 这张设定表就是本库多处「MI-FGSM 设定」的原始出处：后续论文（含 SID、NI-FGSM）沿用 T=10、ε=16/255、μ=1，引用时可直接指这里。

## 方法

- 每步梯度先做 L1 归一化 `g_t/||g_t||_1`，消掉不同模型间的梯度尺度差异 —— [Method](method.md)
- 动量累积 `g_{t+1} = μ·g_t + 归一化梯度`，把历史方向带进当前步 —— [Method](method.md)
- 用 `sign(g_{t+1})` 走固定步长 ε/T，保持 L∞ 约束 —— [Method](method.md)

三条缺一不可：只做动量不归一化，尺度大的模型会主导方向；只归一化不加动量，就退回 I-FGSM。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| 黑盒成功率多数情形超 I-FGSM 两倍 | 「more than 2 times」 | Table 1、§4.2 | 1000 张单次 | 同 ε 同 T |
| 白盒成功率接近 100% | 未列具体值于正文 | Table 1 | 单次 | 同设定 |
| 对对抗训练模型仍无效 | IncRes-v2ens 黑盒 < 16% | §4.2 | 单次 | — |
| 集成 4 个模型后显著提升 | 见 Table 2/3 | §4.3 | 单次 | 等权集成 |

`[待核]` Table 1 在 PDF 中是位图，文本层拿不到逐格数值。要引用具体数字须回看第 5 页原表，不能从本页转抄。

## 局限

- `[作者]` 承认动量对对抗训练模型无效（IncRes-v2ens 黑盒 < 16%），并把它留给集成方法解决。
- `[我的]` 白盒接近 100% 意味着 Table 1 的差异只体现在黑盒列；用它比较方法时，白盒列没有信息量。
- `[我的]` μ 固定为 1.0，Fig 2 扫了 0 到 2，但没解释为什么不取更大值——只说 1 附近最好，缺机制解释。
- `[我的]` 只用 L∞ 无目标，L2 与有目标放在补充材料，正文结论不外推到 L2 预算。
- `[我的]` 动量累积的是归一化后的梯度，等价于对方向做指数平滑；这解释了稳定性，但也意味着早期步的方向错误会持续拖累，论文未讨论该代价。

## 待核

- 逐模型数值：Table 1 为位图，需回看 PDF 第 5 页。
- 种子与重复：未报告，1000 张单次结果。
- Fig 2 的 μ 扫描只在 Inc-v3 代理上做，其他代理是否同趋势未报。
- 集成部分（§4.3）的权重要求与模型选择规则，正文只说等权。

## 覆盖

本文 9 节、11 张图表，覆盖第 1–10 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Acknowledge](acknowledge.md)（第 8 页）、[Conclusion](conclusion.md)（第 8 页）、[Reference](reference.md)（第 9 页）、[Appendix](appendix.md)（第 10 页）。
图表：[assets/index.md](assets/index.md)（11 个文件）。
