---
type: Spec
title: svre · 本层规则
description: SVRE 的归属边界（多代理集成梯度估计 + SVRG 式方差缩减，归 ensemble-based）、算力约 9 倍未对齐（仅 Fig 5 按梯度次数对齐）、无梯度方差测量、种子只报均值、无偏性条件与算法/实验不一致。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-29T21:50:00+08:00
review_after: 2027-06-01
---

# svre · 本层规则

全库通用规则见 [spec](../spec.md)；方向判据见 [方向层](../../spec.md)。本层只写这篇论文特有的边界：归属、约 9 倍算力、种子与方差、无偏性条件、代理命名与表间不可横比。

## R4 归属

进本层的是本文的原文分节、表 1–4、Fig 1–6、算法 1、速览与归档图片——可被引用的一手对象及其入口。归 `ensemble-based`，判据落到具体行为：

- **核心变量是「多个代理的梯度怎么组合、怎么估」**：SVRE 的更新方向由集成梯度 g^ens_t 与随机抽到的单个代理梯度 ∇J_k 共同决定，内层校正项 (∇J_k(x^adv_t) − g^ens_t) 以 K 个代理为参照；把 K 降到 1，内层随机抽样、g^ens 与校正项、以及全部 Ens 对照都消失——符合方向层 R4 的「把集成的模型数降到 1，主要结论是否消失」判据。
- **不是单个代理的架构/权重研究**：4 个代理都是现成模型，论文不研究架构族、分辨率或权重来源。**不进 model-related**。
- **不是梯度更新规则本身**：I-FGSM / MI-FGSM / TIM / TI-DIM / SI-TI-DIM 的更新式未改，SVRE 改的是「每一步的梯度用哪些模型、怎么估」；与方向层 R4「集成只是实验设置、主张在算法上」的排除项不同，这里的算法主张就是集成方式本身。**不进 gradient-based**。
- **不是输入变换**：TIM / TI-DIM / SI-TI-DIM 只是被套用的基攻击，SVRE 不引入新的输入变换。**不进 input-transformation-based**。
- **与同方向 [Ghost Networks](../ghost-networks/spec.md) 的边界**：Ghost Networks 用一个基模型侵蚀出虚拟模型池、按迭代轮换，没有梯度方差缩减；SVRE 用多个独立训练的代理、权重固定 1/K，靠 SVRG 式控制变量压低代理间梯度方差。
- **与同方向 [SMER](../ensemble-diversity-smer/spec.md) 的边界**：SMER 主张不压制代理间梯度差异、每个内层步只用一个代理产生扰动并学习集成权重；SVRE 主张压制代理间梯度方差、内层只是外层梯度的估计器、权重固定 1/K。两者都有内层循环，但目的相反：SMER 让内层扰动成为攻击轨迹，SVRE 把内层轨迹只当作梯度估计、丢弃内层 x̃_M。
- **与 [FPR](../../../model-related/papers/fpr-forward-propagation-refinement/spec.md) 的边界**：FPR 改单个代理的前向传播，没有「代理集合」；SVRE 不改任何代理的前向。

不进本层的是「代理间梯度方差大导致过拟合/局部最优」这个一般性因果判断。Fig 1 只是单张图的模型间余弦相似度，全文没有测 SVRE 的梯度方差，写成因果结论属超出原文，应进 `thoughts/`。

## R2 不算证据

