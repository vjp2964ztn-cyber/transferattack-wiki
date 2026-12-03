---
type: Spec
title: Nesterov Accelerated Gradient and Scale Invariance 中译约定
description: 本篇译文的记号与数值约定；两套参数写法不得跨位置统一。
status: stable
extends: ../../../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-03T16:50:00+08:00
review_after: 2027-06-01
confirmed:
  by: human:Lianxu
  at: 2026-12-03T20:23:29+08:00
---

# Nesterov Accelerated Gradient and Scale Invariance 中译约定

通用规则见 [中文译本宪法](../../../spec.md)。

## R2 本篇不算证据

正文、算法框与附录给出的步长与副本范围不完全一致（见 [P-0003](../../../../../wiki/adversarial-examples/thoughts/problems/P-0003-ni-fgsm-paper-parameters.md)）。因此：

1. **译文里的步长数值不可引用**。要引用就回 PDF 对应位置，并写明取自正文、算法框还是附录。
2. **译文不得擅自统一两套写法**。统一之后矛盾消失，再也查不出来——这正是 P-0003 记录的东西。
3. **组合结果不可拆分归因**。NI-FGSM + SIM 的数值不能写成「Nesterov 项的贡献」，论文从未单独报告该拆分。

## R5 禁止改动

1. **组件名**。`NI-FGSM` 与 `SIM` 始终分开书写，不合并成任何简称。
2. **`Nesterov`**。保留英文，不音译。
3. **步长下标**。`α_t` 的下标不得省略；丢掉下标就抹掉了衰减，而衰减正是本篇与前作的主要差别之一。
4. **术语首现**。`scale invariance` 译为「尺度不变性」，首次出现附英文原词，之后统一。
5. **数值的出处位置**。遇到数字照抄所在位置的原值并标注位置，不做跨位置调和。
