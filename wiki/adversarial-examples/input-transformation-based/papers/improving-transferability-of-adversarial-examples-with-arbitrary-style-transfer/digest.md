---
type: Digest
title: 速览：Improving the Transferability of Adversarial Examples with Arbitrary Style Transfer
description: STM 在每次迭代用风格迁移网络生成 N=20 张跨域风格化图、按 γ=0.5 与干净原图混合并加噪，平均梯度后走 MI-FGSM；表 2 集成均值 90.30% 对 S2IM 85.38%，但各基线同用 T=10 而每步梯度样本数不同（算力未对齐），无无变换基线、无种子数与方差，表 4 正文与表数矛盾。
status: draft
coverage: partial
paper_title: Improving the Transferability of Adversarial Examples with Arbitrary Style Transfer
generated:
  by: workbuddy/agent
  at: 2026-12-16T11:07:11+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-14T00:00:00+08:00
---

# 速览：Improving the Transferability of Adversarial Examples with Arbitrary Style Transfer

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet-compatible 1000 张、ε=16（**原文只写 16，未写 /255**）、T=10、α=1.6、μ=1.0 的设定下，STM 每次迭代用 N=20 张「风格迁移图（z∼N(0,1)）+ 与原图按 γ=0.5 混合 + 随机噪声 r」的图求平均梯度再走 MI-FGSM；`[作者]` 表 2 三模型集成设置下，5 个黑盒模型均值 **90.30% vs S2IM 85.38%（+4.92 点）**，表 1 单代理设置下 4 个代理的 Avg 列比 S2IM 高 **1.37–6.43 点**。`[我的]` 但所有方法都只用 T=10，而每步梯度样本数从 DIM/TIM 的约 1 个到 S2IM/STM 的 20 个不等（STM 每步还需 20 次风格迁移网络生成前向），**算力未对齐**；且没有「关闭变换且不加噪」的基线、无种子数与方差。引用「+4.92 点」只能说「在 T=10、N=20 的 STM 对 N=20 的 S2IM 这一组里」，不能写成同预算或统计显著。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 单代理：Inc-v3、Inc-v4、IncRes-v2、Res-101 轮换；集成：Inc-v3、Inc-v4、IncRes-v2 三个正常训练模型，logit 输出等权融合（各 1/3） | [§4.1、§4.3，PDF 第 6–7 页](experiment.md) |
| 评测模型 | 表 1：Inc-v3、Inc-v4、IncRes-v2、Res-101（`*` 为当行代理的白盒格）＋ Inc-v3<sub>ens3</sub>、Inc-v3<sub>ens4</sub>、IncRes-v2<sub>ens</sub>；表 2：Res-101、Res-152 ＋ 三个对抗训练模型；表 4：HGD、R&P、NIPS-r3、Bit-Red、JPEG、ComDefend、RS、NPR（**表里 8 个**，表注与正文写「six」） | [表 1–2、表 4，PDF 第 6–8 页](experiment.md) |
| 数据集 | ImageNet-compatible 1000 张，299×299×3，带 ground-truth 标签与 targeted 标签；**但正文所有表都只报 untargeted** | [§4.1，PDF 第 6 页](experiment.md)；[§3.1，PDF 第 3 页](method.md) |
| ε / 步数 / 步长 | ε=16（原文未写 /255）；T=10；α=ε/T=1.6；μ=1.0；ℓ∞ 约束（§3.1 取 p=∞） | [§4.1，PDF 第 6 页](experiment.md)；[§3.1，PDF 第 3 页](method.md) |
| 基线 | DIM、TIM、SIM、Admix、S2IM，全部与 MI-FGSM 结合；默认参数：DIM p=0.5；TIM k=7；SIM/Admix m1=5、m2=3、η=0.2；S2IM ρ=0.5、σ=16、N=20 | [§4.1，PDF 第 6 页](experiment.md) |
| 变换种类与参数 | 任意风格迁移：x<sub>s</sub> = ST(x<sub>t</sub><sup>adv</sup>, z)，z∼N(0,1)；混合 x̄ = γ·x + (1−γ)·x<sub>s</sub> + r；γ=0.5，β=2.0，N=20；细调 ST：Adam、30 轮、lr=1×10<sup>−4</sup>，1000 张图，4 模型（Inc-v3、Inc-v4、Res-101、Res-152）等权交叉熵平均 | [§3.3 式 (4)–(7)、Algorithm 1，PDF 第 4–5 页](method.md)；[§4.1，PDF 第 6 页](experiment.md) |
| 变换次数 N | 每次迭代固定 N=20（不随迭代变化），每张用独立采样的 z 与 r；`[我的]` 这是「每步 20 次分类器梯度 + 20 次 ST 生成前向」，须与 T 一起计入 | [Algorithm 1，PDF 第 5 页](method.md)；[§4.1，PDF 第 6 页](experiment.md) |
| 预算是否对齐 | **未对齐，原文无时间/FLOPs/查询数也未声明**。`[我的]` 按设置折算每步梯度样本数：DIM 约 1（概率 p 单次变换）、TIM 约 1（单次梯度 + 核卷积）、SIM 5、Admix m1×m2=15、S2IM 20、STM 20（另有 N 次 ST 前向）；全部 T=10 | [§3.1 式 (1)–(3)、Algorithm 1，PDF 第 3–5 页](method.md)；[§4.1，PDF 第 6 页](experiment.md) |

