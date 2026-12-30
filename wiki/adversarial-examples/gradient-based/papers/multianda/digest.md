---
type: Digest
title: 速览：Strong Transferable Adversarial Attacks via Ensembled Asymptotically Normal Distribution Learning
description: MultiANDA 用 SGA 渐近正态性学习梯度分布的均值与协方差，输出 sign(δ̄) 或从 N(δ̄,σ) 采样的最后一步；ImageNet 1000 张、无目标、单代理下，表 1 四个源模型的黑盒 Avg：ANDA 77.1/94.5/86.5/64.1、MultiANDA 79.6/95.2/87.7/65.9，最强基线 FIA 79.6/87.4/77.7/47.9；表 2 防御模型 Avg 对 ANDA/MultiANDA 行与所印五列算术不相容，VGG-19 源上印值 3.7/7.9 远低于 TAIG 28.2。附录不在本 PDF，ε/T/n/K 未给。
status: draft
coverage: partial
paper_title: Strong Transferable Adversarial Attacks via Ensembled Asymptotically Normal Distribution Learning
generated:
  by: workbuddy/agent
  at: 2026-12-30T17:25:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-28T00:00:00+08:00
---

# 速览：Strong Transferable Adversarial Attacks via Ensembled Asymptotically Normal Distribution Learning

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 1000 张（NIPS 2017 非目标集）、L∞、**无目标**、单代理（Inc-v3 / ResNet-50 / IncRes-v2 / VGG-19）的设定下，ANDA 每步对 n 个随机平移增广样本求梯度、维护历史随机梯度的累积均值 δ̄，用 sign(δ̄) 更新，并输出 `x^{(T)}` 或从 N(δ̄, σ=DDᵀ/(nT−1)) 采样的最后一步 `Clip{x^{(T−1)}+α·sign(δ_m)}`；MultiANDA 做 K 次不同随机初始化的 ANDA 并对 δ̄ 取平均。表 1 所示四个黑盒目标上的 Avg：Inc-v3 源 ANDA 77.1 / MultiANDA 79.6（最强基线 FIA 79.6、VMI 65.3），ResNet-50 源 94.5 / 95.2（FIA 87.4、VMI 78.4），IncRes-v2 源 86.5 / 87.7（FIA 77.7、VMI 72.7），VGG-19 源 64.1 / 65.9（VNI 53.8、VMI 53.6）；Fig 3 用 ResNet-50 生成、骗过全部 6 个黑盒模型的样本数为 ANDA 840/1000、MultiANDA 863/1000、VMI 517/1000。`[我的]` 表 2 的 Avg 列对 ANDA/MultiANDA 行在算术上不可能（如 Inc-v3 源五列和 167.0 > 7×20.3），VGG-19 源印值 3.7/7.9 远低于 TAIG 28.2，与 §4.3「in most cases 一致提升」相矛盾；正文未给 ε、T、n、K，附录不在本 PDF，算力是否对齐无法核。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 单代理：Inc-v3、ResNet-50、IncRes-v2、VGG-19（白盒源，表中带 *）；不集成 | [§4.1 Models，PDF 第 6 页](experiment.md)；[表 1，PDF 第 6 页](experiment.md) |
| 评测模型 | 7 个正常训练：Inc-v3、ResNet-50、ResNet-101、ResNet-152、Inc-v4、IncRes-v2、VGG-19；7 个防御：Inc-v3ens3、Inc-v3ens4、IncRes-v2ens、HGD、NRP、RS、NIPS-r3。主表每个源只展示 5 个目标（正常模型缺 Inc-v4、ResNet-101；防御缺 Inc-v3ens4、RS），完整 7 目标称在附录 | [§4.1 Models，PDF 第 6 页](experiment.md)；[表 1–2 题注，PDF 第 6、8 页](experiment.md) |
| 数据集 | ImageNet1k [33]（NIPS 2017 非目标 Kaggle 1000 张，随机取自 ImageNet [37]）；无目标攻击；ASR 定义未写（按惯例为误分类） | [§4.1 Datasets，PDF 第 6 页](experiment.md) |
| ε / 步数 / 步长 | **未报告**（附录缺失）。正文只给 α=ε/T 与「T often =10 for non-targeted attacks」；Algorithm 1 列参数 T、ε、n、M，§4.4 只给 M=20；n、K 数值全篇未见 | [§3.1，PDF 第 4 页](method.md)；[§4.4，PDF 第 7 页](experiment.md) |
| 基线 | 10 个：BIM、TIM、SIM、DIM、FIA、TAIG、NI-FGSM、MI-FGSM、VMI-FGSM、VNI-FGSM；超参未在本 PDF 列出 | [§4.1 Baselines，PDF 第 6 页](experiment.md) |
| 计算预算是否对齐 | **无法核实**：ANDA 每步 n 次增广前向+反传，MultiANDA 再乘 K；n、K 未给，基线各自查询数也未列（SIM 的 m、VMI/VNI 的方差调优样本数等）；结论称开销「on par with similar baseline methods」但指向缺失的附录 | [§5，PDF 第 8 页](conclusion.md)；[Algorithm 1，PDF 第 5 页](method.md) |
| 种子 / 方差 | 未报告重复次数、种子或标准差 | [§4.2–4.4，PDF 第 6–8 页](experiment.md) |

