---
type: Digest
title: 速览：Enhancing Adversarial Transferability via Component-Wise Transformation
description: CWT 把图像切成 2×2 块，逐块做先缩后放的双线性插值与选择性旋转；主张在 ImageNet 1000 张、T=10、N=20、ε=16/255 下平均 ASR 84.5% 高于 BSR 81.1%，但均值领先落在 ±3 点噪声带内。
status: draft
coverage: full
paper_title: Enhancing Adversarial Transferability via Component-Wise Transformation
generated:
  by: workbuddy/agent
  at: 2026-12-06T14:06:03+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-04T00:00:00+08:00
---

# 速览：Enhancing Adversarial Transferability via Component-Wise Transformation

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 验证集 1000 张（1000 类各 1 张）、ε=16/255、T=10、N=20、步长 α=ε/T、MI-FGSM 框架、untargeted、单代理的设定下，CWT 在四个 CNN 代理上的 8 模型平均 ASR 为 84.5 / 84.8 / 81.1 / 84.8%（RN-18 / RN-101 / RX-50 / DN-121），最强基线 BSR 为 81.1 / 81.4 / 77.9 / 82.5%，即 **+3.4 / +3.4 / +3.2 / +2.3 点**。`[作者]` 结论称"consistently achieves state-of-the-art performance, with the highest mean ASR and lowest standard deviation"（§4.2，PDF 第 6 页）。`[我的]` 这四个平均领先全部落在或贴着 1000 张单次 ASR 的 ±3 点 95% 抽样区间（[sample-size-noise](../../../thoughts/notes/sample-size-noise.md)），按本库口径**不能当作"方法有效"的证据**；出界的部分是另外两处：标准差系统性更低（14.3/8.3/11.2/14.0 对 BSR 16.7/10.9/14.1/15.3），以及在 Transformer 受害模型上的逐格领先（RN-18 代理：ViT-B 55.9 vs 49.1 = +6.8，PiT-B 68.8 vs 62.3 = +6.5）。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | ImageNet 单模型，四个 CNN 代理：RN-18、RN-101、RX-50、DN-121（表 1）；四个 Transformer 代理：ViT-B、PiT-B、ViF-S、Swin-T（表 2） | [§4.1，PDF 第 5 页](experiment.md)；[表 1，PDF 第 6 页](experiment.md)；[表 2，PDF 第 7 页](experiment.md) |
| 受害模型集 | 8 个同集模型（4 CNN + 4 Transformer），表 1/2 的 8 列即全部受害模型，代理自身那一格标 `*` 为白盒；防御侧另有 AT / HGD / RS / Diffure 四类（表 3–6）与对抗训练集成 + NRP（表 A1–A3） | [§4.1，PDF 第 5 页](experiment.md)；[表 3–6，PDF 第 7 页](experiment.md)；[表 A1–A3，PDF 第 13–14 页](appendix.md) |
| 数据集 | ImageNet 验证集 1000 张，1000 类各 1 张，且全部能被模型正确分类；`[待核]` 未说明是否为 NIPS 2017 那 1000 张（仅引 TransferAttack 仓库脚注 1） | [§4.1，PDF 第 5 页](experiment.md) |
| ε / 迭代次数 T / 步长 α | ε=16/255；**T=10**（原文 §4.1 把迭代次数称作「训练轮次」，用词见 [Experiment](experiment.md) 的原文块；算法 1 用 `T`）；α=ε/T=ε/10；batchsize=8；动量衰减 μ=1；ℓ∞、untargeted、交叉熵损失 | [§4.1，PDF 第 5 页](experiment.md)；[算法 1 第 1 步，PDF 第 5 页](method.md) |
| 基线 | 全部集成进 MI-FGSM，参数照各自原文：scale 类 DIM、SIM；mixed image 类 Admix、US-MM；block 类 MaskBlock、BSR | [§4.1，PDF 第 5 页](experiment.md) |
| 变换种类 | 逐块双线性插值（先 pre-interpolation 缩小、再 block-wise scaling 放大，两次用同一个随机因子 s）＋选择性旋转（绕块中心旋转、零填充补边）＋裁回原块尺寸；不做 shuffle | [§3.3 第 1–6 步，式 (4)–(10)，PDF 第 4 页](method.md)；[§3.4，PDF 第 5 页](method.md) |
| 采样分布 | 分块固定 n×n=2×2（无随机）；缩放因子 s∼Uniform[smin=1.0, smax=1.3] 逐块独立采样；旋转角 r∼Uniform(−26°, 26°)；被旋转的块从 N=4 个块里随机选 k=2 个 | [式 (4)(9)，PDF 第 4 页](method.md)；[§4.1，PDF 第 5 页](experiment.md) |
| 变换次数 N | 每次迭代 20 个变换副本，对 20 个副本的梯度取算术平均（式 11）；N 固定不随迭代变化 | [式 (11)，PDF 第 4 页](method.md)；[§4.1，PDF 第 5 页](experiment.md)；[§4.5 图 4(e)，PDF 第 8 页](experiment.md) |
| 无变换对照 | **未报告**。表 1/2 里没有"关闭变换的纯 MI-FGSM"行；图 5 的 with/without pre-interpolation 是去掉 CWT 内部一步的消融，不是无变换基线 | [表 1，PDF 第 6 页](experiment.md)；[图 5，PDF 第 8 页](experiment.md) |
| 计算预算是否对齐 | 按本库 `BP = T × N` 口径：CWT = 10×20 = **200**；BSR 同为 N=20 → **200**，**与最强基线对齐**（原文 §4.5 明说"to maintain consistency with the BSR baseline ... we set N = 20"）。但 DIM、SIM、Admix、US-MM、MaskBlock 不设 N（按 N=1 计）→ **BP=10**，对它们有 20 倍梯度查询差，那些 +17 点以上的差距按方向 R2.1 属算力不对等，只能作参考 | [§4.1，PDF 第 5 页](experiment.md)；[§4.5，PDF 第 8 页](experiment.md)；[评测协议](../../../thoughts/evaluation-protocol.md) |

