---
type: Digest
title: 速览：Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks
description: BMAT 把迁移攻击重构成 bilevel-minimax（外层学初始化 δ、内层 SWM 适配代理 soft weights、IGA 近似超梯度）。正文的「平均增益 23.28%」是相对增益、绝对只 5.07 点；SWM 的增益只落在 Transformer victim，CNN victim 8/8 退化；摘要的「2× mIoU」只在 Segformer 代理一档成立。
status: draft
coverage: partial
paper_title: Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks
generated:
  by: workbuddy/agent
  at: 2026-12-21T15:14:31+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-19T00:00:00+08:00
---

# 速览：Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet、10 受害模型、单代理 ResNet-50 下，BMAT 挂到 9 个基础攻击的 24 个组合上，相对基础攻击的**平均相对增益 23.28%**（`[我的]` 逐格复算为 22.92%，对应**绝对 +5.07 点**，不是 23 个百分点）；分割任务以 Segformer 为代理时 CNN victim 的 mIoU 约减半。`[我的]` 这是「相对增益」被写成「%」的高危口径，且 SWM 模块的收益只落在 Transformer victim、CNN victim 全部退化。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 分类：ResNet-50（主）/ Inc-v3（BMAT 的 pseudo-surrogate P、MBA 的集成成员）；分割：FCN / DLV3-R50 / Segformer 三种，pseudo-surrogate 用 GCNet | [§4 Datasets and Models，PDF 第 8 页](experiment.md) |
| 评测模型 | 分类 10 个：4 CNN（IncRes-v2、MobileNet、PNASNet、SENet）+ 3 鲁棒集成（Inc-v3ens3/4、IncRes-v2ens）+ 3 Transformer（ViT、Visformer、Swin）；分割每数据集 10 个：8 CNN + 2 Transformer（Segformer、Setr） | [§4，PDF 第 8 页](experiment.md) |
| 数据集 | ImageNet（分类）；Cityscapes、ADE20K（分割）；规模未报 | [§4，PDF 第 8 页](experiment.md) |
| ε / 步数 / 步长 | `[我的]` 实验节未明确写出 ε、α、K 的具体值（方法节只给符号与 α=β=γ=c/√T）；表 8/图 5 消融里出现 K=10、T=2~3、K̃=5~10 | [§4，PDF 第 8 页](experiment.md)；[表 8，PDF 第 14 页](experiment.md) |
| 基线 | 分类 12+：PGD、SGM、Ghost、SI、DI、TI、MI、VMI、GMI、RAP、MBA、BETAK、DRA、FAUG；分割：PGD、SegPGD、CosPGD、NI、MI、EBAD | [§4 Baselines，PDF 第 8 页](experiment.md) |
| 计算预算是否对齐 | 部分对齐：表 3 按 BP（backward passes）归一化到 40 比较，BMAT(14.41) > BETAK(11.64) > RAP(9.34@BP400 / 5.28@BP40)；但表 9 显示 BMAT Fast 运行 1.489s / 1201MB 对 DI-MI 0.347s / 399MB，即 **4.3× 时间、3× 显存**。方法节称 SWM「without incurring extra backward passes compared to VTA」，与表 9 实测口径不同 | [表 3，PDF 第 10 页](experiment.md)；[表 9，PDF 第 14 页](experiment.md)；[§3.2，PDF 第 6 页](method.md) |

## 方法

