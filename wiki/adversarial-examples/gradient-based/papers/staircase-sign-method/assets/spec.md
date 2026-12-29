---
type: Spec
title: assets · 本层规则
description: S2M 归档图片的归属与限制：第 1 页 2 条示例图带（Fig 1 的两行）、第 5 页 3 张扰动热力图（Fig 3 的 a/b/c）；矢量图（Fig 2、Fig 4–7）与表 1–9 不在归档图片里。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-29T22:18:00+08:00
review_after: 2027-06-01
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)。本层只写本篇归档图片特有的边界：五个文件各对应哪张图的哪一部分、哪些图根本没被提取。

## R4 归属

进本层的是 `wiki.py ingest` 从 PDF 提取的 5 个嵌入位图：

- **第 1 页 2 张（`page-01-image-01.png`、`page-01-image-02.png`，各 1182×382）**：Fig 1 的两条示例图带，每条 3 格（Clean / I-FGSM / I-FGS2M(Ours)）。`-01` 是第 1 行（Brake: 95% / Brake: 42% / Water bottle: 25%），`-02` 是第 2 行（Electric locomotive: 87% / Electric locomotive: 34% / Megalith: 19%）；预测标签与置信度印在位图内。提取清单里 `section` 为 `null`。
- **第 5 页 3 张（`page-05-image-01..03.png`，各 640×480）**：Fig 3 的三张扰动热力图——`01` 是 (a) 无 SM 与 S2M 的集成梯度，`02` 是 (b) SM 扰动，`03` 是 (c) S2M（K=64）扰动；右下角的平均余弦相似度 1.00/0.64/0.84 是 PDF 文本层，不在 PNG 里。`section` 为 `null`。

**不在归档图片里**：Fig 2（sign 与 staircase sign 函数图及方向示意）、Fig 4（K 的 Ensemble 消融）、Fig 5（K 的 Hold-out 消融）、Fig 6（余弦相似度柱状图）、Fig 7（K 的 AoE 消融）都是矢量图，未被嵌入图提取捕获；表 1–9 与算法 1 在文本层。需要看这些图请回原 PDF 第 3、6、7、9、13 页。

不进本层的是「从热力图色块读出的余弦值」或「从示例图照片读出的攻击效果」——那属于读图推断，不能当原文数值引用。

## R2 不算证据

1. **Fig 1 只是两组单样本示例**：两条图带各 3 格，没有 ASR、扰动幅度或感知指标；图上标签是「预测类别: 置信度」，不能当迁移性数值证据。[Fig 1，PDF 第 1 页](../paper.pdf#page=1)。
2. **Fig 3 的热力图没有数值标签**：1.00/0.64/0.84 是 PDF 文本层的平均余弦相似度（首次迭代、1000 张图）；只凭色块不能读出「S2M 把方向改进了多少」或任何 ASR。[Fig 3，PDF 第 5 页](../paper.pdf#page=5)。
3. **Fig 2、Fig 4–7 不在归档图里**：本层没有它们的位图，不能把别的 PNG 当作它们；引用这些图的趋势只能回原 PDF，且它们本身没有数值表。[Fig 2/4/5/6/7，PDF 第 3、6、7、9、13 页](../paper.pdf#page=6)。

## R5 禁止

1. **禁止按文件序号推图号**：`page-01-image-01/02.png` 是 Fig 1 的两行，`page-05-image-01/02/03.png` 是 Fig 3 的 (a)/(b)/(c)，不是 Fig 1–5 的编号。
2. **禁止声称归档图覆盖了本文全部图表**：5 个文件只覆盖 Fig 1 与 Fig 3；Fig 2、Fig 4–7 与表 1–9 不在其中。
3. **禁止从 Fig 3 色块读出精确余弦值**，或从 Fig 1 示例图判断 ASR/迁移性。
4. **禁止把 Fig 1 的两条图带拼成 6 张独立图片或改写成 6 个样本**；它是 2 行 × 3 列的同一张图。
5. **禁止在原文块内修图、补画缺失的 Fig 2/4–7**；图片不可编辑。