## 方法

- `[作者]` **以风格迁移图作跨域输入变换**：每步对当前对抗样本 x<sub>t</sub><sup>adv</sup> 采 z∼N(0,1) 经风格迁移网络 ST 得风格化图 x<sub>s</sub>；风格预测器 P(·) 被省去，直接用标准分布采样式 (4) 的嵌入采样。→ [§3.3 式 (4)–(5)，PDF 第 5 页](method.md)
- `[作者]` **与干净原图混合再加噪**：x̄ = γ·x + (1−γ)·x<sub>s</sub> + r，γ=0.5；r∼U[−(β·ε)<sup>d</sup>, (β·ε)<sup>d</sup>]、β=2.0。混合锚点是原图 x（不是 x<sub>t</sub><sup>adv</sup>），用来让风格化图保留原语义标签，噪声 r 再增加多样性。→ [§3.3 式 (7) 及后文，PDF 第 5 页](method.md)；[Algorithm 1 第 6 行，PDF 第 5 页](method.md)
- `[作者]` **平均 N 张的梯度后走 MI-FGSM**：g<sub>t+1</sub> = μ·g<sub>t</sub> + ḡ/‖ḡ‖<sub>1</sub>，x<sub>t+1</sub><sup>adv</sup> = Clip<sub>ε</sub>{x<sub>t</sub><sup>adv</sup> + α·sign(g<sub>t+1</sub>)}；ḡ = (1/N)Σ<sub>i</sub> ḡ<sub>i</sub>，ḡ<sub>i</sub> = ∇<sub>x̄</sub>J(x̄, y; θ)。变换只作用在**梯度估计点** x̄ 上，扰动仍累加在 x<sub>t</sub><sup>adv</sup>。→ [Algorithm 1，PDF 第 5 页](method.md)
- `[作者]` **语义保持靠细调 + 混合**：细调损失 L(x)=Σ<sub>i=1</sub><sup>k</sup> w<sub>k</sub>J<sub>k</sub>(ST(x,z), y; θ)（4 个分类器的平均交叉熵），先让风格化图仍被分类器判对；再与 x 混合。表 6 四行（Inc-v3 代理）依次为 49.7→57.8→71.9→90.8（Inc-v4 列）。→ [§3.3 式 (6)，PDF 第 5 页](method.md)；[表 6，PDF 第 8 页](experiment.md)
- `[作者]` **动机是 domain bias / domain generalization 类比**：既有输入变换（DIM、TIM、SIM、Admix、S2IM）都在同一源域内做增广，STM 引入不同风格域的数据来提升迁移。→ [§1，PDF 第 2 页](introduction.md)；[§2.2、§3.2，PDF 第 3–4 页](related-work.md)
- `[我的]` 变换在每步前向内发生且是主要改动，不新增损失项、不改动量与 sign 更新，按方向 R4 归 `input-transformation-based`；代价是每步 N=20 次 ST 生成 + 20 次反传而 T 不变，比较时必须写清 N 与额外生成成本。→ [Algorithm 1，PDF 第 5 页](method.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 单代理设置下 STM 的 ASR 最高 | 以 Inc-v3 为代理：STM 在 Inc-v4/IncRes-v2/Res-101 为 **90.8/90.1/82.4**，S2IM 为 87.5/86.7/77.7，DIM 72.4/66.7/62.8；Avg 列 STM **77.98** vs S2IM 71.55；表 1 四行 Avg 差 +1.37 至 +6.43 点 | [表 1，PDF 第 6 页](experiment.md)；[§4.2，PDF 第 6–7 页](experiment.md) | 单次，未报种子数 | 同为 T=10；Avg 含每行白盒对角格（99–100%）；与 DIM/TIM/SIM/Admix 的 N 不同，与 S2IM 同为 N=20 但 ST 生成未计 |
| `[作者]` 集成设置下五个黑盒模型均值 90.30%，超 S2IM 4.92 点 | STM 94.8/95.6/89.4/89.1/82.6，Avg **90.30**；S2IM 85.38；SIM 79.82、Admix 78.80、DIM 63.08 | [表 2，PDF 第 7 页](experiment.md)；[§4.3，PDF 第 7 页](experiment.md) | 单次，未报种子数 | T=10；STM 与 S2IM 均 N=20，是相对最可比的一组；三模型集成代理（正常训练） |
| `[作者]` 与 DIM/TIM/SIM 组合后仍优于 S2IM 组合 | 表 3 Avg：ST-DIM **83.23** vs S²I-DIM 79.99（+3.24）；ST-TIM **83.56** vs 80.96（+2.60）；ST-SIM **84.37** vs 80.50（+3.87） | [表 3，PDF 第 8 页](experiment.md)；[§4.4，PDF 第 7 页](experiment.md) | 单次，未报种子数 | 组合时各分量的 N 如何叠加未说明；Avg 含白盒列（Inc-v3 99.8–99.9*） |
| `[作者]` 对防御模型有效（正文与表 4 冲突） | **表 4**：STM Avg **82.0**（8 个防御：HGD 80.7、R&P 82.5、NIPS-r3 87.6、Bit-Red 72.1、JPEG 91.5、ComDefend 93.7、RS 70.6、NPR 77.6）；Admix 61.6、S2IM 72.4。**§4.5 正文却写**「六个防御」Admix 66.9、S2IM 77.5、STM 84.7，领先 17.8/7.2 点 | [表 4，PDF 第 8 页](experiment.md)；[§4.5，PDF 第 7 页](experiment.md) | 单次，未报种子数 | 正文与表数不符；全部防御模型未报 clean accuracy，按领域 R2.1 不能把 ASR 变化归给攻击方法 |
| `[作者]` 消融：四个策略叠加单调提升 | 表 6（Inc-v3 代理，**均加噪**）：✗✗✗ 49.7 → ✓✗✗ 57.8 → ✓✓✗ 71.9 → ✓✓✓ 90.8（Inc-v4 列）；同时 IncRes-v2 47.1→90.1、Res-101 61.9→82.4、三个对抗训练模型均单调 | [表 6，PDF 第 8 页](experiment.md)；[§4.6，PDF 第 7 页](experiment.md) | 单次，无方差 | 首行 ✗✗✗ 仍加随机噪声，不是 MI-FGSM；无 N/γ/β 等参数扫描 |
| `[作者]` 语义保持用分类准确率衡量 | 表 5 六个正常模型均值：原图 **91.45%** → 仅风格迁移 30.52% → +细调 50.55% → +混合 81.57%（仍比原图低 9.88 点） | [表 5，PDF 第 8 页](experiment.md)；[§4.6，PDF 第 7 页](experiment.md) | 单次，未报种子数 | 细调集成用 Inc-v3/Inc-v4/Res-101/Res-152，与表 5 的 6 个模型有 4 个重合；81.57% 只说明「比不处理风格图好」，不是语义等价 |

## 局限

- `[作者]` §3.3 自陈：风格化图虽对人保持内容，却改变纹理、颜色、对比度等低层特征，可能让代理模型判错、产生不准的梯度；因此需要细调 ST 并与原图混合。→ [§3.3，PDF 第 5 页](method.md)
- `[我的]` **算力未对齐**：全部方法同为 T=10，但每步梯度样本数 N 从约 1（DIM/TIM）到 20（S2IM/STM，STM 另有 20 次 ST 生成）不等；表 1 相对 DIM 的 +33.5 点（Inc-v4）或表 4 的领先都混着额外查询与生成成本。同 N 的 S2IM 对照只有表 2（+4.92）、表 3（+2.60 至 +3.87）、表 4（+9.6 表值）。→ [§4.1，PDF 第 6 页](experiment.md)
- `[我的]` **无纯无变换基线**：表 6 的 ✗✗✗ 行「Each strategy adds random noise by default」，仍加 r；全文没有 r=0 且无变换的 MI-FGSM 行，无法把收益拆成「风格化 vs 噪声 vs 数量」。→ [表 6，PDF 第 8 页](experiment.md)
- `[我的]` **无种子数、无方差、无重复次数**：§4 只说「performed multiple times and averaged」；表 1 的 Inc-v4 Avg 差 +1.37 点、表 2 Res-101 差 +2.1 点这类小差值无法判稳。→ [§4，PDF 第 6 页](experiment.md)；[表 1–2，PDF 第 6–7 页](experiment.md)
- `[我的]` **表 4 正文与表数矛盾**：正文 66.9/77.5/84.7（六防御），表 4 为 61.6/72.4/82.0（八防御）；引用只能取表值或明确报两者冲突，不能混用。→ [§4.5，PDF 第 7 页](experiment.md)；[表 4，PDF 第 8 页](experiment.md)
- `[我的]` **Avg 列混入白盒**：表 1、表 3 的 Avg 含每个源模型自己的白盒格（99–100%），按领域 R2.3 白盒与黑盒应分列；按表 1 的 24 个纯黑盒格复算 STM 均值 73.25% vs S2IM 68.74%（+4.51），低于 Avg 列差。→ [表 1、表 3，PDF 第 6、8 页](experiment.md)
- `[我的]` **防御模型未报 clean accuracy**：表 4 的 8 个防御与三个对抗训练模型都没有干净精度；按领域 R2.1 不能把 ASR 变化归因于攻击。→ [表 4，PDF 第 8 页](experiment.md)
- `[我的]` **只在同一数据集内迁移**：ImageNet-compatible 1000 张 299×299，代理与受害同源数据集同一规模；按领域 R2.2 测不出数据分布影响，也无跨数据集/分辨率结果。→ [§4.1，PDF 第 6 页](experiment.md)
- `[我的]` **动机只是类比**：domain bias / domain generalization 的说法没有跨域数据或 domain shift 实验支撑；风格迁移图是合成域，不是真实域偏移。→ [§3.2，PDF 第 4 页](method.md)
- `[我的]` **只覆盖 CNN 家族**：表 1–4 的评测模型全为 Inception / ResNet 系列（含其对抗训练版本），无 ViT 等 Transformer；迁移结论不外推到跨架构。→ [表 1–4，PDF 第 6–8 页](experiment.md)
- `[我的]` **targeted 主张无正文证据**：结论称在 non-target 与 targeted 上都优于 SOTA，但全文 6 张表全是 Untargeted attack success rates，PDF 10 页无附录、无 targeted 实验。→ [§5，PDF 第 8 页](conclusion.md)；[表 1–6，PDF 第 6–8 页](experiment.md)

## 待核

- `[待核]` **ε 分母未写**：§4.1 只写 `ϵ = 16`、`α = 1.6`，全文无 `/255`；不得代填为 16/255，引用时写「ε=16（原文未标 /255）」。
- `[待核]` **表 4 与 §4.5 的数值/防御数量**：表注与正文都说 six defense models，表内却列 8 个（HGD、R&P、NIPS-r3、Bit-Red、JPEG、ComDefend、RS、NPR）；正文 66.9/77.5/84.7 与表 4 的 61.6/72.4/82.0 对不上（两组差 17.8/7.2 各自内部自洽）。不能确定是表更新还是正文旧稿；需作者版本或代码。
- `[待核]` **风格迁移网络到底是什么**：§1 说「a new arbitrary style transfer network」、§3.3 说「our proposed arbitrary style transfer network」，但正文只给 P(·) 与式 (4)–(5)，未给网络结构、预训练权重、参数量、训练数据来源；细调只写 Adam、30 轮、lr=1×10⁻⁴、1000 张图，无 batch size、z 的维度。
- `[待核]` **z 的分布表述**：§3.3 写「a standard orthogonal distribution vector」但式 (5) 是 z = N(0,1)；是 standard normal 的笔误还是另有「orthogonal」含义？维度也未说明。
- `[待核]` **噪声 r 的式子**：r∼U[−(β·ε)^d, (β·ε)^d]，d 未定义（疑似图像维数或逐元素）；β=2.0、ε=16 时按字面 βε=32 远超像素范围；x̄ 是否裁剪到 [0,1] 未写。
- `[待核]` **细调数据与评测集是否重合**：细调用「randomly select 1,000 images on the Imagenet-1000 validation dataset」；攻击评测用 ImageNet-compatible 1000 张（同是 ImageNet 的 1000 张），是否同一批/有重叠未说明，可能影响表 5 与迁移结果的独立性。
- `[待核]` **细调集成与代理/评测模型的重叠**：细调用 Inc-v3、Inc-v4、Res-101、Res-152；表 1 单代理的四个源模型中 3 个在这组里，集成代理（Inc-v3、Inc-v4、IncRes-v2）中 2 个在；是否让风格网络偏向这些模型未讨论。
- `[待核]` **「多次运行取平均」的细节**：§4 开头称多次重复取平均，但未给次数、随机种子、方差、置信区间；表 1–6 每格只有单个数。引用只能按「单次报告、未报方差」处理。
- `[待核]` **targeted 结果缺失**：§3.1 定义 targeted、§4.1 说数据集带 target labels、§5 称 targeted 也优于 SOTA，但 10 页 PDF 无任何 targeted 表/图，也无附录；可能只在未归档的补充材料或代码里。
- `[待核]` **式 (6) 的求和下标**：印作 L(x)=Σ<sub>i=1</sub><sup>k</sup> w<sub>k</sub>J<sub>k</sub>(ST(x,z), y; θ)，正文又说「k-th model」「Σ<sub>k</sub> w<sub>k</sub> = 1」，下标 i/k 混乱；意图应是 4 模型等权平均但需核对实现。
- `[待核]` **§4.1 的 DIM/TIM 引用互换**：§4.1 写「DIM [9], TIM [52]」，但参考文献 [9] 是 Dong 等 Translation-invariant attacks（TIM），[52] 是 Xie 等 Input diversity（DIM）；§2.1 的引用顺序则正确。另 [35] 与 [36] 两条参考文献完全同为 Simonyan & Zisserman 2014（重复条目）。
- `[待核]` **模型名 Resnet-v2-101 (Res-101)**：§4.1 写「Resnet-v2-101 (Res-101) [14]」，[14] 是 ResNet（He et al. 2016）；表 5 又有 Res-50、Res-101、Res-152 三个 ResNet，疑为 ResNet-101 的笔误，具体指哪个版本需核对代码。
- `[待核]` **代码未核**：摘要给 https://github.com/Zhijin-Ge/STM；本次投喂未访问，无法确认默认参数（N=20、γ=0.5、β=2.0、细调 30 轮、噪声实现、是否裁剪 x̄）与论文一致。
- `[待核]` **期刊/会议信息**：归档 PDF 为 ACM MM '23（Ottawa, 2023-10-29 至 11-03），DOI 10.1145/3581783.3612070，arXiv:2308.10601v1 [cs.CV] 2023-08-21；本库未访问 ACM 正式版核对与 arXiv 的差异。

## 覆盖

本文 8 节、2 张图表，覆盖 第 1–10 页（含参考文献第 9–10 页，无附录）。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 6 页）、[Acknowledge](acknowledge.md)（第 8 页）、[Conclusion](conclusion.md)（第 8 页）、[Reference](reference.md)（第 9 页）。
图表：[assets/index.md](assets/index.md)（2 个文件）。
