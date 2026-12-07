---
type: Digest
title: 速览：Frequency Domain Model Augmentation for Adversarial Attack
description: SSA 把模型增广搬到频域——对整图 DCT 后加高斯噪声并乘均匀随机掩码再 IDCT，每步取 N=20 个变换图的平均梯度；主张在 ImageNet 1000 张、ε=16、T=10 下集成代理对九个防御平均 95.4%，但该数字来自四模型集成、单代理只有 74.7–86.7，且 §4.3 的差值算式与表 3 对不上。
status: draft
coverage: full
paper_title: Frequency Domain Model Augmentation for Adversarial Attack
generated:
  by: human:vjp2964ztn-cyber
  at: 2026-12-07T15:44:29+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-05T00:00:00+08:00
---

# 速览：Frequency Domain Model Augmentation for Adversarial Attack

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 兼容集 1000 张（299×299）、ε=16（**正文未写 /255**）、T=10、α=1.6、μ=1、**单一代理**（Inc-v3 / Inc-v4 / IncRes-v2 / Res-152 分别作代理）的设定下，SSA 把输入整图做 DCT，在频域加高斯噪声 ξ 并乘均匀随机掩码 M，再 IDCT 回空域，每步取 N=20 张变换图的平均梯度走 I-FGSM 更新（S2I-FGSM），叠加动量后为 S2I-MI-FGSM：六个正常训练模型上的平均迁移率 **88.8%**，比 SI-NI-FGSM 高 7.3、比 FI-MI-FGSM 高 6.3、比 VT-MI-FGSM 高 12.2；九个防御模型上，单代理最好一档 **86.7%**（Res-152 ⇒ S2I-SI-TI-DIM），四模型集成时 **95.4%**。`[作者]` 称这是「在频域做模型增广」，并用一个谱显著图（spectrum saliency map）论证频域变换比空域变换更能造出多样的代理。`[我的]` 机制上它仍是「一步采 N=20 张、平均梯度」，与 SIA/Admix/VT 同构，差别只在**这 20 张怎么造**——用 DCT 后的随机噪声与随机增益；「频域更优」的证据是图 3 左的半对数柱状图与附录 A 的一个形式化命题，而该命题只证明「显著图的表达式变了」，没有证明「变出来的代理更接近受害模型」。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | **单一代理**：Inc-v3、Inc-v4、IncRes-v2、Res-152 分别作代理（表 1–2）；表 3 另用这四者的**等权集成**（各 1/4） | [§4.1，PDF 第 8 页](experiment.md)；[表 3 图注，PDF 第 12 页](experiment.md) |
| 评测模型 | 正常训练 6 个：Inc-v3、Inc-v4、IncRes-v2、Res-50、Res-101、Res-152；防御 9 个：Inc-v3ens3、Inc-v3ens4、IncRes-v2ens、HGD、R&P、NIPS-r3、JPEG、RS、NRP | [§4.1，PDF 第 8–9 页](experiment.md) |
| 数据集 | ImageNet-compatible，1000 张、299×299×3 | [§4.1，PDF 第 8 页](experiment.md) |
| ε / T / α / μ | ε=16（**未写 /255**）、T=10、α=ε/T=1.6、μ=1.0 | [§4.1 Parameter Settings，PDF 第 9 页](experiment.md) |
| SSA 超参 | 谱变换次数 **N=20**、掩码调节因子 **ρ=0.5**、噪声标准差 **σ=ε=16**；DCT/IDCT **作用在整图**，不切块 | [§4.1，PDF 第 9 页](experiment.md)；[§3.3，PDF 第 7 页](method.md) |
| 基线 | 单步类：MI、DI（p=0.5）、TI（k=7）、PI（β=10, γ=16, k_w=3/7）、FI（p_d=0.3/0.1）、SI-NI（m1=5）、VT（β=1.5、采样 20 张）、Admix（m1=5, m2=3, η=0.2）；组合类：TI-DIM、PI-TI-DI、SI-NI-TI-DIM、VT-TI-DIM、FI-TI-DIM、Admix-TI-DIM | [§4.1，PDF 第 9–10 页](experiment.md) |
| 计算预算是否对齐 | 按 `BP = T × N`（[评测协议](../../../thoughts/evaluation-protocol.md)）：SSA=10×20=**200**；**同预算的只有 VT（采样 20 张）与 Admix（m1×(m2+1)=20）**；MI/DI/TI/PI/FI 都是 N=1，即 **10**；SI-NI 的 m1=5 即 **50** | [Algorithm 1，PDF 第 8 页](method.md)；[§4.1，PDF 第 9–10 页](experiment.md) |

