---
type: Spec
title: assets · 本层规则
description: 本篇图表归档：Fig.1/2/3/4/5 共 7 张均为嵌入位图，逐张归档；Table 1–7 是文本表格，留在章节页原文块。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-17T10:25:00+08:00
review_after: 2027-06-16
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)；篇级规则见 [论文 spec](../spec.md)。

## R4 归属

**进本层**：PDF 里可被单独引用的一手图像对象——本篇 7 张图全部由提取器按嵌入位图导出，无矢量图、无需 `--figure` 裁切：
- `page-02-image-01`（Fig.1，PDF 第 2 页）：一张对抗样本在三个黑盒模型上的扰动与置信度；
- `page-03-image-01`（Fig.2，第 3 页）：TIM 在 shift size 5–25 下两行图像（第一行逐渐模糊，第二行条纹图保持稳定）；
- `page-03-image-02`（Fig.3，第 3 页）：多样性尺度 340–500 下 diverse example 的梯度可视化（黑条为零值）；
- `page-08-image-01`（Fig.4，第 8 页）：value fitting 与 region fitting 十步迭代的扰动可视化（两行）；
- `page-11-image-01/02/03`（Fig.5(a)(b)(c)，第 11 页）：RDI-FGSM、RDI-MI-FGSM、TI-RDIM 随 diversity scale 变化的黑盒成功率曲线。

**不进本层**：Table 1–7（PDF 第 10、12–14 页）是文本表格，已由提取器写入 `experiment.md` 的原文块，不是图像；不得另外裁成图片造成第二个版本。Fig.5 被切成三张是提取事实，逐张保留。

## R2 不算证据

1. **Fig.1/2/3/4 是机制示意，不是成功率证据**：Fig.1 是单个样本展示，Fig.2 是 TIM 对不同图像的模糊效果对比，Fig.3 是梯度可视化，Fig.4 是扰动纹理对比；均无成功率口径，不能用来支撑「RDIM 更迁移」的数字结论。
2. **Fig.5 只能看趋势，不能读精确值**：三条曲线为 320–520 区间的折线，正文与 caption 对区间写法不一致（320–500 vs 超过 520）；引用具体成功率以 `experiment.md` 的 Table 2 为准，不从图上目测读数。
3. **表格数字以 PDF 目视为准**：Table 2–5 在 `experiment.md` 抽取块中行序错乱（双栏拼接），Fig. 及 assets 中亦无表格图像；引用前必须回 PDF 第 12–14 页核对。

## R5 禁止

1. **不手改 `pdf-extraction` 块与裁切图的对应关系**：图表页码由 `extraction.json` 管，重抽用 `wiki.py extract`，不手工搬动 PNG。
2. **不重复归档同一图**：Fig.5 的三张子图是三个独立曲线面板，逐张保留但不得再合成一张「完整 Fig.5」覆盖它们——那会造出无法由 PDF 直接复现的版本。
3. **不把 Fig.1 的单样本展示当作迁移性证据**：它只展示一个对抗样本在三个黑盒模型下的预测分布。
