---
type: Spec
title: assets · 本层规则
description: SmuDPatch 论文 6 个嵌入位图（Fig. 1–4）的分节归属、单图组成与引用边界；无裁切图、无附录图。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-16T10:30:00+08:00
review_after: 2027-06-01
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)。本层记录本篇 6 个图表文件的归属与使用边界；均为 PDF 内嵌位图，没有 `--figure` 裁切图，归档 PDF 也无附录图表。

## R4 归属

- **abstract**：`page-01-image-01.png`（第 1 页 Fig. 1 整图）= (a)/(b) LLaVA-NeXT 对 Pintor 固定方形补丁 vs SmuDPatch 可变形补丁的描述对比 + (c) NAPGuard mAP 柱（64.07 vs 45.97）+ (d) AdvPatchXAI 平均检测准确率柱（89.60 vs 86.54）。因第 1 页由 abstract 章节拥有，manifest 归 `abstract`；内容上属于引言动机，引用时写 Fig. 1 并标 PDF 第 1 页/§1 第 2–3 页。
- **method**：`page-05-image-01.png`（第 5 页 Fig. 2 整图）= SmuDPatch 框架总览：(i) Shape Representation（初始圆 → 变异/交叉 → 子代 → 内层优化选出形状）与 (ii) Patch Optimization（仿射变换 A、SGD 更新、模型集成梯度、野外示例）。第 5 页由 method 章节拥有（重抽把 method 起点设为 5:1 后消除与 related-work 的页码重叠）。
- **experiment**：
  - `page-12-image-01.png` = Fig. 3 左图（鲁棒精度对比，Pintor et al. vs SmuDPatch，7 个模型分组柱，纵轴 30–80）；
  - `page-12-image-02.png` = Fig. 3 右图（ASR 对比，纵轴 0–30，同 7 个模型）；
  - `page-13-image-01.png` = Fig. 4a（LLaVA-NeXT 各 patch-0..9 的检测计数：蓝 SmuDPatch vs 橙 Ojaswee et al.）；
  - `page-13-image-02.png` = Fig. 4b（跨形状检测：Train: SmuDPatch / Train: Ojaswee et al. (Square) 下 NASNet/VGG16 的准确率柱，含 SmuDPatch/Circle/Ojaswee 三组）。

## R2 不算证据

1. **柱图读数当精确数字表**。Fig. 3/4 没有坐标数字表、无误差条；正文只给个别读数（765 vs 1704、NAPGuard 45.97/64.07 等）。引用 Fig. 4b 的 NASNet/VGG16 数值只能作「图内约值」，不能当作者报告的精确均值。
2. **把嵌入图里的说明文字/图内数字当正文**。Fig. 1 的 yellow prompt、绿色/红色文本框（“Yes, the image appears…”/“No, the image does not appear…”）、Fig. 2 的管线标签都在图片里，不是章节原有文字块；引用必须回到章节页原文或标注为图内内容。
3. **把 Fig. 1 单个示例当样本统计**。Fig. 1(a)(b) 的两张足球图是抽取示例，不是随机样本；其 caption 与正文的说法不能替代 Table 1/2/3 的统计。
4. **把 page-13-image-01 的 765/1704 当作可比检测率**。它来自每形状每类 2000 图的 “Yes” 响应计数，未给 clean 图假阳性，且正文与图例对橙色系列的归属/出处不一致（见 digest 待核）。

## R5 禁止

1. **改名、移动或删除这 6 个文件**：section 归属由 `extraction.json` 决定；它们与 PDF 重抽结果一一对应（论文层 R9 的第 3 条）。
2. **把两张 Fig. 3/Fig. 4 面板说成一个资产或只嵌一半**：译文必须同时嵌入 `page-12-image-01.png` + `-02`（Fig. 3 左右）和 `page-13-image-01.png` + `-02`（Fig. 4 左右）。
3. **把 `page-05-image-01.png` 当作 related-work 的图**：虽然该图在 PDF 第 5 页顶部、紧邻 §3 标题，它描述 SmuDPatch 框架，归 method；不要把它拆到 3–4 页的 related-work 文本块里引用。
4. **为缺失的附录「补画」图表或把 Fig. 1–4 重命名为 appendix 图**：本归档 PDF 无附录，也不存在 appendix 图。
