---
type: Spec
title: assets · 本层规则
description: 本篇图表归档：Fig.1/2/3/6 为嵌入图逐张归档，Fig.4/5 为矢量图须用裁切复现，表格留在章节页原文块。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-16T19:26:00+08:00
review_after: 2027-06-16
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)；篇级规则见 [论文 spec](../spec.md)。

## R4 归属

**进本层**：PDF 里可被单独引用的一手图像对象——嵌入位图（`page-NN-image-MM.png`）与 `--figure` 裁切的矢量图（`fig-*.png`）。本篇包含：
- `page-02-image-*`（18 张，Fig.1 的 benign/masked 显著性与三模型 saliency 子图）、`page-03-image-01`（Fig.2 pipeline）、`page-05-image-01`（Fig.3 掩码演化）、`page-08-image-*`（9 张，Fig.6 对抗样本示例）为嵌入位图；
- `fig-patch-size-mask-number`（Fig.4，patch size/mask number 曲线，PDF 第 5 页）、`fig-ablation-de`（Fig.5，消融柱状图，PDF 第 6 页）为矢量图裁切，坐标记录在 `../extraction.json` 的 `figure_requests`，可由 `wiki.py extract` 复现；
- `page-10-image-*`（2 张，作者简介照片）虽非实验对象，属原文图像，一并归档。

**不进本层**：Table I–VII（PDF 第 7–9 页）是文本表格，已由提取器写入 `../experiment.md` 的原文块，不是图像；不得另外裁成图片造成第二个版本。

## R2 不算证据

1. **别拿 Fig.1/Fig.3 的显著性图当迁移率证据**：它们只是作者用 smoothgrad 做的可视化，用来支撑「背景=模型特定区域」的解释；聚集成簇不等于攻击成功。
2. **别拿 Fig.6 的单张对抗样本当成功率**：那是三个个案展示（benign / S²I-MI-DTS / LPM-S²I-MI-DTS），无标注、无成功率口径。
3. **矢量裁切图的数值须回原文块核对**：Fig.4/5 的曲线/柱子由 PDF 矢量绘制，裁切仅便于查看；引用具体数字以 `experiment.md` 的原文块与 Table I–VII 为准，不从图上目测读数。

## R5 禁止

1. **不手改 `pdf-extraction` 原文块与裁切图的对应关系**：图表页码、起始页由 `extraction.json` 管，重抽用 `wiki.py extract`，不手工搬动 PNG。
2. **不把作者简介照片当方法/实验结果引用**：`page-10-image-*` 只作归档完整性，不进速览的结果或方法栏。
3. **不重复归档同一图**：Fig.1 被切成 18 张嵌入图是提取事实，逐张保留但不得再拼一张「完整 Fig.1」覆盖它们——那会造出无法由 PDF 直接复现的版本。