## 方法

- `[作者]` **随机化 BIM（式 3）**：把随机增广 AUG（实验用图像平移）放进每次迭代的梯度里：`x^{(t+1)} = Φ(x^{(t)} + α·sign(∇_x L(AUG(x^{(t)}), y)))`，用增广带来的梯度噪声制造 SGA 的平稳分布；t-SNE 观察 300 步 × 3 张图呈高斯团（Fig 2a）。→ [§3.1 式 (3)，PDF 第 4 页](method.md)；[Fig 2，PDF 第 4 页](method.md)
- `[作者]` **分布目标（式 5）**：`max_{Π_δ} E_{δ~Π_δ} Σ_{i=1}^n L(AUG_i(x+δ), y), s.t. ||δ||∞ ≤ ε`，把优化对象从单个扰动换成扰动分布；式 (4) 是其点质量特例。→ [§3.1 式 (4)(5)，PDF 第 4 页](method.md)
- `[作者]` **ANDA 的累积平均（式 6–10，算法 1）**：每步对 n 个增广副本算 `δ_i^{(t)} = ∇_{x^{(t)}} J(f(AUG_i(x^{(t)})), y)`；累积均值 `δ̄^{(t+1)} = ((t·n)δ̄^{(t)} + Σ_i δ_i^{(t)})/((t+1)·n)`；把每列 `δ_i^{(t)} − δ̄^{(t+1)}` 追加到矩阵 D；用 `x^{(t+1)} = Clip_{x,ε}{x^{(t)} + α·sign(δ̄^{(t+1)})}` 更新。→ [§3.2 式 (9)，PDF 第 5 页](method.md)；[Algorithm 1，PDF 第 5 页](method.md)
- `[作者]` **两种输出**：(a) `x^adv = x^{(T)}`；(b) `σ = DDᵀ/(nT−1)`、`δ̄ = δ̄^{(T)}`，采 `δ_m ~ N(δ̄, σ)`，`x_m^adv = Clip_{x,ε}{x^{(T−1)} + α·sign(δ_m)}`，M 任意（§4.4 取 M=20）。→ [§3.2 式 (10)，PDF 第 5 页](method.md)；[Algorithm 1 第 6 行，PDF 第 5 页](method.md)
- `[作者]` **MultiANDA**：对同一 x 做 K 次带随机初始值的 ANDA，平均扰动 `δ̄_mean = (1/K)Σ_{k=0}^{K−1} δ̄_k`，每次保留 `N(δ̄_k, σ_k)`，整体为混合高斯（深度集成近似贝叶斯边缘化）。→ [§3.3，PDF 第 5 页](method.md)
- `[作者]` **机制佐证**：Fig 1 只给两张样本的扰动可视化（VMI-FGSM 扰动更弥散，ANDA/MultiANDA 更集中在语义区域）；Fig 4 比较 `δ̄` 与 20 个采样样本在正常/防御模型上的 ASR（无数字表）。→ [Fig 1，PDF 第 1 页](introduction.md)；[Fig 4，PDF 第 7 页](experiment.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 正常模型上显著优于 10 个基线（4 个源模型的黑盒 Avg） | 源 Inc-v3：ANDA 77.1 / MultiANDA 79.6，FIA 79.6、VMI 65.3；源 ResNet-50：94.5 / 95.2，FIA 87.4、VMI 78.4；源 IncRes-v2：86.5 / 87.7，FIA 77.7、VMI 72.7；源 VGG-19：64.1 / 65.9，VNI 53.8、VMI 53.6。白盒 99.8–100.0* | [表 1，PDF 第 6 页](experiment.md) | 单次、无种子/方差；Avg 口径见表下注 | 同数据集 1000 张、无目标、单代理；n/K 未给，算力无法对齐；Avg 是否含未展示的 Inc-v4/ResNet-101 无法核（TIM 行 Avg 与所示四列均值差 +4.7/−5.9/−1.7/+13.5） |
| `[作者]` 防御模型上多数情况提升；ResNet-50 源最优 | 印刷 Avg：源 Inc-v3 ANDA 20.3 / MultiANDA 29.9（TAIG 28.6、VMI 25.9）；源 ResNet-50 41.6 / 50.1（VMI 36.4）；源 IncRes-v2 32.6 / 41.8（VNI 38.4、VMI 37.7）；源 VGG-19 3.7 / 7.9（TAIG 28.2、VNI 22.9、VMI 16.7）。按所示五列均值：33.4/43.0、59.0/67.5、51.0/60.2、17.1/21.4 | [表 2，PDF 第 8 页](experiment.md) | 单次、无种子/方差 | 同源、同目标集；`[我的]` 印刷 Avg 对 ANDA/MultiANDA 行算术不相容（见局限 2），两套口径结论不同；防御模型 clean acc 未报 |
| `[作者]` 生成样本能骗过全部 6 个黑盒模型 | ResNet-50 源：ANDA 840/1000、MultiANDA 863/1000、VMI-FGSM 517/1000 | [Fig 3 与 §4.2，PDF 第 7 页](experiment.md) | 单次；只给柱状图与三个数 | 同 1000 张、无目标；VMI 的查询数未列，算力未对齐 |
| `[作者]` 从 N(δ̄,σ) 采样的对抗样本与单个 δ̄ 有可比 ASR | M=20；Fig 4 六组柱（δ̄ 与 {δ_m}、Suc.{δ_m}，ANDA 与 MultiANDA），无数字表 | [§4.4 与 Fig 4，PDF 第 7 页](experiment.md) | 只有矢量柱状图；Suc. 子集是条件于 δ̄ 成功后的样本（选择偏差） | 同源模型；采样只改最后一步，样本间差异限于 sign(δ_m) |
| `[作者]` 相比 10 个 SOTA 黑盒攻击更好 | 摘要与 §4.2 的定性总结 | [摘要，PDF 第 1 页](abstract.md)；[§4.2，PDF 第 6–7 页](experiment.md) | 单次 | `[我的]` 有例外：Inc-v3→VGG-19 FIA 83.5 > ANDA 77.0、MultiANDA 78.8；VGG-19 源防御上 ANDA/MultiANDA 明显低于 TAIG |

## 局限

- `[作者]` 全文无 Limitations 节；结论称计算开销「on par with similar baseline methods」并指向附录（本 PDF 无附录），也未讨论理论假设的适用范围。→ [§5，PDF 第 8 页](conclusion.md)
- `[我的]` **附录缺失，关键设置全无**：本 PDF 是 CVPR 公开版主文（10 页），正文五处写「in Appendix」；ε、T、n、K、α、AUG 平移范围、基线超参、完整 7 目标表、消融与开销分析都不在文件内。§3.1 只说 T「often =10 for non-targeted attacks」，不能当成实验值。
- `[我的]` **表 2 的 Avg 列对 ANDA/MultiANDA 行算术不可能**：Inc-v3 源 ANDA 所示五列和 167.0，若 Avg=20.3 则七目标总和 142.1 < 167.0；ResNet-50 源 41.6×7=291.2 < 294.8；IncRes-v2 源 32.6×7=228.2 < 254.8；VGG-19 源 3.7×7=25.9 < 85.5（MultiANDA 四行中三行同样不可能，仅 ResNet-50 的 50.1 可容）。同一表其余基线行与五列均值吻合（VNI 四行例外，可由七目标平均解释）。结果：按印刷 Avg，VGG-19 源上 ANDA 3.7 / MultiANDA 7.9 远低于 VMI 16.7、VNI 22.9、TAIG 28.2，与 §4.3「consistently improve ... in most cases」矛盾；按所示五列均值，ANDA 17.1 / MultiANDA 21.4 仍低于 TAIG 28.2。→ [表 2，PDF 第 8 页](experiment.md)；[§4.3，PDF 第 7 页](experiment.md)
- `[我的]` **表 1 的 Avg 口径不一致**：TIM 行 Avg 与所示四列黑盒均值差 +4.7 / −5.9 / −1.7 / +13.5 点（VGG-19 源 TIM 印 46.0，四列均值 32.5，若按 6 个黑盒目标平均，未展示的 Inc-v4 与 ResNet-101 需平均 73.0）；其余 44 行均等于所示四列均值（或无法区分）。另 TIM 的白盒值 64.3*/77.0*/36.0* 远低于其他方法的 99–100%，原文未解释。→ [表 1，PDF 第 6 页](experiment.md)
- `[我的]` **δ 的所指前后不一**：式 (2)(3) 把 δ 写成一步扰动 α·sign(∇L)，式 (5) 的 δ 是受 ε 约束的图像扰动，而式 (6)/算法 1 的 `δ_i^{(t)} = ∇J(...)` 是梯度（无界），N(δ̄,σ) 实际是**梯度**的分布；摘要称「posterior distribution over the perturbations」是把梯度分布当成了扰动分布。采样式 `x_m = Clip{x^{(T−1)} + α·sign(δ_m)}` 只随机化最后一步，所有样本共享 x^{(T−1)}，所谓「unlimited adversarial perturbations」的多样性仅限最后一步每个像素的 ±α。→ [§3.2 式 (5)(6)，PDF 第 4 页](method.md)；[Algorithm 1，PDF 第 5 页](method.md)
- `[我的]` **理论只有定性示意**：渐近正态性依赖常数小学习率、平滑梯度、满秩平稳分布与「接近局部最优」；sign() 与投影非光滑，§3.1 自己说「increased gradient noise ... may due to the use of sign() and projection」，§3.2 却直接省略二者称不影响渐近正态性；证据只有 3 张图、300 步的 t-SNE（Fig 2）与「first 10 steps converging with tight covariance」的目测，没有正态性检验。σ 为 d×d（d=3×224×224≈15 万），由 nT 列偏差外积得到，秩 ≤ nT−1 ≪ d，必然奇异；原文未说明如何从奇异协方差采样（实际可用 δ̄ + Dz/√(nT−1)）。→ [§3.1–3.2，PDF 第 3–5 页](method.md)；[Fig 2，PDF 第 4 页](method.md)
- `[我的]` **算力不可比**：ANDA 每步 n 次增广前向+反传，MultiANDA 为 K 次独立 ANDA；n、K 均未给，基线 SIM（m 份）、VMI/VNI（方差调优样本）的查询数也未列；「开销相当」无数据支撑。
- `[我的]` **实验面窄**：只测 CNN（无 ViT/Transformer），只做无目标，1000 张单次；未报防御模型 clean accuracy；未报标准差或显著性；Fig 4 的 Suc. 子集条件于单样本成功，不能与无条件 ASR 并列。
- `[我的]` **§4.3 的 28.3% 对不上表 2**：VGG-19 源各方法印刷 Avg 最大为 TAIG 28.2（五列均值 28.16），不是 28.3。→ [§4.3，PDF 第 7 页](experiment.md)；[表 2，PDF 第 8 页](experiment.md)

## 待核

- `[待核]` **ε、T、α、n、K、M 的实验取值**：正文全无；M=20 只在 §4.4 出现；「T=10」是 §3.1 的一般陈述而非实验设置。需查附录或代码仓库（https://github.com/CLIAgroup/ANDA）。
- `[待核]` **表 2 的 Avg 口径与 ANDA/MultiANDA 行数值**：Avg 是 5 个展示目标还是 7 个全部防御目标？若为 7 个，ANDA/MultiANDA 四行的 Avg 无法由展示列复算，需原文附录表或作者勘误。
- `[待核]` **表 1 的 Avg 口径**：4 个展示黑盒目标还是 6 个全部黑盒目标？TIM 行与其余行不一致；TIM 白盒值偏低的原因。
- `[待核]` **MultiANDA 的随机初始化**：add random initial values on origin sample x 的分布与尺度未写；δ̄_mean 如何用于「iteratively obtained by (2)」也未写清。
- `[待核]` **采样实现**：σ 为奇异 d×d 矩阵，如何采样 M=20 个 δ_m 未写；采样是否用式 (b) 的 x^{(T−1)} 还是别处。
- `[待核]` **AUG 的具体设置**：只写「like image translation」，平移范围、是否随机、每步是否重采都未写。
- `[待核]` **ASR 定义**：无目标是否按「预测≠真实类」统计，未写。
- `[待核]` **种子与重复次数**：未报。
- `[待核]` **算力/开销**：正文称 on par，附录缺失；n、K 未知。
- `[待核]` **「first 10 steps converging with tight covariance」的量化依据**：Fig 2 只有 t-SNE 散点。

## 覆盖

本文 8 节、12 张嵌入图（全部为第 1 页 Fig 1 的 2 行 × 6 列示例图），覆盖 第 1–10 页。**附录不在本 PDF 内**（正文 5 处引用 Appendix），Fig 2/3/4 为矢量图未提取，表 1–2 与算法 1 在文本层。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Acknowledge](acknowledge.md)（第 8 页）、[Conclusion](conclusion.md)（第 8 页）、[Reference](reference.md)（第 8 页）。
图表：[assets/index.md](assets/index.md)（12 个文件）。
