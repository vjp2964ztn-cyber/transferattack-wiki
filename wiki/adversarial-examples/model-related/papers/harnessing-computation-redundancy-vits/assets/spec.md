---
type: Spec
title: assets · 本层规则
description: 13 个归档图里只有 6 张是数据曲线/附录图（含裁切的 Fig 6），另 7 张是装饰图标与 Fig 1 示意图；装饰图不能当证据，曲线图只能作趋势读数。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-21T16:22:00+08:00
review_after: 2027-06-01
---

# assets · 本层规则

全库通用规则见 [spec](../spec.md)。本层只写这批图表的一件事：12 个文件里多数不是可引用证据，须按目视内容分组。

## R4 归属

进本层的是从 PDF 提取的 12 个嵌入图、1 个裁切的矢量图（Fig 6）与索引 [index.md](index.md)。按目视内容分三组：

- **可作趋势证据的曲线/示意图（5 个）**：`page-03-image-01.png` 是 Fig 1 方法总览（每层选操作、Learn to redundantize、Ghost MoE、Permuting Attention Heads、Clean Token、Sparsifying Attention Weights）；`page-04-image-01.png` 是 Fig 2 注意力权重丢弃比率 vs 各目标 ASR；`page-05-image-03.png` 是 Fig 3 层置换概率 p 与头置换比例 r 的消融；`page-06-image-03.png` 是 Fig 4 干净 token 比例消融；`page-06-image-04.png` 是 Fig 5 ghost MoE 的专家数 E 与 dropout rate 消融；`page-15-image-01.png` 是 Fig 7 附录的 token/结构丢弃下 top-1 精度（四子图）。其中 Fig 1 是示意图，不提供数值。
- **装饰图标（6 个）**：`page-04-image-02.png`、`page-05-image-01.png`、`page-06-image-01.png` 是同一张弓箭图（512×512）；`page-05-image-02.png`、`page-06-image-02.png`、`page-07-image-01.png` 是同一张天平图（1920×1920）。这些是论文排版用的装饰素材，与结果无关。
- **不构成数据的其他图**：见上两组，无第三类。

不进本层的是「从曲线里目测出的精确数值」。Fig 2–5 的消融结果只在图里、不在 PDF 文本层，只能作趋势描述；精确数须回正文表 1/2。

## R2 不算证据

1. **装饰图标不算图表证据**。弓箭与天平图共 6 个文件，虽尺寸合格（512² / 1920²），但不携带任何实验数据；把它们算进「12 个图表」会高估证据量。
2. **Fig 2–5 的曲线只能作趋势读数**。正文只给「r≤0.4 白盒仍高」「E 增大一致变好」等方向性描述，没有把曲线数值列成表；从像素位置反推的百分比不构成可引用数字。
3. **Fig 7 的 top-1 精度曲线不直接等于攻击成功率**。附录用干净模型在 token/结构丢弃下的分类精度论证冗余存在，与 §3.3 的攻击实验是两类量；不能用「丢 50% token 精度还高」直接推出「攻击成功率必然高」。
4. **Fig 3 的 p=0.5/r=1.0 退化是单点观察**。图里只有一条曲线在该组合下降，正文称「excessive disorder」；没有重复实验或方差，不能当成普遍规律。

## R5 禁止

1. **禁止按文件序号推断图号**。`page-04-image-01.png` 是 Fig 2 而不是「图 4.1」，`page-05-image-03.png` 才是 Fig 3；序号只是 PDF 嵌入顺序，必须先目视确认。
2. **禁止把 12 个文件数当「图表丰富」的证据**。其中 6 个是装饰图标、1 个是示意图，真正的数据曲线只有 5 张。
3. **禁止从曲线图目测精确 ASR 数值并写成表**。这类数字不在文本层，无法核对；引用消融趋势时只写方向，不写具体点数。
