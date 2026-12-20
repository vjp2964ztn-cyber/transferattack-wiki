---
type: Spec
title: assets · 本层规则
description: 本篇 4 张裁切矢量图与 2 张嵌入位图的归属与效力；图 1 为 BIM 观察性案例，图 2/3/4 为曲线/柱状图，读数只作趋势，精确数值回表格。未写明的条款继承上级。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-20T18:28:00+08:00
review_after: 2027-06-01
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)。

## R4 归属

**归本目录**：4 张按图号裁切的矢量图——fig1-gradient-decomposition（第 2 页，Introduction，ResNet-18 最后 3 个残差块的跳连/残差梯度分解示意与 BIM 各路径成功率）、fig2-unsecured-transfer（第 7 页，Experiment，8 源模型→VGG19/SE154/IncV3 的 5 方法成功率柱状组图）、fig3-gamma-tuning（第 9 页，Experiment，γ∈[0.1,1.0] 的参数扫描曲线）、fig4-whitebox（第 10 页，Experiment，FGSM/SGM 白盒成功率与 ε 扫描）；以及 2 张 PDF 内嵌位图 page-02-image-01（图 1 的示意图主体）、page-13-image-01（附录图 5 的 6 组干净/对抗样本可视化）。

**不归本目录**：Table 1–7 是正文表格，读数值回 Experiment 章节页，不另裁成图片计数；附录 Table 8–11 是既有工作的实验设置差异表，读文字层，不把可视化截图当数值表。

## R2 不算证据

1. fig1 的跳连路径成功率是 BIM（非 SGM）在单一 VGG19 目标上的观察性案例，未报步数与 γ，不能写成 SGM 方法的成功率或统计证据。
2. fig2/fig3/fig4 都是曲线或柱状图，图上读数只能作趋势（如「更多跳连更迁移」「γ 越小越迁移到某阈值」），精确数值以 Table 1–7 与正文为准。
3. 嵌入位图 page-02-image-01 与 fig1 是同一图的不同提取路径，不是彼此独立证据，不重复计数。
4. 附录 page-13-image-01 只是定性可视化（扰动人眼不可见），不含数值，不作精确数字证据。
5. 裁切图坐标以 PDF 左上为原点、单位为点；坐标偏差会把正文文字裁进图里，按 fig 内容核对后再引用。

## R5 禁止

1. 重抽时必须照抄 `extraction.json` 中的全部 `--figure` 参数，否则裁切图回退为 0 或坐标错误。
2. 不手改任何 PNG，也不删除嵌入位图；要改只能由 `wiki.py extract` 重生成。
3. 不把表格单独裁成图片冒充一手数据表。
4. 不把 fig3 的 γ 曲线读数写成精确成功率，精确口径以 Table 1/3 与正文为准。
