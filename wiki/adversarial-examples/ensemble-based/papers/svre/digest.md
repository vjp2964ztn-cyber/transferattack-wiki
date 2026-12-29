---
type: Digest
title: 速览：Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability
description: SVRE 把集成攻击看成 SGD，用 SVRG 式控制变量压低不同代理间的梯度方差：外层取集成梯度、内层随机抽 1 个代理跑 M=4K 步校正更新。4 个 CNN 代理、ε=16/255、T=10 下，MI-FGSM 对 3 个对抗训练模型的黑盒平均 ASR 从 44.03% 升到 54.21%（+10.18 点），TIM 从 67.10% 升到 84.40%（+17.30 点）；代价是每外层迭代约 9 倍梯度计算（M=16、K=4），只有 Fig 5 在 MI-FGSM 上做了同梯度次数对照；SVRE 为 5 种子平均但无标准差，Ens 列为单次。
status: draft
coverage: partial
paper_title: Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability
generated:
  by: workbuddy/agent
  at: 2026-12-29T21:45:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-27T00:00:00+08:00
---

# 速览：Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 NIPS 2017 的 1000 张 ImageNet-compatible 图像、ε=16/255、T=10、4 个正常训练 CNN（Inc-v3、Inc-v4、IncRes-v2、Res-101）等权 logits 集成的设定下，SVRE 相对基线 Ens 提升黑盒迁移率：表 2 三个对抗训练模型平均，MI-FGSM 44.03%→54.21%（+10.18 点）、TIM 67.10%→84.40%（+17.30 点）、TI-DIM 83.10%→93.02%（+9.92 点）、I-FGSM 22.43%→34.05%（+11.62 点）；表 1 四个留出正常模型平均，I-FGSM 62.83%→79.02%（+16.19 点）、MI-FGSM 84.13%→93.59%（+9.46 点）。`[我的]` 代价是每外层迭代的模型梯度计算从 K=4 次增到 2M+K=36 次（约 9 倍，附录 A 的 (2M+n)/n）；只有 Fig 5 在 MI-FGSM 上给了同「总梯度计算次数」对照（约 360 次时 SVRE 约 64% vs Ens 约 45%）。SVRE 为 5 个随机种子平均、未报标准差；Ens 列全是 0.1 的整数倍（单次）。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 表 1 留出：Inc-v3、Inc-v4、IncRes-v2、Res-101 四选三（每次攻击其余三个）；表 2/3/4：这四个全部；`[我的]` §4.1 只介绍 Res-152 未介绍 Res-101，§4.3 写「Res-15」，§4.5 与 Fig 6 题注写 Res-152，代理到底是 Res-101 还是 Res-152 见待核 | [§4.1 Networks，PDF 第 5 页](experiment.md)；[表 1–2，PDF 第 5–6 页](experiment.md) |
| 评测模型 | 表 1：四个正常模型的留出者；表 2：Inc-v3ens3、Inc-v3ens4、IncRes-v2ens；表 3：9 个防御（HGD、R&P、NIPS-r3、Bit-R、JPEG、FD、ComDefend、RS、NRP）；表 4：同表 2 | [§4.1 Networks，PDF 第 5 页](experiment.md)；[表 2–3，PDF 第 6 页](experiment.md)；[表 4，PDF 第 11 页](appendix.md) |
| 数据集 | 「ImageNet-compatible dataset」1000 张（cleverhans 的 nips17 数据链接）；是否筛过（如全部模型分对）未写 | [§4.1 Dataset，PDF 第 5 页](experiment.md) |
| ε / 步数 / 步长 | ε=16/255，T=10，α=1.6；MI-FGSM 动量衰减 μ1=1.0；TIM 高斯核 7×7；TI-DIM 变换概率 p=0.5；SI-TI-DIM 副本数 m=5；SVRE：内层步数 M=4×集成模型数（4 模型→16，3 模型按规则推 12），内层步长 β=α=1.6，内层动量衰减 μ2=1.0 | [§4.1 Hyper-parameters，PDF 第 5 页](experiment.md) |
| 基线 | Ens（logits 等权集成，式 (2)，w_k=1/K）配 I-FGSM / MI-FGSM / TIM / TI-DIM / SI-TI-DIM；附录 B 加 Admix-TI-DIM（单模型与集成） | [§4.1 Baselines，PDF 第 5 页](experiment.md)；[附录 B，PDF 第 11 页](appendix.md) |
| 计算预算是否对齐 | **主表未对齐**：每个外层迭代 Ens 需 K 次模型梯度，SVRE 需外层 K 次 + 内层每步 2 次 × M = 2M+K 次（M=16、K=4 时 36 vs 4，约 9 倍，附录 A 的 (2M+n)/n）；Fig 5 只在 MI-FGSM、3 个对抗训练目标上按「总梯度计算次数」对齐（不计 FLOPs/耗时/前向） | [算法 1，PDF 第 4 页](method.md)；[§4.5 与 Fig 5，PDF 第 8 页](experiment.md)；[附录 A，PDF 第 11 页](appendix.md) |

