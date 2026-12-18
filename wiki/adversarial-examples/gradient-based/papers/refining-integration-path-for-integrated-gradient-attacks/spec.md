---
type: Spec
title: refining-integration-path-for-integrated-gradient-attacks · 本层规则
description: 本篇只认把积分路径-refine 单独隔离出来的梯度证据；组合收益与不对齐预算不算。未写明的条款继承上级。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-18T18:34:41+08:00
review_after: 2027-06-01
---

# refining-integration-path-for-integrated-gradient-attacks · 本层规则

全库通用规则见 [spec](../../../../spec.md)；方向规则见 [gradient-based spec](../../spec.md)；收录规则见 [papers spec](../spec.md)。

## R4 归属

**进本篇**：改变积分路径而导致梯度估计本身变化的机制——基线从固定黑图改为分布（MuIG）、单调路径约束与命题 1、LBQ 下界基线生成（MuMoIG）、插值点处加输入变换增加梯度多样性、丢弃非单调路径（MuMoDIGall → MuMoDIG），以及这四个版本在 RN-18 代理上的逐级对照（Experiment 表 1）。

**不进本篇**：

- RP/AF 输入变换作为独立方法的贡献归 input-transformation-based；本篇只在「路径多样性」这一步记录它，不把它的增益单独写成梯度方向结论。
- 动量项本身归 gradient-based 的通用条目；SGM/PNAPO 属代理模型改动，本篇只在组合段（表 3）提一句。
- −log f(x) 损失的改动未给消融数字，只在方法段记录，不作为结论。

判据：拿掉某个改动后，若积分路径与由此得到的梯度估计不变，它就不属于本篇的梯度证据。

## R2 不算证据

1. **不对齐预算的逐行横比**：表 1 的 MuIG(NB=6,NI=6) 与 MuMoIG(NB=6,NI=6) 用 NB·NI=36 个辅助输入，MIG 与最终 MuMoDIG 用 N=6；这两行与其余行横比不算「单调/多样」单独收益的证据。
2. **表 4 的单变量扫描**：改变 NI、NB 或 NT 时其余固定为 1，总 N 随之从 1 变到 50；只能看趋势，不能当作等预算改进。表 5 固定 N=6 才可用于组合比较。
3. **摘要的两个最大值**：37.3% 是表 2 两格单模型差（DN-121→ViT-B、Swin-T→JPEG），8.4% 是表 2 Mean 列最大差（MN-v3 代理对 SIA）；都不是平均提升，引用必须点名格位置。
4. **单次无方差**：1,000 张、未报种子与重复次数；23.1 点与 8.4 点只作该设置下的观察，不判显著。
5. **防御缺 clean accuracy**：AT/HGD/NRP/Bit/JPEG 的成功率变化不能单独归给攻击方法。
6. **同数据集内迁移**：ImageNet 训练、ImageNet 评测，无跨数据集结果；按领域 R2 不能写成泛化的「可迁移」。
7. **「几乎全部领先」有反例**：表 2 中 Swin-T 代理下 GRA 74.5 高于 MuMoDIG 73.0，引用优势声明须带上这一行。
8. **分组口径未定义的表**：表 3、表 5、表 6、表 7 只写「CNNs/ViTs」而未列目标集合，不能跨表并列或当成同一组目标。

**正向门槛**：引用本篇作为梯度方向证据时，必须同时写明 K=10、ε=16、α=1.6、N=6、代理模型、目标集、Mean 是否剔除白盒星号列，以及上述不对齐行是否被排除；缺任一项只作趋势参考。

## R5 禁止

1. 把 MuMoDIGall → MuMoDIG 的差写成「多样性」单项贡献——这一步同时做了非单调路径过滤。
2. 把附录命题 1 的证明写成已实验验证的一般定理；证明用单像素特例与「过拟合前」假设。
3. 把 −log f(x) 的「slightly better」写成有量化收益的结论。
4. 把本篇数字与库内其他论文横比而不先对齐 ε、K、代理与目标集、数据集与是否 targeted。
5. 为凑梯度方向归属，把 RP/AF 输入变换当作本篇主贡献。
