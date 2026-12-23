---
type: Spec
title: assets · 本层规则
description: SAPR 的 12 个图表文件——5 张按 PDF 坐标裁切的图（方法流程、VGG16 迁移、P 扫描、gradcam、对抗样本）与 7 张 PDF 内嵌位图。规定裁切归属与不得手改数字。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-20T18:44:00+08:00
review_after: 2027-06-18
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)。

## R4 归属

**裁切图（按 PDF 点坐标、左上原点裁出）**：

- `fig1-sapr-procedure.png`：PDF 第 1 页右栏，SAPR 方法流程示意（Transformer block 内 embedded patches 在第 l 层注意力按概率 P 重排、p_l≤P 才重排）。归属 [Introduction](../introduction.md)，因图 1 在第 1 页 introduction 区内。
- `fig2-vgg16-transfer.png`：PDF 第 5 页顶部，MIM/DIM/SIM 在 8 个白盒 ViTs 上对 VGG16 黑盒的柱状图（含 SE 与 SAPR+SE 对比）。归属 [Experiment](../experiment.md)。
- `fig3-probability-threshold.png`：PDF 第 5 页左栏，11 白盒 ViTs 用 MIM 按 P 扫描的迁移曲线。归属 [Experiment](../experiment.md)。
- `fig4-gradcam.png`：PDF 第 6 页顶部，MIM / MIM+SE / MIM+Ours 在 T2T-vit-24 上迭代中的 gradcam 与 ResNet50 干净图对照。归属 [Experiment](../experiment.md)。
- `fig5-adversarial-examples.png`：PDF 第 6 页左栏，DeiT-B/16 上生成的对抗样本与 MS-SSIM 分数。归属 [Experiment](../experiment.md)。

**PDF 内嵌位图**：`page-01-image-01.png`、`page-05-image-01.png`…`page-05-image-04.png`、`page-06-image-01.png`、`page-06-image-02.png`，由 ingest 从 PDF 文本层嵌入图像自动提取，按所在页命名，归属对应章节的原文块。

## R2 不算证据

1. **裁切图是定位辅助，不是独立数据**：fig2/fig3 的柱状图与曲线是图形化结果，文本层无法逐格抽取；正文与速览中的数字来自 Table 1 与作者叙述，不得从裁切图目测反推精确数字。
2. **fig4 的 gradcam 是单次可视化**：单模型、单样本、单次迭代过程的定性观察，不构成统计证据。
3. **fig5 的 MS-SSIM 是单图指标**：且 SIM 组合后下降（0.9534→0.9516），不能作"普遍提升图像质量"的证据。

## R5 禁止

1. **不得手改裁切图或内嵌位图**：图片是 PDF 归档的忠实副本，不得裁剪掉不利数据、不得重绘。
2. **不得把裁切图的 fig 号与内嵌位图混淆**：fig1–fig5 是本次按坐标裁出的图，page-* 是 PDF 原生嵌入图；引用时按 assets/index.md 的清单。
3. **不得从 fig2/fig3 目测填 Table 1 的数字**：精度不够，且 P 扫描（60 黑盒）与 Table 1（9 目标）口径不同。
