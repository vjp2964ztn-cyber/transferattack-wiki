---
type: Spec
title: assets · 本层规则
description: 本篇 16 张资产含 Fig.1 的 10 张位图碎片与 5 张矢量裁切图、1 张空白碎片；只有 5 张裁切图按章节入原文块，图读数不可当数值证据。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-17T15:20:00+08:00
review_after: 2027-06-01
---

# assets · 本层规则

全库通用规则见 [知识库宪法](../../../../../spec.md)；收录与图表可重取要求见 [论文收录规则](../../spec.md)。

本层只记本篇图表特有的陷阱。

## R4 归属

16 个资产分三类：

- `page-01-image-01..10.png`：Fig. 1 的 10 块嵌入位图（3 行×3 列 Grad-CAM 热度图 + 1 列对抗图像），由 ingest 自动抽出；不单独分配章节，按 `extraction.json` 的 assets 映射保留。
- `fig1-visual-comparison.png` 与 `fig2`–`fig5`：矢量图由 `wiki.py extract --figure` 按 PDF 点坐标裁切，分配在 introduction（Fig. 1）/ method（Fig. 2）/ experiment（Fig. 3–5），出现在对应章节原文块与译本中。
- `page-03-image-01.png`：920 字节的空白/透明碎片（公式字符或装饰的 XObject 误抽），无可见内容；重抽会复现，不参与阅读，也不作为图表计数依据。

`[我的]` 重抽时以 `extraction.json` 的 `figure_requests` 与 assets 映射为准，不按文件序号猜测；Fig. 1 的 10 块位图与 `fig1-visual-comparison.png` 是同一图的碎片与合成版，引用 Fig. 1 用合成版。

## R2 不算证据

1. **图读数当数值**。Fig. 3（λ）、Fig. 4（层与层组合）、Fig. 5（p₁/p₂）的曲线/曲面没有配套数值表；「[1.0,1.5] 最优」「中间层最好」「大 p₁ 配小 p₂」之外的具体数字只能标图读数。
2. **Grad-CAM 当定量证据**。Fig. 1 是源 Inc-v3、目标 Vgg-16 的定性对比（VIM/FIA/FMAA 三行，Iteration 0/5/10 与对抗图），没有成功率或特征距离数值，不能用来量化「更有效扰动类别相关特征」。
3. **空白碎片**。`page-03-image-01.png` 无渲染内容，不能据其存在推断方法章节有独立示意或公式图被漏抽。
4. **图 2 的示意图不是实验**。Fig. 2 只画 (a) 现有固定 β 与 (b) 每步 β_t→β_{t+1} 的流程对照，属于方法示意，不能当作消融证据。

## R5 禁止

1. **把 Fig. 1 的 10 块位图当作 10 张独立图计数**；图表数按 5 个图号（Fig. 1–5）与 16 个文件分别说明。
2. **为 Fig. 3/4/5 臆造逐点数值**；任何精确到 0.1 的读数都不存在于正文或表格。
3. **把 Fig. 2 的 (a)/(b) 流程差异写成性能差异**；它是固定 β 与动态 β 的机制对比，不含成功率。
4. **用未分配章节的 `page-01-image-*` 碎片替代合成图引用**。