## 方法

- `[作者]` **把集成攻击看成 SGD**：K 个代理相当于数据批次，不同模型梯度方向差异大（Fig 1 的 sign 梯度余弦相似度接近 0），单纯平均输出会过拟合集成模型、落到差的局部最优。→ [§3.2，PDF 第 3–4 页](method.md)；[Fig 1，PDF 第 3 页](method.md)
- `[作者]` **外层集成梯度**：每个外层步先对集成损失 J 求梯度 g^ens_t；算法第 6 行写作 g^ens_t = (1/K)∇_x J(x^adv_t, y)。→ [算法 1，PDF 第 4 页](method.md)
- `[作者]` **内层 SVRG 式方差缩减**：从 x̃_0=x^adv_t 出发跑 M 步；每步随机抽一个代理 k，算 g̃_m = ∇J_k(x̃_m) − (∇J_k(x^adv_t) − g^ens_t)，内层动量 G̃_{m+1}=μ2·G̃_m+g̃_m，更新 x̃_{m+1}=Clip_x^ε{x̃_m+β·sign(G̃_{m+1})}。→ [算法 1 第 8–17 行，PDF 第 4 页](method.md)
- `[作者]` **外层只带走内层动量**：G_{t+1}=μ1·G_t+G̃_M，x^adv_{t+1}=Clip_x^ε{x^adv_t+α·sign(G_{t+1})}；内层的 x̃_M 被丢弃，只把 G̃_M 接进外层。→ [算法 1 第 19–21 行，PDF 第 4 页](method.md)
- `[作者]` **只改梯度估计，不改集成权重、不改基攻击**：w_k 固定 1/K，可套在 I-FGSM / MI-FGSM / TI-DIM / SI-TI-DIM 上；作者称 g̃_m 是集成梯度的无偏估计，减去的 (∇J_k(x^adv_t)−g^ens_t) 是控制变量。→ [§3.3，PDF 第 4 页](method.md)
- `[我的]` **无偏性依赖所用 J**：E_k[g̃_m]=(1/K)Σ∇J_k(x̃_m) 要求 g^ens_t=(1/K)Σ∇J_k(x^adv_t)；基线 Ens 用的是式 (2) logits 集成，∇J 不等于 (1/K)Σ∇J_k，算法第 6 行的 1/K 又与式 (3) 的 w_k=1/K 重复；实验未说明 SVRE 用式 (1)/(2)/(3) 哪个 J。→ [§3.1–3.3，PDF 第 3–4 页](method.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 留出正常模型上五种基攻击全面超过 Ens | I-FGSM 62.83→79.02（+16.19）；MI-FGSM 84.13→93.59（+9.46）；TIM 85.98→91.33（+5.35）；TI-DIM 93.28→96.14（+2.86）；SI-TI-DIM 97.08→98.35（+1.27） | [表 1，PDF 第 5 页](experiment.md) | SVRE 为 5 种子平均、无标准差；Ens 为单次 | 同 3 模型留出集成、同 ε/T；`[我的]` SVRE 约 9× 算力（M=12、K=3 时 2M+K=27 vs 3） |
| `[作者]` 对抗训练模型上黑盒大幅提升 | MI-FGSM 44.03→54.21（+10.18）；TIM 67.10→84.40（+17.30）；TI-DIM 83.10→93.02（+9.92）；SI-TI-DIM 94.37→97.38（+3.01）；I-FGSM 22.43→34.05（+11.62） | [表 2，PDF 第 6 页](experiment.md) | 同上 | 4 模型集成；9× 算力；`[我的]` 白盒列 I-FGSM 四列 SVRE 均略低于 Ens（99.80/99.60/99.38/99.58 vs 100.00/100.00/99.60/99.80） |
| `[作者]` 9 个防御模型上仍全面领先 | SI-TI-DIM 89.82→93.59；TI-DIM 76.99→86.12；TIM 64.16→77.36；MI-FGSM 48.78→56.03；I-FGSM 29.39→40.40 | [表 3，PDF 第 6 页](experiment.md) | 同上 | 4 模型集成；9× 算力；`[我的]` RS、NRP 等防御上部分增益较小（如 MI-FGSM 的 HGD +2.76 点） |
| `[作者]` 同等总梯度计算次数下仍领先 Ens | MI-FGSM、3 个对抗训练目标：Ens 在约 8 次迭代（约 32 次梯度）达峰约 51% 后随计算量衰减，360 次时约 45%；SVRE 单调上升，360 次（10 个外层迭代）约 64% | [Fig 5，PDF 第 8 页](experiment.md) | 只有图、无数值表；只测 MI-FGSM | 按「梯度计算次数」对齐，非 FLOPs/耗时；`[我的]` 只覆盖 3 个对抗训练目标 |
| `[作者]` 内层步数 M 在 16 附近最优、β 的最优值随方法不同 | M=0 退化为 Ens；M≈16 达峰；β 从 0.1 到 25.6 扫描后固定 β=1.6 | [Fig 3–4 与 §4.5，PDF 第 7–8 页](experiment.md) | 只有图；只测 3 个对抗训练目标 | `[我的]` 图上 β=1.6 的读数与表 2 的 SVRE 数值一致（如 I-FGSM 40.2 vs 40.08、MI-FGSM 64.0 vs 64.54） |
| `[作者]` 黑盒平均损失显著高于 Ens、白盒与 Ens 相当 | 4 个白盒模型 + 3 个黑盒模型的平均损失曲线 | [Fig 2，PDF 第 7 页](experiment.md) | 只有图，定性 | 只作机制佐证 |
| `[作者]` 与 Admix-TI-DIM 叠加后进一步提升 | Admix-TI-DIM 74.3 → Ens-Admix-TI-DIM 95.5 → SVRE-Admix-TI-DIM 97.9（3 个对抗训练模型平均） | [表 4，PDF 第 11 页](appendix.md) | 1 位小数，是否 5 次平均未说明 | `[我的]` Admix-TI-DIM 是单模型 Inc-v3，Ens/SVRE-Admix 是 4 模型集成，三者算力不同；未报 ε/T/M 等超参 |

## 局限

- `[作者]` 全文无 Limitations 节；结论只重申 SVRE 考虑多模型梯度方差、黑盒显著优于 Ens、白盒大致持平，并呼吁对集成攻击做更多设计。→ [§5 Conclusion，PDF 第 8 页](conclusion.md)
- `[我的]` **算力未对齐**：主表 1–4 的 SVRE 每个外层迭代需 2M+K 次模型梯度（M=16、K=4 时 36 vs Ens 的 4），约 9 倍；只有 Fig 5 的 MI-FGSM 做了同总梯度次数对照，且只计梯度次数，不含 FLOPs、耗时与前向开销。
- `[我的]` **种子与方差**：只有 SVRE 做 5 个种子平均，Ens 列全是 0.1 的整数倍（单次）；全文无标准差、方差或置信区间，表 4 数值 1 位小数，是否 5 次平均未说明。
- `[我的]` **机制没有被直接测量**：全文没有测 SVRE 的梯度方差是否真的比 Ens 小，也没有测「方差降低→迁移提升」的因果链；Fig 1 只是单张图、7 个模型 sign 梯度余弦相似度热力图（色条 −0.0050 至 0.0150），无跨图平均。
- `[我的]` **无偏性条件与算法/实验不一致**：g̃_m 对 (1/K)Σ∇J_k(x̃_m) 无偏需 g^ens_t=(1/K)Σ∇J_k(x^adv_t)，但基线 Ens 用式 (2) logits 集成；算法第 6 行 (1/K)∇J 与式 (3) 的 w_k=1/K 重复；实验未说明 SVRE 用哪个 J。
- `[我的]` **内层每步重算 ∇J_k(x^adv_t)**（M 次），该值对每个模型固定、可缓存为 K 次；原文的 9× 是未缓存计数。
- `[我的]` **代理模型命名不一致**：§4.1 只列 Res-152，表 1/2 用 Res-101，§4.3 写「Res-15」，§4.5 与 Fig 6 题注写 Res-152。
- `[我的]` **表 1 与表 2/3 不可横比**：表 1 是 3 模型留出集成（每个目标不同集合），表 2/3 是 4 模型全体集成。
- `[我的]` **表 4 不是同算力比较**：Admix-TI-DIM 在单模型 Inc-v3 上生成，Ens-Admix 与 SVRE-Admix 在 4 模型集成上生成；表 4 未报超参。
- `[我的]` **图 6 与正文数量不符**：附录 C 说「six randomly selected raw images」，图中只有 4 列（熊猫、蝴蝶、穹顶、棕榈树）。
- `[我的]` **正文笔误**：§4.2 写「DIM」实为 TI-DIM；§4.5 两处写「SI-MI-DIM」实为 SI-TI-DIM，且「as the setting in Section 4.2」应为 4.3；§4.3 写「Res-15」；附录 B 写「Admix-TIM-DIM」实为 Admix-TI-DIM。
- `[我的]` **白盒说法与表 2 不符**：正文说 SVRE「can slightly improve the white-box attack performance in most cases」，但表 2 的 I-FGSM 白盒四列 SVRE 均略低于 Ens。

## 待核

- `[待核]` **代理模型到底是 Res-101 还是 Res-152**：§4.1 列「Resnet-v2-152 (Res-152)」，表 1 题注与表 2 表头写 Res-101，§4.3 写「Res-15」，§4.5 与 Fig 6 题注写 Res-152。
- `[待核]` **SVRE 实验用哪个集成损失 J**：算法 1 输入允许式 (1)/(2)/(3)，实验只说基线 Ens 用 logits 集成。
- `[待核]` **表 1 的 M 取值**：按「M=4×集成模型数」应 M=12（3 模型），原文未逐一列出。
- `[待核]` **SVRE-I-FGSM 的外层动量 μ1**：§4.1 只给 MI-FGSM 的 μ1=1.0；算法第 19 行对所有基攻击都用 μ1。
- `[待核]` **数据集是否筛选**：只写 1000 张 ImageNet-compatible，未写是否要求全部模型分对。
- `[待核]` **5 个种子的具体做法**：种子怎么选、Ens 是否也多次平均、标准差为何不报。
- `[待核]` **表 4 的设置**：是否 5 次平均、M 取值、ε/T/α 是否与表 2 相同。
- `[待核]` **Fig 6 是 4 张还是 6 张**：正文写 six，图中 4 列。
- `[待核]` **TIM / TI-DIM / SI-TI-DIM 与 SVRE 结合时**，内外层是否共享同一次随机变换（原文只说「same technique」）。
- `[待核]` **ASR 定义**：未写是「预测为非真实类」还是「预测为指定类」；非目标攻击按惯例是前者。

## 覆盖

本文 9 节、2 个嵌入图（Fig 1 热力图、Fig 6 示例图），覆盖 第 1–11 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Acknowledge](acknowledge.md)（第 8 页）、[Conclusion](conclusion.md)（第 8 页）、[Reference](reference.md)（第 9 页）、[Appendix](appendix.md)（第 11 页）。
图表：[assets/index.md](assets/index.md)（2 个文件）。
