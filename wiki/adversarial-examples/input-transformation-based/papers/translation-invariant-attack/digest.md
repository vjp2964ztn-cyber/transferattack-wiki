---
type: Digest
title: 速览：Evading Defenses to Transferable Adversarial Examples by Translation-Invariant Attacks
description: TIM 用平移不变性把「对 (2k+1)² 张平移图求梯度」化简成「对原图求一次梯度再与高斯核卷积」，算力与基线完全相同（BP=10）；在 ImageNet 1000 张、ε=16/255、T=10 下 TI-DIM 单代理把八个防御的成功率从 24.2–41.2% 提到 46.9–66.2%，四模型集成平均 82%，是本方向少见的零额外算力增益。
status: draft
coverage: full
paper_title: Evading Defenses to Transferable Adversarial Examples by Translation-Invariant Attacks
generated:
  by: human:vjp2964ztn-cyber
  at: 2026-12-07T16:07:59+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-05T00:00:00+08:00
---

# 速览：Evading Defenses to Transferable Adversarial Examples by Translation-Invariant Attacks

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 1000 张、**ε=16（原文明确写「pixel values in [0, 255]」，即 16/255）**、T=10、α=1.6、μ=1.0 的设定下，TIM 把目标从「单点损失」换成「一组平移图的加权损失和」，并借 CNN 的平移不变性把 (2k+1)² 张图的梯度化简为**对原图求一次梯度再与 15×15 高斯核卷积**：Inc-v3 代理、八个防御上，TI-DIM 把 DIM 的 24.2% 提到 **46.9%**，IncRes-v2 代理从 41.2% 提到 **61.3%**；四模型集成下 TI-DIM 平均 **82%**。`[我的]` 这是本方向**唯一在算力上完全不吃亏**的方法——卷积只作用在梯度上，每步仍只查一次梯度，`BP = T = 10` 与 FGSM/MI-FGSM/DIM 完全相同，所以「+22.7 点」不需要任何预算折算。代价是把结论压在一条经验假设上：平移不变性只在 k≤10 的小位移内近似成立，而这条假设只由损失曲面的光滑性（图 3）旁证，没有误差界。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | **单一代理**：Inc-v3、Inc-v4、IncRes-v2、Res-v2-152 分别作代理（表 2–4）；表 5 用这四者的**等权集成**（logit 融合） | [§4.1，PDF 第 5 页](experiment.md)；[§4.6，PDF 第 8 页](experiment.md) |
| 评测模型 | 防御 8 个：Inc-v3ens3、Inc-v3ens4、IncRes-v2ens、HGD、R&P、JPEG、TVM、NIPS-r3；正常训练模型的对照放在附录 | [§4.1，PDF 第 5 页](experiment.md)；[§4.5 末段，PDF 第 8 页](experiment.md) |
| 数据集 | ImageNet 1000 张（与 NIPS 2017 对抗赛同源） | [§4.1，PDF 第 5 页](experiment.md) |
| ε / T / α / μ | **ε=16，像素取值 [0,255]（即 16/255，原文明确）**、T=10、α=1.6、μ=1.0；DIM 的变换概率 0.7 | [§4.1，PDF 第 5–6 页](experiment.md) |
| TIM 超参 | 最大平移 **k≤10**、核长 **15×15**、核型 **高斯**（也测了 uniform 与 linear） | [§3.2.2 与 §4.4，PDF 第 7 页](experiment.md)；[表 1，PDF 第 6 页](experiment.md) |
| 基线 | FGSM、MI-FGSM、DIM 及其 TIM 版（TI-FGSM、TI-MI-FGSM、TI-DIM）；BIM 与 C&W 未纳入，理由是它们本就不擅长迁移 | [§4.1，PDF 第 5 页](experiment.md) |
| 计算预算是否对齐 | **完全对齐**。按 `BP = T × N`（[评测协议](../../../thoughts/evaluation-protocol.md)）：TIM 每步只对原图求一次梯度、再把梯度与核卷积，**N=1**，故 BP=**10**，与 FGSM/MI-FGSM/DIM 相同。这是本方向唯一不需要折算预算的方法 | [§3.2.1，PDF 第 4 页](method.md)；[式 (12)(13)，PDF 第 5 页](method.md) |

## 方法

