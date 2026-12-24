---
type: Digest
title: 速览：Generating Adversarial Examples with Better Transferability via Masking Unimportant
  Parameters of Surrogate Model
description: MUP 用一阶 Taylor 重要度逐迭代掩码代理模型的不重要参数，不改攻击更新规则。NIPS2017 ImageNet-compatible、ε=16、T=10 下，TAIG-R 配 MUP 在 Inc-v3 / Inc-v4 / DN121 代理上分别提升 4.9 / 5.2（正文写 4.2，与表冲突）/ 2.9 点；三代理 Average 的受害模型集合不同、无种子数、防御缺 clean accuracy、算力未对齐。
status: draft
coverage: full
paper_title: Generating Adversarial Examples with Better Transferability via Masking Unimportant
  Parameters of Surrogate Model
generated:
  by: workbuddy/agent
  at: 2026-12-24T19:35:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-22T00:00:00+08:00
---

# 速览：Generating Adversarial Examples with Better Transferability via Masking Unimportant Parameters of Surrogate Model

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 NIPS 2017 ImageNet-compatible 数据集、ε=16、T=10、单代理下，MUP 用一阶 Taylor 重要度逐迭代掩码代理模型中不重要的参数，配 TAIG-R 后按表 II 的 Average 列分别比 TAIG-R 高 4.9 点（Inc-v3 代理，55.6→60.5）、5.2 点（Inc-v4 代理，61.4→66.6；正文写 4.2%，与表冲突）、2.9 点（DN121 代理，85.7→88.6）；`[我的]` 三个 Average 的受害模型集合不同（前两者 8 个、DN121 是 9 个），且全篇无种子数与方差，这些差值不能在跨代理或统计意义上直接当作显著增益。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | Inc-v3、Inc-v4、DN121（均为公开预训练 CNN，权重来源与版本未报告）；掩码率按代理给定 r=15%、30%、25% | [§4.1，PDF 第 5 页](experiment.md) |
| 评测模型 | 9 个：正常训练 Inc-v3、Inc-v4、IncRes-v2；防御 Inc-v3ens3、Inc-v3ens4、IncRes-v2ens、HGD、R&P（表中写 R&D）、NIPS-r3；任一代理与自身同名时该格为白盒、`-` 不计入 Average | [§4.1 与表 I–II，PDF 第 5–6 页](experiment.md) |
| 数据集 | NIPS 2017 对抗学习竞赛的 ImageNet-compatible 数据集（样本数未报告） | [§4.1，PDF 第 5 页](experiment.md) |
| ε / 步数 / 步长 | ε=16（未写 /255）、N=10、β=2、动量 µ=1.0；SIM 的尺度数 m=5、TAIG-R 的采样数 S=20 | [§4.1，PDF 第 5 页](experiment.md) |
| 基线 | MIM、SIM、TAIG-R；对照方法 GN（Ghost Network，手工注入 dropout 层，只用于 Inc-v3 / Inc-v4 代理） | [§4.1–4.2，PDF 第 5 页](experiment.md) |
| 计算预算是否对齐 | `[我的]` 未对齐且未量化：MUP 每迭代需对参数求一次梯度计算重要度（式 5），再对掩码后的模型求输入梯度（算法 1 第 6 步），比固定代理的基线多一次反向传播；论文未报时间、显存或额外反向次数 | [§3.A 与算法 1，PDF 第 3–4 页](method.md) |

## 方法

