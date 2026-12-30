---
type: Spec
title: multianda · 本层规则
description: MultiANDA 的归属边界（只改每步更新方向的梯度估计与 sign 归一化——n 个平移增广样本梯度的累积均值 δ̄ 与从 N(δ̄,σ) 采样的最后一步，归 gradient-based）、附录缺失致 ε/T/n/K 全无、表 2 的 Avg 对 ANDA/MultiANDA 行算术不可能、表 1 的 TIM 行 Avg 与白盒值异常、δ 的所指前后不一、σ 奇异未说明采样、28.3% 对不上表 2。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-30T18:20:00+08:00
review_after: 2027-06-01
---

# multianda · 本层规则

全库通用规则见 [spec](../spec.md)；方向判据见 [方向层](../../spec.md)。本层只写这篇论文特有的边界：归属、缺失的附录设置、表 1–2 的算术与口径问题、理论假设的落地缺口、δ 的歧义与读表规则。

## R4 归属

进本层的是本文的原文分节、表 1–2、Fig 1–4、算法 1、速览与归档图片——可被引用的一手对象及其入口。归 `gradient-based`，判据落到具体行为：

- **改动落在「每步更新方向怎么从梯度算出」**：ANDA 不换损失、不换代理模型数，只把单步的 `sign(∇L)` 换成对 n 个平移增广样本随机梯度的历史累积均值 `δ̄^{(t+1)}`，再取 `sign(δ̄^{(t+1)})` 更新；可选的采样式输出（式 (b)）把最后一步的 `sign(δ̄)` 换成从 `N(δ̄, σ)` 采样的 `sign(δ_m)`。按方向层 R4「改动落在梯度估计、归一化（L1 归一化、sign）……」进本方向；把增广样本平均拿掉后，梯度仍是原 BIM 的 `sign(∇L)`。
- **不是 input-transformation-based**：AUG（§4.1 说「like image translation」）只是给每步梯度注入随机噪声的手段，不是要搜索的变换；BayAtk 等把输入变换本身当作攻击对象（搜索软删除等变换）才归 input-transformation-based。把 AUG 拿掉后 ANDA 退化为原 BIM，但改动的核心（累积均值 + 协方差采样）仍在梯度上。**不进 input-transformation-based**。
- **不是 ensemble-based**：§3.3 的 MultiANDA 对**同一模型**做 K 次带随机初始值的 ANDA，是单代理上的多次运行，不是多代理集成；「deep ensemble」在这里指同一模型不同随机初始化的运行集合。把代理数降到 1，MultiANDA 的 K 次运行与混合高斯仍成立。**不进 ensemble-based**。
- **不是 advanced-objective**：损失仍是交叉熵 `J`（式 (1)(2) 的 `J(f(x), y)`、式 (6) 的 `L(AUG_i(x), y)`），式 (5) 改的是对扰动分布取期望的优化对象，不是新的损失函数。**不进 advanced-objective**。
- **与同方向 [S2M](../staircase-sign-method/spec.md) 的边界**：S2M 改的是「梯度→扰动」的 sign 加权（按 |梯度| 百分位的阶梯权重），不看历史；ANDA 改的是梯度的估计与平滑（跨增广样本、跨步的累积平均），sign 本身不加权。
- **与同方向 [NI-FGSM](../nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/spec.md) 的边界**：NI 的前瞻点是沿当前累积梯度外推的确定性点；ANDA 的每个样本是随机平移增广后的点，并对 n×T 个随机梯度取平均与估协方差。
- **与同方向 [MI-FGSM](../boosting-adversarial-attacks-with-momentum/spec.md) 的边界**：MI 是历史梯度的指数滑动平均（一阶矩、固定衰减）；ANDA 的 `δ̄^{(t+1)}` 是等权累积平均（无衰减，式 (9) 的权重 (t·n)/((t+1)·n)），并额外估计二阶矩（协方差 σ）用于采样。两者都可与 TI/DI 等叠加，但本文未测与 MI 的组合（本文基线含 MI-FGSM 等，未做叠加实验）。

不进本层的是「梯度分布趋近正态、采样能覆盖迁移方向，所以迁移性更高」这个一般性因果判断。机制证据只有 Fig 2（3 张图 300 步的 t-SNE）、Fig 1（两个样本的扰动可视化）与 Fig 4（δ̄ vs 采样样本的柱状图），没有正态性检验，也没有 ASR 与分布参数之间的定量关系，写成因果结论属超出原文，应进 `thoughts/`。

## R2 不算证据

