---
type: Glossary
title: 方向术语 · Advanced objective
description: 区分目标函数、特征目标与目标项权重，便于查阅损失设计。
generated:
  by: workbuddy/agent
  at: 2026-12-03T19:50:00+08:00
status: draft
stale_after: 2027-12-02T00:00:00+08:00
related:
  - /adversarial-examples/glossary.md
  - /glossary.md
---

# 方向术语 · Advanced objective

本表只收**本方向的专有叫法**。跨方向的统一用词见[对抗样本术语表](../glossary.md)，库结构词见[公共术语表](../../glossary.md)。

`出处` 指向库内首次使用该词的论文。出处为 `—` 表示还没有本方向的论文用到它，只是方法常识，引用前须回原文确认。`不要写成` 是本库的用词约定，不是论文原文的禁令。

| 术语 | 统一叫法 | 不要写成 | 出处 |
|---|---|---|---|
| 目标函数 | objective function | "损失函数"（目标可以是特征层的量，不一定是损失） | — |
| 特征目标 | feature-level objective | "中间层损失" | — |
| 目标项权重 | objective term weight | "系数"（未指明是哪一项的） | — |

收录判据与加词命令见[领域术语表](../glossary.md#收录判据)。只在一篇论文里出现、且没有歧义的具体方法名不进表——它是该论文的词汇，不是本方向的词汇。
