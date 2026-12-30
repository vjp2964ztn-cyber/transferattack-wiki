---
type: Spec
title: assets · 本层规则
description: MultiANDA 归档图片的归属与限制：第 1 页 12 张嵌入图全部是 Fig 1 的 2 行 × 6 列示例格（x_adv 与 δ，VMI-FGSM / ANDA / MultiANDA），行列映射已由 PDF 图片坐标确定；Fig 2–4 为矢量图未提取，表 1–2 与算法 1 在文本层，附录不在本 PDF。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-30T19:05:00+08:00
review_after: 2027-06-01
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)。本层只写本篇归档图片特有的边界：12 个文件各对应 Fig 1 的哪一格、哪些图根本没被提取、为什么不能按文件序号推图号。

## R4 归属

进本层的是 `wiki.py ingest` 从 PDF 提取的 12 个嵌入位图（`page-01-image-01..12.png`），全部位于第 1 页，都是 Fig 1 的 2 行 × 6 列示例格。列标题（`x_adv(VMI-FGSM)`、`δ(VMI-FGSM)`、`x_adv(ANDA)`、`δ(ANDA)`、`x_adv(MultiANDA)`、`δ(MultiANDA)`）在 PDF 文本层，不在 PNG 里；第 1 行是「fool all selected normally trained models」的蜂鸟样本，第 2 行是「fool all selected defense models」的紫花样本。提取清单里 `section` 全为 `null`。

行列映射由 PDF 第 1 页的图片 XObject 坐标确定（y=480.1 为第 1 行，y=442.4 为第 2 行；x 从 317.0 到 504.1 为第 1–6 列；pypdf `page.images` 按字典序 Im1、Im10、Im11、Im12、Im2… 命名，故文件序号不等于版面顺序）：

| 文件 | PDF 对象 | 尺寸 | 行 | 列 |
|---|---|---|---|---|
| `page-01-image-12.png` | Im9 | 150×150 | 1（蜂鸟，正常模型） | x_adv(VMI-FGSM) |
| `page-01-image-03.png` | Im11 | 150×150 | 1 | δ(VMI-FGSM) |
| `page-01-image-06.png` | Im3 | 150×150 | 1 | x_adv(ANDA) |
| `page-01-image-01.png` | Im1 | 150×150 | 1 | δ(ANDA) |
| `page-01-image-10.png` | Im7 | 299×299 | 1 | x_adv(MultiANDA) |
| `page-01-image-08.png` | Im5 | 299×299 | 1 | δ(MultiANDA) |
| `page-01-image-02.png` | Im10 | 150×150 | 2（紫花，防御模型） | x_adv(VMI-FGSM) |
| `page-01-image-04.png` | Im12 | 150×150 | 2 | δ(VMI-FGSM) |
| `page-01-image-07.png` | Im4 | 150×150 | 2 | x_adv(ANDA) |
| `page-01-image-05.png` | Im2 | 150×150 | 2 | δ(ANDA) |
| `page-01-image-11.png` | Im8 | 299×299 | 2 | x_adv(MultiANDA) |
| `page-01-image-09.png` | Im6 | 299×299 | 2 | δ(MultiANDA) |

**不在归档图片里**：Fig 2（3 张图 300 步的 t-SNE）、Fig 3（成功骗过目标模型数的柱状图）、Fig 4（δ̄ vs 采样样本的六组柱）都是矢量图，未被嵌入图提取捕获；表 1–2 与算法 1 在文本层；附录不在本 PDF。需要看这些图请回原 PDF 第 4、7 页。

不进本层的是「从示例图或扰动图读出的攻击效果 / 迁移性数值」——那属于读图推断，不能当原文数值引用。

## R2 不算证据

1. **Fig 1 只是两个单样本示例**：2 行 × 6 列，没有 ASR、扰动幅度或感知指标；题注说「fool all selected ... models」但未给具体置信度或分类结果，不能当迁移性数值证据。[Fig 1，PDF 第 1 页](../paper.pdf#page=1)。
2. **δ 格的扰动图不能读数值**：白底比例只反映扰动像素的多寡，不能读出 ‖δ‖、ε 或任何 ASR；颜色深浅也不是量化色标。[Fig 1，PDF 第 1 页](../paper.pdf#page=1)。
3. **Fig 2–4 不在归档图里**：本层没有它们的位图，不能把别的 PNG 当作它们；引用这些图的趋势只能回原 PDF，且它们本身没有数值表（Fig 3 只有三个可读数字，Fig 4 只有柱高）。[Fig 2/3/4，PDF 第 4、7 页](../paper.pdf#page=7)。

## R5 禁止

1. **禁止按文件序号推图号或行列**：`page-01-image-01..12.png` 是 Fig 1 的 12 个格，不是 Fig 1–12 的编号；行列必须按上表（PDF 坐标），不能按文件名顺序。
2. **禁止声称归档图覆盖了本文全部图表**：12 个文件只覆盖 Fig 1；Fig 2–4、表 1–2 与附录不在其中。
3. **禁止从 Fig 1 示例图判断 ASR/迁移性**，或从 δ 格白底比例读出精确扰动量。
4. **禁止把 Fig 1 的 12 格拆成 12 个独立样本或改写成 12 张图**；它是同一张 2 行 × 6 列图。
5. **禁止在原文块内修图、补画缺失的 Fig 2–4**；图片不可编辑。