1. **算力未对齐**：主表 1–4 的 SVRE 每个外层迭代需外层 K 次 + 内层每步 2 次 × M = 2M+K 次模型梯度（M=16、K=4 时 36 次），基线 Ens 需 K=4 次，约 9 倍（附录 A 的 (2M+n)/n）。只有 Fig 5 在 MI-FGSM、3 个对抗训练目标上按「总梯度计算次数」对齐，且只计梯度次数，不含 FLOPs、耗时与前向开销；表 1/3/4 没有同预算对照。[算法 1，PDF 第 4 页](paper.pdf#page=4)；[§4.5 与 Fig 5，PDF 第 8 页](paper.pdf#page=8)；[附录 A，PDF 第 11 页](paper.pdf#page=11)。
2. **只有 SVRE 做了 5 种子平均，Ens 是单次，且无标准差**：表 1–3 的 Ens 列全是 0.1 的整数倍（1000 张单次的粒度），SVRE 列为两位小数（5 次平均）；全文没有标准差、方差或置信区间，表 4 数值只有 1 位小数、是否 5 次平均未说明。[§4.1 Baselines，PDF 第 5 页](paper.pdf#page=5)；[表 1–4，PDF 第 5–11 页](paper.pdf#page=5)。
3. **机制没有被直接测量**：全文没有测 SVRE 的梯度方差是否比 Ens 小，也没有测「方差降低→迁移提升」的因果链。Fig 1 只是单张图、7 个模型 sign 梯度余弦相似度热力图（色条 −0.0050 至 0.0150，非对角多为 0.000–0.005，Inc-v4×Res-101 约 0.015），无跨图平均、无误差、无「相似度高则迁移低」的对照。[Fig 1，PDF 第 3 页](paper.pdf#page=3)；[§3.2，PDF 第 3 页](paper.pdf#page=3)。
4. **无偏性条件与算法/实验不一致**：E_k[g̃_m]=(1/K)Σ∇J_k(x̃_m) 要求 g^ens_t=(1/K)Σ∇J_k(x^adv_t)；但基线 Ens 用式 (2) logits 集成，∇J(x^adv_t) 不等于 (1/K)Σ∇J_k(x^adv_t)。算法第 6 行写 g^ens_t=(1/K)∇J，与式 (3) 的 w_k=1/K 重复缩放；实验未说明 SVRE 用式 (1)/(2)/(3) 哪个 J。[§3.1–3.3 与算法 1，PDF 第 3–4 页](paper.pdf#page=4)。
5. **代理模型命名不一致**：§4.1 只介绍 Res-152，表 1 题注与表 2 表头写 Res-101，§4.3 写「Res-15」，§4.5 与 Fig 6 题注写 Res-152；表 1 的留出结果与表 2/3 的 4 模型集成不可横比。[§4.1–4.5，PDF 第 5–8 页](paper.pdf#page=5)；[表 1–2，PDF 第 5–6 页](paper.pdf#page=5)。
6. **表 4 不是同算力比较**：Admix-TI-DIM 在单模型 Inc-v3 上生成（74.3），Ens-Admix-TI-DIM 与 SVRE-Admix-TI-DIM 在 4 模型集成上生成（95.5、97.9）；表 4 未报 ε/T/M 等超参，数值 1 位小数。[表 4 与附录 B，PDF 第 11 页](paper.pdf#page=11)。
7. **Fig 2/3/4/5 只有图没有数值表**：曲线与点值不能当精确数值引用；Fig 3/4 只测 3 个对抗训练目标、只测 I-FGSM/MI-FGSM/SI-TI-DIM，没有对 K、集成位置、损失选择的敏感性实验。[Fig 2–5 与 §4.5，PDF 第 7–8 页](paper.pdf#page=7)。
8. **白盒只在表 2 有**：表 1/3/4 未报白盒；表 2 的白盒 I-FGSM 四列 SVRE 均略低于 Ens（99.80/99.60/99.38/99.58 vs 100.00/100.00/99.60/99.80），正文「slightly improve in most cases」对 I-FGSM 不成立。[表 2，PDF 第 6 页](paper.pdf#page=6)。
9. **图 6 与正文数量不符**：附录 C 写「six randomly selected raw images」，图中只有 4 列（熊猫、蝴蝶、穹顶、棕榈树）；示例图不含 ASR、扰动幅度或感知指标，不能当定量证据。[Fig 6 与附录 C，PDF 第 11 页](paper.pdf#page=11)。

## R3 引用

1. **三种集成定义不要混**：式 (1) ensemble on predictions、式 (2) ensemble on logits、式 (3) ensemble on losses，权重都取 w_k=1/K；基线 Ens 用 logits 集成（作者称其优于 predictions/losses），不要写成「Ens 用损失集成」。[§3.1，PDF 第 3 页](paper.pdf#page=3)。
2. **SVRE 不是「随机选模型迭代攻击」**：内层随机抽模型只是为了估 g̃_m，外层更新仍用集成梯度参照；内层 x̃_M 被丢弃，只把 G̃_M 接进外层。[算法 1 第 8–21 行，PDF 第 4 页](paper.pdf#page=4)。
3. **M 的取值**：M=4×集成模型数；4 模型（表 2/3/4）为 16，3 模型（表 1 留出）按同一规则推为 12（原文未逐一列出）。[§4.1 Hyper-parameters，PDF 第 5 页](paper.pdf#page=5)。
4. **算力倍数**：附录 A 的 (2M+n)/n，M=16、n=4 时为 9 倍；正文 §4.5 的「16×2=32 additional queries」是未缓存计数——∇J_k(x^adv_t) 对每个模型固定，可缓存为 K 次。[§4.5，PDF 第 8 页](paper.pdf#page=8)；[附录 A，PDF 第 11 页](paper.pdf#page=11)。
5. **数值精度**：SVRE 两位小数（5 种子平均），Ens 一位（0.1 的整数倍，单次）；引用时注明。[表 1–3，PDF 第 5–6 页](paper.pdf#page=5)。
6. **表 2 白盒列**：I-FGSM 四列 SVRE 均略低于 Ens；MI-FGSM / TIM / TI-DIM / SI-TI-DIM 略高或持平。[表 2，PDF 第 6 页](paper.pdf#page=6)。
7. **正文笔误按原意读**：§4.2 的「DIM」应作 TI-DIM；§4.5 两处「SI-MI-DIM」应作 SI-TI-DIM，「as the setting in Section 4.2」应作 4.3；§4.3 的「Res-15」应作 Res-152 或 Res-101；附录 B 的「Admix-TIM-DIM」应作 Admix-TI-DIM；引用时以表与算法为准并标出口径差。[§4.2–4.5，PDF 第 5–8 页](paper.pdf#page=5)；[附录 B，PDF 第 11 页](paper.pdf#page=11)。
8. **表 4 的生成设置**：Admix-TI-DIM 在单模型 Inc-v3 上生成；Ens-Admix-TI-DIM 与 SVRE-Admix-TI-DIM 在 Inc-v3、Inc-v4、IncRes-v2、Res-152（原文如此）的集成上生成。[表 4 与附录 B，PDF 第 11 页](paper.pdf#page=11)。
9. **Fig 1 是 7 个模型**：Inc-v3、Inc-v4、IncRes-v2、Res-101、Inc-v3ens3、Inc-v3ens4、IncRes-v2ens；含 3 个对抗训练模型，不是只画 4 个代理；纵轴色条上限 0.0150。[Fig 1，PDF 第 3 页](paper.pdf#page=3)。

## R5 禁止

1. **禁止把 SVRE 的增益写成「同算力下优于 Ens」**；主表 SVRE 约 9 倍梯度计算，只有 Fig 5 的 MI-FGSM 有同总梯度次数对照，且只计梯度次数。
2. **禁止把 SVRE 写成「随机选一个模型迭代」或「单模型攻击」**；外层仍以 K 个代理的集成梯度为参照，权重固定 1/K。
3. **禁止把「SVRE 的梯度方差更小」写成已测事实**；全文没有梯度方差或方差缩减量的测量。
4. **禁止把表 1 与表 2/3 横比**；表 1 是 3 模型留出集成，表 2/3 是 4 模型全体集成。
5. **禁止把表 4 的 Admix-TI-DIM 74.3 与 Ens/SVRE-Admix 当同算力比较**；单模型与 4 模型集成不同算力。
6. **禁止把「g̃_m 是 g^ens 的无偏估计」写成对任意 J 成立**；需注明依赖 g^ens=(1/K)Σ∇J_k 与所用 J，且实验未说明 J 的选择。
7. **禁止把 Ens 列当多种子平均**；Ens 数值为 0.1 的整数倍（单次），SVRE 为 5 次平均、无标准差。
8. **禁止把 Fig 6 写成 6 张图或 6 列**；图中只有 4 列。
9. **禁止在原文块内修正代理命名、正文笔误或表 4 数值**；差异留在速览「待核」，原文不可编辑。
