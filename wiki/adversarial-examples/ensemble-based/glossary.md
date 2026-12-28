---
type: Glossary
title: 方向术语 · Ensemble-based
description: 解释代理集成、集成位置和集成权重，帮助阅读多模型组合。
generated:
  by: workbuddy/agent
  at: 2026-12-28T22:15:51+08:00
status: draft
stale_after: 2027-12-02T00:00:00+08:00
related:
  - /adversarial-examples/glossary.md
  - /glossary.md
---

# 方向术语 · Ensemble-based

本表收录本方向论文中可复用于写作的术语和搭配。跨方向的统一用词见[对抗样本术语表](../glossary.md)。

`出处` 指向用到该说法的论文，新增或更新条目时定位到章节或 PDF 页。`—` 表示原文出处待补。

| 术语 | 统一叫法 | 不要写成 | 出处 |
|---|---|---|---|
| 代理集成 | ensemble of surrogates | "模型集成"（未限定这些模型是代理） | — |
| 集成位置 | ensemble point | — | — |
| 集成权重 | ensemble weight | "加权系数" | — |
| 网络侵蚀 | network erosion | 模型剪枝 | [§3 Ghost Networks，PDF 第 2–3 页](papers/ghost-networks/paper.pdf#page=2) · 攻击时对中间结构施加随机扰动生成虚拟模型，不改权重、不重训 |
| 幽灵网络 | ghost network | 影子模型 | [§3，PDF 第 2 页](papers/ghost-networks/paper.pdf#page=2) · 不存储、不训练的虚拟模型，由基模型按需侵蚀生成 |
| 基模型 | base model | 教师模型 | [§4，PDF 第 4 页](papers/ghost-networks/paper.pdf#page=4) · 与 ghost network 相对，指从零训练的原始模型 |
| 侵蚀幅度 | magnitude of erosion | 丢弃率 | [§3，PDF 第 3 页](papers/ghost-networks/paper.pdf#page=3) · Λ 越大侵蚀越重；dropout 侵蚀下保留概率为 1−Λ |
| 内在模型数 | number of intrinsic models | 集成规模 | [表 1 题注，PDF 第 5 页](papers/ghost-networks/paper.pdf#page=5) · #I = 标准集成模型数 × 每分支 longitudinal 模型数 |
| 标准集成 | standard ensemble | — | [§3，PDF 第 4 页](papers/ghost-networks/paper.pdf#page=4) · 每次迭代平均池内所有模型的梯度/输出，与 longitudinal ensemble 相对 |
| 留出模型 | hold-out model | — | [§4，PDF 第 6–7 页](papers/ghost-networks/paper.pdf#page=6) · 攻击 5/6 个正常训练模型，留出 1 个作黑盒目标 |
| 相对算力 | computational cost (CC) | — | [表 1 题注，PDF 第 5 页](papers/ghost-networks/paper.pdf#page=5) · 以 S1 为 1 的相对值；S3=1、S4/S5=10 |

## 方法名与缩写

| 缩写 | 全称 | 备注 | 出处 |
|---|---|---|---|
| Ghost Networks | Ghost Networks | 本篇方法名；由单个基模型侵蚀出大量虚拟模型，配合 longitudinal ensemble 使用，不是独立训练的模型集合 | [§3，PDF 第 2 页](papers/ghost-networks/paper.pdf#page=2) |
| Longitudinal Ensemble | Longitudinal Ensemble | 第 j 次迭代只攻击 ghost 网络 M_j，每次迭代换一个模型；区别于每次迭代平均所有模型梯度的 standard ensemble | [§3，PDF 第 4 页](papers/ghost-networks/paper.pdf#page=4) |
| Dropout Erosion | Dropout Erosion | 用于非残差网络（Inc-v3、Inc-v4）：每个块密集 dropout 并除以 1−Λ | [§3，PDF 第 3 页](papers/ghost-networks/paper.pdf#page=3) |
| Skip Connection Erosion | Skip Connection Erosion | 用于残差网络（Res-50/101/152、IncRes-v2）：跳连乘 λ_l~U[1−Λ,1+Λ]，不重训 | [§3，PDF 第 3–4 页](papers/ghost-networks/paper.pdf#page=3) |
| JSD | Jensen-Shannon Divergence | 衡量两个模型 softmax 输出分布的差异；Fig 5 用它比较 ghost 与独立训练模型的多样性 | [§4，PDF 第 6 页](papers/ghost-networks/paper.pdf#page=6) |

见[收录判据与登记命令](../glossary.md#收录判据)。
