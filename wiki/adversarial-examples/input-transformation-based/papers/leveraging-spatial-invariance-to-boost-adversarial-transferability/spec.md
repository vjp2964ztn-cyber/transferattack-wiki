---
type: Spec
title: Leveraging Spatial Invariance to Boost Adversarial Transferability · 阅读约定
description: 本篇的算力不对等、单次运行与表格歧义；通用规则继承上层。
status: stable
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-03T19:58:00+08:00
review_after: 2027-06-01
confirmed:
  by: human:Lianxu
  at: 2026-12-03T20:23:29+08:00
---

# Leveraging Spatial Invariance to Boost Adversarial Transferability

全库通用规则见 [知识库宪法](../../../../spec.md)；收录与必录项见 [论文收录规则](../spec.md)。

本层只记本篇特有的陷阱，通用规则不下沉到这里。

## R2 本篇不算证据

1. **SID 对 DIM、TIM 的领先**。`N=20`（每次迭代变换 20 次）只对 SSA、SIA、BSR、SID 设定，DIM 与 TIM 按各自默认设置每次迭代变换 1 次。这组对比的梯度查询量相差约 20 倍，按方向 R2.1 属算力不对等，只能作参考；SID 与 SSA、SIA、BSR 的比较才是同预算的。
2. **单次运行的成功率**。原文未报随机种子数与方差，Table 1 是单次结果。对 SIA 的 3.5%、对 BSR 的 4.0% 这类小幅领先，是否落在未测量的方差内，本篇无法排除。
3. **把消融的增益加到主表上**。Table 1 与 Fig. 3、Fig. 4 的消融设置不同，各部分贡献不能相加成主表的总提升。

## R3 引用定位陷阱

1. **`∗` 标记是白盒成功率**。Table 1 对角线上的数值带 `∗`，是代理模型自身的成功率，不是迁移结果；算平均值时不得计入对角线。
2. **`ϵ = 16` 要按 255 归一化**。原文写 `ϵ = 16`，须按 MI-FGSM 惯例读作 16/255；引用时补上换算，否则会与 L2 约束下的结果混为一谈。
3. **组合方法名要还原成叠加项**。`SID-TIM`、`SID-SI-TIM`、`SIA-TI-DIM` 都是叠加配置，引用时必须写明叠加了哪几项，单看缩写无法复现。

## R5 禁止

1. **把「多位置」写成「多尺度」**。本篇两个机制并存——多尺度下采样与位置扰动；增益各占多少要看消融，不能用一个词概括。
2. **把对抗训练模型上的提升当作普遍结论**。对 SIA 的 16.8% 是三个对抗训练模型上的平均，常规训练模型上只有 3.5%；两组数字不能互换。
3. **把作者句读成结论**。原文用 `could`、`demonstrate` 的地方，笔记里保留原有语气。