- `[作者]` **bilevel-minimax 重述**：外层最小化初始化 δ 在伪代理 P 上的损失 F(δ)=−Lp(ϕ*(δ))；内层是 min_ϕ max_ω 的 minimax，f=−Ls(ϕ,Sω)−τ·R(Sω)，R 是自然精度正则。ϕ₀=δ 把初始化与扰动显式耦合。→ [§3.2 式 (3)(4)，PDF 第 5–6 页](method.md)
- `[作者]` **SWM（Soft Weight Modulator）**：内层一步联合更新扰动与代理 soft weights：ω←ω+γ∇ωf、ϕ←ϕ−β∇ϕf；ω₀ 是预训练硬权重，每 outer 步从干净代理恢复，只做局部适配、不跨 batch 累积。→ [§3.2 式 (5)，PDF 第 6 页](method.md)
- `[作者]` **IGA（Implicit Gradient Approximator）**：用隐函数定理把 δ 的超梯度写成 (∇²δϕf)ᵀh、∇²ϕϕf·h=∇ϕF，再用 Fletcher-Reeves 共轭梯度迭代解 h，避免展开内层与显式 Hessian；实践中用阻尼 (∇²+ρI)⁻¹。→ [§3.2 式 (6)(7)、算法 2，PDF 第 7 页](method.md)
- `[作者]` **Fast / Full 两阶段**：Phase-I 学种子 δ（含 SWM 联合适配）；Fast 的 Phase-II 用标准 sign/projection 更新（普通 I-FGSM 从 δ 热启动），Full 在 Phase-II 保留 SWM。→ [算法 1 第 12–15 行，PDF 第 6 页](method.md)；[表 9 说明，PDF 第 14 页](experiment.md)
- `[作者]` **理论**：Lemma 1/2 与 Theorem 1 给正则化 BMAT 的下降不等式与平均驻点界，α=β=γ=c/√T 时平均梯度范数 ≤ C/√T + 误差项。→ [§3.2 Analysis，PDF 第 8 页](method.md)
- `[我的]` 归属 `gradient-based`：最终 transfer 阶段是标准梯度上升（目标函数与 sign 更新未改），不进 advanced-objective；内层 ω 每 batch 从 ω₀ 恢复、不是换预训练模型，不进 model-related；P 复用同一代理或其贝叶斯版、不是多模型组合，不进 ensemble-based。改动落在初始化 δ、梯度估计（IGA）与迭代中的代理权重动态，拿掉后梯度退回普通 I-FGSM——与库内 GI 初始化学习先例一致。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 平均 ASR 增益 23.28%（24 组合） | `[我的]` 24 组合逐格复算：绝对增量 **+5.07 点**、相对增益 **22.92%**（逐组合相对增长平均）、全局相对 21.61%。23.28% 与相对口径吻合，与绝对口径差 4.6 倍 | [表 1，PDF 第 9 页](experiment.md)；[§4.1，PDF 第 9 页](experiment.md) | 单次，未报种子数 | 24 组合 = 9 个基础攻击 × 有/无 IP 对照的部分组合；`[我的]` 引用必须写「相对增益 23%」或「绝对 +5 点」，不能写「+23 个百分点」 |
| `[作者]` Fig 1：ImageNet 26.2% ASR gain、16 base attackers | `[我的]` 与正文 23.28% / 24 组合不一致（16 vs 24、26.2 vs 23.28），Fig 1 的组合集未说明 | [Fig 1，PDF 第 2 页](experiment.md)；[§4.1，PDF 第 9 页](experiment.md) | 图 caption，无表 | `[待核]` 口径冲突，见待核 |
| `[作者]` 超过 GMI（全局动量初始化）与 DRA/FAUG（代理适配） | MI 组 Ours−GMI 逐列 +2.54~+10.08、VMI 组 +2.78~+12.38（均为正）；DRA/FAUG 组 Ours 也逐列更高 | [表 2，PDF 第 10 页](experiment.md) | 单次，未报种子数 | 同 ResNet-50、同 10 victim；`[我的]` VMI 组里 GMI 有 2 列反低于零初始化（[7] −0.36、[8] −0.28），正文未提 |
| `[作者]` 归一化预算下超过 RAP 与 BETAK | BP=40：Ours 平均 14.41、BETAK 11.64、RAP 5.28、PGD 7.75；RAP 加到 BP=400 也只有 9.34 | [表 3，PDF 第 10 页](experiment.md) | 单次，未报种子数 | BP 对齐但显存/时间未对齐（BETAK 22.69GB 对 Ours 7.89GB）；表 3 的 Avg 列 PDF 未逐格给出，14.41 是我按 4 列均值复算 |
| `[作者]` 分割上「以 Segformer 为代理，transferability 近 2×」 | Segformer 代理的 8 个 CNN victim：Ours mIoU 8.63~14.36，MI 为 16.23~26.93（约减半）；但 Segformer 白盒格 Ours 2.70 **高于** MI 2.09、PGD 1.85（即白盒更差） | [表 4，PDF 第 11 页](experiment.md)；[§4.1，PDF 第 10 页](experiment.md) | 单次，未报种子数 | 2× 只属 Segformer 代理一档；FCN/DLV3-R50 代理下增益小得多；表 4 有 Clean Data 行作参照 |
| `[作者]` 摘要「up to 2× mIoU reduction」 | 对应上一条 Segformer 代理一档 | [摘要，PDF 第 1 页](abstract.md)；[表 4，PDF 第 11 页](experiment.md) | 单次 | `[我的]` 「up to」是最好一档，不能写成普遍 2× |
| `[作者]` IGA 与 SWM 消融 | `[我的]` 加 SWM 后 **CNN victim 8/8 全部退化**（FCN 代理 +0.15~+0.66 mIoU、DLV3 代理 +0.14~+0.68），Transformer victim 2/2 全部改善（−0.58~−1.81）；IGA 本身 8/8 CNN 改善 | [表 5，PDF 第 12 页](experiment.md)；[§4.2，PDF 第 12 页](experiment.md) | 单次，未报种子数 | 正文只说「SWM brings complementary gains on transformer victims」，未提 CNN 退化；这是收益结构的真实边界 |
| `[作者]` 单代理零先验设定仍提升 30.17% / 58.34% | 表 6 用贝叶斯版同代理做 P；PGD 平均 13.64→17.10、PGD+MBA 15.34→26.08 | [表 6，PDF 第 13 页](experiment.md)；[§4.2，PDF 第 13 页](experiment.md) | 单次 | `[待核]` 30.17/58.34 的精确口径未复现（我按两行均值算相对增益约 25%） |

