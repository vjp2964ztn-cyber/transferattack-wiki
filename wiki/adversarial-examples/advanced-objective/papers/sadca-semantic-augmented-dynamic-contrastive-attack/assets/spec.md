---
type: Spec
title: assets · 本层规则
description: SADCA 图表的分节归属与裁切/嵌入结构；嵌入位图按原页分节，不当作独立证据。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-15T20:25:00+08:00
review_after: 2027-06-01
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)。本层记录本篇 51 个图表文件的归属与使用边界。

## R4 归属

- **introduction**：`fig1-overview.png`（第 1 页右栏矢量图，含 (a) SGA、(b) SA-AET、(c) SADCA、(d) 迁移性柱图）。
- **experiment**：`fig2-visualization.png`（第 7 页 Fig. 2 整图，含 VG 与 IC 各 3 例）；`fig3-hyperparameters.png`（第 8 页四联参数曲线）；`fig4-module-ablation.png`（第 8 页九柱消融图）；`page-07-image-01.png` 至 `page-07-image-06.png`（Fig. 2 的 6 张照片/热图分格，属 Fig. 2 组成，不单独引用）。
- **appendix**：`fig5-semantic-augmentation.png`（第 11 页）；`fig6-visualization-examples.png`（第 16 页 4×5 网格）；`fig7-lvlm-visualization.png`（第 17 页 4 组商业 LVLM 描述）；`page-16-image-01.png` 至 `page-16-image-20.png`（Fig. 6 的 20 张原图/对抗图分格）；`page-17-image-01.png` 至 `page-17-image-11.png`（Fig. 7 的对抗图与模型图标分格）。
- **未归属（section=None）**：`page-01-image-01.png`（第 1 页 Fig. 1(d) 的柱图位图层，矢量文字叠在上面）与 `page-11-image-01.png` 至 `page-11-image-06.png`（Fig. 5 的 6 张人物图分格，提取时位于附录章节起点之前）。它们不是章节资产，不作为任何章节的必嵌图，仅作 Fig. 1/Fig. 5 的组成来源。

## R2 不算证据

1. **把分格位图当作独立图或独立实验结果**。`page-07-image-*`、`page-16-image-*`、`page-17-image-*` 是 Fig. 2/6/7 的组成格，单张只有照片/截图内容，看图只能定性，无 ASR 数值。
2. **把裁切图内的图内文字当正文引用**。`fig6`、`fig7` 的裁切框包含图内说明文字（描述句、红色改动词），这些是图中内容，原文正文里没有；引用措辞需回到章节页原文块核对。
3. **用 Fig. 4 柱图读点值**。Fig. 4 无 y 轴数值标签、柱高只能估读，不能当消融数；Fig. 3 亦无数值表。

## R5 禁止

1. **移动或改名图表文件**：51 个文件的 section 归属由 `extraction.json` 决定，跨章节拷贝会造成索引重复（宪法 R4/R5.4）。
2. **删除 `section=None` 的 7 张图**：它们是 Fig. 1 与 Fig. 5 的位图组成，删除后与 PDF 重抽结果不一致（论文层 R9）。
3. **把 `fig5-semantic-augmentation.png` 说成只有图像增强**：Fig. 5 含 (a) 图像局部语义增强与 (b) 文本混合语义增强两半，缺一不可。
