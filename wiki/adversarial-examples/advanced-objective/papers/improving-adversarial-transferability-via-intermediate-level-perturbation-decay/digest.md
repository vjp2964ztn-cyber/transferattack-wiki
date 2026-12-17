---
type: Digest
title: '速览：Improving Adversarial Transferability via Intermediate-level Perturbation Decay'
description: ILPD 把中间层扰动按 1/γ 衰减后喂给分类器 g、单阶段优化（L(g(h(x+Δx)/γ+(1−1/γ)h(x)),y)），ImageNet（ResNet-50 代理、13 目标）平均 57.06% 比 ILA++ 高 10.07 点，CIFAR-10（VGG-19 代理、7 目标）62.82% 比 ILA++ 高 3.88 点；均值含同类架构目标、γ 逐模型取值未报、层与 γ 消融只有图读数等待核。
status: draft
coverage: partial
paper_title: Improving Adversarial Transferability via Intermediate-level Perturbation Decay
generated:
  by: workbuddy/agent
  at: 2026-12-17T15:45:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-16T00:00:00+08:00
---

# 速览：Improving Adversarial Transferability via Intermediate-level Perturbation Decay

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet（ResNet-50 代理、13 个目标含一个另训的同架构 ResNet-50）、untargeted ℓ∞ ε=8/255、T=100/步长 1/255 下，ILPD 用单阶段特征目标 `L(g(h(x+Δx)/γ+(1−1/γ)h(x)),y)`（γ>1，主实验 0.1≤1/γ≤0.5）取得 57.06% 平均成功率，比最强基线 ILA++（46.99%）高 10.07 点；CIFAR-10（VGG-19 代理、7 个目标、ε=4/255）为 62.82% 对 58.94%（+3.88 点）。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | ImageNet：ResNet-50；CIFAR-10：VGG-19（含 BN）；附录：ViT-B、DeiT-B、Swin-B、MLP Mixer-B | §5.1、Appendix A |
| 评测模型 | ImageNet 13 个：ResNet-50（另训）、ResNet-152、DenseNet-121、WRN-101、Inception v3、RepVGG-B1、VGG-19、MLP Mixer-B、ConvNeXt-B、ViT-B、DeiT-B、Swin-B、BEiT-B；CIFAR-10 7 个：VGG-19、ResNet-18、WRN、ResNeXt、DenseNet、PyramidNet、GDAS；另测 4 个鲁棒模型与两类防御（随机平滑、NRP） | §5.1、Table 1–3 |
| 数据集 | CIFAR-10 全测试集；ImageNet 验证集随机 5000 张；尺寸 32×32 / 224×224（无 crop） | §5.1 |
| ε / 步数 / 步长 | untargeted ℓ∞；ε=8/255（ImageNet）、4/255（CIFAR-10）；T=100；步长 1/255（两数据集同）；§4 分析另用步长 ε/100；每步裁剪到 [0,1] | §5.1 |
| 基线 | I-FGSM、MI-FGSM、DI²-FGSM、TI-FGSM、SI-FGSM、SGM、LinBP、Admix、TAIG-R、NAA、ILA++；组合 MI-FGSM / DI²-FGSM / Admix；鲁棒模型表列 NAA、ILA++、DI²-FGSM | §5.1–5.3 |
| 计算预算是否对齐 | 与 I-FGSM 同为 T=100 次迭代，单阶段目标无预先 guide 阶段；对 ILA++/NAA 计算梯度时给 benign 样本加 σ=0.05 高斯噪声作对照；未报 FLOPs、墙钟、种子与方差 | §3.2、§5.1 |

`[我的]` 方向必录项：目标函数 `max_{‖Δx‖p≤ε} L(g(h(x+Δx)/γ + (1−1/γ)h(x)), y)`（式 3，等价于 `L(g(h(x)+(1/γ)(h(x+Δx)−h(x))), y)`）；权重只有 γ（decay factor，`1/γ=1` 退化为基线多步攻击；主实验取 `0.1≤1/γ≤0.5`，建议 `γ≥2`，无逐模型取值表）；特征目标层：ImageNet ResNet-50 取「第二个 ResNet meta layer 最后一个 building block 的输出」，CIFAR-10 VGG-19 取「第四个 VGG block 的输出」，附录代理取「前两个 block」；约束为 untargeted ℓ∞，无 mask、无语义约束。目标只有单一衰减项，无多目标项权重；分项消融无独立表格，只有层位置（Fig. 5）与 γ（Fig. 6）两张曲线图。

