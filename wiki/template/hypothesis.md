---
type: Template
title: 假设实体模板
description: 把可疑的因果解释写成可检验的猜想，明确比较条件和接受、反驳或暂缓判断的标准。
for_type: Hypothesis
defaults:
  status: draft
  coverage: stub
  tags:
  - hypothesis
---

# 假设实体模板

## 猜想

待补。写出条件、预期和对比对象。

## 为什么可能是真的

待补。列出证据与局限。

## 怎么验证

待补。记录可执行的验证设计。

## 成本全景

待补。四件套缺一即退回：BP 数（`T × N × 图数`）、图数、折合多少个标准实验（1 个 = `T=10, N=1, 1000 图` = 10⁴ BP）、墙钟区间。再附一句量级建议（轻 ≲10 / 中 10–100 / 重 ≳100）并写明依据。口径见[评测协议](../adversarial-examples/thoughts/evaluation-protocol.md)的「成本」一节。

## 判定标准

待补。区分支持、反驳与无法判断。

## 影响

待补。若成立，谁的什么做法要改？点名一个方法（如 `MI-FGSM`、`SAFER`）或链到库内一页，再说清改什么：撤回哪句、补哪一列、阈值怎么动。**说不出影响的猜想只是复述已知结论**，`idea_forge.py check` 会拦下没有指向的这一段。

## 状态

待补。记录最近进展，首行是查新记录（PROCEED / PROCEED WITH CAUTION / ABANDON）。
