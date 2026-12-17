---
type: Digest
title: 速览：Improving the Transferability of Adversarial Examples with Resized-Diverse-Inputs,
  Diversity-Ensemble and Region Fitting
description: "RDIM 把 DIM 的随机缩放改为随机 resize 到 [299,S1]→pad 到 S1→resize 回 299、去掉变换概率 p 并放大 S1；DEM 对 5 个尺度 logits 等权融合；RF 把步长 α 换成 ε 每步推满再裁剪。最强组合 RF-DE-TIM 四模型集成源下六防御均值 93.02%；单模型下 RDIM 相对 DIM 24 单元均值 +8.68（TI 系）/ +4.52（NI 系）。全篇单次无方差，DEM 与基线对照混杂，多项超参正文漏报须查官方代码。"
status: draft
coverage: partial
paper_title: Improving the Transferability of Adversarial Examples with Resized-Diverse-Inputs, Diversity-Ensemble and Region Fitting
generated:
  by: workbuddy/agent
  at: 2026-12-17T10:25:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2112.06011v1
  title: arXiv:2112.06011v1（2021-12-11，ECCV 2020）
stale_after: 2027-06-16T00:00:00+08:00
---

# 速览：Improving the Transferability of Adversarial Examples with Resized-Diverse-Inputs, Diversity-Ensemble and Region Fitting

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet（NIPS 2017 的 299×299 子集）、ε=16/255、T=10 的迁移设定下，RDIM + DEM + RF + TIM + MI-FGSM 的最强组合 RF-DE-TIM 在四模型等权集成源下对六个黑盒防御的平均成功率为 **93.02%**（作者取整 93%）；同设置的 DE-TIM 为 90.30（RF 贡献 +2.72 点）。单模型设定下最干净的 RDIM 对照 TI-RDIM vs TI-DIM 四源六防御 24 单元均值 **+8.68 点**（49.70 → 58.39）；DEM 的对照 DE-TIM vs SI-TIM 差值 +20.88，但同时替换了 RDIM/DIM 与 DEM/SIM，不能单独归给 DEM。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 单模型：Inc-v3 / Inc-v4 / IncRes-v2 / Res-v2-152 逐个作源；集成实验：四者等权集成 | [Experiment](experiment.md) §4.1，PDF 第 9 页；§4.4，第 13 页 |
| 评测模型 | 六个黑盒防御：Inc-v3ens3、Inc-v3ens4、IncRes-v2ens、HGD、R&P、NIPS-r3（均非攻击源） | [Experiment](experiment.md) §4.1，PDF 第 9 页 |
| 数据集 | ImageNet-compatible NIPS 2017 子集，299×299×3；正文未写张数，官方 README 称 1000 张（外部） | [Experiment](experiment.md) §4.1，第 9 页；仓库 README（非论文） |
| ε / 步数 / 步长 | ε=16（原文未写 /255；官方代码为 [-1,1] 空间 `2×16/255`，即 16/255）、T=10、µ=1.0；TIM 核 15×15（代码 σ=3）；SI m=5；普通迭代 α=ε/T，RF 每步直接用 ε | [Experiment](experiment.md) §4.1，第 9 页；[Algorithm 2](method.md)，第 9 页；官方代码（外部） |
| 基线 | TI-DIM、NI-TI-DIM（单尺度）；SI-TIM、SI-NI-TIM、SI-NI-TI-DIM（多尺度）；Table 1 定义全部组合 | [Experiment](experiment.md) Table 1，第 10 页 |
| 计算预算是否对齐 | `[作者]` 称单尺度方法运行时间相近、RDIM 与 RF 不增加运行时间；DEM 用 K=5 尺度、基线 SIM 用 m=5 副本。`[我的]` 按前向次数：TI-DIM 与 TI-RDIM 同为 1 次/步；DE-TIM 5 次/步对 SI-TIM 5 副本/步大致对齐；全篇无实测耗时表 | [Method](method.md) §3.3，第 7 页；[Experiment](experiment.md) §4.3，第 11 页 |

## 方法

只写改变梯度估计的机制：