## 方法

- 两阶段 ILA 的问题：先在特征空间定方向引导 `v=z_h^(u)−z_h^(0)`，再最大化标量投影 `vᵀ(h(x+Δx)−h(x))`（式 2）；所得中间层扰动方向与 v 不可控地偏离，Fig. 1 的快速实验显示偏离越大、受害模型预测损失越低（VGG-19、CIFAR-10 示意） —— [Method](method.md)
- ILPD 目标（式 3）：不走「先 guide 再放大投影」两阶段，而是在单阶段优化中最大化「衰减后特征」的分类损失：`L(g(h(x+Δx)/γ+(1−1/γ)h(x)), y)`；γ>1 时被喂给 g 的扰动是原扰动的 1/γ，等价于要求原中间层扰动在方向对齐的同时模长比 guide 大 γ 倍 —— [Method](method.md)
- 与 baseline 的关系：`1/γ=1` 时退化为普通基线多步攻击（I-FGSM）；建议 `0.1≤1/γ≤0.5`（即 γ≥2），过大（γ≫10）因 g 非线性不能保证损失同步放大 —— [Method](method.md)
- 梯度对齐解释（式 4–5）：输入梯度可拆成 `∇_x h · (∏D_i W) · ∇_z L`；ILPD 用衰减特征 `z̃_h^(j)=1/γ z_h^(j)+(1−1/γ)z_h^(0)` 处的梯度替代 `z_h^(j)` 处梯度，使跨模型的输入梯度余弦相似度更高（Fig. 4(a)），100 步时成功率相对 I-FGSM +4.00 点（Fig. 4(b)，图读数） —— [Method](method.md)
- 实现：以 I-FGSM 为后端，T=100、步长 1/255；官方代码 https://github.com/qizhangli/ILPD-attack 使用 timm 模型；未使用随机输入变换 —— [Experiment](experiment.md)

