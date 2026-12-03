---
type: Glossary
title: 方向术语 · Input transformation-based
description: 解释输入变换、变换分布和变换次数，区分优化过程与固定预处理。
generated:
  by: workbuddy/agent
  at: 2026-12-03T20:32:58+08:00
status: draft
stale_after: 2027-12-02T00:00:00+08:00
related:
  - /adversarial-examples/glossary.md
  - /glossary.md
---

# 方向术语 · Input transformation-based

本表只收**本方向的专有叫法**。跨方向的统一用词见[对抗样本术语表](../glossary.md)，库结构词见[公共术语表](../../glossary.md)。

`出处` 指向库内首次使用该词的论文。出处为 `—` 表示还没有本方向的论文用到它，只是方法常识，引用前须回原文确认。`不要写成` 是本库的用词约定，不是论文原文的禁令。

| 术语 | 统一叫法 | 不要写成 | 出处 |
|---|---|---|---|
| 输入变换 | input transformation | "数据增强"（增强指训练期做法，这里是优化期做法） | — |
| 变换分布 | transformation distribution | — | — |
| 变换次数 | number of transformations | "采样数" | — |
| SID | Spatial Invariance Diversity（SID） | 多位置攻击（只说位置，漏了多尺度与融合） | [原文](papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md) |
| SIA | Structure Invariant Attack（SIA） | — | [原文](papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md) |
| SSA | SSA，本文引 [19] 的标题为 Frequency domain model augmentation | — | [原文](papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md) |
| BSR | Block Shuffle and Rotation（BSR） | — | [原文](papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md) |
| LI-Boost | Local Invariance Boosting approach（LI-Boost） | 局部不变性攻击（它不改更新规则，是插件，须写成「在 X 之上加 LI-Boost」） | [原文](papers/boosting-the-local-invariance-for-better-adversarial-transferability/index.md) |
| 局部不变性 | local invariance | 平移不变性（SIA、TIM 的 translation invariance 指模型对整图平移的鲁棒；本文指扰动平移后仍骗过代理模型的比例，是可测指标） | [原文](papers/boosting-the-local-invariance-for-better-adversarial-transferability/index.md) |

收录判据与加词命令见[领域术语表](../glossary.md#收录判据)。只在一篇论文里出现、且没有歧义的具体方法名不进表——它是该论文的词汇，不是本方向的词汇。
