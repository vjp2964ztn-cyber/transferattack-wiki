---
type: Spec
title: Improving Adversarial Transferability with Local Perturbation Augmentation · 本层规则
description: LPAA 一篇论文的归属与证据边界；本层只约束这篇论文的推断，未写明的条款继承上级。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-09T21:09:48+08:00
review_after: 2027-06-07
---

# Improving Adversarial Transferability with Local Perturbation Augmentation · 本层规则

全库通用规则见 [spec](../../spec.md)；方向规则见 [gradient-based](../spec.md)；论文收录门槛见 [papers](../spec.md)。

## R4 归属

进本层的是**改变梯度求值点与更新方向**的两件事：LPA 在 `x+δ⊙M_i·β` 处求梯度并对 N 个子空间取平均，PI 把 GMI 动量方向与 LPA 初始化转成首步扰动。按方向层判据，拿掉掩码后梯度求值点变回 `x+δ`，因此归 gradient-based。

不进本层：

- DIM / TIM / SIM / Admix 是表 3 的组合项，归 input-transformation-based，本层只记组合收益，不把增益记给 LPA；
- GMI 的动量初始化机制归 gradient-based 下 GMI 自己的论文页，本层只记「GMIPI 借用了它的方向」；
- NRP / HGD / Bit-Red 是被攻击的防御，不归本库任何攻击方向。

论文目录名用 LPAA 作简称便于检索；**LPAA 是方法框架名（Local Perturbation Augmentation Attack）**，其中 LPA 是采样机制、PI 是初始化策略，三者不可互换。

## R2 不算证据

1. 表 1 的 Avg. 把带 `*` 的白盒成功率一起平均；RN-50 LPAA 十一格均值 79.96 才约等于表中 80.0，黑盒十格重算是 78.47。引用 80.0 / 91.5 时必须说明口径，或直接改用黑盒重算值。
2. 单次结果、无种子数、无方差；1.5–5.7 点的领先幅度不足以称显著。
3. 表 2 的防御模型没有 clean accuracy，成功率变化不能单独归给攻击方法。
4. 表 3、表 4 是组合实验，论文未在表内重述各基线的 T 与梯度预算，组合增益不算 LPA 的净收益。
5. 表 1 中 LPAA 用 N=20 子空间 × T=10，基线多数只跑 T=10；没有等算力对照或墙钟时间时，幅度差不能归因为更新规则更优。
6. 图 4 热力图的精确数值在 PDF 文本层不可读，定性趋势不算数值证据。
7. 正文引用的 Appendix A / C / D 未随 11 页 PDF 归档，附录结论一律按「未核」处理。

## R5 禁止

1. 不要把「80.0%」「91.5%」写成纯黑盒迁移率，也不要省略它们含白盒列。
2. 不要写「LPAA 在等算力下优于 SOTA」——论文没有等算力对照。
3. 不要把 LPA 与 LPAA、PI 与 GMIPI/LPAPI 混用；GMIPI 是 GMI 动量方向投影，LPAPI 是 LPA 初始化，PI 是两者组合。
4. 不要写「p=0.95 表示保留 95% 扰动」——原文定义是每元素以 p 的概率置零，保留约 5%。
5. 不要把 β=35、p=0.95 写成理论最优；它们是在被测模型上扫出的取值，ViT 数据在缺失的附录里。
6. 不要写「附录已证明局部平坦最优」；附录未归档，正文只说见 Appendix A。
7. 不要把 GMI 的 P=5、S=10 写成 LPAA 的已报告设置；原文只说 GMIPI 沿用 GMI 默认设置。