- `[作者]` **把优化目标从单点换成平移集**：`argmax Σ_{i,j} w_ij J(T_ij(x_adv), y)`，其中 T_ij 是沿两维各移 i、j 像素，i,j ∈ {−k,…,k}；理由是防御模型的判别区域与正常模型不同，只对单点优化的扰动会过拟合代理的判别区域。→ [式 (7) 与 §3.2，PDF 第 4 页](method.md)；[图 2，PDF 第 2 页](introduction.md)
- `[作者]` **为什么选平移而不选旋转/缩放**：只有平移能借上 CNN 的平移不变性，从而把 (2k+1)² 次梯度计算压成一次。→ [§3.2，PDF 第 4 页](method.md)
- `[作者]` **关键近似**：假设小幅平移下「平移图的梯度 ≈ 原图的梯度」，于是把对平移集的梯度写成对原图梯度的加权和，进而化为**与原图梯度的卷积**：`∇_x Σ w_ij J(T_ij(x),y) ≈ W * ∇_x J(x,y)`。k≤10 时该假设成立。→ [式 (8)–(11)，PDF 第 4–5 页](method.md)
- `[作者]` **核的三种取法**：uniform（等权）、linear（线性衰减）、Gaussian（高斯）；实验结论是「给大位移更低权重」更好，最终用 15×15 高斯核。→ [§3.2.2，PDF 第 5 页](method.md)；[表 1，PDF 第 6 页](experiment.md)
- `[作者]` **更新规则不动**：TIM 可挂到任意梯度类方法上，得到 TI-FGSM / TI-MI-FGSM / TI-DIM；扰动因此更平滑（图 1、图 5）。→ [§3.2.3，PDF 第 5 页](method.md)
- `[我的]` 按方向 R4 判定归属：变换（平移集）在每次迭代的梯度估计里发生、且论文主张它改变梯度本身，进 `input-transformation-based` 无争议。但它的实现路径与 SIA/SSA/Admix 相反——那些靠**多采几次**换多样性，TIM 靠**一次梯度 + 卷积**近似同样的期望，所以它是本方向里唯一能把「多变换」与「多算力」解耦的方法。→ [§3.2.1，PDF 第 4 页](method.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` TIM 能显著提升对防御模型的迁移性（FGSM 系列） | Inc-v3 代理：FGSM 15.6 → TI-FGSM **28.2**（Inc-v3ens3）；Res-v2-152 代理：FGSM 20.2 → **34.6** | [表 2，PDF 第 7 页](experiment.md) | 单次，未报种子数 | **同预算**（都是 BP=10），唯一变量是核卷积；这是全篇最干净的对照 |
| `[作者]` 叠加动量后提升更大 | Inc-v3 代理：MI-FGSM 20.5 → TI-MI-FGSM **35.8**；IncRes-v2 代理：31.3 → **50.7**（Inc-v3ens3） | [表 3，PDF 第 7 页](experiment.md) | 单次，未报种子数 | 同预算（BP=10 对 10） |
| `[作者]` 与 DIM 组合后最强，单代理即可翻倍 | Inc-v3 代理：DIM 24.2 → TI-DIM **46.9**；IncRes-v2 代理：DIM 41.2 → **61.3**；Res-v2-152 代理：40.5 → **56.1**（均为 Inc-v3ens3 列） | [表 4，PDF 第 8 页](experiment.md) | 单次，未报种子数 | 同预算（DIM 每步 1 次梯度，TI-DIM 也是 1 次）；**这是本方向少见的「不靠加算力」的翻倍** |
| `[作者]` 集成模型下 TI-DIM 平均骗过八个防御达 82% | TI-DIM：84.8 / 82.7 / 78.0 / 82.6 / 81.4 / 83.4 / 79.8 / 83.1，**按行求均值 81.97**；同表按行均值 DIM 61.86、TI-MI-FGSM 72.84、MI-FGSM 45.59、TI-FGSM 35.95、FGSM 21.38 | [表 5，PDF 第 8 页](experiment.md)；[§5，PDF 第 8 页](conclusion.md) | 单次，未报种子数 | 四模型等权集成；`[我的]` 摘要与结论都写「82%」，需注明是集成设定，单代理最高只有 66.2（表 4 的 IncRes-v2 代理 TVM 列） |
| `[作者]` 高斯核优于线性核，两者都优于均匀核 | Inc-v3 代理、TI-DIM：Gaussian 46.9 / Linear 45.2 / Uniform 32.6（Inc-v3ens3） | [表 1，PDF 第 6 页](experiment.md)；[§4.3，PDF 第 6 页](experiment.md) | 单次 | 三种核的 k 与 T 相同，单变量对照；均匀核差 14 点，说明「大位移降权」是关键设计而非细节 |
| `[作者]` 核长 15×15 之后饱和 | 核长 1→21 扫，成功率上升后在 15×15 趋于平稳 | [图 4，PDF 第 6 页](experiment.md)；[§4.4，PDF 第 7 页](experiment.md) | 单次，**数值只在曲线里** | `[待核]` 核长是在**同一批被攻击的防御模型**上选的，属于在同评测集上调参 |
| `[作者]` 平移不变性假设在 k≤10 内近似成立 | 图 3：四个模型的损失曲面在 ±10 像素内「generally smooth」 | [图 3，PDF 第 5 页](experiment.md)；[§4.2，PDF 第 6 页](experiment.md) | 定性观察 + 1000 张的平均损失 | `[我的]` 只给了「曲面光滑」这一视觉判断，**没有给出「平移图梯度与原图梯度的相对误差」这个直接量**，而式 (8) 用的正是后者 |

## 局限

- `[作者]` 没有独立的「局限」节。结论只强调「现有防御远未达到真实安全」。正文承认方法依赖一条假设，并把验证放在 §4.2。→ [§5，PDF 第 8 页](conclusion.md)；[§4.2，PDF 第 6 页](experiment.md)
- `[我的]` **结论压在一条没有误差界的近似上**。式 (8) 假设 `∇J(T_ij(x)) ≈ ∇J(x)`，整个高效算法都建立在这上面；§4.2 的验证是「损失曲面光滑」（图 3），而需要的是**梯度**之间的接近程度。光滑的损失曲面并不保证梯度接近（可以有同值不同斜率的平台）。这条近似从头到尾没有被量化。→ [式 (8)，PDF 第 4 页](method.md)；[图 3，PDF 第 5 页](experiment.md)
- `[我的]` **核长在评测集上选**。§4.4 用图 4 在 IncRes-v2ens、HGD、R&P、TVM、NIPS-r3 五个防御上扫核长、取 15×15，随后 §4.5–4.6 又用同一批防御报成绩。这是超参与被测目标重合，表 2–5 的数字带一点乐观偏差。→ [§4.4，PDF 第 7 页](experiment.md)；[表 4–5，PDF 第 8 页](experiment.md)
- `[我的]` **「82%」是集成成绩**。摘要与结论都写「82%」，但表 5 是四模型等权集成；单代理（表 4）最好也只有 66.2（IncRes-v2 代理的 TVM 列），Inc-v3 代理只有 46.9–47.1。引用时必须带集成设定。→ [Abstract，PDF 第 1 页](abstract.md)；[表 4–5，PDF 第 8 页](experiment.md)
- `[我的]` **防御集合是 2017–2018 年的八个**：Inc-v3ens3/4、IncRes-v2ens、HGD、R&P、JPEG、TVM、NIPS-r3。没有更晚的对抗训练（如 TRADES/AWP）、没有 certified 类（RS）。所以「防御远未达到真实安全」这句只在当时的防御谱系内成立。→ [§4.1，PDF 第 5 页](experiment.md)
- `[我的]` **正常训练模型的结果不在正文**。§4.5 明说「our attacks remain the success rates of baseline attacks in the white-box setting and the black-box setting against normally trained models, which will be shown in the Appendix」。也就是说本篇主文只报了防御侧，正常模型侧（迁移性的常规口径）要靠附录。→ [§4.5，PDF 第 8 页](experiment.md)；[Appendix，PDF 第 11 页](appendix.md)
- `[我的]` **单次运行、未报种子数**：平移本身是确定性的（不像 DIM 有随机变换），但 TI-DIM 里叠了 DIM 的随机缩放与填充（p=0.7），这部分方差未报。表 1 里 46.9 与 45.2 这种 1.7 点的差判不了稳。→ [表 1，PDF 第 6 页](experiment.md)；[sample-size-noise](../../../thoughts/notes/sample-size-noise.md)
- `[我的]` **防御侧未报 clean accuracy**，按领域 R2.1 不能把 ASR 变化单独归因。→ [表 2–5，PDF 第 7–8 页](experiment.md)
- `[我的]` **「平移不变」是模型的假设，不是攻击的性质**。TIM 并没有让攻击变得对平移不变，它借的是 CNN 对平移的近似不变性来省算力。行文与术语里这两件事必须分开，否则会与 SIA 的「结构不变」混淆。→ [§3.2.1，PDF 第 4 页](method.md)

## 待核

- `[待核]` **种子数与重复次数全篇未报**，包括表 1–5 与图 3、图 4。
- `[待核]` **图 3、图 4 的数值不在文本层**：图 3 是四个 3D 损失曲面，图 4 是核长-成功率的折线，只有坐标轴刻度；「±10 内光滑」「15×15 后饱和」都是作者据图读数。
- `[待核]` **图 3 的损失曲面被 PDF 切成 2708 个 50×N 的碎片**（第 5 页），逐张归档只会得到一堆读不出内容的窄条，故本篇用 `--min-image-area 10000` 跳过、**图 3 未归档为图片**，只保留章节里的文字与图注。要看图 3 须回 PDF 第 5 页。详见 [assets/spec.md](assets/spec.md)。
- `[待核]` **式 (8) 的近似误差从未量化**，也没有「k 增大到多少时近似失效」的实验；k 的上界 10 是设定而非测出来的。
- `[待核]` **附录的具体内容未逐页核对**：附录从第 11 页起，正文只说正常训练模型与白盒结果放在那里。
- `[待核]` **版本是 arXiv 预印本**：第 1 页左侧竖排有 `arXiv:1904.02884v1 [cs.CV] 5 Apr 2019`，版式为 CVPR 双栏（页脚无 LNCS 页眉）。文件本身是 v1 预印本，不是正式出版版；引用页码时以本归档 PDF 为准。→ [PDF 第 1 页](paper.pdf#page=1)
- `[待核]` **代码仓库未访问**：`https://github.com/dongyp13/Translation-Invariant-Attacks` 本次投喂未打开。

## 覆盖

本文 9 节、38 张图表，覆盖第 1–13 页（含参考文献第 9–10 页与附录第 11–13 页）。**图 3 因被 PDF 切成 2708 个碎片而未归档**。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 8 页）、[Acknowledge](acknowledge.md)（第 8 页）、[Reference](reference.md)（第 9 页）、[Appendix](appendix.md)（第 11 页）。
图表：[assets/index.md](assets/index.md)（38 个文件）。
