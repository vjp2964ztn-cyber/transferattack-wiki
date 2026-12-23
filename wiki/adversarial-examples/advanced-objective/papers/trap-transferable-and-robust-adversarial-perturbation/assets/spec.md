---
type: Spec
title: assets · 本层规则
description: 裁切图与 PDF 嵌入位图的来源与读法；曲线图不得按坐标反推精确数字。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-23T20:57:24+08:00
review_after: 2027-06-21
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)。

## R4 归属

**进本层**：6 张按 PDF 点坐标裁切的矢量/多面板图（fig1–fig6）与 27 张 PDF 文本层嵌入位图（page-02-image-01 至 27）。裁切图按原文图号命名，位图按「页码-页内序号」命名，均保留在章节页的原位置。

**不进本层**：Table 1–3 的数字不另存图片，直接来自 PDF 文本层并已誊入实验章节，避免同一张表出现两个版本。

## R2 不算证据

1. **曲线按像素反推的数值**：fig2、fig3、fig4、fig5、fig6 均为折线/柱状图，原文未附数值表；从图上估读的 ASR 与 destruction rate 只能作趋势参考，不是可引用的精确数字。
2. **fig1 的示例图**：fig1 是 Inception-v3 上 ε=16 的单张图定性演示（含置信度标签），不能替代 Table 1–3 的统计结果。
3. **27 张 page-02-image-* 位图**：这些是 PDF 文本层对 fig1 各子图与文字块的拆分嵌入，与 fig1-demonstration.png 同源，重复引用不增加证据。

## R5 禁止

1. **禁止把裁切图重新裁切后覆盖原文件**：需要调整裁切框须改 `extraction.json` 的 `--figure` 参数并重跑 `wiki.py extract`，且必须带齐全部 6 组图参数。
2. **禁止在译本中漏引原文引用的位图**：译本校验会核对 `page-02-image-*` 的图片链接，漏引会导致翻译层报错。