- **RDIM（重缩放多样性输入）**：每次迭代取 `a ~ Unif(S, S1)`，先把输入 resize 到 `a×a`，再随机 pad 到 `S1×S1`，最后 resize 回原尺寸 `S×S` 后求梯度；相对 DIM 去掉变换概率 p（每步必变换）、放大 S1、并缩回原尺寸。→ [Method](method.md) §3.3 与 Algorithm 1，PDF 第 7 页
- **DEM（多样性集成）**：对 K 个多样性尺度 `S_k` 下同一张图的前向 logits 加权融合 `l(X)=Σ ω_k l(T(X,S_k))` 后求一次梯度；默认 K=5、尺度表 [340,380,420,460,500]。→ [Method](method.md) §3.4 式 (10)，第 8 页；§4.1，第 9 页
- **区域拟合（RF）**：更新式由 `x + α·sign(g)` 改为 `Clip_ε{x + ε·sign(g)}`，即每步把扰动推满 ε 再裁剪，只改更新规则、不加前向。→ [Method](method.md) §3.5 式 (11)，第 8 页
- **TIM 梯度高斯核**：对梯度做 15×15 高斯卷积（W∗∇）后再动量累积；RF-DE-TIM 的完整流程见 Algorithm 2。→ [Method](method.md) Algorithm 2，第 9 页

## 结果

| 声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 最强攻击对六防御平均 93% | RF-DE-TIM 六防御 94.7/94.5/89.1/93.2/92.7/93.9，均值 **93.02** | [Experiment](experiment.md) Table 7，第 14 页 | 单次、无种子 | 四模型等权集成源；每步 5 尺度前向，作者称与 SI 系同量级，无实测耗时 |
| `[作者]` 区域拟合提升迁移性 | RF-DE-TIM 93.02 vs DE-TIM 90.30（**+2.72**）；RF-TI-RDIM 88.02 vs TI-RDIM 82.70（**+5.32**） | Table 7 / Table 6，第 14 页 | 单次 | 同组合内只改更新步长，单变量干净 |
| `[作者]` RDIM 优于 DIM（单模型） | 24 单元均值：TI-DIM 49.70 → TI-RDIM 58.39（**+8.68**）；NI-TI-DIM 50.25 → NI-TI-RDIM 54.77（**+4.52**） | Table 2 / Table 3，第 12 页 | 单次 | 两者同为 1 前向/步；同 ε、T、代理、防御 |
| `[作者]` DEM 优于 SIM 系基线（单模型） | 24 单元均值：SI-TIM 49.79 → DE-TIM 70.67（**+20.88**）；SI-NI-TIM 51.62 → DE-NI-TIM 67.19（**+15.57**） | Table 4 / Table 5，第 13 页 | 单次 | 对照同时改 RDIM/DIM 与 DEM/SIM，**混杂**，不能单独归给 DEM |
| `[作者]` RDIM 在集成设定也提升 | TI-RDIM 82.70 vs TI-DIM 82.30（**+0.40**）；RF-TI-RDIM 88.02 vs NI-TI-DIM 83.03（+4.99） | Table 6，第 14 页 | 单次 | 集成源；RDIM 单独增益仅 +0.40，远小于 RF |
| `[作者]` DE-TIM 打 IncRes-v2 时六防御均 ≥78% | IncRes-v2 行 79.8/79.5/78.2/80.0/79.3/80.1，最小 78.2 | Table 4 / Table 5 相关行，第 13 页 | 单次 | 仅此一行成立，非全表 |

## 局限

