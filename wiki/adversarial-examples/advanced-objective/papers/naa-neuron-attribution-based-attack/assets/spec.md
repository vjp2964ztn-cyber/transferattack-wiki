---
type: Spec
title: assets · 本层规则
description: NAA 图表归档的归属与读图口径。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-06T17:05:00+08:00
review_after: 2027-06-01
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)。

## R4 归属

只放从本论文 `paper.pdf` 抽出的 11 张图：第 1 页 6 张为 Fig. 1 的分格，第 7 页 1 张为 Fig. 2（目标层扫描），第 8 页 4 张为 Fig. 3（n）、Fig. 4（γ）与 Fig. 5（两个热力图分面）。Fig. 5 的两张分面分别对应未防御与对抗训练模型，不合并成一张新图。

表格（Table 1–3）不在 `assets/` 内单独归档；其数值在 `method.md`/`experiment.md` 的原文块里，按 PDF 页码定位。需要引用表格时链接到章节页，不截图替代表格文本。

## R2 不算证据

1. Fig. 1 是注意力可视化，属示例，不作迁移性证据；抽查的鼠标与湖面例子不能替代 Table 1–3 的成功率。
2. Fig. 2–4 的曲线与 Fig. 5 的热力图只有图读数，PDF 文本层没有逐点数值；引用时写「图读数」，不报精确百分点，也不从色块反推未给出的数字。
3. 第 1 页 6 张 299×299 分格是同一幅 Fig. 1 的拆解，不能当成 6 个独立实验图。

## R5 禁止

1. 用重绘图、截图或另存的图片替换归档原图；重抽后文件名与页码必须仍能对应 PDF。
2. 把图注中的「best result is in bold」当作对 Fig. 2–5 的统计检验；原文没有方差、种子数或显著性检验。
3. 在章节页的 `pdf-extraction` 块里手工补图注或改图号；图注以 PDF 为准，修订只能通过 `wiki.py extract` 重抽。
