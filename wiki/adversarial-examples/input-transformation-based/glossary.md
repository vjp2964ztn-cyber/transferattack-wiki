---
type: Glossary
title: 方向术语 · Input transformation-based
description: 解释输入变换、变换分布和变换次数，区分优化过程与固定预处理。
generated:
  by: workbuddy/agent
  at: 2026-12-05T18:54:27+08:00
status: draft
stale_after: 2027-12-02T00:00:00+08:00
related:
  - /adversarial-examples/glossary.md
  - /glossary.md
---

# 方向术语 · Input transformation-based

本表收录本方向论文中可复用于写作的术语和搭配。跨方向的统一用词见[对抗样本术语表](../glossary.md)。

两张表分工不同：「术语表」说一个概念该怎么写，「方法名与缩写」说一个方法叫什么。判据是术语列——纯 ASCII 的缩写进后者，含中文的概念留在前者。

`出处` 指向用到该说法的论文，新增或更新条目时定位到章节或 PDF 页。`—` 表示原文出处待补。

| 术语 | 统一叫法 | 不要写成 | 出处 |
|---|---|---|---|
| 输入变换 | input transformation | "数据增强"（增强指训练期做法，这里是优化期做法） | — |
| 变换分布 | transformation distribution | — | — |
| 变换次数 | number of transformations | "采样数" | — |
| 局部不变性 | local invariance | 平移不变性（SIA、TIM 的 translation invariance 指模型对整图平移的鲁棒；本文指扰动平移后仍骗过代理模型的比例，是可测指标） | [原文](papers/boosting-the-local-invariance-for-better-adversarial-transferability/index.md) |
| 共识区域 | consensus region / 共识区域 | 关键目标区域（笼统，未说明是跨架构共识） | [Method §3.1，PDF 第 4-5 页](papers/optiencode-vit-blackbox-transfer/paper.pdf#page=4) |
| 高频区域 | high-frequency region / 高频区域 | — | [Method §3.2，PDF 第 5 页](papers/optiencode-vit-blackbox-transfer/paper.pdf#page=5) |
| 输入侧扰动编码 | input-side perturbation encoding / 输入侧扰动编码 | — | [Method §3.3，PDF 第 6 页](papers/optiencode-vit-blackbox-transfer/paper.pdf#page=6) |
| 透视变换 | perspective transformation / 透视变换 | 视角变换（原文用 perspective，指射影类几何变换，不是视角渲染） | [Method §III-C.1，PDF 第 4 页](papers/perspective-invariant-attack/paper.pdf#page=4) |
| 自由度 | degrees of freedom (DOF) / 自由度 | — | [Method §III-B，PDF 第 3 页](papers/perspective-invariant-attack/paper.pdf#page=3) |
| 多自由度顶点采样 | multi-DOF vertex sampling / 多自由度顶点采样 | — | [Method §III-C.3，PDF 第 5 页](papers/perspective-invariant-attack/paper.pdf#page=5) |
| 互补变换池 | complementary transformation pool / 互补变换池 | — | [Method §III-C.5，PDF 第 6 页](papers/perspective-invariant-attack/paper.pdf#page=6) |
| 形变预算 | distortion budget / 形变预算 | 角点位移范围（只说位移，漏了它是采样框的预算参数；与 ε 的扰动预算是两回事，引用时写全名） | [Method §III-C.2，PDF 第 5 页](papers/perspective-invariant-attack/paper.pdf#page=5) |

## 方法名与缩写

| 缩写 | 全称 | 备注 | 出处 |
|---|---|---|---|
| SID | Spatial Invariance Diversity (SID) | 不写「多位置攻击」——那只说位置，漏了多尺度与融合 | [原文](papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md) |
| SIA | Structure Invariant Attack (SIA) | — | [原文](papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md) |
| SSA | 本文未展开，引 [19] 的标题为 Frequency domain model augmentation | 原文没给展开式，不要自己拼一个 | [原文](papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md) |
| BSR | Block Shuffle and Rotation (BSR) | — | [原文](papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md) |
| LI-Boost | Local Invariance Boosting approach（LI-Boost） | 它不改更新规则，是插件；写「在 X 之上加 LI-Boost」，不写「局部不变性攻击」 | [原文](papers/boosting-the-local-invariance-for-better-adversarial-transferability/index.md) |
| OptiEncode | OptiEncode（输入侧扰动编码策略） | Grad-CAM 共识区 ∩ Sobel 高频区增强 + 丢弃非关键 patch；机制上正交可叠加于 SE/PNA/FPR；首次出现写全称 | [Method §3.3，PDF 第 6 页](papers/optiencode-vit-blackbox-transfer/paper.pdf#page=6) |
| PIA | Perspective-Invariant Attack (PIA) | 视角不变攻击；首次出现写全称，它只是单一透视变换，不写「PIA 组合攻击」 | [Method §III-C.4，PDF 第 6 页](papers/perspective-invariant-attack/paper.pdf#page=6) |
| PIA-Mix | PIA with Complementary Transformation Pool (PIA-Mix) | PIA 的组池扩展；默认 PIA+SID 概率 (0.5,0.5)，写全配置时不省略概率 | [Method §III-C.5，PDF 第 6 页](papers/perspective-invariant-attack/paper.pdf#page=6) |
| TPS | Thin-Plate Spline (TPS) | 薄板样条，非刚性变换对照；不要与透视变换混为一谈 | [§V-D，PDF 第 12 页](papers/perspective-invariant-attack/paper.pdf#page=12) |

见[收录判据与登记命令](../glossary.md#收录判据)。