## 方法

- `[作者]` **先把「模型差异」搬到频域来看**：不同模型对同一幅图关注的**空间区域**相似（关键物体位置固定），但依赖的**频率成分**不同；用 DCT 把图转到频域后，频谱的排布比空域表示更固定，因此更适合做「模型指纹」。→ [§3.2，PDF 第 6 页](method.md)
- `[作者]` **定义谱显著图 S_φ = ∂J(D_I(D(x)),y;φ) / ∂D(x)**，即损失对频谱的梯度；图 1 显示它随模型而变，作者据此把它当作区分代理的指标。→ [式 (4)，PDF 第 6 页](method.md)；[图 1，PDF 第 2 页](introduction.md)
- `[作者]` **用「加性噪声 + 乘性随机增益」造谱变换**：`T(x) = D_I((D(x)+D(ξ)) ⊙ M)`，其中 ξ~N(0,σ²I)、M 的每个元素 ~U(1−ρ,1+ρ)。作者引用 Lemma 1（可逆矩阵可经一个矩阵变换变成另一个矩阵）说明「两个显著图可以在形式上被拉到一起」。→ [式 (5)(6) 与 Lemma 1，PDF 第 7 页](method.md)
- `[作者]` **不做分块 DCT**：常见的 n×n 分块 DCT/IDCT 对提升迁移性无效（消融见图 4），因此直接在整图上做；代价是慢，附录 C 单列了 DCT/IDCT 的耗时。→ [§3.3，PDF 第 7 页](method.md)；[§4.4 与图 4，PDF 第 13–14 页](experiment.md)
- `[作者]` **更新规则不动，只换梯度估计点**：Algorithm 1 每步对 N=20 张 T(x′_t) 求梯度取平均，再走 I-FGSM 的 sign 更新；与 MI 组合即 S2I-MI-FGSM。→ [Algorithm 1 与式 (7)，PDF 第 8 页](method.md)
- `[我的]` 按方向 R4 判定归属：变换在每次迭代的前向里发生、且论文主张它改变梯度本身，进 `input-transformation-based` 无争议。它同时是「模型增广」谱系的一员（OPS 论文把 model augmentation 追到这条线），但**机制上仍是多采样平均**，与 SIA 的块级变换、Admix 的掺混是同一层的不同多样性来源。→ [§3.3，PDF 第 7 页](method.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 六个正常训练模型上全面最优 | S2I-MI-FGSM 四代理平均 **88.8%**；Inc-v3 代理 86.6、Inc-v4 代理 87.3、IncRes-v2 代理 88.7、Res-152 代理 **92.7**；同表最强基线 FI-MI-FGSM 为 81.7/81.1/78.6/88.6 | [表 1，PDF 第 10 页](experiment.md)；[§4.2，PDF 第 11 页](experiment.md) | 单次，未报种子数 | `[我的]` 对 MI/DI/PI/FI（N=1，BP=10）是 **20 倍算力**；**同预算的是 VT-MI（采样 20 张）**，Inc-v3 代理下 86.6 vs 72.9，+13.7 点，这一格最干净 |
| `[作者]` 与 SI-NI/VT/FI 的差距「仍然很大」 | 88.8 比 SI-NI-FGSM 高 **7.3**、比 VT-MI-FGSM 高 **12.2**、比 FI-MI-FGSM 高 **6.3** | [§4.2，PDF 第 11 页](experiment.md) | 单次 | `[我的]` 三个差值经表 1 复核成立（81.5/76.6/82.5 对 88.8）；但 SI-NI 是 BP=50、VT 是 BP=200、FI 是 BP=10，三个「差距」各在不同预算上，不能并列成一个结论 |
| `[作者]` 单代理攻击九个防御 | Inc-v3 代理：TI-DIM 39.0 → S2I-TI-DIM **74.7**（正文称「约 2 倍」、+35.7）；Res-152 代理：S2I-SI-TI-DIM **86.7** | [表 2，PDF 第 11 页](experiment.md)；[§4.3，PDF 第 12 页](experiment.md) | 单次，未报种子数 | 同 N=20 对 Admix-TI-DIM（Inc-v3 代理 66.1）可比，+8.6 点；对 TI-DIM 的 +35.7 含 20 倍算力 |
| `[作者]` 集成代理攻击九个防御，平均 95.4% | S2I-SI-TI-DIM **95.4**；Admix-TI-DIM 89.8、SI-NI-TI-DIM 83.1、VT-TI-DIM 79.3、FI-TI-DIM 78.3、PI-TI-DI 72.3、TI-DIM 72.6 | [表 3，PDF 第 12 页](experiment.md) | 单次，未报种子数 | `[我的]` **这是摘要里「95.4%」的唯一来源，且是四模型等权集成**；单代理最高只有 86.7（表 2），摘要未区分。对同为 N=20 的 Admix-TI-DIM 是 +5.6 点，干净 |
| `[作者]` 频域变换优于空域变换 | 攻击 Inc-v3 时频域比空域高 **15.0%** | [图 3 左，PDF 第 13 页](experiment.md)；[§4.4，PDF 第 13 页](experiment.md) | 单次，**数值只在柱状图里** | 「空域」指去掉 DCT/IDCT 的同款 T(·)，是干净的单变量对照；但只有 Inc-v3 一个代理给了具体差值，其余三个只画柱 |
| `[作者]` ξ 与 M 各自都有用 | 图 3 右：只用 M、只用 ξ、两者都用，三者递增 | [图 3 右，PDF 第 13 页](experiment.md) | 单次，**数值只在柱状图里** | 三个变体的 N 与 ρ/σ 是否同步固定未在正文写 |
| `[作者]` DCT 分块越大越好，整图最佳 | 块尺寸从 8×8 扫到 299×299，ASR 单调升，299×299 达峰 | [图 4，PDF 第 13–14 页](experiment.md) | 单次，**数值只在柱状图里** | 这是「不切块」的依据；但整图 DCT 的耗时代价只放在附录 C，主文未与基线并列 |
| `[作者]` 攻击把注意力从关键物体移开 | Grad-CAM 对比图 5 | [图 5，PDF 第 14 页](experiment.md) | 定性示例，无统计 | 单张示例，不能当作机制验证 |

## 局限

- `[作者]` 没有独立的「局限」节。结论只陈述「现有防御仍脆弱」。附录 C 承认整图 DCT/IDCT 是耗时操作并做了时间分析，但正文没把它与基线的墙钟时间并列。→ [§5，PDF 第 14 页](conclusion.md)；[附录 C，PDF 第 21 页](appendix.md)
- `[我的]` **摘要的 95.4% 与正文的单代理数字差 9 个点以上**：95.4 来自表 3（四模型集成），而表 2 的单代理最高只有 86.7、Inc-v3 代理只有 74.7。摘要写「attacking nine state-of-the-art defense models with an average success rate of 95.4%」而不提集成，读起来像单代理成绩。→ [Abstract，PDF 第 1 页](abstract.md)；[表 2–3，PDF 第 11–12 页](experiment.md)
- `[我的]` **§4.3 的差值算式与表 3 对不上**：正文写「outperforms SI-NI-TI-DIM, VT-TI-DIM, FI-TI-DIM and Admix-TI-DIM by 23.1%, 12.4%, 16.1%, 17.1% and 5.6%」——四个方法给了**五个**百分比。按表 3 实算应为 12.3 / 16.1 / 17.1 / 5.6，其中 23.1 与引言里的「防御模型 5.6%~23.1%」上界同值，疑为把引言区间混进了这句；12.4 在表 3 里找不到对应项。引用这组差值必须自己重算。→ [§4.3，PDF 第 12 页](experiment.md)；[表 3，PDF 第 12 页](experiment.md)；[§1 贡献 3)，PDF 第 3 页](introduction.md)
- `[我的]` **基线大半是 N=1**：MI/DI/TI/PI/FI 每步只查一次梯度（BP=10），SSA 是 200。按方向 R2.1，表 1 里 S2I-MI 对 FI-MI 的 +6.3 点是 20 倍算力换来的；真正同预算的只有 VT（20）、Admix（20）两栏。→ [表 1，PDF 第 10 页](experiment.md)；[§4.1，PDF 第 9–10 页](experiment.md)
- `[我的]` **「理论上证明」证的只是表达式变了**：附录 A 的命题说谱变换能产生多样的谱显著图，证明方式是把 S′_φ 写成 D′₁D′₂⊙M 并指出它与 S_φ 形式不同。这只说明「显著图确实被改了」，没有说明「改出来的代理更接近受害模型」——而后者才是迁移性提升的关键。作者自己在 §3.3 也承认受害模型的显著图在黑盒下拿不到。→ [附录 A，PDF 第 18 页](appendix.md)；[§3.3，PDF 第 7 页](method.md)
- `[我的]` **σ 与 ε 耦合**：σ 直接取 ε=16，附录 B.1 也只扫到 36。这意味着噪声幅度与扰动预算是同一个量，换 ε 时 σ 是否要跟着换、以及 σ>16 之后下降是噪声过大还是别的原因，都没分开。→ [附录 B.1，PDF 第 19 页](appendix.md)
- `[我的]` **单次运行、未报种子数**：T(·) 每步抽 N=20 组 (ξ, M)，随机源比 DIM 多两层；全文无方差、无重复。表 1 里 86.6 与 87.3 这种 0.7 点的差判不了稳。→ [表 1–3，PDF 第 10–12 页](experiment.md)；[sample-size-noise](../../../thoughts/notes/sample-size-noise.md)
- `[我的]` **防御侧未报 clean accuracy**，按领域 R2.1 不能把 ASR 变化单独归因；RS 是 certified 类，其 ASR 尤其依赖干净精度。→ [表 2–3，PDF 第 11–12 页](experiment.md)
- `[我的]` **「单代理」只有四个同族 Inception/ResNet-v2**，没有跨架构代理（无 ViT/Swin）。这一点在 2022 年可以理解，但与本方向后来 SIA 的八模型评测不可直接比。→ [§4.1，PDF 第 8 页](experiment.md)