## 局限

- `[作者]` 理论分析是 stability-oriented 的平均驻点界（O(1/√T)），不是迁移性理论；结论称「provide insights into optimization dynamics」。→ [§3.2 Analysis，PDF 第 8 页](method.md)
- `[作者]` Fast 变体在 Phase-II 用标准 I-FGSM，Full 变体才保留 SWM；主结果表未标明用哪一档，表 9 才交代。→ [表 9 说明，PDF 第 14 页](experiment.md)
- `[我的]` **SWM 的收益结构被正文只说了一半**：表 5 显示加 SWM 让 8 个 CNN victim 全部退化、只换到 2 个 Transformer victim 改善。正文表述为「complementary gains on transformer victims」而未给 CNN 侧退化量，引用「SWM 有效」时必须同时给出两侧。
- `[我的]` **23.28% 是相对增益不是百分点**：在 ASR 基线已 20~40 的组合上，相对 23% 只对应绝对 5 点。这是与库内其他论文横比时最容易错的一步。
- `[我的]` **算力口径两处不一致**：方法节强调 SWM「one backward pass、不额外增加反传」，但表 9 实测 Fast 是 DI-MI 的 4.3× 时间、3× 显存；表 3 的 BP=40 对齐只看反传次数，不覆盖 IGA 共轭梯度迭代开销。
- `[我的]` **分割增益高度依赖代理选择**：近 2× 只出现在 Segformer（Transformer）代理；用 CNN 代理（FCN/DLV3-R50）时增益小得多。摘要「up to 2×」与正文「consistently enhances across diverse models」是两种强度的说法。
- `[我的]` **白盒格可能变差**：表 4 里 Segformer 代理时 Ours 白盒格 mIoU 2.70 高于 MI 2.09 和 PGD 1.85，说明代理上的白盒优化不是单调变强；这与作者「更强白盒不一定更强黑盒」的讨论方向一致，但正文没列这一格。

## 待核

- `[待核]` **Fig 1 的 26.2% / 16 base attackers 与正文 23.28% / 24 combinations 冲突**。两者组合集与口径都不同，Fig 1 的组合列表未给，无法核对。引用增益数只用表 1 + 正文 23.28%（相对）。
- `[待核]` **ε、α、T、K 的具体实验值未在实验节给出**。方法节只有符号与调度 α=β=γ=c/√T；表 8/图 5 出现 K=10、T=2~3、K̃=5~10，但主实验默认 K̃、T、阻尼 ρ、τ 取值不完整。按方向 R3，缺这些设置时迁移率数字只能作趋势参考。
- `[待核]` **主结果表（表 1/2/4）用的是 Fast 还是 Full BMAT**。表 9 才引入两档，表 1–4 未标注；若主表是 Fast 则 Phase-II 是标准 I-FGSM，若 Full 则含 SWM，机制解释不同。
- `[待核]` **表 3、表 9 的 Avg / 分组列口径**。表 3 的 Avg ASR 列在 PDF 文本层无逐格数值，我按 4 列均值复算；表 9 的四个分组列也未给组内模型清单。
- `[待核]` **种子数与方差完全未报**。表 1–9 都是单次结果，分割 mIoU 在 0.1~0.7 的改善量级（表 5）下没有区间，无法判断是否噪声。
- `[待核]` **数据集样本规模未报**。只说用 ImageNet 与两个分割数据集，未给评测图数；按方向 R2，能否称「可迁移」取决于样本规模与模型覆盖。
- `[待核]` **30.17% / 58.34%（单代理零先验）的口径**。表 6 只给逐列 ASR，我复算两行相对增益约 25%，对不上 30.17/58.34，可能是别的组合基准。
- `[待核]` **pseudo-surrogate 的威胁模型边界**。论文称 P 复用白盒代理或其贝叶斯版「without introducing any extra victim access」，但主实验用 Inc-v3 作 P，而 Inc-v3 的鲁棒集成版本（ens3/ens4）在 victim 列表里。P 与 victim 共享架构是否算「架构先验」，论文说不算，需按领域 R2.2 判断。
- `[待核]` **图 3 的代理模型前后矛盾**。图注写「We adopt Segformer as the surrogate model」，紧邻正文 Qualitative Comparison 写「using DLV3-R50 as the surrogate model」；同一组可视化图两个代理说法。

## 覆盖

本文 7 节、183 张图表，覆盖 第 1–21 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 3 页）、[Method](method.md)（第 5 页）、[Experiment](experiment.md)（第 8 页）、[Conclusion](conclusion.md)（第 15 页）、[Reference](reference.md)（第 16 页）。
图表：[assets/index.md](assets/index.md)（183 个文件）。
