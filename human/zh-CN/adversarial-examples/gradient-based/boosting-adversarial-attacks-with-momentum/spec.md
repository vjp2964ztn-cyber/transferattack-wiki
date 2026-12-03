---
type: Spec
title: Boosting Adversarial Attacks with Momentum 中译约定
description: 本篇译文的记号约定；译文中的数字一律不作证据。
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

# Boosting Adversarial Attacks with Momentum 中译约定

通用规则见 [中文译本宪法](../../../spec.md)。

## R2 本篇不算证据

1. **译文里的成功率数字**。引用前回到 PDF 对应表的表头，核 ε、T 与模型列；译文的表格只用于阅读，不用于引用。
2. **「动量攻击」这类合并称呼**。它不是一个可检索的方法名，出现在笔记里会让读者以为是第四种方法。

## R5 禁止改动

1. **方法名**。`FGSM`、`I-FGSM`、`MI-FGSM` 保留英文，不译、不缩写、不加中文后缀。
2. **符号**。`ε`（扰动预算）、`α`（步长）、`T`（迭代次数）保留原符号，不用「学习率」代替 `α`。
3. **等式 `α = ε/T`**。必须连同等式一起译出。只说「步长等于预算除以迭代次数」而不给等式，读者会以为这个关系恒定——它只在无衰减设置下成立。
4. **术语一致性**。`ensemble` 首次出现译为「集成」并附英文，之后统一用「集成」。
5. **`momentum` 与 `MI-FGSM` 的层级**。前者是机制，后者是方法名，译文不得混为同一层。
