---
type: Spec
title: assets · Admix 图表
description: Admix 图表为矢量绘制，需按登记的裁切框重抽；记录 5 张图的文件名、图号与归属章节。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-06T18:25:00+08:00
review_after: 2027-06-04
---

# assets · Admix 图表

全库通用规则见 [上层 spec](../spec.md)。本目录 5 张图均为 PDF 矢量内容手工裁切，`page.images` 抽不到。

## 图表清单

| 文件 | 图号 | PDF 页 | 归属章节 | 内容 |
|---|---|---|---|---|
| fig1-mixup-admix.png | Figure 1 | 4 | method | mixup 与 admix 在输入空间的机制示意（绿线/绿三角为可能的变换图） |
| fig2-num-sampled.png | Figure 2 | 8 | experiment | 采样图像数 m2 对 Admix / Admix-TI-DIM 迁移性的影响，(a)(b) 两子图 |
| fig3-admix-strength.png | Figure 3 | 8 | experiment | 混合强度 η 的消融，(a)(b) 两子图 |
| fig4-mixup-variants.png | Figure 4 | 8 | experiment | Mixup / Mixup_wlm / Admix_lm / Admix 四者对比柱状图 |
| fig5-cutmix.png | Figure 5 | 8 | experiment | SIM / Cutmix / Admix 对比柱状图 |

## R4 归属

只放从 `paper.pdf` 裁切或抽取的图。正文表格（Table 1–5）在章节页原文块中，不另存图片；它们的数值可从 PDF 文本层复现。

## R2 不算证据

- Figure 2/3/4/5 的曲线与柱值只在图里，文本层无精确数值引用，只能作趋势引用，不能写成精确百分点；
- Figure 4/5 的柱顶数字是作者标注的单次结果，未报种子与方差。

## R5 禁止

- 重抽时省略 `--figure`：会让图表回退为 0。裁切坐标已登记在 `extraction.json` 的 `figure_requests`，照抄即可。
- 把裁切图当作原文证据之外的独立数据来源；它们是同一 PDF 的矢量渲染。