## 待核

- `[待核]` **ε 的分母未写**：§4.1 只写 `ϵ = 16`、`α = ϵ/T = 1.6`，全文未出现 `/255`；数据集是 299×299×3 的 ImageNet-compatible 集，本库不代填。
- `[待核]` **种子数与重复次数全篇未报**，包括表 1–3 与全部消融图。
- `[待核]` **图 3、图 4 的数值不在文本层**：只有坐标轴刻度与「15.0%」一处文字差值；块尺寸扫描的峰值、ξ/M 三档的具体 ASR 都读不到。
- `[待核]` **§4.3 差值的口径**：正文五个百分比对应四个方法，与表 3 实算不一致（见「局限」），需以表为准。
- `[待核]` **附录 B 的其余小节未在正文索引**：B.1 是 σ，正文另称 ρ 与 N 的讨论在附录 B；本次只核到 B.1，B.2/B.3 的标题在 PDF 文本层未检出。
- `[待核]` **版本是 arXiv 预印本**：第 1 页左侧竖排有 `arXiv:2207.05382v1 [cs.CV] 12 Jul 2022`，版式为 Springer LNCS（页眉「Y.Long et al.」、章节号无点），符合 ECCV 论文集格式，但文件本身是 v1 预印本，不是正式出版版。引用页码时以本归档 PDF 为准。→ [PDF 第 1 页](paper.pdf#page=1)
- `[待核]` **代码仓库未访问**：`https://github.com/yuyang-long/SSA` 本次投喂未打开，实现是否与 Algorithm 1 一致未核。

## 覆盖

本文 8 节、36 张图表，覆盖第 1–22 页（含参考文献第 15–17 页与附录第 18–22 页）。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 3 页）、[Method](method.md)（第 5 页）、[Experiment](experiment.md)（第 8 页）、[Conclusion](conclusion.md)（第 14 页）、[Reference](reference.md)（第 15 页）、[Appendix](appendix.md)（第 18 页）。
图表：[assets/index.md](assets/index.md)（36 个文件）。
