---
type: Spec
title: assets · 本层规则
description: LAMP 图表归档的归属与读图口径：8 张裁切主图与 37 张嵌入分格的对应关系。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-15T19:41:38+08:00
review_after: 2027-06-01
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)。

## R4 归属

本目录收 45 个文件，全部来自本论文 `paper.pdf`：

- 8 张手工裁切的矢量主图：`fig1-overview`（第 1 页）、`fig2-methodology`（第 4 页）、`fig3-hyperparameters` 与 `fig4-attention-maps`（第 7 页）、`fig5-contagious-attention` 与 `fig6-asr-epoch`（第 9 页）、`fig7-position-original`（第 12 页）、`fig8-position-flipped`（第 13 页）。裁切框记录在 `extraction.json` 的 `figure_requests` 中，可用 `wiki.py extract` 重抽。
- 37 张 `page-NN-image-MM.png` 是 PDF 内嵌位图自动抽出的分格：第 1 页 19 张（Fig. 1 的位图组件）、第 4 页 7 张（Fig. 2 的位图组件）、第 7 页 7 张（Fig. 3/Fig. 4 的位图组件）、第 12 页 2 张与第 13 页 2 张（Fig. 7/Fig. 8 的两张示例照片）。

表格（Table 1–12）不单独截图归档；数值以 `experiment.md`、`appendix.md`、`reference.md` 的原文块为准，按 PDF 页码定位。

## R2 不算证据

1. **Fig. 1、Fig. 2 是示意图，Fig. 4、Fig. 7、Fig. 8 是单例可视化**，不作成功率证据；Table 1、Table 6 的数字才是主证据。
2. **Fig. 3、Fig. 5、Fig. 6 只有曲线/柱状图，PDF 文本层没有逐点数值**；引用时写「图读数」，不报精确百分点，不从图上反推未给出的数字。
3. **第 1、4、7、12、13 页的 `page-*` 分格是同一批图的嵌入组件**，不是独立实验图；不能把 37 张分格当成 37 个证据。
4. **Fig. 3 顶部图例含 6 个目标模型**，3b 正文只说 Mantis-CLIP / Mantis-Eval；引用曲线属于哪个模型/数据集时以原图注与正文为准，不自行指派。

## R5 禁止

1. 用重绘图、截图或另存图片替换归档原图；重抽后文件名与页码必须仍能对应 PDF。
2. 把图注里的「LAMP outperforms all baselines significantly in all settings」当成统计检验；原文没有方差、种子数或显著性检验。
3. 在章节页的 `pdf-extraction` 块里手工补图注或改图号；图注以 PDF 为准，修订只能通过 `wiki.py extract` 重抽。
