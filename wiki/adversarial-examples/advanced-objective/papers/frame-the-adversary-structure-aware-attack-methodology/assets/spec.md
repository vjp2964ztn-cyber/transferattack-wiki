---
type: Spec
title: assets · 本层规则
description: 本篇 19 个图表文件的分节归属与裁切/嵌入结构；嵌入位图按原页分节，不当作独立证据。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-16T11:00:00+08:00
review_after: 2027-06-01
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)。本层记录本篇 19 个图表文件的归属与使用边界。

## R4 归属

- **introduction**：`fig1-evaluation.png`（第 2 页 Fig. 1 的裁切矢量图，含 (a) ImageNet 单例与 SSIM/ASR、(b) 空间/频域表示）；`page-02-image-01.png`、`page-02-image-02.png`（Fig. 1a 的图像/位图层，属 Fig. 1 组成，不单独引用）。
- **method**：`fig2-evaluation.png`（第 6 页 Fig. 2，含 (a) CIFAR100 单例与 SSIM/ASR、(b) 空间/频域表示）；`page-06-image-01.png`、`page-06-image-02.png`（Fig. 2a 的位图层，不单独引用）。
- **experiment**：`fig3-heatmaps.png`（第 8 页 Fig. 3，含 (a) ImageNet 与 (b) CIFAR100 的预训练/RobustBench 热图）；`page-08-image-01.png`、`page-08-image-02.png`（Fig. 3 的位图层，不单独引用）。
- **appendix**：`fig4-examples.png`（第 13 页 Fig. 4，ImageNet/CIFAR100 示例）；`fig5-heatmaps.png`（第 15 页 Fig. 5，ImageNet ε=8/255）；`fig6-heatmaps.png`（第 16 页 Fig. 6，CIFAR100 ε=16/255）；`fig7-spectral.png`（第 18 页 Fig. 7，空间/频域表示）；`page-13-image-01.png`、`page-13-image-02.png`（Fig. 4 位图层）；`page-15-image-01.png`、`page-16-image-01.png`（Fig. 5/6 位图层）；`page-18-image-01.png`、`page-18-image-02.png`（Fig. 7 位图层，属 Fig. 7 组成）。它们都不单独引用。
- **无 section=None 项**：19 个文件均有归属；若重抽后出现 None，先核对 `extraction.json` 与本规则，不擅自改归属。

## R2 不算证据

1. **把分格位图（`page-*`）当独立图或独立实验结果**。它们是 Fig. 1/2/3/4/5/6/7 的组成层（图像、热图色块或图例），单张只有像素内容，无独立数值。
2. **把裁切图内的图内文字与色块读数当正文数值**。`fig3`/`fig5`/`fig6` 只有热图色块与轴标签，无逐格数值；`fig1`/`fig2`/`fig4` 的 SSIM/ASR 是单例数字，不能当多样本统计；正文 Table 1/2 才是作者汇总的数。
3. **用热图色块估读 ASR**。颜色深浅只作趋势；引用具体数字必须回到 Table 1/2 或正文，且注意对角线（白盒）与非对角（黑盒）同色阶。
4. **把 `fig1`/`fig2`/`fig4` 的图注当机制证据**。图注中「best of both worlds」「strategically-placed energy localization」是作者表述，不等于频域分析的实测结果。

## R5 禁止

1. **移动或改名图表文件**：19 个文件的 section 归属由 `extraction.json` 决定，跨章节拷贝会造成索引重复（宪法 R4/R5.4）。
2. **删除任一 `page-*` 位图层**：它们是 Fig. 1–7 的组成层，删除后与 PDF 重抽结果不一致（论文层 R9）。
3. **把 `fig3`/`fig5`/`fig6` 说成数值表**：它们只是热图；Table 1/2 的 Average 来自非对角，不能从图里逐格核对。
4. **把 `fig7` 当作 Fig. 4 的重复图**：Fig. 7 是 Fig. 4 样本的空间/频域表示，图注与子图 (a) ImageNet、(b) CIFAR100 独立成图。
