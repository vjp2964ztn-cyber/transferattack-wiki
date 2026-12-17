---
type: Spec
title: assets · 本层规则
description: 本篇 32 个图表文件的来源、可重抽方式与引用边界。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-17T09:24:58+08:00
review_after: 2027-06-15
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)；收录标准见 [../spec.md](../spec.md)。

## R4 归属

**进本层**：
- `paper.pdf` 文本层直接嵌入的 26 张图：8 张 Figure 1 热力图（page-01-image-01..08）、18 张 Figure 3 框架图碎片（page-05-image-01..18）。
- 6 张矢量图裁切，由 `wiki.py extract --figure` 从 PDF 对应页生成并登记在 `extraction.json`：fig-sim-scale-m（Fig2，method，第 4 页）、fig-usm-lower-bound（Fig4，experiment，第 6 页）、fig-usm-upper-bound（Fig5，第 6 页）、fig-usm-vs-sim（Fig6，第 8 页）、fig-mix-range（Fig7，第 8 页）、fig-simm-vs-admix（Fig8，第 8 页）。
- Table 1 是文本层表格（在 `experiment.md`），不作为图片归档。

**不进本层**：从网页重下的外部图、手动 PS 过的图、截图替代的矢量图。裁切只认 `--figure` 生成的版本，以保证可由 PDF 重抽。

## R2 不算证据

1. **裁切图里的示意标注不算实验数字**。Fig-sim-scale-m 等曲线图只给趋势；精确数值以 `experiment.md` 的 Table 1 为准。
2. **Figure 1 热力图是定性可视化**。红区「显著」是作者用 Grad-CAM 类方法给出的解释，不构成 US-MM 更优的量化证据。
3. **Figure 3 框架图碎片（page-05-image-*）是机制示意**，其中的 `L`、`H`、`r` 标注不代替方法章节的公式 (6)–(9)。

## R5 禁止

1. 不得手工覆盖 `--figure` 生成的裁切图；需要改边界就改 `extraction.json` 的坐标后重跑 `wiki.py extract`。
2. 不得在 `assets/spec.md` 的 YAML `description` 里写冒号后接值（会被 YAML 解析成嵌套映射）——用自然语言整句。
3. 不得让译本引用不存在的图片名；每张裁切图须同时出现在英文章节页与 `human/zh-CN` 对应章节，链接到同一文件名。
