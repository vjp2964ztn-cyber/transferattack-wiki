---
type: Digest
title: 速览：Structure Invariant Transformation for better Adversarial Transferability
description: SIA 把图像切成 3×3 块、每块独立抽一种变换（10 种池），用 N=20 张变换图的平均梯度走 MI 更新；主张在 ImageNet 1000 张、ε=16、T=10 下单代理黑盒比最强基线平均高 14.3%，但主结果只在矢量柱状图里、无附录，且与 SSA 同为 N=20 才是唯一同预算对照。
status: draft
coverage: full
paper_title: Structure Invariant Transformation for better Adversarial Transferability
generated:
  by: human:vjp2964ztn-cyber
  at: 2026-12-07T15:22:49+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-05T00:00:00+08:00
---

# 速览：Structure Invariant Transformation for better Adversarial Transferability

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 验证集 1000 张（1000 类各一张）、ε=16（**正文未写 /255**）、T=10、α=1.6、μ=1、**单一代理 ResNet-18** 的设定下，SIA 把图像随机切成 s×s=3×3 块、每块从 10 种变换里独立抽一种（SIT），每步在 N=20 张 SIT 图上算平均梯度再走 MI 更新，**单模型攻击时比最强基线平均高 14.3%、每个模型至少高 2.8%**（图 3），集成模型设定下八个模型全部 ≥88.3%、超次优 6.5%（图 6）。`[作者]` 主张收益来自「变换图越多样、迁移性越好」，SIT 在不破坏图像结构的前提下把多样性拉满。`[我的]` 机制上它就是 **N=20 次采样平均的集成**，"structure invariant" 只说明多样性怎么造，不构成一种不变性机制；它与 SSA 的 N 同为 20（BP=200），这是全篇**唯一同预算对照**，对 DIM（N=1，BP=10）的 14.3% 里混着 20 倍梯度查询量。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | **单一代理**：全部实验用 ResNet-18 生成；无跨代理验证 | [§4.1–4.6，PDF 第 5–8 页](experiment.md) |
| 评测模型 | 8 个：ResNet-18（白盒）、ResNet-101、ResNeXt-50、DenseNet-121、MobileNet、ViT、Swin | [§4.1，PDF 第 5 页](experiment.md) |
| 防御模型 | 9 个：Inc-v3ens、HGD、R&P、NIPS-r3、FD、JPEG、Bit-Red、RS（certified）、NRP | [§4.1，PDF 第 5 页](experiment.md) |
| 数据集 | ImageNet ILSVRC 2012 验证集，随机抽 1000 张、1000 类各一张，且被所采用模型全部分对 | [§4.1，PDF 第 5 页](experiment.md) |
| ε / T / α / μ | ε=16（**未写 /255**）、T=10、α=ε/T=1.6、μ=1 | [§4.1，PDF 第 5 页](experiment.md) |
| SIA 超参 | 分块数 s=3（即 9 块）、每次迭代的变换图数 N=20；变换池 10 种（VShift/HShift/VFlip/HFlip/Rotate/Scale/Add Noise/Resize/DCT/Dropout） | [§4.1，PDF 第 5 页](experiment.md)；[表 2，PDF 第 4 页](method.md) |
| 基线 | 输入变换类 5 个：DIM（p=0.5）、TIM（7×7 高斯核）、DEM（resize 比 [1.14,1.27,1.4,1.53,1.66]）、Admix（3 张异类图、强度 0.2、5 个缩放副本）、SSA（turning factor 0.5、标准差 ε），全部嵌在 MI-FGSM 里；另与 SGM、LinBP 组合 | [§4.1，PDF 第 5 页](experiment.md) |
| 无变换对照 | **有，但只在图里**：图 9 同时画了 MI-FGSM（无变换）、SIAr（对整图重复 s×s 次变换）与 SIA | [§4.6 与图 9，PDF 第 8 页](experiment.md) |
| 计算预算是否对齐 | 按 `BP = T × N`（[评测协议](../../../thoughts/evaluation-protocol.md)）：SIA=10×20=**200**、SSA=**200**、Admix=10×15=**150**、SIM=10×5=50、DIM=**10**、TIM=**10**。**只有对 SSA 是同预算**；对 DIM 的领先含 20 倍算力 | [§3.1，PDF 第 3 页](method.md)；[Algorithm 1，PDF 第 4 页](method.md) |

