---
type: Digest
title: 速览：Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
description: FRO 在 ResNet-18 代理块报 88.67%，但表 1 的 CWT 行与表 3 的 SID 行逐格相同、正文「31 个最优格」与加粗的 38 格不符、表 2 标题写 eight 而表体 9 列——三处都指向表格转录问题，引用基线数值前必须交叉核对。
status: draft
coverage: full
paper_title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
generated:
  by: workbuddy/agent
  at: 2026-12-06T14:08:19+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-04T00:00:00+08:00
---

# 速览：Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 1000 张子集、ε=16/255、T=10、每步变换视图数 N=21（论文称隐式集成规模）、MI-FGSM 优化器、untargeted 的设定下，以 ResNet-18 为代理，FRO 在 10 个黑盒受害模型上的平均迁移率为 88.67%，比表 1 中名为 CWT 的那一行（均值 84.84%）高 3.83 点。`[我的]` 这 3.83 点几乎全部来自 5 个 Transformer 受害模型（平均 +6.88 点，逐格 +6.2 到 +8.2），6 个 CNN 上只有 +0.78 点（逐格 −0.1 到 +2.4），量级与 1000 张的抽样波动同阶；换到 ViT-B/16 代理块，FRO 平均 85.89% 反而低于 SID 的 86.68%。`[我的]` 但「最强基线是 CWT」这个身份不可靠：表 1 的 CWT 行与表 3 的 SID 行在 10 个共有列上逐格相同，两表对 CWT 与 SID 的描述互斥，见局限第 2 条。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 5 个源块：ResNet-18、Inception-v3、ViT-B/16、ResNet-101、DenseNet-121 | [§4.1，PDF 第 12 页](experiment.md)；[表 1，PDF 第 15 页](experiment.md) |
| 评测模型 | 6 个 CNN（RN-18、RN-50、ResNeXt-50、DN-121、Inc-v3、Inc-v4）+ 5 个 Transformer（ViT-B/16、PiT、Visformer、Swin、CaiT），共 11 个；代理同时出现在受害集时其白盒结果从黑盒均值中剔除 | [§4.1，PDF 第 12 页](experiment.md)；[表 1 脚注 ∗/†，PDF 第 15 页](experiment.md) |
| 数据集 | ImageNet 验证集 1000 张，每类 1 张（附录 A）；正文只说「an ImageNet subset」，具体规格声明沿用 TransferAttack 的数据集约定 | [Abstract，PDF 第 1 页](abstract.md)；[附录 A，PDF 第 21 页](appendix.md) |
| ε / 迭代数 T / 步长 η | ε=16/255；T=10；η=ε/T=1.6/255；动量 μ=1；batch size B=1；随机种子 42（DiffPure 实验另用 1234） | [§4.1，PDF 第 12 页](experiment.md)；[附录 A，PDF 第 21 页](appendix.md) |
| targeted 与否 | 全部 untargeted，负交叉熵类攻击损失，MI-FGSM 作基础优化器 | [§4.1，PDF 第 12 页](experiment.md)；[§3.5，PDF 第 9 页](method.md) |
| 基线 | SIA、DeCoWA、OPS、CWT、SID，全部并入同一 MI-FGSM 与同一组攻击超参；CWT 用官方实现，其余取 TransferAttack 库（2025 年 3 月版本）未作修改；`torchvision==0.13.1` | [§4.1，PDF 第 12 页](experiment.md)；[附录 A，PDF 第 21 页](appendix.md) |
| 变换种类 | 两个算子串联：Local Scaling Operator（分块拉伸-收缩，沿高、宽两个空间维各做一次）+ Projection Operator（全局相干的透视形变，解 3×3 单应后反向 warp，越界用反射填充） | [§3.4，PDF 第 7–9 页](method.md) |
| 采样分布 | 分块：每块缩放分数 $s_i \sim \mathcal{U}\!\left(\frac{1-r/2}{2},\frac{1+r/2}{2}\right)$，默认 r=1、分段点数 M=2、边界距 db=35、点间最小距 dp=40；透视：倾角 $\alpha\sim\mathcal{U}(-\alpha_{\max},\alpha_{\max})$、轴角 $\theta\sim\mathcal{U}(0,2\pi)$、$\alpha_{\max}=\frac{\pi}{180}A_{\max}$，默认虚拟焦距 fp=1.5、$A_{\max}$=15 | [式 (10)(17)，PDF 第 7–8 页](method.md)；[§4.5 与图 5、图 6，PDF 第 16–17 页](experiment.md) |
| 变换视图数 N | 主表与防御表固定 N=21；N 扫描取 N∈{10,17,21,26,37,101}；消融固定 N=30（参数在此档调好后再用于 N=21 的主表） | [§4.2，PDF 第 12 页](experiment.md)；[§4.5，PDF 第 16 页](experiment.md)；[表 3，PDF 第 22 页](appendix.md) |
| 无变换对照 | **未报告**。表 1、表 3、表 2 的基线全部是变换类方法，没有「同一更新规则、关闭两个算子」的 MI-FGSM（N=1）对照 | [§4.1 基线段，PDF 第 12 页](experiment.md)；[表 1，PDF 第 15 页](experiment.md) |
| 算力口径是否对齐 | 名义对齐：同类方法同 T=10、同 N，故 BP=T×N 相等（N=21 时 BP=210，N=101 时 BP=1010）。`[我的]` 但同 N 不等于同开销：表 5 在 N=101 时 FRO 1.85 s/图、SID 39.52 s/图，差 21 倍，说明各方法的 N 语义不同（CWT 是 2×2 分块副本、SID 是多尺度多位置副本、OPS 是搜索框架 OPS(10,5,4)） | [表 5，PDF 第 24 页](appendix.md)；[§3.7，PDF 第 11–12 页](method.md) |
| 防御实验设定 | 代理固定 Inception-v3，N=21，9 个受防御列：ens3/ens4 对抗训练 Inc-v3、ens2 对抗训练 Inc-ResNet-v2、RS、HGD、NRP(→RN18)、NRP(→ViT)、AT、DiffPure | [§4.4，PDF 第 13 页](experiment.md)；[表 2，PDF 第 16 页](experiment.md) |
| 前端响应诊断设定 | ResNet-18 的 `layer1.0.conv2` 与 ViT-B/16 的 `blocks.0`；每图每方法 21 个变换视图，构造 CNN/ViT 两张 T-FRDM，算一个 Gap 与一个 Corr，在 1000 张上取均值 | [§3.6，PDF 第 10–11 页](method.md)；[附录 A、C，PDF 第 21–22 页](appendix.md)；[表 4，PDF 第 23 页](appendix.md) |