- `[作者]` 未设局限章节；只说明 RDIM 与 RF 不增加运行时间，DEM 的 K 倍前向未讨论。
- `[我的]` 无种子数、无重复次数、无方差——所有百分比为单次结果；RDIM 每次迭代随机采样缩放尺寸与 padding 位置，随机性不比 DIM 小（违方向 R2.2）。
- `[我的]` 只在 ImageNet 内迁移，代理与目标全是 CNN（Inception/ResNet 家族），无跨数据集、无跨架构（ViT 等）测试（违领域 R2.4 的「跨架构」要求）。
- `[我的]` 防御模型未报 clean accuracy，成功率变化无法排除防御本身降精度造成（违领域 R2.1）。
- `[我的]` DEM 每步 5 次前向，是 TI-DIM 的 5 倍；论文「与单尺度方法耗时相近」只对 RDIM/RF 成立，且全篇没有实测耗时，算力对齐只能按前向次数估算（违方向 R2.1）。
- `[我的]` DE-TIM vs SI-TIM 的对照混杂：Table 1 定义 SI-TIM = SIM + DIM + TIM + MI-FGSM，DE-TIM = RDIM + DEM + TIM + MI-FGSM，同时换了两个组件，论文却把 +20.88 归给 DEM（违方向 R5.1）。
- `[我的]` Table 7 中 NI 变体 DE-NI-TIM 均值 76.73，比 DE-TIM 低 13.57 点，甚至低于 SI-NI-TI-DIM 的 83.15；论文未解释，也未报 RF 与 NI 组合（RF-DE-NI-TIM）的结果。
- `[我的]` ε=16 未写分母；官方代码确认在 [-1,1] 空间用 `2×16/255`，即 16/255，引用时按 16/255 记录并注明正文未写。
- `[我的]` 集成实验四模型等权集成作为攻击源，与单模型设定不可混比；「93%」是集成源下的数值，不是单模型迁移率。

## 待核

- **单尺度 RDIM 的多样性尺度 S1 正文未报**（Algorithm 1 只给 `a ~ Unif(S, S1)`；Table 2/3 用哪个 S1 没写）。官方代码 `TI-RDIM_SingleModel.py` 与 `DE-TIM_SingleModel.py` 调 `input_diversity(x, 500)`，即 S1=500；`RF-TI-RDIM_MultiModel.py` 也用 500——外部代码信息，不是论文原文。
- **DEM 融合权重 ω_k 正文未报**（只写 ω_k≥0、Σω_k=1）；官方代码对 5 个尺度 logits 取等权 `/5`（ω_k=1/5）——外部信息。
- **Algorithm 2 第 8 行写「Update g_{t+1} by Eq. (6)」**：Eq. (6) 是 NI-FGSM 的 Nesterov 梯度式（含 X^nes），但正文与 Table 1 称 RF-DE-TIM 用 MI-FGSM，Algorithm 2 也没有 X^nes 步骤；官方代码无 Nesterov。疑为笔误（应为 Eq. (3)），保留待核。
- **百分比区间口径**：作者称 RDIM 方法优于基线「2% ~ 14%」，逐单元复算 Table 2/3 差值 0.8–13.7；称 DEM「11% ~ 24%」，逐单元 8.9–28.7、按行均值 13.17–24.73。区间都不完全吻合，口径未说明。
- **正文一句与表格不符**：「In Table 2, Table 3, Table 4 and Table 5 ... no less than 78% success rates」——仅 Table 4/5 的 DE-TIM IncRes-v2 行达到（最小 78.2），Table 2/3 多数单元低于 50%；疑为重复表述时写错指代。
- **Fig. 5 区间不一致**：Fig. 5 caption 写 diversity scale 320–500（正文另说「超过 520 后下降」），横轴点数需对照 PDF 图确认；官方代码单尺度用 500。
- **数据集张数**：论文正文只说 NIPS 2017 ImageNet-compatible 子集，未写 1000；官方 README 称 1000 张 validation 子集（外部）。
- **Table 2–5 在机器抽取块里行序错乱**（双栏表格被按行拼接，如 TI-DIM 与 TI-RDIM 数字交错）；本速览所有均值与差值按 PDF 第 12–14 页目视表格重算，原文块不改。
- **RF 公式与 Algorithm 2 的 α**：Alg 2 第 1 行仍设 α=ε/T，但第 9 行按式 (11) 用 ε 更新；官方代码同样保留未用的 alpha 并用 eps 更新。以式 (11) 为准。

## 覆盖

本文 7 节、7 张图表，覆盖 第 1–16 页（正文 1–14，参考文献 15–16）。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 4 页）、[Method](method.md)（第 5 页）、[Experiment](experiment.md)（第 9 页）、[Conclusion](conclusion.md)（第 14 页）、[Reference](reference.md)（第 15 页）。
图表：[assets/index.md](assets/index.md)（7 个文件：Fig.1 单张、Fig.2/3 各一张、Fig.4 单张、Fig.5 三张）。