## 方法

- `[作者]` **先把「多样性」立成可测假设**：用 LPIPS（SqueezeNet 特征逐层 L2 均值）量原图与变换图的语义距离，发现迁移性越强的基线 LPIPS 越大（表 1），据此写死 Assumption 1——「不破坏语义的前提下，变换图越多样，迁移性越好」。→ [§3.1 式 (1) 与表 1，PDF 第 3 页](method.md)
- `[作者]` **多样性靠「局部化」而不是「换更强的变换」**：以 scale 为例，整图缩放只均匀改所有像素的强度，多样性有限；改成把图随机切成 s×s 块、每块用不同缩放因子，视觉上差别大得多。→ [§3.2 与图 2，PDF 第 4 页](method.md)
- `[作者]` **用「结构」解释为什么人还认得**：Definition 1 把图像结构定义为各块中心（锚点）之间的相对关系；块级变换只改块的尺寸与内容，不改锚点相对位置，所以结构保住、语义保住。→ [Definition 1，PDF 第 4 页](method.md)
- `[作者]` **变换池是 10 种现成操作的混合，并加了防丢信息的约束**：例如旋转只允许 180°，以免插值丢像素。→ [§3.2 与表 2，PDF 第 4 页](method.md)
- `[作者]` **更新规则完全不动，只换梯度估计点**：Algorithm 1 每步先用 SIT 造 N 张图，对 N 个梯度取算术平均，再走 MI 的 ℓ1 归一化动量与 sign 更新。→ [Algorithm 1 式 (2)–(4)，PDF 第 4 页](method.md)
- `[作者]` **划清与 AutoAugment 的界**：目的不同（攻击 vs 训练）、采样方式不同（随机抽 vs 搜策略）、作用范围不同（块级局部 vs 整图串行两步）、多样性程度不同。→ [§3.3，PDF 第 5 页](method.md)
- `[我的]` 按方向 R4 判定归属：变换发生在每次迭代的前向里、且论文主张它改变梯度本身，进 `input-transformation-based` 无争议。但它与 SSA/Admix 是**同一机制的不同多样性来源**——都是「一步采 N 张、平均梯度」，差别只在「这 N 张怎么造出来」。所以 SIA 相对它们的增益必须靠同 N 对照才说得清，而 SIA 恰好与 SSA 同为 N=20，这一格是干净的。→ [Algorithm 1，PDF 第 4 页](method.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 单模型攻击全面最优 | 八个模型上 SIA 均高于最强基线，**平均高 14.3%**，**每个模型至少高 2.8%**；白盒 ASR 全部 100.0% 或接近 | [图 3，PDF 第 5 页](experiment.md)；[§4.2，PDF 第 6 页](experiment.md) | 单次，未报种子数 | `[我的]` 14.3% 是对 **N=1 的 DIM/TIM（BP=10）** 算的，含 20 倍算力；对 N=20 的 SSA 只报「至少 +2.8%」。**逐格数字只在柱状图里，PDF 文本层读不出** |
| `[作者]` 与模型特定方法组合后仍领先 | 集成到 SGM 平均 **+3.3%**、集成到 LinBP 平均 **+3.6%** | [图 4–5，PDF 第 6 页](experiment.md)；[§4.3，PDF 第 6 页](experiment.md) | 单次，未报种子数 | 只在 ResNet-18 上生成；「平均」跨哪几个模型未在正文写死 |
| `[作者]` 集成模型设定下跨架构迁移 | 八个模型**全部 ≥88.3%**，超次优 **+6.5%**；ViT **94.9%**、Swin **99.3%** | [图 6，PDF 第 7 页](experiment.md)；[§4.4，PDF 第 7 页](experiment.md) | 单次，未报种子数 | CNN 系代理 → Transformer 目标、以及反向；同 N=20 对 SSA 才可比，对 DIM 不可比 |
| `[作者]` 防御模型上同样最强 | RS 上 **78.2%**，其余八个防御 **≥89.9%**（含 NRP） | [图 7，PDF 第 7 页](experiment.md)；[§4.5，PDF 第 7 页](experiment.md) | 单次，未报种子数 | **未报任何防御模型的 clean accuracy**，按领域 R2.1 不能把 ASR 变化单独归给攻击 |
| `[作者]` 每一种变换都有用 | 去掉任一变换：SIA 92.1 → 88.3（−Rotate）~90.7（−Dropout），全部低于 92.1 | [表 3，PDF 第 8 页](experiment.md) | 单次，平均跨 7 个模型 | 同 s=3、N=20，唯一变量是变换池；但降幅 1.4~3.8 点，未报种子，判不了稳 |
| `[作者]` 两种变换组合比单种更好 | 单一变换（对角）**67.3~90.2**，任意两种组合普遍更高 | [图 8，PDF 第 8 页](experiment.md) | 单次，**数值只在热图里** | `[我的]` 对角最高是 HFlip **90.2**，而全 10 种的 SIA 是 **92.1**，差 **1.9 点**——「10 种混合」的净贡献落在噪声带内（[sample-size-noise](../../../thoughts/notes/sample-size-noise.md)） |
| `[作者]` 块级施加优于整图重复施加 | SIAr（对整图重复 s×s 次变换）> MI-FGSM，SIA > SIAr | [图 9，PDF 第 8 页](experiment.md) | 单次，**数值只在柱状图里** | `[待核]` SIAr 的 N 未写；若 SIAr 只做 9 次而 SIA 做 20 次，「块级更优」与「样本更多更优」混在一起 |
| `[作者]` 块数与 N 存在饱和点 | s 越大越好（图 10）；N 从 1 到 30，N≤20 时单调升，N>20 只增成本，故取 N=20 | [图 10–11，PDF 第 9 页](experiment.md)；[§4.6，PDF 第 9 页](experiment.md) | 单次，**数值只在图里** | 与主表同设定，但正文未给 s 的候选集与具体数值 |

## 局限

- `[作者]` 全文没有「局限」一节，结论只写「SIA 明显更好，开辟了块级变换的新方向」。这是本篇在自省上的空缺。→ [§5，PDF 第 9 页](conclusion.md)
- `[我的]` **主结果全部只存在于矢量柱状图**（图 3–7、9–11），PDF 文本层里读不到任何一格数字。所有「平均高 14.3%」「至少 2.8%」「≥88.3%」「78.2%」都是作者对图的读数，本库无法逐格复核。这不是排版问题——它使这篇的核心证据从「表」降级成「图」。→ [图 3–7，PDF 第 5–7 页](experiment.md)
- `[我的]` **14.3% 这个招牌数字的比较对象算力不对等**：DIM、TIM 每次迭代只做 1 次前向，SIA 做 20 次，按 R2.1 这是 20 倍梯度查询量换来的。同预算可比的是 SSA（同为 N=20），而正文对 SSA 只给「至少 +2.8%」这种下界式表述。→ [§3.1，PDF 第 3 页](method.md)；[§4.2，PDF 第 6 页](experiment.md)
- `[我的]` **机制是集成，名字说的是不变性**：SIA 的增益路径是「一步采 20 张 → 平均梯度 → 降方差」，与 SSA/Admix 同构；"structure invariant" 描述的是**变换怎么造**（保住锚点相对关系），不是「模型对某种变换不变」这一可测性质。按方向 R5.1，不能把「多采样平均」的效果写成「结构不变性」的效果。→ [Algorithm 1，PDF 第 4 页](method.md)；[Definition 1，PDF 第 4 页](method.md)
- `[我的]` **LPIPS 假设的验证漏了自己**：表 1 只量了 TIM/DIM/SIM/SSA/Admix 五个前作的 LPIPS 与迁移性（5 个点、单调），**SIA 自己的 LPIPS 从未报出**。也就是说「越多样越好」是用别人的方法证的，自己有没有更「多样」全靠图 1 的肉眼对比。→ [表 1，PDF 第 3 页](method.md)；[图 1，PDF 第 1 页](introduction.md)
- `[我的]` **「10 种变换」的净贡献很薄**：图 8 对角显示只用 HFlip 一种就到 90.2，全 10 种混合的 SIA 是 92.1，差 1.9 点；而表 3 去掉任一种只掉 1.4~3.8 点。合起来看，真正的增益来自**分块 + N=20**，而不是「变换池够大」。→ [图 8 与表 3，PDF 第 8 页](experiment.md)
- `[我的]` **单一代理**：全部结果由 ResNet-18 生成。方向 R2.2 要求换代理验证，否则「跨架构」结论仍可能是 ResNet-18 的特性——尤其它把 ViT/Swin 的迁移率推到 94.9%/99.3%，这个幅度更需要换代理确认。→ [§4.1–4.6，PDF 第 5–8 页](experiment.md)
- `[我的]` **单次运行、未报种子数**：SIT 有两层随机（切块 + 每块抽变换），再叠 N=20 的采样，方差来源比 DIM 多得多。1000 张把抽样区间压到约 ±3 点，但采样方差完全没报，表 3 里 1.4 点的降幅、图 8 里 1.9 点的差都判不了稳。→ [表 3，PDF 第 8 页](experiment.md)；[sample-size-noise](../../../thoughts/notes/sample-size-noise.md)
- `[我的]` **防御侧未报 clean accuracy**，按领域 R2.1 不能把 ASR 变化单独归因；RS 是 certified 类，其 ASR 尤其依赖干净精度。→ [图 7，PDF 第 7 页](experiment.md)
- `[我的]` **变换参数不可核对**：表 2 只给了 10 个变换的名字与示意图，具体幅度、采样概率、Scale 的范围、Add Noise 的 σ 都指向「Appendix A」，而**本 PDF 没有附录**。方法一节因此不可复现到参数级。→ [表 2，PDF 第 4 页](method.md)

## 待核

- `[待核]` **本 PDF 没有附录**。正文两处指向 Appendix A（表 2 的 10 种变换细节、图 1 的变换示例），页 10–13 全是参考文献，这四项都无法在归档文件内核对。引用「变换参数如下」时必须注明出处不在本 PDF 内。
- `[待核]` **图 3–7、9–11 的数值不在文本层**，只能作趋势引用。所有具体百分比均为作者据图读数，本库不代填。
- `[待核]` **ε 的分母未写**：§4.1 只写 `ε = 16`、`α = ε/T = 1.6`，未出现 `/255`。本库不代填，引用时写「ε=16（未标 /255）」。
- `[待核]` **种子数与重复次数全篇未报**，包括表 1、表 3 与全部图。
- `[待核]` **SIAr 的 N 未说明**：正文只说「对整图随机施加变换 s×s 次」，未写它一共造多少张图；若为 9 张则与 SIA 的 20 张不同预算，图 9 的对照即不干净。
- `[待核]` **表 1 表头与图注顺序不一致**：表头是「TIM DIM SIM SSA Admix」，图注写「TIM, DIM, SIM, Admix, SSA」。按数值单调性（83.6 应属最强基线 Admix）判断末列是 Admix，但顺序矛盾未在正文说明。
- `[待核]` **表 3 有拼写错误**：表头写作 `-Sclae`（应为 `-Scale`）。按位置对应 Scale 列，不影响读数，但说明该表未经校对。
- `[待核]` **图 10 的 s 候选集未写**：只画了曲线，正文未说测了哪些 s 值，也未给最优 s 之外的数字。
- `[待核]` **会议与年份**：PDF 第 1 页页脚有水印「This ICCV paper is the Open Access version, provided by the Computer Vision Foundation」，页码 4607–4619，故属 **ICCV** 论文集版；但文件内未标具体年份，本次投喂未核对正式版。→ [PDF 第 1 页](paper.pdf#page=1)
- `[待核]` **摘要与正文的方法名不一致**：摘要写「a novel input transformation based attack, called Structure Invariant Transformation (SIA)」，把变换名当成了攻击名；正文（§3.2、§5）把变换记为 SIT、把攻击记为 SIA。本库按正文口径使用 SIT / SIA，引用摘要原句时须注明这处笔误。→ [Abstract，PDF 第 1 页](abstract.md)；[§3.2，PDF 第 4 页](method.md)
- `[待核]` **代码仓库未访问**：`https://github.com/xiaosen-wang/SIT` 本次投喂未打开，实现是否与 Algorithm 1 一致未核。

## 覆盖

本文 7 节、21 张图表，覆盖第 1–13 页（含参考文献第 9–13 页，无附录）。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 9 页）、[Reference](reference.md)（第 9 页）。
图表：[assets/index.md](assets/index.md)（21 个文件）。
