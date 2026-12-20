---
type: Spec
title: assets · 本层规则
description: 本篇 3 张裁切图与 39 张嵌入位图的归属与效力；可视化不给数值，曲线图读数只作趋势。未写明的条款继承上级。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-20T17:48:00+08:00
review_after: 2027-06-01
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)。

## R4 归属

**归本目录**：3 张按图号裁切的矢量图——fig1-ig-attention（第 3 页，方法，原图与 ResNet50/InceptionV3/DenseNet121 的 IG 对比）、fig2-sign-approximation（第 5 页，方法，`‖sign(IG)−sign(∇f)‖` 与 `‖sign(RIG)−sign(∇f)‖` 相对频率分布）、fig3-ig-before-after（第 6 页，方法，TAIG-S/R 攻击前后 IG/RIG 变化）；以及 39 张 PDF 内嵌位图：page-03-image-01..04（Fig.1 的四张照片/热力图碎片）、page-05-image-01（Fig.2 的分布曲线）、page-06-image-01（Fig.3 的 2×4 图组）、page-17-image-01（附录 A.4 组合示意）、page-23-image-01..12（附录 A.8 可视化原图）、page-24-image-01..08、page-25-image-01..06、page-26-image-01..06（附录可视化续）。

**不归本目录**：Table 1–4 是正文表格，读数值回 Experiment 章节页，不另裁成图片计数；附录 Table 5–13 的数值以附录文字层为准，不把可视化截图当数值表。

## R2 不算证据

1. fig1 与 fig3 是定性可视化，只能说明「不同模型 IG 相似」「攻击显著改变 IG」，不能替代 ASR 数值。
2. fig2 的 68%/58% 同号率是中间量，作者明说近似精度不是目标；图上读数不能写成「因为更准所以更迁移」。
3. 嵌入位图是裁切图对应区域的原始碎片，与 fig1/fig2/fig3 不是彼此独立的证据，不重复计数。
4. 附录 page-23..26 的可视化图组只对 A.8 的定性结论有效，不含逐点数值，不作精确数字证据。
5. 裁切图坐标以 PDF 左上为原点、单位为点；坐标偏差会把正文文字裁进图里，按 fig 内容核对后再引用。

## R5 禁止

1. 重抽时必须照抄 `extraction.json` 中的全部 `--figure` 参数，否则裁切图回退为 0 或坐标错误。
2. 不手改任何 PNG，也不删除嵌入位图；要改只能由 `wiki.py extract` 重生成。
3. 不把表格单独裁成图片冒充一手数据表。
4. 不把 Fig.2 曲线的图上读数写成精确数值，精确口径以正文文字与表为准。
