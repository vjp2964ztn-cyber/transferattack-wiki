---
type: Problem
title: BSR 论文有四处内部不一致，都影响引用哪个名字或哪个数
description: §4.1 的模型名与表列不符、Table 4 图注与表体不符、附录与正文的组合方法名不一致、Table 2 与 5–7 图注说七模型而表体六列。四处都可逐处核对，均影响引用。
problem_type: P-CONFLICT
problem_state: open
severity: medium
status: draft
tags: [verification, naming, table]
generated:
  by: workbuddy/agent
  at: 2026-12-06T19:35:00+08:00
sources:
- id: sec41
  resource: /adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=5
  title: §4.1 实验设置（模型名与参数）
- id: table1
  resource: /adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=6
  title: Table 1 单模型主表
- id: table4
  resource: /adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=7
  title: Table 4 防御实验
- id: sec61
  resource: /adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=12
  title: 附录 §6.1
- id: table5
  resource: /adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=13
  title: Table 5–7 附录表
related:
- /adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/experiment.md
- /adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/method.md
- /adversarial-examples/thoughts/problems/P-0004-cwt-table-conflicts.md
---

# P-0007 BSR 论文的四处内部不一致

## 现象

四处，都可单独核对：

1. **§4.1 正文的模型名与表 1 列名不符**。正文写「Inception-Resnet-v3 (IncRes-v3)」，但 Table 1 的受害列名是 `IncRes-v2`，四个代理行的标注也是 `Inc-v3` / `Inc-v4` / `IncRes-v2` / `Res-101`。[^sec41][^table1] 至少一处笔误。

2. **Table 4 图注与表体不符**。图注写「Attack success rates (%) of eight defense methods by Admix, SSA and BSR input transformations」，但表体四行是 `Admix-TI-DIM` / `PAM-TI-DIM` / `BSR-TI-DIM` / `BSR-SI-TI-DIM`——既没有 SSA 行，也不止三种变换，且方法是组合式而非单一变换。[^table4]

3. **附录与正文的组合方法名不一致**。§4.3 正文与 Table 2/3 用 `BSR-SI-TI-DIM`，附录 §6.1 正文写 `BSR-SI-DI-TIM`（SI-DI-TIM），而 Table 5–7 又回到 `BSR-SI-TI-DIM`。[^sec61][^table5] 同一方法三种写法。

4. **Table 2 与 Table 5–7 的图注说「seven models」但表体只有六列**。图注写「on seven models」，表体列是 Inc-v4 / IncRes-v2 / Res-101 / Inc-v3ens3 / Inc-v3ens4 / IncRes-v2ens 共 6 个受害列；代理模型（Inc-v3）只在标题里说明，未列成表内一列。若「seven」把代理算进去，则与 Table 1 的「七个模型」（4 代理候选 + 3 对抗训练）口径不同。[^table1][^table5]

## 影响

- 第 1 条：引用代理或受害模型名时，`IncRes-v3` 与 `IncRes-v2` 是两个不同架构（v3 与 v2），写错会让读者去找一个本篇根本没用的模型。库内 CWT、FRO 两篇都以 BSR 为基线，它们复述 BSR 设定时若照抄正文就会把 v2 写成 v3。
- 第 2 条：Table 4 是「BSR 对八种防御有效」这条结论的唯一证据。图注点名 SSA 而表体无 SSA，读者会以为 SSA 也在对比里；实际对比对象是 PAM 与 Admix 的组合式。引用该表时若照抄图注，等于把没做的对比写进去。
- 第 3 条：`TI`（translation-invariant）与 `DI`（diverse input）是两种不同变换。附录写 `SI-DI-TIM` 会被读成「BSR + SI + DI + TIM」四个变换，与正文的「BSR + SI + TI + DIM」不同。复现时按哪种组合搭，结果不可比。
- 第 4 条：影响「七个模型」这个数字的引用。若按表体 6 列算平均，与按 7 个（含代理）算不同；库内 [评测协议](../evaluation-protocol.md) 要求「平均迁移率必须标注对哪些模型平均」，此处的分母本身就是含糊的。

## 证据

- PDF 第 5 页 §4.1 的模型段（`Inception-Resnet-v3 (IncRes-v3)`）。[^sec41]
- PDF 第 6 页 Table 1 的列名与代理行标注（`IncRes-v2`）。[^table1]
- PDF 第 7 页 Table 4 的图注与四行表体。[^table4]
- PDF 第 12 页附录 §6.1 正文（`BSR-SI-DI-TIM`）。[^sec61]
- PDF 第 13 页 Table 5–7 的方法名（`BSR-SI-TI-DIM`）与六列受害模型。[^table5]

## 本库的处置

四处都**不改原文**，按本库 R5 只登记：

1. 模型名一律以 **Table 1 的 `IncRes-v2`** 为准，引用正文时注明原文写作 `IncRes-v3`。速览的「设定」表已按此处理。
2. Table 4 引用时以**表体四行**为准，并注明图注原文点名 SSA 但表体无 SSA。
3. 组合方法名统一写 **`BSR-SI-TI-DIM`**（表里的写法），引用附录时注明原文写 `BSR-SI-DI-TIM`。
4. 「七个模型」这个数字不单独引用；需要时按表体的 6 个受害列重算并写明分母。

## 关闭条件

取得作者勘误、带版本记录的官方代码或数据表，确认：模型到底是 IncRes-v3 还是 v2、Table 4 是否含 SSA、附录的 `SI-DI-TIM` 是否为 `SI-TI-DIM` 的笔误、「seven models」是否含代理。四者缺一，本条保持 `open`。

## 进展

2026-12-06 建立本条，四处均已按 PDF 页码核对，未改原文。翻译中文译本时由译本核对环节发现第 2、3 条，第 1、4 条由速览审读发现。

[^sec41]: [原始 PDF 第 5 页](../../input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=5)
[^table1]: [原始 PDF 第 6 页](../../input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=6)
[^table4]: [原始 PDF 第 7 页](../../input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=7)
[^sec61]: [原始 PDF 第 12 页](../../input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=12)
[^table5]: [原始 PDF 第 13 页](../../input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=13)