## 方法

只写改变梯度/更新方向的机制：

- `[作者]` **Local Scaling Operator（分块拉伸-收缩）**：在给定空间维上按边界距 $d_b$ 与最小间距 $d_p$ 采样 M 个分段点，把输入切成 M+1 块；每块抽缩放分数 $s_i$ 并归一化为长度比例 $w_i$，目标长度 $\hat l_i=\mathrm{round}(L\cdot w_i)$，经 $\mathrm{Adj}(\cdot)$ 修正为和等于 L 的正整数，再双线性插值回目标长度后拼接。整体图尺寸不变，改的是局部尺度、纹理密度、边界位置与感受野/patch 级内容；高、宽两维各做一次。→ [§3.4.1 式 (7)–(15)，PDF 第 7–8 页](method.md)、[图 2，PDF 第 8 页](method.md)
- `[作者]` **Projection Operator（全局相干透视形变）**：用 4 个归一化角点定义像平面，由共享的倾角 α、轴角 θ、虚拟焦距 $f_p$ 生成目标角点集，再用 DLT 解单应 H，按 $q=H^{-1}q'$ 反向 warp、越界坐标反射填充后双线性采样。因为四个角点由同一组几何参数导出而非各自独立扰动，形变保持全局相干。→ [§3.4.2 式 (16)–(21)，PDF 第 8–9 页](method.md)
- `[作者]` **两算子串联 + 多次采样**：第 t 步对 $x+\delta_t$ 先做分块算子再做投影算子，抽 N 次得变换视图集 $\mathcal{T}_N(x+\delta_t)$；两个算子顺序固定、参数各自独立重抽。→ [§3.4.3 式 (22)–(23)，PDF 第 9 页](method.md)
- `[作者]` **聚合与更新**：对 N 个视图的损失取平均得 $\bar\nabla_t$，按 MI-FGSM 累积动量 $g_t=\mu g_{t-1}+\bar\nabla_t/\|\bar\nabla_t\|_1$，再 $\delta_{t+1}=\mathrm{clip}_{[-\epsilon,\epsilon]}(\delta_t+\eta\cdot\mathrm{sign}(g_t))$。更新规则本身没有改动，改动全部在梯度估计点上。→ [§3.5 式 (24)–(27)，PDF 第 9–10 页](method.md)
- `[作者]` **隐式集成与统一 N 的控制变量设计**：把每个变换视为代理模型前的预处理算子，成员为 $f_s\circ T_i$；拆 $f_s=g_s\circ h_s$ 后成员差异来自 $h_s\circ T_i$，即「变换诱导的前端响应差异」而非模型参数差异。N 同时控制视图数与前端响应成员数，因此横比必须固定 N。→ [§3.2 式 (1)–(4)，PDF 第 5–6 页](method.md)、[§3.7 式 (36)–(38)，PDF 第 11–12 页](method.md)
- `[作者]` **前端响应关系诊断（RSA/T-FRDM）**：对每个视图算响应位移 $\Delta_i^h=h(T_i(x))-h(x)$，按归一化耦合响应距离构造 N×N 的 T-FRDM，再用 $Gap=\mathrm{mean}_{i\neq j}|R_{CNN}-R_{ViT}|$ 与 $Corr=\mathrm{corr}(\mathrm{vec}R_{CNN},\mathrm{vec}R_{ViT})$ 比较两种前端的关系结构。→ [§3.6 式 (29)–(35)，PDF 第 10–11 页](method.md)、[图 3，PDF 第 11 页](method.md)
- `[我的]` 按方向 R4 判断归属：变换在每一次迭代的前向里发生（式 23），论文明确声称它改变梯度估计（式 25 对 N 个视图求平均梯度），两项都成立；论文不引入新损失项、不改动量与裁剪规则，因此归 `input-transformation-based`。前端响应部分是解释框架与诊断指标，没有进入目标函数或更新式。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 五个源块整体优于五个基线，按块内最优格计数「31 个最佳黑盒结果」 | ResNet-18 代理块：FRO 均值 88.67%，CWT 84.84%、OPS 80.58%、SIA 78.53%、DeCoWA 77.97%、SID 77.19%（我按表逐格算，剔除白盒列） | [表 1，PDF 第 15 页](experiment.md)；[§4.3，PDF 第 13 页](experiment.md) | 单次，种子 42，无方差 | 同 T=10、同 N=21、同 5 基线、同 11 受害模型；`[我的]` **「31」与表格自身的加粗不符**。按字体层判定（`CMBX10` 为粗体），表 1 的加粗与「块内逐列最大」在 **55/55 列**上完全吻合（含平局全部加粗），其中 FRO 占 **38 格**（独占 37，另 1 格与 SID 并列于 ViT 代理块的 Inc-v4，同为 86.3）。差的 7 格还原不出：只算独占 37、只算 6 个 CNN 列 20、只算 5 个 Transformer 列 18。可引用的是 38/51（74.5%），不是 31 |
| `[作者]` 增益主要出现在 Transformer 受害模型 | ResNet-18 块逐格差值（相对列内最强基线）：ViT +6.9、PiT +8.2、Visformer +6.2、Swin +6.2、CaiT +6.9；CNN 侧 RN-50 +2.4、RNX-50 +1.1、DN-121 +0.4、Inc-v3 +0.1、Inc-v4 −0.1 | [表 1 ResNet-18 块，PDF 第 15 页](experiment.md) | 单次 | 同块同 N；`[我的]` CNN 侧 5 格中 4 格落在 1000 张的未配对抽样带内（p≈0.95 时半宽 ±1.3，p≈0.80 时 ±2.5） |
| `[作者]` Inception-v3 代理块领先最大 | FRO 均值 83.38%，逐列最强基线均值 78.06%（该块最强单方法为 SIA 78.00%）；ViT 受害列 +12.4（61.0 vs CWT 48.6）、CaiT +11.2（73.2 vs SIA 62.0） | [表 1 Inception-v3 块，PDF 第 15 页](experiment.md) | 单次 | 同 T=10、N=21；`[我的]` 该块 10 列全胜，是全文最硬的一组数字 |
| `[作者]` 换代理后仍稳；深模型不一定更好 | 五块 FRO 均值：RN-18 88.67、Inc-v3 83.38、ViT 85.89、RN-101 87.30、DN-121 89.59 | [表 1，PDF 第 15 页](experiment.md)；[§4.3，PDF 第 13 页](experiment.md) | 单次 | `[我的]` ViT 代理块 FRO 85.89 低于 SID 86.68，逐列 10 格中仅 1 格最好（DN-121 +0.4）；「对代理选择稳健」在 ViT 代理上不成立 |
| `[作者]` 全局黑盒最优覆盖 6/11 受害模型 | FRO 在 RN-50、RNX-50、DN-121、Inc-v3、Inc-v4、Visformer 上持有跨源块全局最优；RN-18 列最优为 SID 99.0（FRO 98.8），PiT 差 0.4、Swin 差 0.2、CaiT 差 5.3 | [表 1，PDF 第 15 页](experiment.md)；[§4.3，PDF 第 13 页](experiment.md) | 单次 | 我逐列复核，6/11 这个数与表一致；但正文「Swin 只低 0.8%」与表算出的 0.2 不符，见待核 |
| `[作者]` 不同 N 尺度下逐档领先 | N=10/17/21/26/37/101 时 FRO 的 11 列黑盒均值 85.25/88.16/89.00/89.68/90.71/92.67，逐列最强基线均值 81.87/85.00/85.59/86.77/87.77/90.75，差值 +3.38/+3.16/+3.41/+2.91/+2.94/+1.92；逐列胜格 9/11、11/11、10/11、9/11、10/11、9/11 | [表 3，PDF 第 22 页](appendix.md)；[图 4，PDF 第 14 页](experiment.md) | 单次，6 档 N 各一次；**432 格已全表核对**（36 行 × 12 列，逐行解析成功，无歧义） | 同源 RN-18、同 T=10；`[我的]` 差值在 N=21 最大、N=101 最小，不是「N 越大优势越大」；表 3 的 12 个受害模型与表 1 的 11 个不同（多 RN-101、VGG-16，少 DN-121），两表均值不可互比；FRO 的 11 个黑箱列里 10 列随 N 严格单调升，只有 Inc-v3 在 N=21 回落 0.4（96.7→96.3→97.0）；表 3 的加粗有 3/72 与列最大不符，且 3 处全部涉及 CWT 行 |
| `[作者]` 防御场景 9 列中 8 列最优，均值 69.0% 对次优 SID 64.92% | ens3 96.2、ens4 93.3、ens2 89.7、HGD 92.3、NRP(→RN18) 81.7、NRP(→ViT) 41.4、AT 43.0、DiffPure 47.6；RS 35.8，比 OPS 的 36.0 低 0.2 | [表 2，PDF 第 16 页](experiment.md)；[§4.4，PDF 第 13 页](experiment.md) | 单次，DiffPure 用种子 1234 | 同代理 Inc-v3、同 N=21；我复核 9 列均值与 8/9 胜格均与论文一致；`[待核]` 9 个受防御列未报 clean accuracy |
| `[作者]` 前端响应关系差距最低 | Gap Mean：FRO 0.0550 < SID 0.1020 < SIA 0.1158 < OPS 0.1263 < CWT 0.1340 < DeCoWA 0.1927；比 SID 低约 46.1%（我复核 (0.1020−0.0550)/0.1020=46.1%） | [表 4，PDF 第 23 页](appendix.md)；[附录 C，PDF 第 21–22 页](appendix.md) | 单次，1000 张均值 | 同批干净图、同 21 视图、同种子；`[我的]` 这是 6 个方法各一个标量的排序，不是机制实验 |
| `[作者]` Corr 接近最高但非最高 | Corr Mean：OPS 0.9280 > CWT 0.9187 > FRO 0.9173 > DeCoWA 0.8703 > SID 0.8559 > SIA 0.8018 | [表 4，PDF 第 23 页](appendix.md) | 单次 | 同上；`[我的]` FRO 在 Corr 上只排第 3，论文自己也承认「close to the highest」 |
| `[作者]` 运行时间最短、显存与其他并行方法相当 | N=101：FRO 1.85 s/图 5660 MB；SIA 2.11 s/5662 MB；CWT 3.08 s/5740 MB；OPS 9.50 s/1892 MB；DeCoWA 24.0 s/2154 MB；SID 39.52 s/1868 MB | [表 5，PDF 第 24 页](appendix.md)；[附录 D，PDF 第 23 页](appendix.md) | 单机单次测量 | 同 T=10、同 N、同 RTX 3090 24 GB；`[待核]` batch、是否含模型加载与数据 IO 未报，跨硬件不可直接比 |