1. **附录缺失，关键设置全无**：本 PDF 是 10 页主文，正文 5 处写「in Appendix」；ε、T、α、n、K、AUG 平移范围、基线超参、完整 7 目标表、开销分析都不在文件内。§3.1 的「T often =10 for non-targeted attacks」是一般陈述，不能当实验值。[§3.1，PDF 第 4 页](paper.pdf#page=4)；[§4.4，PDF 第 7 页](paper.pdf#page=7)。
2. **表 2 的 Avg 列对 ANDA/MultiANDA 行算术不可能**：Inc-v3 源 ANDA 所示五列和 167.0，若 Avg=20.3 则七目标总和 142.1 < 167.0；ResNet-50 源 41.6×7=291.2 < 294.8；IncRes-v2 源 32.6×7=228.2 < 254.8；VGG-19 源 3.7×7=25.9 < 85.5；MultiANDA 的 Inc-v3（29.9）、IncRes-v2（41.8）、VGG-19（7.9）同样不可能，仅 ResNet-50 的 50.1 可容。同一表其余基线行与五列均值吻合（VNI 四行例外，可由七目标平均解释）。[表 2，PDF 第 8 页](paper.pdf#page=8)。
3. **表 1 的 Avg 口径不一致且 TIM 白盒异常**：TIM 行 Avg 与所示四列黑盒均值差 +4.7 / −5.9 / −1.7 / +13.5 点（VGG-19 源 TIM 印 46.0，四列均值 32.5）；TIM 的白盒值 64.3*/77.0*/36.0* 远低于其他方法的 99–100%，原文未解释；其余 44 行均等于所示四列均值（或无法区分）。[表 1，PDF 第 6 页](paper.pdf#page=6)。
4. **δ 的所指前后不一**：式 (2)(3) 把 δ 写成一步扰动 α·sign(∇L)，式 (5) 的 δ 是受 ε 约束的图像扰动，而式 (6) 与算法 1 的 `δ_i^{(t)} = ∇J(...)` 是**梯度**（无界），`N(δ̄, σ)` 实际是梯度的分布；摘要称「posterior distribution over the perturbations」把梯度分布当成了扰动分布。采样式 `x_m = Clip{x^{(T−1)} + α·sign(δ_m)}` 只随机化最后一步，所有样本共享 x^{(T−1)}。[§3.2 式 (5)(6)，PDF 第 4 页](paper.pdf#page=4)；[Algorithm 1，PDF 第 5 页](paper.pdf#page=5)。
5. **理论只有定性示意，σ 奇异未说明采样**：渐近正态性依赖常数小学习率、平滑梯度、满秩平稳分布与接近局部最优；sign() 与投影非光滑，§3.1 自己说「increased gradient noise ... may due to the use of sign() and projection」，§3.2 却省略二者称不影响渐近正态性；证据只有 3 张图 300 步的 t-SNE（Fig 2）与「first 10 steps converging with tight covariance」的目测，无正态性检验。σ 为 d×d（d≈15 万），由 nT 列偏差外积得到，秩 ≤ nT−1 ≪ d 必奇异，原文未说明如何采样。[§3.1–3.2，PDF 第 3–5 页](paper.pdf#page=3)；[Fig 2，PDF 第 4 页](paper.pdf#page=4)。
6. **算力不可比**：ANDA 每步 n 次增广前向+反传，MultiANDA 再乘 K；n、K 未给，基线 SIM（m 份）、VMI/VNI（方差调优样本）的查询数也未列；结论称开销「on par with similar baseline methods」但指向缺失的附录。[§5，PDF 第 8 页](paper.pdf#page=8)。
7. **实验面窄**：只测 CNN（无 ViT/Transformer），只做无目标，1000 张单次、无种子/方差/显著性；未报防御模型 clean accuracy；Fig 4 的 `Suc.{δ_m}` 子集条件于单个 δ̄ 样本已成功（选择偏差），不能与无条件 ASR 并列。[§4.1–4.4，PDF 第 6–8 页](paper.pdf#page=6)。
8. **§4.3 的 28.3% 对不上表 2**：VGG-19 源各方法印刷 Avg 最大为 TAIG 28.2（五列均值 28.16），不是 28.3。[§4.3，PDF 第 7 页](paper.pdf#page=7)；[表 2，PDF 第 8 页](paper.pdf#page=8)。
9. **Fig 3 只有柱状图与三个数**：6 个黑盒目标上的「成功骗过目标数」分布与全骗过样本数（ANDA 840、MultiANDA 863、VMI 517 /1000）来自 ResNet-50 源单次运行，VMI 的查询数未列，算力未对齐。[Fig 3 与 §4.2，PDF 第 7 页](paper.pdf#page=7)。

## R3 引用

1. **算法 1（ANDA）的流程**：输入 x、y、f；参数 T、ε、n、M；`α←ε/T, δ̄^{(0)}←0, D←∅, x_0←x`；对 t=0..T−1：算 `δ_i^{(t)}=∇_{x^{(t)}}J(f(AUG_i(x^{(t)})),y)`（i=1..n），`δ̄^{(t+1)}=((t·n)δ̄^{(t)}+Σ_i δ_i^{(t)})/((t+1)·n)`，把 `{δ_i^{(t)}−δ̄^{(t+1)}}` 追加为 D 的列，`x^{(t+1)}=Clip_{x,ε}{x^{(t)}+α·sign(δ̄^{(t+1)})}`；输出 (a) `x^adv=x^{(T)}` 或 (b) `C=NUM_COLS(D)=n×T`、`σ=DDᵀ/(C−1)`、采 `{δ_m}_{m=1}^M ~ N(δ̄^{(T)}, σ)`、`x_m^adv=Clip_{x,ε}{x^{(T−1)}+α·sign(δ_m)}`。[Algorithm 1，PDF 第 5 页](paper.pdf#page=5)。
2. **MultiANDA（§3.3）**：对同一 x 做 K 次带随机初始值的 ANDA，`δ̄_mean=(1/K)Σ_{k=0}^{K−1} δ̄_k`，每次保留 `N(δ̄_k, σ_k)`，整体为混合高斯；「adversarial examples can be iteratively obtained by (2)」。[§3.3，PDF 第 5 页](paper.pdf#page=5)。
3. **表 1 的列与注**：4 个源模型（Inc-v3、ResNet-50、IncRes-v2、VGG-19）× 5 个目标（3 个正常黑盒 + 源自身白盒带 `*`）+ Avg 列；12 行攻击（BIM、TIM、SIM、DIM、FIA、TAIG、NI-FGSM、MI-FGSM、VMI-FGSM、VNI-FGSM、ANDA、MultiANDA）。[表 1，PDF 第 6 页](paper.pdf#page=6)。
4. **表 2 的列与注**：4 个源模型 × 5 个防御目标（Inc-v3ens3、IncRes-v2ens、HGD、NRP、NIPS-r3）+ Avg 列，同 12 行；与表 1 同源同集。[表 2，PDF 第 8 页](paper.pdf#page=8)。
5. **数值精度与平均**：表 1–2 的 Avg 为印刷列的平均（口径见 R2 第 2–3 条）；`*` 表示白盒源；摘要与 §4.2 的定性结论只对应表 1 的黑盒列，有例外（Inc-v3→VGG-19 FIA 83.5 > ANDA 77.0、MultiANDA 78.8；VGG-19 源防御上 ANDA/MultiANDA 明显低于 TAIG）。[表 1–2，PDF 第 6、8 页](paper.pdf#page=6)。
6. **Fig 3 与 §4.2 的数字**：ResNet-50 源、其余 6 个黑盒目标，「Number of Successfully Deceived Target Models」0–6；6 目标时 ANDA 840、MultiANDA 863、VMI 517（/1000）。[Fig 3 与 §4.2，PDF 第 7 页](paper.pdf#page=7)。
7. **Fig 4 与 §4.4 的数字**：M=20；图例 `{δ_m}: 20 sampled`、`{δ_m} | δ̄`；`Suc.{δ_m}` 是「the 20 sampled adversarial examples for the input image whose corresponding single adversarial example has succeeded」。[§4.4 与 Fig 4，PDF 第 7 页](paper.pdf#page=7)。
8. **Fig 1 的题注**：「Perturbation visualization of the adversarial examples generated by ANDA/MultiANDA that fool all selected normally trained (first row) and defense (second row) models.」[Fig 1，PDF 第 1 页](paper.pdf#page=1)。
9. **实验设置（§4.1）**：ImageNet1k [33] 的 1000 张（NIPS 2017 非目标 Kaggle，随机取自 ImageNet [37]）；无目标；7 正常 + 7 防御目标模型，白盒源 Inc-v3、ResNet-50、IncRes-v2、VGG-19；10 个基线；AUG「like image translation」；超参见 R2 第 1 条。[§4.1，PDF 第 6 页](paper.pdf#page=6)。

## R5 禁止

1. **禁止把 ANDA/MultiANDA 写成「改损失 / 改输入变换 / 改集成」**；损失仍是交叉熵，AUG 是随机化手段，MultiANDA 的 K 次是同一模型的重复运行而非多代理。
2. **禁止把表 2 的印刷 Avg（20.3/29.9、41.6/50.1、32.6/41.8、3.7/7.9）当作与所示五列一致的数值引用**；需同时写出复算的五列均值（33.4/43.0、59.0/67.5、51.0/60.2、17.1/21.4）或标待核。
3. **禁止把 §4.3 的 28.3% 当作表 2 的数值引用**；表 2 印刷最大值是 TAIG 28.2。
4. **禁止把「T=10」写成实验设置**；它是 §3.1 的一般陈述，实验超参在缺失的附录里。
5. **禁止把 `N(δ̄,σ)` 写成「扰动分布」而不说明 δ 在式 (6)/算法 1 中是梯度**；摘要的 posterior over perturbations 与式 (6) 的 δ_i=∇J 指的不是同一量。
6. **禁止把 MultiANDA 的 K 次运行写成多代理集成**，也禁止把「deep ensemble」译成「深度模型集成」。
7. **禁止把渐近正态性写成已检验的事实**；原文只有 t-SNE 目测与「first 10 steps converging」的文字，没有正态性检验；σ 奇异与如何采样未说明。
8. **禁止把 `Suc.{δ_m}` 当作无条件 ASR**；它条件于单个 δ̄ 样本已成功。
9. **禁止把「开销相当」写成有数据支持**；n、K 与基线查询数均未给，附录缺失。
10. **禁止在原文块内修正算法 1、式 (5)(6) 的 δ 记法、表 1–2 的 Avg 或 §4.3 的 28.3%**；差异留在速览「待核」，原文不可编辑。
