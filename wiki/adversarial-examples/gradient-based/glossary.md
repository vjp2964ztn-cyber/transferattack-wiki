---
type: Glossary
title: 方向术语 · Gradient-based
description: 解释梯度估计、更新规则与动量，便于区分当前估计与历史状态。
generated:
  by: workbuddy/agent
  at: 2026-12-03T19:50:00+08:00
status: draft
stale_after: 2027-12-02T00:00:00+08:00
related:
  - /adversarial-examples/glossary.md
  - /glossary.md
---

# 方向术语 · Gradient-based

本表只收**本方向的专有叫法**。跨方向的统一用词见[对抗样本术语表](../glossary.md)，库结构词见[公共术语表](../../glossary.md)。

`出处` 指向库内首次使用该词的论文。出处为 `—` 表示还没有本方向的论文用到它，只是方法常识，引用前须回原文确认。`不要写成` 是本库的用词约定，不是论文原文的禁令。

| 术语 | 统一叫法 | 不要写成 | 出处 |
|---|---|---|---|
| 梯度估计 | gradient estimate | "梯度"（估计可来自近似模型，与真梯度不等价） | — |
| 更新规则 | update rule | "优化器"（更新规则指方向如何由估计与历史状态算出） | — |
| 动量 | momentum | "惯性项" | [MI-FGSM](papers/boosting-adversarial-attacks-with-momentum/index.md) |
| Nesterov 前瞻 | Nesterov lookahead | "Nesterov 动量" | [NI-FGSM](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/index.md) |
| 尺度不变 | scale invariance | — | [NI-FGSM](papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/index.md) |
| L1 归一化 | L1 normalization | "L1 范数归一" | — |

收录判据与加词命令见[领域术语表](../glossary.md#收录判据)。落到本方向只需一句话：只在一篇论文里出现、且没有歧义的具体方法名（某篇自创的模块缩写）不进表——它是该论文的词汇，不是本方向的词汇。