## 局限

- `[作者]` 论文**没有独立的局限节**。§5 Summary 只重述「从隐式集成与前端响应关系重看输入变换攻击」，未写适用边界、失败情形或未做的对照；§3.2 只作了两处自我限定：不主张前端响应本身是迁移性的直接来源，且承认「跨前端响应保持不是迁移性的充分条件」。→ [§3.2，PDF 第 6 页](method.md)、[§5，PDF 第 16 页](conclusion.md)
- `[我的]` **表 1 与表 3 对 CWT、SID 的描述互斥，且表 1 的 CWT 行就是表 3 的 SID 行**。两表同为 ResNet-18 代理、N=21，理应给出同一组数。按 10 个共有列逐行比对（RN-18、RN-50、RNX/RegX-50、Inc-v3、Inc-v4、ViT、PiT、Visformer、Swin、CaiT）：SIA、DeCoWA、OPS、FRO 四行 **10/10 完全相同**，证明两表同源同一次运行；CWT 行 **8/10 不同**（RN-50 93.2 vs 94.2、Inc-v3 96.2 vs 95.2、Inc-v4 96.9 vs 95.6、ViT 62.2 vs 58.7 等）；SID 行 **9/10 不同**，而**表 3 的 SID 行在 10 个共有列上逐格等于表 1 的 CWT 行**。旁证方向一致：表 3 的加粗有 3/72 与列最大不符，3 处全部落在 CWT 上——N=10 的 VGG-16 与 Inc-v3 处，CWT 的 99.2/94.4 高于 FRO 的 99.0/94.1，却标了 FRO；N=26 的 VGG-16 两行同为 99.5，只标 FRO——即加粗所依据的 CWT 数据低于印出来的 CWT 行。两种读法各自都能自洽（表 1 的 CWT 行错，或表 3 的 CWT 行错），PDF 内无法判定。**后果**：「FRO 比 CWT 高 3.83 点」必须改写成「比表 1 中名为 CWT 的那一行高 3.83 点」；若表 3 的 CWT 行才是真的，则块内 Inc-v4 一列也归 FRO，最优格数由 38 变 39。见 [P-0006](../../../thoughts/problems/P-0006-fro-table-text-mismatch.md)。
- `[我的]` **缺无变换基线，是本篇最大的证据缺口**。方向 R2.3 要求「同一更新规则、关闭变换」的对照，论文三条主表都没有 MI-FGSM（N=1）行。于是 N=21 的 21 次前反向带来的收益与两个算子设计带来的收益无法分离——这一点论文用 §3.7「统一 N」回应了「不同方法之间」的比较，却没有回应「与不做变换相比」。
- `[我的]` **单种子，无方差**。全文只用种子 42（DiffPure 用 1234），没有多种子、标准差或区间。方向 R2.2 直接不满足，因此任何小于抽样带的差值都不能判为方法效果。
- `[我的]` **增益的结构是「Transformer 上出界、CNN 上入界」**。RN-18 块 CNN 侧逐格 −0.1 到 +2.4 点，而该区间的 ASR 在 94–99%，未配对二项半宽只有 ±0.4 到 ±1.5 点，所以 RN-50 的 +2.4 名义上出界、其余四格入界；ViT 侧 +6.2 到 +8.2 点（Inc-v3 块达 +12.4）明显出界。把全文读成「FRO 普遍更强」会掩盖这个结构。
- `[我的]` **ViT 作代理时优势消失**。ViT-B/16 代理块 FRO 均值 85.89%，低于 SID 86.68%、也低于 CWT 85.83 的邻近水平；逐列 10 格只有 1 格最好。这与论文「不针对特定代理架构」的表述冲突。
- `[我的]` **「frontend response」是解释框架与相关性诊断，不是可检验的机制**。理由三条：(1) 论文自己写两个算子「not used to directly optimize the target model or minimize the cross-front-end gap」，即生成过程不优化 Gap；(2) 唯一的量化联系是表 4 的 6 个方法各一个标量，属于跨方法相关，不是操纵前端响应多样性的受控实验；(3) 该排序与迁移率排序不一致——SIA 的 Gap 0.1158 优于 OPS 的 0.1263，但 RN-18 块平均迁移率 78.53% 低于 OPS 80.58%；OPS 的 Corr 最高 0.9280 却不是最强方法。n=6 的秩相关本身也很弱，所以正确读法是「一个与结论方向大致相容的诊断量」，不能读成「增益来自前端响应多样性」。
- `[我的]` **诊断只建立在一层、一对模型上**。取层是 ResNet-18 的 `layer1.0.conv2` 与 ViT-B/16 的 `blocks.0`，都是很浅的层，论文未说明为何选这两层，也没有层位置的敏感性消融。换层后 Gap/Corr 的排序是否保持，PDF 里查不到。
- `[我的]` **「统一 N」统一的是标称视图数，不是开销**。表 5 在 N=101 时给出 21 倍的单图耗时差（1.85 s 对 39.52 s），说明各方法的「一个视图」工作量不同。所以 §3.7 的公平性只在「按 N 计的反传次数」这一层成立；跨方法比墙钟、比每视图变换开销都不成立。
- `[我的]` **表 3 是 N 扫描，不是等 BP 的 T×N 分配对照**。T 固定 10、只动 N，所以它回答「同一 N 下谁更强」，不回答「同样的 BP 总量该分给 T 还是 N」。本库 H-0002 关心的是后者，本篇不能作为那一问的证据。
- `[我的]` **消融的 N 与主表不一致**。参数（db=35、dp=40、r=1、M=2、fp=1.5、$A_{\max}$=15）是在 N=30 下调出来的，然后直接用于 N=21 的主表与表 2、表 3。参数最优点是否随 N 移动，未做。
- `[我的]` **两个算子没有在同一 N 下单独拆开**。图 6 给了「Projection 单独评」的曲线，但表里没有「只用分块」「只用投影」「两者串联」三行同 N 对照，因此两个算子各自的贡献无法从表值读出，只能读曲线。
- `[我的]` **两套标题并存**。归档文件名与 PDF `/Title` 元数据是 v1 的 `Enhancing Adversarial Transferability through Block Stretch and Shrink`，正文第 1 页印的是 v2 的 `Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks`。图 2 里仍留着 7 处 `Block Stretch and Shrink` 标签，是 v1 只做分块拉伸-收缩时留下的痕迹；v2 才加入 Projection Operator 与前端响应框架。本库按正文标题建目录。详见 [P-0005](../../../thoughts/problems/P-0005-fro-two-titles.md)。