## 方法

- `[作者]` **分块 + 先缩后放的双线性插值**：把图像切成 n×n 个不重叠块 B_{i,j}，每块按随机因子 s_{i,j}∼Uniform[1.0, 1.3] 先用插值缩到 ⌊H/s⌋×⌊W/s⌋，再用同一个 s 放大到 ⌊H·s⌋×⌊W·s⌋，最后裁回原尺寸。作者的动机是"缩"把注意力分散、"放"把注意力重新集中到物体的另一块区域，两步合起来改变注意力分布而不是单纯丢信息。→ [§3.3 第 2–3、5 步，式 (5)–(8)，PDF 第 4 页](method.md)
- `[作者]` **选择性旋转而非对所有块旋转**：只从 N 个块里随机抽 k 个旋转，角度 r∼Uniform(−26°, 26°)，零填充补边。旋转全部块会引入大量 padding 造成信息损失，所以限制数量；消融显示 k 增大反而降 ASR（图 4(d)）。→ [§3.3 第 4 步，式 (9)，PDF 第 4 页](method.md)；[§4.5，PDF 第 8 页](experiment.md)
- `[作者]` **N 副本梯度平均**：¯g = (1/N)·Σ∇J(T(x^adv, n, N, smax, k, r), y; θ)，只改梯度估计点的平均，不动 MI-FGSM 的动量与符号更新（算法 1 第 3–7 步）。→ [式 (11)，PDF 第 4 页](method.md)；[算法 1，PDF 第 5 页](method.md)
- `[作者]` **与 DIM、BSR 的区分**：相对 DIM，CWT 是随机放大＋pre-interpolation 且作用在块而非整图；相对 BSR，CWT 去掉 shuffle，主要靠块内插值改结构，旋转只做选择性的一部分。→ [§3.4，PDF 第 5 页](method.md)
- `[作者]` **动机来自 Grad-CAM 观察**：即使分类结果相同，不同模型（RN-18 看蛇腹、Swin 看头尾）的注意力分布差异很大；DIM/SIM/Admix/MaskBlock/US-MM 生成的变换图几乎没改变注意力，BSR 则把注意力推到物体之外的无关区域。→ [§3.2，图 2–3，PDF 第 2–3 页](method.md)
- `[我的]` 按方向 R4 判断归属：变换发生在**每次迭代的前向里**，且论文明确声称它改变注意力分布/梯度方向（§3.2–3.3），不引入新损失项、不改更新规则，符合 `input-transformation-based` 的判据；它改的是"变换的形状"（块内插值＋选择性旋转），不是"变换的采样策略"，与 PIA 的多自由度顶点采样属同一族的不同方向。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` CNN 代理主表 SOTA（平均 ASR 最高、标准差最低） | 8 模型 Mean：RN-18 代理 CWT 84.5（Std 14.3）vs BSR 81.1（16.7）；RN-101 84.8（8.3）vs 81.4（10.9）；RX-50 81.1（11.2）vs 77.9（14.1）；DN-121 84.8（14.0）vs 82.5（15.3） | [表 1，PDF 第 6 页](experiment.md) | 单次，未报种子数 | 同 T=10、同 N=20、同 MI 框架、同 8 个受害模型；**Mean 列含代理自身的白盒格**（如 RN-18 代理的 RN-18 列 = 100*），按领域 R2.3 白盒与黑盒应分开报 |
| `[作者]` Transformer 受害模型上领先最大 | RN-18 代理：ViT-B 55.9 vs BSR 49.1（+6.8）、PiT-B 68.8 vs 62.3（+6.5）、ViF-S 84.1 vs 79.4（+4.7）、Swin-T 83.6 vs 79.2（+4.4） | [表 1，PDF 第 6 页](experiment.md) | 单次，未报种子数 | 同表同一行对照；`[我的]` 这是全篇唯一稳定出 ±3 点噪声带的维度 |
| `[作者]` Transformer 代理主表 SOTA（"across most of experimental settings"） | 8 模型 Mean：ViT-B 代理 CWT 81.9 vs BSR 80.3（+1.6）；PiT-B 90.0 vs 86.0（+4.0）；ViF-S 90.7 vs 89.5（+1.2）；Swin-T 90.6 vs 87.4（+3.2） | [表 2，PDF 第 7 页](experiment.md) | 单次，未报种子数 | 同 T=10、N=20；`[我的]` 四个里三个 ≤+3.2 点在噪声带内；且 ViF-S 代理行有两格 CWT 低于 BSR（RN-18 列 89.1 vs 90.7、ViF-S 列 99.1 vs 99.3），与摘要/结论的"consistently outperforms"不完全一致，§4.3 自己写的是"most of" |
| `[作者]` 防御模型（AT / HGD / RS / Diffure） | AT（表 3）RN-18 列 CWT 41.1 vs BSR 40.3（+0.8）；HGD（表 5）91.2 vs 86.9（+4.3）；RS（表 6）30.9 vs 27.8（+3.1）；Diffure（表 4）RN-18 列 40.5 vs 33.6（+6.9）、RN-101 列 56.7 vs 45.5（+11.2）。正文称 Diffure 下"outperforms BSR by 8.1% in mean ASR" | [表 3–6，PDF 第 7 页](experiment.md)；[§4.4，PDF 第 6 页](experiment.md) | 单次，未报种子数 | 同 T=10、N=20。`[我的]` 表 4 无 Mean 列，8.1 是逐模型差值的算术平均（我按 8 列算得 8.15），不是表里的 Mean 行；AT 一表的 +0.8 点落在噪声内 |
| `[作者]` 对抗训练集成与 NRP 防御 | 表 A1 五个对抗训练模型：Inc-v3ens 84.4 vs BSR 79.3（+5.1）、Inc-v3ens3 82.7 vs 77.0（+5.7）、Inc-v3ens4 81.5 vs 75.2（+6.3）、IncRes-v2ens 76.7 vs 69.4（+7.3）、Res50in 86.0 vs 83.9（+2.1），正文称平均提升 5.3%；表 A2/A3（NRP）称平均提升 >5% | [表 A1–A3，PDF 第 13–14 页](appendix.md)；[§A，PDF 第 12 页](appendix.md) | 单次，未报种子数 | 同 T=10、N=20。5.3 我按五行 Mean 差重算为 (5.1+5.7+6.3+7.3+2.1)/5=5.3，与正文一致；`[作者]` 自己交代这五个模型 clean 精度不到 100%，错分率均 <5%——按领域 R2.1 未报 clean accuracy 时 ASR 变化不能单独归给攻击 |
| `[作者]` 消融：五个超参 + pre-interpolation，均在 RN-101 单代理上做 | n=1→2 显著升、n>2 下降（图 4(a)）；smax>1.4 开始降（4(b)）；r 增到 25° 以上出现波动、取 26°（4(c)）；k 增大在多数模型上降（4(d)）；N 增大单调升、为与 BSR 对齐取 20（4(e)）；pre-interpolation 明显有益（图 5，RN-101 代理 ViT-B 60.0→67.5 的差距最大） | [图 4，PDF 第 8 页](experiment.md)；[图 5，PDF 第 8 页](experiment.md) | 单次，曲线值只在图里 | 同 RN-101 单代理、7 个黑盒受害模型。`[我的]` 图 4/图 5 的数值不在文本层，只能作趋势引用，不能写成精确百分点 |

## 局限

- `[作者]` 只处理"变换怎么做"，不解释为什么注意力分散能提升迁移；结论停在"提供 a novel perspective"，未给统一理论。[§5，PDF 第 8 页](conclusion.md)
- `[作者]` 消融全部在 RN-101 单一代理上做，未验证结论对其它代理是否成立；`[我的]` 这意味着"n=2 最优""smax=1.3 最优""k=2 最优"可能绑在这一个代理上。[§4.5，PDF 第 8 页](experiment.md)
- `[我的]` **平均领先全部落在 ±3 点噪声带内**：对最强基线 BSR 的 8 模型平均领先为 +3.4 / +3.4 / +3.2 / +2.3（四个 CNN 代理）与 +1.6 / +4.0 / +1.2 / +3.2（四个 Transformer 代理）。按 [sample-size-noise](../../../thoughts/notes/sample-size-noise.md) 的算法，1000 张、p 在 0.8 附近时 SE≈1.3 点、95% 区间约 ±2.5 点，这些差值大多与之同量级（论文在 p≈0.6 一带的格子上区间更宽，约 ±3 点）。**不能用它们支撑"方法有效"**。同一份标准要同时用在有利与不利两侧：出界的是标准差更低（这是分布形状，不是单点幅度，抽样噪声解释不了系统性的方差收窄）与 Transformer 受害模型上的逐格领先（+4 至 +9.5 点）。
- `[我的]` **均值领先的幅度被白盒格稀释也说不清**：Mean 列把代理自身的白盒格（≈100%）算进 8 模型平均，而这一格对所有方法都接近 100，既拉高均值也压低方差。我另算 7 个黑盒模型的平均，RN-18 代理 CWT 82.2 vs BSR 78.4（+3.8）、DN-121 代理 82.6 vs 80.0（+2.6），量级与论文的 Mean 差一致，说明结论不依赖这一点，但论文没有说明 Mean 的口径，读者无法自己判断。
- `[我的]` **"consistently SOTA"在表 2 有两格不成立**：ViF-S 代理行 CWT 在 RN-18 列（89.1 vs BSR 90.7）与 ViF-S 列（99.1 vs 99.3）低于 BSR。§4.3 写的是"across most of experimental settings"，摘要与结论写的是"consistently outperforms"，两处口径不一致。
- `[我的]` **算力只在 BSR 那一档对齐**：BP=200 对 BSR 的 200 成立，但表 1/2 里 DIM、SIM、Admix、US-MM、MaskBlock 都是 N=1（BP=10），CWT 对它们有 20 倍梯度查询。§4.2 那句"outperforms other baseline methods by at least 17.4%"正是对这几个低算力基线的差距，不能与对 BSR 的 +3.4 点并列读。
- `[我的]` **缺无变换对照**：全文没有"同一 MI-FGSM、关闭 CWT"的基线行。方向 R2.3 要求这一行才能说清收益来自变换还是来自多算 20 次。图 5 的 with/without pre-interpolation 只拆掉 CWT 内部一步，替代不了这个对照。
- `[我的]` **旋转与插值的"多样性"没有与等量随机变换对照**：BSR 也做分块＋旋转，CWT 声称靠"块内插值＋选择性旋转"更好，但两边的块数、被旋转的块数、角度范围都不同（BSR 旋转全部块），差异里混着超参差异，不是单一变量的比较。

## 待核

- `[待核]` **种子数与重复次数完全未报**。表 1–6、A1–A3 都是单次结果，没有标准差跨运行、没有方差来源。按方向 R2.2，随机 resize/旋转的方差不小，单次实现的增益可能落在噪声内。这是本篇最关键的缺口。
- `[待核]` **数据集是否为 NIPS 2017 那 1000 张未说明**。原文只说"1000 images belonging to 1000 categories from the validation set of ImageNet"并引 TransferAttack 仓库脚注，未写筛选方式（是否每类一张、是否被哪个模型正确分类）。若是随机抽的 1000 张，则 1000 张的抽样区间仍适用；若是固定评测集，抽样误差为零，[sample-size-noise](../../../thoughts/notes/sample-size-noise.md) 的 ±3 点就不适用。这一条直接决定上一条的结论。
- `[已结]` **与 FRO 的跨篇核对已完成，结果比"是否可比"更严重**。FRO（`frontend-response-oriented-input-transformation`，arXiv:2511.17688v2）把 CWT 列为基线；同为 ResNet-18 代理、N=21，它自己的 Table 1 与 Table 3 给出的 **CWT 行互斥**：10 个共有列里 8 列不同（如 Inc-v3 96.2 对 95.2、ViT 62.2 对 58.7），且 **Table 3 的 SID 行逐格等于 Table 1 的 CWT 行**。SIA / DeCoWA / OPS / FRO 四行在两表间逐格相同，说明同源同一次运行，排除"不同实验"解释。FRO 的加粗另有 3/72 与列最大不符，3 处全落在 CWT 上，方向一致。见 [P-0008](../../../thoughts/problems/P-0008-fro-cwt-sid-row-conflict.md)。后果："FRO 比 CWT 高 3.83 点"只对应 FRO 表 1 的 CWT 行；换表 3 的 CWT 行，9 个共有黑箱列上差 **4.82** 点。本篇自身表格也有冲突（[P-0004](../../../thoughts/problems/P-0004-cwt-table-conflicts.md)），两处叠加后 **CWT 在 FRO 设定下的数值没有可信来源，跨篇引用须先定版本**。
- `[待核]` **N 档位与受害模型集仍不完全可比**。CWT 固定 N=20，FRO 报 N=10/17/21/26/37/101，最接近的 N=21 ≠ 20；受害模型集也不同（本篇 8 个：4 CNN + 4 Transformer；FRO 表 1 为 11 个、表 3 为 12 个）。即便表格冲突解决，"FRO 超过 CWT"仍须按同一 N、同一受害模型集重算后才能引用。
- `[待核]` **符号 N 在同一节里指两件不同的事**：§3.3 第 4 步把 N 定义为"块的总数"（`Let N be the total number of blocks`，PDF 第 4 页），式 (11) 与算法 1 又把 N 用作"变换图像总数"。按 n=2，块总数是 4；而副本数 N=20。两者不相等，复现时按哪种读法实现，被旋转块的比例差 5 倍。已登记 [P-0004](../../../thoughts/problems/P-0004-cwt-table-conflicts.md)。
- `[待核]` 表 4 的图注写"The classifier is RN-101"，但表中 8 列是 8 个不同受害模型、且 RN-101 列的值是 56.7 而非白盒的 ~100，所以 RN-101 实际是**代理**。图注用 "classifier" 指代理，与本库"受害模型/代理模型"的用词规范冲突，易被读成白盒结果。已在 [P-0004](../../../thoughts/problems/P-0004-cwt-table-conflicts.md) 登记。
- `[待核]` 表 A2 中 RN-101 代理那一组的 US-MM 行与 RN-18 代理组的 US-MM 行**逐格完全相同**（99.4\* 46.6 51.3 76.2 21.5 29.3 39.5 42.6 50.8 25.5），且 `*` 标在 RN-18 列而不是 RN-101 列，疑为复制粘贴错误。已在 [P-0004](../../../thoughts/problems/P-0004-cwt-table-conflicts.md) 登记，未改原文。
- `[待核]` 原文 §4.1（PDF 第 5 页）把迭代次数称作训练轮次（英文原文用词见 [Experiment](experiment.md) 的 `pdf-extraction` 块），算法 1 用 `T`，两处指同一量。按本库术语表「迭代数」的写法，本页一律写 T=10，引用原文时须注明其用词。这不影响 α=ε/10 的取值，但照抄原词会让读者以为做的是训练轮次。
- `[待核]` 图 4 的 (a)–(e) 五个消融曲线、图 5 的 pre-interpolation 对照，数值都不在 PDF 文本层，只能靠图读数。要引精确百分点需作者提供数据表，或按图目测并标明"图读数"。
- `[待核]` 表 1–6 只报 8 个受害模型，其中 4 个是代理候选、4 个是 Transformer，但**没有任何一个受害模型是跨数据集的**（全部 ImageNet 预训练）。按领域 R2.2 第 2 条，这测不出数据分布的影响。
- `[待核]` RS（表 6）用 ResNet-50 作防御模型、noise level 0.50，但 ResNet-50 不在 8 个受害模型之列，RS 的 ASR 与其它防御表不共享同一目标集，不能直接横比。

## 覆盖

本文 8 节、7 张图表，覆盖 第 1–15 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 2 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 8 页）、[Reference](reference.md)（第 9 页）、[Appendix](appendix.md)（第 12 页）。
图表：[assets/index.md](assets/index.md)（7 个文件）。

PDF 第 1 页页脚印有 `arXiv:2501.11901v2 [cs.CV] 30 Mar 2025`；PDF 元数据的 Title / Author 字段均为空，因此未登记原文 URL，只按 `--file` 归档本地 PDF。
