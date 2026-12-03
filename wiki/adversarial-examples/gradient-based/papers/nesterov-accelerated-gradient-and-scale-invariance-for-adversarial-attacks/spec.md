---
type: Spec
title: Nesterov Accelerated Gradient and Scale Invariance · 阅读约定
description: 本篇的两套参数写法与组合归因问题；通用规则继承上层。
status: stable
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-03T16:50:00+08:00
review_after: 2027-06-01
confirmed:
  by: human:Lianxu
  at: 2026-12-03T20:23:29+08:00
---

# Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks

全库通用规则见 [知识库宪法](../../../../spec.md)；收录与必录项见 [论文收录规则](../spec.md)。

本层只记本篇特有的陷阱。通用规则不下沉到这里。

## R3 引用定位陷阱

1. **步长有两套写法**（详见 [P-0003](../../../thoughts/problems/P-0003-ni-fgsm-paper-parameters.md)）。§4.1 报 `α=1.6`（T=16），而算法 1 / 算法 2 第 1 步定义 `α=ε/T`，代入得 `α=1`。引用步长时必须写明取自哪一处，不能只写「α=1.6」。
2. **尺度副本的求和范围差一**。§3.3 式（9）按 `i=0,…,m` 求和，算法 1 / 算法 2 第 6 步遍历 `i=0,…,m−1`。m 的取法不同，参与平均的副本数就不同。
3. **组合流程只在附录给出**。NI-FGSM 与 SIM 的完整叠加见附录算法 2；正文表格对应的是哪一套流程，引用前需核对。
4. **步长带迭代下标**。`α_t` 的下标不能省，衰减正是本篇与前作的主要差别之一。

## R2 本篇不算证据

1. **把 NI-FGSM + SIM 的组合结果归给 Nesterov 项**。论文没有单独报告该拆分，任何拆分归因都属于本库的推断，须标注为判断。
2. **与前作的数字直接横比**。本篇的 ε、T、代理与目标模型集与 MI-FGSM 一文不同，差值里混有设置差异。
3. **用单次实现的 targeted 结果说明普遍迁移性**。targeted 的难度基线不同，且随机性影响更大。

## R5 禁止

1. **未核对上述两处参数就引用具体数值**。引用前回 PDF 对应页确认，或直接引用 P-0003。
2. **把 `α_t` 写成常数**。抹掉下标等于抹掉衰减，与原文不符。
3. **把本篇的实验设置当作领域通用设置引用**。