## 待核

以下只剩 PDF 内确实无法判定的项。原先的四条已核结：**「31 个最优格」**（加粗实为 38，见结果表第 1 行）、**「Swin 只低 0.8%」**（表算 0.2，按块内算也是 1.0，两种读法都不是 0.8）、**表 2 标题的「eight」**（表体 9 列、正文写「eight of the nine」，标题错）、**表 3 只抽查**（432 格已全表核对，见结果表第 6 行）。三处文字错误统一记在 [P-0006](../../../thoughts/problems/P-0006-fro-table-text-mismatch.md)。

- `[待核]` **各方法的 N 语义是否一致**。论文把 N 定义成「每步用于梯度聚合的变换视图数」，但 CWT 的 N 对应 2×2 分块与缩放/旋转副本、SID 的 N 对应下采样多尺度多位置副本、OPS 是搜索框架（表 5 标作 OPS(10,5,4)）。同写 N=21 不等于同样的每视图工作量，表 5 的 21 倍耗时差是旁证。跨方法引用「同 N 对齐」时必须同时给出这个限定。
- `[待核]` **与 CWT 的跨篇比较需要重算，而且本篇内部对 CWT 就先不一致**。CWT 固定 N=20（2×2 分块、缩放 1.0–1.3、旋转 26°），本篇报 N=10/17/21/26/37/101，最接近的 N=21 ≠ 20；受害模型集也不同（本篇 11 个，CWT 侧 8 个 + 4 个防御模型）。叠加局限第 2 条的跨表冲突，任何「FRO 超过 CWT」的说法都要先确定用的是哪一版 CWT 数值。
- `[待核]` **图 5、图 6 的参数消融只有曲线，没有数值表**。db、dp、r、M、fp、$A_{\max}$ 的最优值（35、40、1、2、1.5、15）只能标图号作作者声称，不能写成精确百分点。
- `[待核]` **防御列未报 clean accuracy**。表 2 的 9 个受防御设定都没给干净精度，按领域 R2，这些列的迁移率变化不能单独归给攻击方法。
- `[待核]` **实现版本锚点**。附录 A 写明所有实验沿用 TransferAttack 的数据集规格，DeCoWA/SIA/SID/OPS 取自该库「as of March 2025」的版本，并报 `torchvision==0.13.1` 以保证可复现。`[我的]` 这为库内 `P-0002`（方法↔代码映射未核对）提供了一个外部版本锚点，但本篇没有给出仓库 commit，也没有给出 FRO 自身代码，因此不构成对 `P-0002` 的关闭证据。
- `[待核]` **正文日期与 arXiv 戳不一致**。正文第 1 页写 July 14, 2026，页脚 arXiv 戳为 `arXiv:2511.17688v2 [cs.LG] 13 Jul 2026`。不影响内容，但引用版本日期时须以 v2 标识为准。

## 覆盖

本文 8 节、5 张表、7 张图，覆盖第 1–25 页（全文）。`[我的]` 五张表已逐格核对：表 1 的 55 个块内列最大格与加粗一一对应、表 3 的 432 格全表解析无歧义、表 2 的 54 格、表 4 的 12 个标量均与正文一致；表 5 只核了正文引用的 N=101 一组。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 3 页）、[Method](method.md)（第 4 页）、[Experiment](experiment.md)（第 12 页）、[Conclusion](conclusion.md)（第 16 页）、[Reference](reference.md)（第 16 页）、[Appendix](appendix.md)（第 21 页，含 A 实现细节、B 全量结果、C 前端响应关系、D 效率）。§4.5 消融归入 Experiment，表 3/4/5 归入 Appendix。

图表：[assets/index.md](assets/index.md)（70 个嵌入图文件）。位图切片只覆盖图 1（第 5 页，21 片）、图 2（第 8 页，14 片）、图 3（第 11 页，9 片）、图 7（第 25 页，26 片）；图 4（第 14 页）与图 5、图 6（第 17 页）是矢量绘图，未被抽成位图，正文按页码引用。表 1–5 均为矢量排版，未抽图，数值按渲染页逐格核对。