- `[作者]` **参数重要度（式 5）**：把「将 θ_i 置零引起的损失变化」`|L(x,y,θ) − L(x,y,θ−θ_i e_i)|` 用一阶 Taylor 展开近似为 `V_i = |∂L(x,y,θ)/∂θ_i · θ_i|`，一次反向传播即可对所有参数同时求值，且依赖当前样本 x 与标签 y。→ [§3.A，PDF 第 3 页](method.md)
- `[作者]` **逐迭代掩码（算法 1）**：取 `V` 中第 `r×|V|` 小的值为阈值 τ，令二值掩码 `M = V > τ`，第 6 步以 `θ⊙M` 计算输入梯度 `δ_{t+1} = ∇_x L(x_t,y,θ⊙M)`，随后的动量累积与 `Clip_ε{ x_t + β·sign(g_{t+1}) }` 与 MIM 完全相同。→ [§3.B 算法 1，PDF 第 4 页](method.md)
- `[作者]` **即插即用**：MUP-SIM（式 6）与 MUP-TAIG-R（式 7）只把第 6 步的损失换成对应优化器的多尺度/积分采样损失，模型仍为 `θ⊙M`；`r` 只由代理决定，不依赖未知受害模型。→ [§3.B 式 (6)(7)，PDF 第 4 页](method.md)
- `[作者]` **与 GN 的差别**：GN 手工指定位置注入 dropout 层、随机屏蔽神经元；MUP 按输入相关的重要度选择性屏蔽单个参数（作者称 synapse），无需为新架构定制注入位置。→ [§3.B，PDF 第 4–5 页](method.md)
- `[我的]` 归属 `model-related`：MUP 改的是代理权重的逐迭代使用方式，攻击目标函数与更新规则未变，拿掉掩码后梯度退回普通 MIM/SIM/TAIG-R；不满足 gradient-based / advanced-objective 的改动判据，也不是多代理集成。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` MUP-MIM 相对 MIM 全面提升 | 表 I Average：Inc-v3 23.4→28.5（+5.1），Inc-v4 23.8→29.6（+5.8），DN121 48.6→59.9（+11.3）；复算与显示值一致 | [§4.2 与表 I，PDF 第 5–6 页](experiment.md) | 单次，无种子数与方差 | `[我的]` 三个 Average 分别是 8、8、9 个受害模型均值，不可跨代理横比；同代理同行同 ε/T/优化器，可比较 MUP 与基线 |
| `[作者]` MUP 与 GN 在 MIM 上相当，GN 在 Inc-v4 代理的部分格略优 | 表 I：Inc-v3 代理 MUP-MIM 全 8 格高于 GN-MIM；Inc-v4 代理 GN-MIM 在 IncRes-v2ens 12.8 vs 12.4、R&D 12.3 vs 11.8、NIPS-r3 16.9 vs 16.4 略优 | [§4.2 与表 I，PDF 第 5–6 页](experiment.md) | 单次 | 同 ε=16、T=10、MIM；GN 未报告 DN121 代理结果（需定制 dropout 位置） |
| `[作者]` GN 在高级优化器上反而掉点，MUP 继续提升 | 表 II：Inc-v3 代理 SIM 37.7→GN-SIM 33.6（−4.1）→MUP-SIM 42.8（+5.1），TAIG-R 55.6→GN-TAIG-R 50.9（−4.7）→MUP-TAIG-R 60.5（+4.9）；Inc-v4 代理 SIM 45.6→34.5→53.2，TAIG-R 61.4→49.5→66.6 | [§4.2 与表 II，PDF 第 5–6 页](experiment.md) | 单次 | `[我的]` 正文称 Inc-v3 代理下 GN 使 SIM 降 1.1%，表 II 实为 −4.1 点，引用按表格复算值 |
| `[作者]` 配 TAIG-R 平均提升 4.9%、4.2%、2.9%（Inc-v3 / Inc-v4 / DN121） | `[我的]` 按表 II 复算：60.5−55.6=**4.9**、66.6−61.4=**5.2**、88.6−85.7=**2.9**；Inc-v4 的 4.2% 与表不符 | [§4.2，PDF 第 6 页](experiment.md)；[表 II，PDF 第 6 页](experiment.md) | 单次 | 同上，三代理 Average 集合不同 |
| `[作者]` 掩码率 r 的最优区间与受害模型无关 | Fig 3：同一代理下 9 条受害模型曲线先升、饱和、再快速下降，饱和区高度重叠；扫描 r∈{0%,5%,…,50%}，固定 TAIG-R | [§4.3 图 3，PDF 第 6–7 页](experiment.md) | 单次曲线，无逐点数值 | `[我的]` 只支持「同代理内可用任一公开受害模型调 r」，换代理仍须重调（15%/30%/25%） |
| `[作者]` Taylor 重要度优于绝对值重要度 | Fig 4 柱顶均值（TAIG-R / 绝对值 / Taylor）：DN121 85.7 / 85.3 / 88.6，Inc-v3 55.6 / 54.0 / 60.5，Inc-v4 61.4 / 59.2 / 66.6 | [§4.3 图 4，PDF 第 7 页](experiment.md) | 单次均值，无方差 | 同代理同 r 同优化器；绝对值基线在三代理上均不升反降 |

## 局限

- `[作者]` 掩码率 r 需要按代理单独设定（15%/30%/25%），过大时模型预测精度受损、迁移性下降；作者声称可用任一公开受害模型搜索，但换代理仍需重调。→ [§4.1 与 §4.3，PDF 第 5–6 页](experiment.md)
- `[作者]` GN 无法直接迁移到 DN121 这类新架构，需手工指定 dropout 注入位置，因此表 I/II 的 GN 对照只覆盖 Inc-v3 与 Inc-v4。→ [§4.2，PDF 第 5 页](experiment.md)
- `[我的]` **正文与表 II 有两处数值冲突**：Inc-v4 代理 TAIG-R 的平均增益正文写 4.2%、表 II 复算 +5.2 点；Inc-v3 代理 GN 对 SIM 的下降正文写 1.1%、表 II 复算 −4.1 点。两处差异未被解释，引用须以表格复算值为准并标出冲突。
- `[我的]` **三代理 Average 口径不一致**：Inc-v3/Inc-v4 排除自身后平均 8 个受害模型，DN121 平均 9 个；用 Average 列做跨代理排序会混入集合差异。
- `[我的]` **没有种子数与方差**：表 I、表 II、图 3、图 4 全篇未报重复次数或误差棒，2.9–11.3 点的领先无法排除单次波动。
- `[我的]` **算力未对齐且未量化**：每步多一次对参数的反向传播，另加二值掩码的构造与逐参数乘法；论文没有时间、显存或额外反向次数，与基线及 GN 的比较只在同一 T=10 下成立，不是同等算力下的比较。
- `[我的]` **六个防御模型未报 clean accuracy**，按领域 R2 不能把防御 ASR 的变化全归给攻击；实验也只在 NIPS 2017 的 ImageNet-compatible 单数据集内，无跨数据集或跨分辨率评测。
- `[我的]` **用公开受害模型调 r 与「受害模型未知」的假设有张力**：作者主张 r 与受害模型无关，但这本身是靠在多个公开受害模型上扫描得到的经验结论；换到分布外受害模型是否仍成立未验证。

## 待核

- `[待核]` 随机种子、重复次数与方差：全篇未报，表 I/II 与图 4 的差值是否稳定无法判断。
- `[待核]` 正文 §4.2 的「4.2%」与表 II 的 +5.2 点、正文「1.1%」与表 II 的 −4.1 点：是笔误还是不同子集口径，原文未说明。
- `[待核]` 代理模型的权重来源与版本（官方 torchvision 预训练 / 自训，检查点轮数）、预处理链（resize 插值、裁剪、归一化常量）与参数量：§4.1 未给，按方向层 R2.2 不可复现。
- `[待核]` ImageNet-compatible 数据集的样本数、ε=16 的量纲（是否 16/255）与像素归一化方式：§4.1 只写 ε=16，未写 /255。
- `[待核]` 六个防御模型的 clean accuracy：表 I/II 未给，无法排除防御本身降精度的效应。
- `[待核]` 额外计算开销：式 (5) 的 `∂L/∂θ` 与式 (6) 的 `∂L/∂x` 是否共用一次反向图、实际墙钟与显存增量多少，论文未报告。
- `[待核]` 原文命名不一致：§4.1 定义防御为 resizing and padding (R&P)，表 I/II 与图 3 图例写 `R&D`；图 3 图例写 `Inc-v4ens4`，表 I/II 写 `Inc-v3ens4`。两者按上下文各指同一对象，但不替原文改字。

## 覆盖

本文 7 节、7 张图表，覆盖 第 1–8 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 7 页）、[Reference](reference.md)（第 7 页）。
图表：[assets/index.md](assets/index.md)（7 个文件）。
