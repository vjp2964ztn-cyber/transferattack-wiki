---
type: Problem
title: FRO 正文的三处数字与表格不符，另有一处实验缺失无法从 PDF 判定
description: §4.3 的「31 个最佳格」与渲染页数出的 38 格不符、「Swin 只低 0.8%」与表算出的 0.2 不符、表 2 标题的「eight classifiers」与表体 9 列不符。三处都影响引用哪个数。
problem_type: P-CONFLICT
problem_state: open
severity: medium
status: draft
tags: [verification, numbers]
generated:
  by: workbuddy/agent
  at: 2026-12-06T14:32:00+08:00
sources:
- id: t1
  resource: /adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=15
  title: 表 1，五个源块 × 11 个受害模型
- id: sec43
  resource: /adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=13
  title: §4.3 正文的计数与差值表述
- id: t2
  resource: /adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=16
  title: 表 2 的标题与表体
related:
- /adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/experiment.md
- /adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/method.md
- /adversarial-examples/thoughts/problems/P-0008-fro-cwt-sid-row-conflict.md
---

# P-0006 FRO 正文的三处数字与表格不符

## 现象

三处可以逐格核对的不一致，都在同一篇论文内：

**一、「31 个最佳格」与表格加粗不符**。§4.3 写「FRO obtains 31 best black-box results, more than SID, OPS, CWT, SIA, and DeCoWA」。[^sec43] 按 PDF 第 15 页表 1 的加粗格逐块数：ResNet-18 块 9 格、Inception-v3 块 10 格、ViT 块 2 格、ResNet-101 块 8 格、DenseNet-121 块 9 格，合计 **38** 格（黑盒格总数 51）。差 7 格。[^t1]

这一条已经从「渲染页目视」升级为**字体层判定**：用 `visitor_text` 逐段取 `/BaseFont`，`CMBX10` 为粗体、`CMR10` 为常规体，再按「每行必须 11 个数」的约束解析出每格的加粗标记。结果：表 1 的加粗与「块内逐列最大」在 **55/55 列**上完全吻合（含平局全部加粗），FRO 占 38 格，其中独占 37、另 1 格与 SID 并列于 ViT 代理块 Inc-v4（同为 86.3）。差的 7 格还原不出任何口径：只算独占得 37、只算 6 个 CNN 列得 20、只算 5 个 Transformer 列得 18。所以「31」是错的，「38/51」才是表格自身编码的数。

**二、「Swin 只低 0.8%」与表算不符**。§4.3 写「On PiT and Swin, FRO is only 0.4% and 0.8% lower than the best results, respectively」。[^sec43] 按表 1 的 †（跨源块全局黑盒最优）列：PiT 最优 89.7（CWT，ViT 代理），FRO 最优 89.3，差 0.4，对得上；Swin 最优 90.2（SIA，ViT 代理），FRO 最优 90.0，差 **0.2**，不是 0.8。[^t1]

**三、表 2 标题的模型数与表体列数不符**。表 2 标题写「on eight image classifiers with different defenses」，表体是 9 列受防御设定（Inception-v3 ens3、ens4、Inception-ResNet-v2 ens2、RS、HGD、NRP→ResNet18、NRP→ViT、AT、DiffPure）。正文 §4.4 写「FRO achieves the best attack success rate in eight of the nine defended settings」，用的是「nine」，与表体一致、与标题冲突。[^t2]

## 影响

- 「31」若被当作「FRO 最优格数」引用，会低报自己的结果；若被当作别的口径（例如剔除某些列），则文中未说明。两种读法都不可靠，**只能引表格逐格数，不能引这句**。
- 「0.8%」会让人以为 Swin 上的差距是 PiT 的两倍，实际是二分之一。差值虽小，但它是论文用来论证「即使不是最优、差距也很小」的论据。
- 表 2 的「eight / nine」影响的是「防御场景胜率 8/9」这个卖点的分母，引用时必须写清是 9 列。

## 证据

- PDF 第 15 页表 1 全表（5 块 × 6 方法 × 11 列，加粗与 ∗/† 标注）。[^t1]
- PDF 第 13 页 §4.3 第 4 段与第 6 段。[^sec43]
- PDF 第 16 页表 2 标题与表体。[^t2]
- 加粗判定用 `pypdf` 的 `visitor_text` 取 `/BaseFont`：粗体为 `CMBX10`（表 1）与 `CMBX7`/`CMMIB7`（表 3），常规体为 `CMR10`/`CMR7`；小数点的 `CMMI10` 与粗体数字属于同一个数，解析时按「数字内可跨字体边界」处理。

另有一处**表格之间**的冲突（不是正文与表格），单独记在 [P-0008](P-0008-fro-cwt-sid-row-conflict.md)：表 1 的 CWT 行与表 3 的 SID 行逐格相同，两表对 CWT、SID 的描述互斥。

## 一处无法从 PDF 判定的缺失（不构成矛盾，但同样影响引用）

**缺无变换基线**。表 1、表 2、表 3 的基线全是变换类方法（SIA、DeCoWA、OPS、CWT、SID），没有「同一更新规则、关闭两个算子」的 MI-FGSM（N=1）行。方向 R2.3 要求这一对照，因此 N=21 带来的 21 次前反向收益与算子设计收益无法分离。这不是论文自相矛盾，是证据缺口，记在此处以便与上面三处一并处理。

## 关闭条件

- 前两处：作者勘误，或提供加粗规则与「31」的计数口径（例如是否只数严格最优、是否排除某几列）、以及 Swin 0.8 的来源。
- 第三处：确认表 2 实际受防御设定数为 9，标题的「eight」为笔误。
- 缺失项：取得同代码同超参的 MI-FGSM N=1 对照数值后，作为独立记录补入，不要求改原文。

关闭前，引用规则见 [论文层 spec](../spec.md) 的 R2.6：只引表格、不引正文这三句。

[^t1]: [原始 PDF 第 15 页](../../input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=15)
[^sec43]: [原始 PDF 第 13 页](../../input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=13)
[^t2]: [原始 PDF 第 16 页](../../input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=16)