`[我的]` 与方向归属：改动落在被优化的特征层目标本身（把分类损失的自变量从 h(x+Δx) 换成衰减后的 `(1/γ)h(x+Δx)+(1−1/γ)h(x)`），优化器仍是普通 sign 梯度迭代；拿掉 γ（令 γ=1）或换回朴素梯度上升，主张对应的仍是目标构造层面的改动，故归 `advanced-objective`。它不改变每步输入图像（不归 input-transformation-based），也不只改梯度估计/归一化/动量（不归 gradient-based）；不涉及第二模型或集成的 loss 形式（不归 ensemble）。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` ImageNet 平均 57.06%，比次优 ILA++ 高 +10.07% | `[我的]` 复算 13 列均值：ILPD 57.06、ILA++ 46.99（差 10.07）、NAA 46.36（+10.70）、DI²-FGSM 46.88（+10.18）、I-FGSM 22.36（+34.70），逐列 ILPD 均最高 | Table 1、§5.2 | 单次，未报方差 | 同 ε=8/255、T=100、步长 1/255；**均值含同架构 ResNet-50 目标** |
| `[作者]` CIFAR-10 平均 62.82%，比次优高 +3.88% | `[我的]` 复算 7 列均值：ILPD 62.82、ILA++ 58.94（+3.88）、LinBP 56.12（+6.70）、NAA 54.10（+8.72）、I-FGSM 48.62（+14.20） | Table 2、§5.2 | 单次 | 同 ε=4/255、T=100；**均值含同架构 VGG-19 目标** |
| `[作者]` 去掉同类目标后的纯迁移 | `[我的]` 复算：Table 1 去掉 ResNet-50 列后 ILPD 54.82 vs ILA++ 44.63（+10.19）、NAA 44.05（+10.77）；Table 2 去掉 VGG-19 列后 ILPD 59.37 vs ILA++ 55.47（+3.90）、LinBP 52.45（+6.92）、NAA 51.25（+8.12） | Table 1–2 | 单次 | 与含同类目标的口径不同，引用须注明是否剔除 |
| `[作者]` 鲁棒模型平均 24.66%，对 NAA +4.13% | `[我的]` 复算 4 列均值：ILPD 24.66、NAA 20.53（+4.13）、ILA++ 18.68（+5.98）、DI²-FGSM 17.64（+7.02）、I-FGSM 10.55（+14.11；原文写 10.56） | Table 3、§5.2 | 单次 | 同 ImageNet 设定；robust 模型来自 timm 与开源仓库 |
| `[作者]` 对 I-FGSM 的绝对增益：MLP-Mixer +20.82%、ConvNeXt +34.86%、Vision Transformer 平均 +19.14% | `[我的]` 复算：Mixer-B 29.82−9.00=20.82；ConvNeXt-B 44.54−9.68=34.86；ViT/DeiT/Swin/BEiT 增益 16.00/17.56/21.72/21.28，均值 19.14，均吻合 | Table 1、§5.2 | 单次 | 点差，不是相对百分比 |
| `[作者]` 与已有方法组合：MI-FGSM 28.57→59.84（+31.27）、DI² 46.88→63.23（+16.35）、Admix 35.59→60.28（+24.69），DI²+ILPD 最高 63.23% | `[我的]` 复算 Table 4 与 Table 1 对应基线一致；相对 ILPD 单独 57.06，组合增益 +2.78 / +6.17 / +3.22 | Table 4、§5.3 | 单次 | 同 ImageNet 设置，I-FGSM 后端；组合收益不能记到 ILPD 单方法 |
| `[作者]` 附录：4 种 Transformer/MLP 代理下 ILPD 平均优于 NAA/ILA++ | `[我的]` 复算 12 列（剔除同架构目标列）均值：ViT-B 46.63 vs NAA 43.52（+3.11）；DeiT-B 44.28 vs 35.35（+8.93）；Mixer-B 41.72 与复算 41.71 差 0.01（vs 35.93，+5.79）；Swin-B 36.77 vs 21.41（+15.36）；**逐列并不全胜**（如 ViT-B 代理下 DenseNet-121 43.78 < NAA 45.74） | Table 5、Appendix A | 单次 | 平均剔除同架构目标；与 Table 1 的 13 列均值口径不同 |
| `[作者]` 对随机平滑与 NRP 防御：平滑 ResNet-50 12.90%（NAA 11.84、基线 7.20）；NRP 净化后 20.03%（DI² 14.54、基线 9.39） | `[我的]` PDF 仅正文段，无对应表格或图；未报方差与逐模型值 | §5.2 末段 | 文字声称，无法从表复核 | 攻击对象/参数细节未在表内展开 |
| `[作者]` 目标层位置消融：ImageNet ResNet-50 前 11 层（「0」到「3-3」）任选平均 >53%，层 0 为 53.12%，均高于 ILA++/NAA/LinBP；CIFAR-10 VGG-19 同理 | `[我的]` Fig. 5(a)(b) 折线图，无逐位置数值表；正文只给上述几个数字 | Fig. 5、§5.4 | 图读数 | 固定代理与超参；层选变化=换代理耦合 |
| `[作者]` γ 消融：1/γ<1 恒优于基线（1/γ=1）；ImageNet 最优 1/γ=0.1（γ=10），CIFAR-10 最优 1/γ=0.3（γ=10/3）；γ>10 留待未来 | `[我的]` Fig. 6(a)(b) 曲线，无逐点表 | Fig. 6、§5.4 | 图读数 | 固定代理；主表未报每个模型具体 γ |

## 局限

- `[作者]` 无独立局限节；结论仅泛称可迁移性与组合有效；§5.4 承认未细调 γ、γ>10 的效果留作未来工作。
- `[作者]` 全文未报种子数、重复次数与方差（仅 Fig. 3/4 的十条模型对曲线有标准差阴影）；Table 1–5 按单次运行看待。
- `[我的]` 平均口径不一致：Table 1 的 13 列、Table 2 的 7 列都含与代理同架构的另训模型（ResNet-50 83.96 / VGG-19 83.52），而 Table 5 明确按 "victim models different from the substitute model" 剔除同架构列；两组平均数不能直接横比。
- `[我的]` Table 5 平均领先但非逐列全胜：ViT-B 代理下多个 CNN 列 ILPD 低于 NAA（DenseNet-121 43.78 vs 45.74、Inception v3 44.02 vs 46.56、RepVGG-B1 44.60 vs 44.98、VGG-19 44.36 vs 46.36），平均优势主要由 Swin-B/DeiT-B 等列拉开。
- `[我的]` 无分项消融表：目标只有 γ 一项，层位置与 γ 的消融只有曲线图；方向规则要求的「分项消融表」在本篇无表格可依，精确到 0.1 的层/γ 数值都不存在。
- `[我的]` 特征目标与代理模型耦合：主表对每个代理只用一个切分层，换层=换代理；Fig. 5 只在一个固定代理内看层，Appendix A 用四种代理但固定「前两个 block」，没有「同层跨代理」的交叉对照。
- `[我的]` 攻击设定单一：只做 untargeted ℓ∞、无 targeted/L2、无自适应防御（专门针对 ILPD 设计）；随机平滑与 NRP 只有一段文字，无表无方差；CIFAR-10 用全测试集、ImageNet 仅 5000 张子集且无 crop，限制外推。
- `[我的]` 算力只给「同为 T=100、单阶段」的论证与 V100 一句，没有墙钟/FLOPs；每步仍要同时算 `h(x+Δx)` 与 `h(x)` 并回传 g，实际开销未与 ILA++/NAA 或基线逐项对齐；ILA++/NAA 被加了 σ=0.05 高斯噪声，其他基线直接采用官方实现。
- `[我的]` 「方向对齐且模长更大」的理论解释依赖 g 的非线性（γ 大时 γ 倍特征扰动不等价于 γ 倍损失）；多数证据是 Fig. 1/2 的 VGG-19 CIFAR-10 小规模示意，不是全基准定量。

## 待核

- **γ 的逐模型取值**：主实验仅说「with γ tuned in the range satisfying 0.1≤1/γ≤0.5」，未给 Table 1/2 每个模型的具体 γ；Fig. 6 只报 ImageNet 最优 1/γ=0.1、CIFAR-10 最优 0.3；Appendix A 固定 1/γ=0.1。复现时应把「范围 + 图最优」与「主表未报」分开写。
- **Table 5 的 Mixer-B 平均数**：印刷值 41.72%，按 12 个非同类列复算为 41.71%（差 0.01，疑舍入）；其余三行均值（46.63 / 44.28 / 36.77）与 12 列复算一致。
- **Table 3 I-FGSM 均值**：印刷 10.56%，四列（11.68+10.88+9.10+10.56）/4 = 10.555%，舍入到 10.55 或 10.56 均可，正文按 10.56。
- **§4 分析的数据集与设置**：§4 用十个 VGG-19 模型对、步长 ε/100，但未说明是 CIFAR-10 还是 ImageNet、ε 取多少；Fig. 3/4 的阴影是十对模型的标准差，非种子的标准误。
- **§4 的 +4.00% 口径**：Fig. 4(b) 写 100 步时 ILPD 对 I-FGSM +4.00 点，未指明是某一对模型、均值还是特定指标；只能作图读数。
- **防御试验细节**：「random smoothing 12.90% / NAA 11.84% / baseline 7.20%」「NRP 20.03% / DI2 14.54% / baseline 9.39%」只在 §5.2 末段出现，未说明平滑 σ、NRP 参数、评测子集与是否同预算，无法从表格复核。
- **random smoothing 处 baseline 指谁**：§5.2 写「second best method (NAA) and baseline show 11.84% and 7.20%」，baseline 应指 I-FGSM，但同段未显式展开；NRP 的 baseline 9.39 也未点名。
- **图 1/2 实验范围**：Fig. 1 用 CIFAR-10 的 VGG-19 代理 + 同 h 的 VGG-19 受害模型（特意做成同 h），ILA guide 由 10 步 I-FGSM 得到；Fig. 2 的 ILPD 点为 1/γ∈{1.0,0.9,...,0.1}，是单一设置示意，不能当作跨模型统计。
- **代码默认值未核**：论文给出 https://github.com/qizhangli/ILPD-attack ，仓库存在（master 分支 README 可读）；但本次抓取 attack 脚本失败，README 未列 γ、目标层或步长默认值；代码级默认参数待核，不得把论文的「tuned」写成某个固定值。
- **符号/单位**：全文多处「+10.07%」「+3.88%」实为百分点差；「γ≥2」「0.1≤1/γ≤0.5」是建议范围而非逐实验设定；「1/γ」与「γ」在图上用 1/γ，正文也用「γ×」表述，引用要统一注明。

## 覆盖

本文 9 节、11 张图表文件，覆盖第 1–13 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 2 页）、[Experiment](experiment.md)（第 6 页）、[Conclusion](conclusion.md)（第 9 页）、[Acknowledge](acknowledge.md)（第 10 页）、[Reference](reference.md)（第 10 页）、[Appendix](appendix.md)（第 13 页）。

图表：[assets/index.md](assets/index.md)（11 个文件）。
