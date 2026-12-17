---
type: Spec
title: boost-adversarial-transferability-uniform-scale-mix-mask · 本层规则
description: 本篇 US-MM 论文页的证据边界：哪些数字可引用、按什么口径引用、哪些结论不能被提升。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-17T09:24:58+08:00
review_after: 2027-06-15
---

# boost-adversarial-transferability-uniform-scale-mix-mask · 本层规则

全库通用规则见 [spec](../../../spec.md)；方向判据见 [../spec.md](../spec.md)；论文收录标准见 [papers/spec.md](../spec.md)。

## R4 归属

**进本篇**：由 US-MM 的尺度采样分布（US）与乘法掩码混合（MM）直接产生的主张、数字、消融，链到 `method.md` 或 `experiment.md`，并可落到 `paper.pdf` 对应页。

**不进本篇**：
- 通用迁移攻击的分门别类（优化器/中层/集成/输入变换）→ 属领域与方向层，本篇只在 `related-work.md` 转述作者综述，不作本篇结论。
- 「SIM 随 m 增大下降」「mixup 线性相加的缺陷」这类对基线的判断 → 是本篇动机，仅在作者引用的范围内成立，不得当成本库对 SIM/Admix 的独立结论。

判据：一个数字能否指回本篇 `paper.pdf` 的具体页码与表图号。能，进本篇；不能，留在上层。

## R2 不算证据

1. **白盒成功率当迁移率**。Table 1 用 `*` 标白盒；含对角的 36 单元均值（US-MM 94.55%）不是迁移证据，只有排除对角的 30 个黑盒单元均值（93.48%）可用。
2. **「7% / 7.3%」不注明参照系**。93.48−86.47=7.01 是对固定 Admix 的差；逐单元对各自最佳基线只有 5.56。引用提升幅度必须同时给参照基线与口径。
3. **单次无方差的消融曲线**。Figure 4/5/6/7 只有单条曲线、无种子区间；MM 含随机采样，单次增益不能当稳定结论。
4. **与 SIM 的算力不等对比**。SIM 为 5 次变换、US-MM 为 15 次；Figure 6 的 USM-vs-SIM 曲线若不同时折算 T·N，测的是算力而非采样分布。

## R5 禁止

1. 不得把「平均提升 7%」写成「普遍提升 7%」或「比所有方法高 7 点」——逐单元幅度从 0.2 到 11.5 不等。
2. 不得把只在 Inc-v3 单源上做的超参消融（L=0.1/H=0.75/r=0.5）写成对任意源模型的最优配置。
3. 不得把 Figure 3 框架图里的示意数值当实验结果；示意图是机制说明，证据只看 Table 1 与 Figure 2/4–8。
4. 不得在没有改动实验的前提下调整 `digest.md` 的复算数字；复算须能由 Table 1 原始数据重得。
