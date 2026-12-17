---
type: Spec
title: assets · 本层规则
description: PAM 的 5 张图表归属与可重取判据；Fig2 曲线与 Fig3 可视化的引用边界。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-17T09:49:27+08:00
review_after: 2027-06-15
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)。本层只管 PAM 归档的 5 张图。

## R4 归属

**进本层**：PDF 文本层可提取的嵌入图——page-01-image-01（Fig1 概念示意：SIM 单路径 vs PAM 多路径）、page-08-image-01（Fig2 n-攻击成功率曲线）、page-08-image-02/03/04（Fig3 原图 / SIM / SIM+SP 三张可视化）。5 张均为嵌入位图，无矢量图需 `--figure` 补裁。

**不进本层**：Table 1–4 是文本层表格，留在 experiment/conclusion 章节页的原文块，不做成图片。

## R2 不算证据

1. **Fig2 曲线不能当精确数值表**。曲线为 n=1..14 的抽样点，正文只据其选 n=8 折中；曲线上读数精度不足以支撑「第 n 条路径贡献 X 点」的定量结论，定量只用 Table 4。
2. **Fig3 单张可视化不作语义一致性证据**。三张图仅展示一个样本的肉眼可辨性，SP 是否普遍保持语义由 Table 4 的 1.6 点均值支撑，不能由图 3 单样本外推。

## R5 禁止

1. **不得手改 assets 内图片或重绘 Fig2/Fig3**。图片须由 `wiki.py extract` 从归档 paper.pdf 重取；改动会破坏可重抽性与页码对应。
2. **不得把 Fig3 三张图误标为三种攻击的结果**。它们分别是原图、SIM 增强图、SIM+SP 增强图，是同一输入的可视化对照，不是三个模型的输出。
