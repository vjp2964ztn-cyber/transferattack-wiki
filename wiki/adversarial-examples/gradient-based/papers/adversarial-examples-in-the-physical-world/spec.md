---
type: Spec
title: Adversarial Examples in the Physical World · 阅读约定
description: 本篇的 ε 尺度、迭代数与物理链路口径；通用规则继承上层。
status: draft
extends: ../spec.md
generated:
  by: deepseek-v4.1-flash/agent
  at: 2026-12-07T21:45:00+08:00
review_after: 2027-06-01
---

# Adversarial Examples in the Physical World

全库通用规则见 [知识库宪法](../../../../spec.md)；收录与必录项见 [论文收录规则](../spec.md)。

本层只记本篇特有的陷阱。通用规则不下沉到这里。

## R3 引用定位陷阱

1. **ε 是 [0,255] 像素尺度**。本篇的 $\epsilon\leq 16$ 与其它论文的 $16/255$ 归一化写法不是同一个数，跨论文比较必须先换算。
2. **迭代数与 ε 绑定**。基础迭代法与最小置信类法都用 $\alpha=1$、迭代数 $\min(\epsilon+4, 1.25\epsilon)$；$\epsilon=16$ 是 20 步、$\epsilon=2$ 是 6 步。表 1–3 里不同 ε 行之间混着步数差异。
3. **表头是两行合并结构**。Table 1–3 的列是「照片/源图 × 干净/对抗 × top-1/top-5」，机器读出的列序容易错位；引用具体格子前回 PDF 第 7–8 页核表头。
4. **§4 的人工变换只给区间**。逐格数字在附录图中，正文写的是「迭代法 80%–90%」这类区间。

## R2 本篇不算证据

1. **把「prefiltered 破坏率更高」当作普遍规律**。这是作者自认的意外结果，解释是迭代法做了细微协同适应；它不构成「预筛样本更稳」的反例通则。
2. **用手机 app 演示说明黑盒物理攻击的定量效果**。§3.4 是定性演示（TensorFlow Camera Demo），没有成功率数字。
3. **把本篇的 ε 与迭代数当作领域默认设置**。$\alpha=1$ 与 $\min(\epsilon+4,1.25\epsilon)$ 是本篇的启发式选择，无推导。

## R5 禁止

1. **把 $\epsilon=16$ 写成 $16/255$**。两者在本篇语境下不等价。
2. **丢掉白盒假设**。全部定量实验用同一个 Inception v3，攻击者完全知晓架构与参数。
3. **把打印链路的参数说成通用**。Ricoh MP C5503、600dpi、Nexus 5x、丢弃率 3%–6% 只报了一次，无敏感性分析。
