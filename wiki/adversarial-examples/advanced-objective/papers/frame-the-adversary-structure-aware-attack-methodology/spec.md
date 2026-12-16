---
type: Spec
title: frame-the-adversary-structure-aware-attack-methodology · 本层规则
description: DGF-PGD 的加权 Gabor 帧扰动集 C_MD、投影更新与实验在本论文页内如何记录；白盒对角线、整套对比、Table 1/2 矛盾与单图示例不作迁移或归因证据。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-16T11:00:00+08:00
review_after: 2027-06-01
---

# frame-the-adversary-structure-aware-attack-methodology · 本层规则

全库通用规则见 [spec](../spec.md)，方向与论文层规则见 [papers/spec](../spec.md)。本层只约束本篇的页面。

## R4 归属

**进本层**：式 (10) `max_δ L(x+δ, y) s.t. δ^T M_D δ ≤ ε²` 这一被改写后的优化问题、扰动集 C_MD（式 (11)）、由帧平均相干性构造的对角权重 D（式 (8)）与 M_D=Ψ*DΨ（式 (9)）、加权 Gabor 范数 ‖w‖_D=√(w*Dw)（式 (7)）、投影闭式 Π_{C_MD}（式 (12)–(14)、Prop. 6）以及 2D 可分扩展（式 (28)–(30)）如何替代 ℓp 球与对应更新；§5 对这些设定的评测（Table 1/2、Fig. 1/3/5、SSIM 与 ASR）。主要改动落在**约束集合与扰动范数**，以及由该几何导出的投影；把投影梯度上升换成朴素梯度上升后，「解是 C_MD 上的加权投影」这一主张仍成立，按主要贡献归 advanced-objective。

**不进本层**：Frame 的一般定义（Def. 1/3/7、式 (15)–(17)）、Gabor 帧为什么与人类视觉/图像模式相关（§3 论证）、Hann 窗与 α=1、β=16/112、τ=1e-6 的工程取值说明（只作设定，不单独当目标函数条款）、AutoAttack 与 F-PGD 的实现细节（属基线）、数据集/模型架构与 RobustBench 榜单本身、附录 D Impact Statement 与 NeurIPS checklist。它们只写在 `method.md` / `experiment.md` / `appendix.md` 的原文与译本里，或 `digest.md` 的设定与待核。

判据：删去 Ψ 的语域解释、只保留「C_MD 约束 + 按 M_D 度量投影的更新」，论文的方法主张仍完整，则那部分进本层；若一段话只在描述 DGF 的构造、基线的机制或实验平台，不进本层。**交叉归属**：不归 input-transformation——前向仍是 `x+δ`，Ψ 不作用于每次前向的输入，只定义扰动参数化与约束几何；不得因为文中出现「frequency-based」「Gabor」就写成频域输入变换或与 SSA/S2I-FGSM 的频域增广混同。

## R2 不算证据

1. **把热图对角线（源=目标的白盒 ASR）当迁移证据或与黑盒混读**。Fig. 3/5/6 的对角线是源模型自攻击；Table 1/2 的 Average 只取非对角。热图把两者放同一色阶，正文对 diagonal 的「nearly ideal / consistently high」是白盒结论，不能当跨模型证据（域 R2.3 要求白盒黑盒分开报）。
2. **把 Table 1/2 的整套 C_MD 对比当分项归因**。全文没有「D 换成单位阵」「改 τ」「有投影 vs 无投影」「同体积 ℓ2/ℓ∞ 球上同更新 PGD」等单项开关；Table 1 只把整套 C_MD 与 AutoAttack、F-PGD 两类不同约束的基线比，Table 2 只是 ε 翻倍后的重跑。按方向 R2.1 与论文层 R9，缺分项消融表。
3. **把 Table 1 与 Table 2 当同一配置或「ε 加倍 ASR 必升」引用**。CIFAR100 RobustBench Proposed 85.1→83.8、AutoAttack 90.1→89.6 反而下降，与附录 C「两基线随 ε 增大都上升」不符；Table 1/2 与 Fig. 3/5/6 只能各按原表引用，异常格写入 `digest.md` 待核，不就地修正或平均替代。
4. **用「只报 ASR/SSIM」证明目标函数行为**。没有损失轨迹、梯度范数、投影触发频率、λ 分布、收敛迭代数；「对齐模型频谱敏感」是机制叙述，不是可观测量（方向 R2.3）。
5. **把同数据集内跨模型当迁移证据**。所有源-目标对都在 ImageNet 模型之间或 CIFAR100 模型之间，无跨数据集、targeted、视觉-语言等任务；按域 R2 不构成迁移证据。
6. **用防御模型的 ASR 当攻击造成的下降**。RobustBench 各模型未报 clean accuracy，ASR 是否只在干净正确样本上统计也未定义；按域 R2 不能单独归因。
7. **把 Fig. 1/2/4 单图示例或热图色块当统计结果**。Fig. 1a/2a 是单张图的 SSIM 与 ASR；Fig. 4 示例同样无多样本表；Fig. 3/5/6 只有色块，无逐格数值表（数值只在 Table 1/2 汇总）。
8. **把 checklist 的统计声称当正文证据**。种子 10 次、std<0.05、误差条省略只在 NeurIPS checklist 第 7 问；正文与图无种子、方差、置信区间。
9. **把结果当同预算比较**。本文与 F-PGD 均 K=20，AutoAttack 默认多攻击、迭代更多（原文举例 K 可达 100）；本文标称 ε_DGF=ηε「等体积」，但 η 与 ε_DGF 数值未给，无法核验实际预算是否对齐。

## R5 禁止

1. **替作者改公式或符号**：式 (8) 的 `d_i`、式 (12) 的 `(ℜ(M_D))^{-1}` 与分母、式 (14) 的分支、Prop. 6 的 `(I+2λℜ(M_D))^{-1}` 均照原文；η 的排版（原文印作 `√(2n/(πe))(πn det(M_D))^{1/2n}`，πn 疑为 π^n）照录并在 `digest.md` 标待核，不在章节页自行改写。
2. **把源列/对角线白盒 ASR 与 Average 黑盒 ASR 混说**：Table 1/2 的 74.5/63.4 等是非对角平均；对角线没有数值表，只有热图。
3. **把未给的值补成具体数**：η、ε_DGF、步长 γ、评测样本量、数据划分/种子、λ 二分容差与迭代次数、CIFAR100 全部 16 个模型名称、γ 是否随步衰减，原文没写就不填。
4. **抹平 Table 1 与 Table 2 的自相矛盾**：按原文照录，异常格在 `digest.md` 标待核。
5. **把本文写成「频域输入变换攻击」或归 input-transformation**：前向是 `x+δ`，Ψ 不在前向里作用于图像；也不要与 FGSM/I-FGSM、SSA/S2I-FGSM、F-PGD 的 ℓ∞ 约束混同。
6. **把 C_MD 说成 ℓ2 球或 ℓp 球，或把「加权 Gabor 帧椭球」简写成「频域约束」**：C_MD 是椭球（`δ^T M_D δ ≤ ε²`），与基线 ℓ∞ 球不同；「等体积」只是作者为公平比较引入的换算。
7. **把「first principled methodology」「convincing partial answer」当本库已核实的结论**：按域 R5.3 不拿 SOTA/首创声明代替判断，只写为 `[作者]` 声称。
