---
type: Digest
title: 速览：Ensemble Diversity Facilitates Adversarial Transferability
description: SMER 把集成攻击拆成「每步只用一个代理的随机小批量扰动 + 用奖励信号经 SGD 更新集成权重」，主张不压制代理间梯度差异、反而放大差异。4 个 CNN 代理 + TI-DIM 下，对 3 个对抗训练模型平均 ASR 96.4% vs SVRE 93.0%，对 3 个鲁棒 ViT 83.3% vs 71.6%。每个外层迭代有 K=4M 个内层步，算力约为基线 4 倍且原文未报；单次运行无种子，数据集规模未写。
status: draft
coverage: partial
paper_title: Ensemble Diversity Facilitates Adversarial Transferability
generated:
  by: workbuddy/agent
  at: 2026-12-28T22:50:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-26T00:00:00+08:00
---

# 速览：Ensemble Diversity Facilitates Adversarial Transferability

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet-compatible 数据集（规模与张数原文未写）、ε=16/255、T=10 的设定下，对 4 个 CNN 代理（Inc-v3、IncRes-v2、Res-101、Inc-v4）做 SMER（随机小批量扰动 + 集成重加权），以 TI-DIM 为基攻击时：对 3 个对抗训练模型的平均 ASR 为 96.4%（SVRE 93.0%、AdaEA 82.2%、Ens 83.1%），对 3 个鲁棒 ViT 为 83.3%（SVRE 71.6%、AdaEA 62.0%、Ens 57.9%）；在 Res-18、Inc-v3、ViT-T、DeiT-T 的混合集成上，TI-DIM 对 5 个 CNN 平均 95.3%（SVRE 82.0%）/ 对 6 个 ViT 平均 84.6%（AdaEA 55.6%）。`[我的]` 每个外层迭代有 K=4M 个内层步（M=4 时 16 步，基线每步一次集成反传），算力约为基线的 4 倍而原文未报算力/时间；主表全是单次运行、无种子与方差，引用前须把这些限制一起带上。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 表 1/3：4 个正常训练 CNN（Inc-v3、IncRes-v2、Res-101、Inc-v4）；表 2：混合 4 模型（Res-18、Inc-v3、ViT-T、DeiT-T）；表 4：3–4 个模型的 Only CNNs / Only ViTs / Mix 三种集成 | [§4.1，PDF 第 5 页](experiment.md)；[表 1–4，PDF 第 5–7 页](experiment.md) |
| 评测模型 | 表 1：3 个对抗训练（Inc-v3ens3、Inc-v3ens4、IncRes-v2ens）+ 6 个输入变换防御（R&P、NIPS-r3、Bit-R、JPEG、FD、ComDefend）+ 3 个鲁棒 ViT（RVT-S*、Drvit、Vit+DAT）；表 2：5 个 CNN（Res-50、WRN101、Inc-v4、BiT-50、BiT-101）+ 6 个 ViT（ViT-B、ViT-S、DeiT-B、DeiT-S、Swin-B、Swin-S）；表 4：3 个 CNN（Res-50、WRN50-2、Bit-101）+ 3 个 ViT（ViT-B、DeiT-B、Swin-B） | [表 1–4，PDF 第 5–7 页](experiment.md) |
| 数据集 | 原文只写「ImageNet-compatible datasets [30]」；张数、是否 NIPS 2017 的 1000 张、是否筛选均未写，[30] 引的是 ILSVRC2015 论文而非 NIPS 2017 数据集说明 | [§4.1 Datasets，PDF 第 5 页](experiment.md) |
| ε / 步数 / 步长 | ε=16/255，T=10，α=ε/10；动量衰减 1.0；平移核 5×5；内层步数 K=4×模型数（M=4 → K=16）；内层步长 β=α；内层动量衰减=外层衰减 | [§4.1 Parameters，PDF 第 5–6 页](experiment.md) |
| 权重优化 | 集成权重 ω 用 SGD 更新，lr=0.02；奖励 R 经 J_R=−ln(R) 变换后最小化 | [§3.3，PDF 第 4–5 页](method.md)；[§4.1 Parameters，PDF 第 6 页](experiment.md) |
| 基线 | Ens（logits 等权集成）、SVRE、AdaEA，各配 4 个基攻击 I-FGSM / MI-FGSM / TIM / TI-DIM | [§4.1，PDF 第 5 页](experiment.md) |
| 计算预算是否对齐 | **未对齐且未报**：SMER 每外层迭代跑 K=4M 个内层步（每步 1 次反传 + 奖励要过全部 M 个模型的前向），基线每外层迭代 1 次集成反传；原文没有 FLOPs、耗时或相对算力表 | [算法 1，PDF 第 3 页](method.md)；[§4.1 Parameters，PDF 第 6 页](experiment.md) |

## 方法

- `[作者]` **随机小批量扰动（stochastic mini-batch perturbing）**：外层第 t 步内，先初始化内部扰动 x̃₀=x̂_t，然后跑 K 个内层步；每个内层步随机（或按序列）选一个代理 f_{ξ_k}，只对它算梯度并走一步 x̃_{k+1}=Clip(x̃_k+β·sign(g̃_{k+1}))；K 步后把内层累计梯度 g̃_K 接进外层动量，走外层一步 x̂_{t+1}。不把 M 个代理的梯度平均，而是让每个代理各自把扰动往自己的方向推。→ [§3.2 式 (3)–(5)，PDF 第 4 页](method.md)；[算法 1，PDF 第 3 页](method.md)
- `[作者]` **集成重加权（ensemble reweighing）**：把集成权重 {ω₁,…,ω_M} 当作可优化变量，每个内层步算奖励 R=J(∑ω_i f_i(x̃_k), y)，经 J_R=−ln(R) 变换后用 SGD 更新 ω，让对当前攻击更有用的代理权重变大。→ [§3.3 式 (6)–(8)，PDF 第 4–5 页](method.md)
- `[作者]` **总目标**：x̂ = arg max_x J(ω_ξ f_ξ(x), y) − J_R(∑ω_i f_i(x), y)，即一边最大化当前被选代理的攻击损失，一边通过权重把集成整体损失压低。→ [式 (8)，PDF 第 5 页](method.md)
- `[作者]` **不约束代理间多样性**：与 SVRE 用 SVRG 压低梯度方差、AdaEA 用 disparity-reduced filter 融合输出相反，SMER 不要求各代理的扰动收敛到同一方向；作者在 Fig 1(a) 用「单步只走一个模型」对比 SVRE/AdaEA 的「整批平均」，在 Fig 1(b) 给出混合集成下基线 ASR 下降的示意。→ [§1，PDF 第 1–2 页](introduction.md)；[Fig 1，PDF 第 1 页](introduction.md)
- `[作者]` **插件式**：SMER 可套在 I-FGSM / MI-FGSM / TIM / TI-DIM 上，只需替换内层梯度来源与权重更新。→ [§3.3 与算法 1，PDF 第 3–4 页](method.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 同构 CNN 集成（4 CNN）下全面超过 Ens/SVRE/AdaEA | TI-DIM 三组防御均值：对抗训练 96.4 vs 93.0 / 82.2 / 83.1；输入变换 97.7 vs 90.2 / 86.4 / 83.0；鲁棒 ViT 83.3 vs 71.6 / 62.0 / 57.9（顺序 SVRE/AdaEA/Ens） | [表 1，PDF 第 5 页](experiment.md) | 单次、无种子数 | 同 4 代理、同 ε=16/255、T=10；`[我的]` SMER 内层步数是基线 4 倍，算力未对齐 |
| `[作者]` 弱基攻击上增益更大 | I-FGSM：对抗训练 49.2 vs 34.0 / 28.6 / 22.4；输入变换 60.3 vs 44.9 / 49.3 / 32.5；鲁棒 ViT 41.1 vs 34.5 / 37.2 / 28.6 | [表 1，PDF 第 5 页](experiment.md) | 单次、无种子数 | 同上；`[我的]` 正文说「比 Ens/SVRE/AdaEA 高 26.8/15.2/20.6 点」只指对抗训练组，不是三组通用 |
| `[作者]` 混合集成（Res-18、Inc-v3、ViT-T、DeiT-T）上仍领先 | MI-FGSM：CNN 均值 90.8 vs 85.4 / 82.4 / 81.8；ViT 均值 88.4 vs 74.8 / 82.4 / 78.5。TI-DIM：CNN 95.3 vs 82.0 / 75.4 / 73.0；ViT 84.6 vs 55.7 / 55.6 / 45.7 | [表 2，PDF 第 6 页](experiment.md) | 单次、无种子数 | 同 4 代理、同预算问题；`[我的]` I-FGSM 的 ViT 均值 75.6 vs AdaEA 75.4 只高 0.2 点，Swin-S 上 63.5 低于 AdaEA 66.6 |
| `[作者]` 目标攻击上大幅领先 | TI-DIM 三目标均值 27.3 vs SVRE 5.1 / AdaEA 2.6 / Ens 2.3；TIM 15.8 vs 4.0 / 1.0 / 1.7 | [表 3，PDF 第 6 页](experiment.md) | 单次、无种子数 | 目标标签选择协议未写；`[我的]` 所有方法绝对 ASR 都很低（≤31.2），表 3 题注写「four attack baselines」但只列了 TIM/TI-DIM |
| `[作者]` 三类集成上均超过 AdaEA，且集成数越多增益越大 | 表 4（MI-FGSM，6 组配置）：SMER 对 AdaEA 在 CNN 目标 +5.1 至 +12.5 点、在 ViT 目标 +8.7 至 +14.0 点 | [表 4，PDF 第 7 页](experiment.md) | 单次、无种子数 | 只比 AdaEA、只用 MI-FGSM；`[我的]` 不同行换的是模型集合而不只是模型数，「模型数越多增益越大」与「换了模型」混杂；正文写「up to 12.5%, 18.1%, 13.9%」，表 4 的 Mix 最大差是 14.0（85.7−71.7） |
| `[作者]` 两个组件逐步提升，随机选择模式优于顺序模式 | Fig 5：Base < Base+RE < Base+RE+MB；随机模式比顺序模式约 +5% | [Fig 5 与 §4.5 Ablation study，PDF 第 8 页](experiment.md) | 仅柱状图，正文无数值；只测 I-FGSM/MI-FGSM/TIM、只对 3 个对抗训练目标取均值 | `[我的]` 没有对 K、权重学习率、奖励变换做敏感性实验；没有在 ViT 或混合集成上做消融 |
| `[作者]` 扰动差异（discrepancy）更大、平均损失更高、注意力改变更大 | Fig 4(a) SMER 的 discrepancy 高于 SVRE/AdaEA；Fig 4(b) SMER 平均损失更高；Fig 3 末步 SSIM：SMER 0.4274–0.5151 vs SVRE 0.7112–0.8231 | [Fig 3–4，PDF 第 8 页](experiment.md) | 定性曲线/热力图，无表格数值；Fig 3 仅 2 张图、4 组对比 | `[我的]` SSIM 是相对原图注意力图的相似度，越低差异越大；只作机制佐证，不能当迁移率的因果证据 |

## 局限

- `[作者]` 全文未设 Limitations 小节；结论只重申 SMER 在同构/异构攻击上均优、且与高差异集成代理配合时更具攻击性。→ [§5 Conclusion，PDF 第 8 页](conclusion.md)
- `[作者]` 承认方法不压制代理间差异，并把 discrepancy 上升解释为「约束下的收敛困难与有限步数」，但没有给出何时该压制、何时该放大的判据。→ [§4.5 Discrepancy，PDF 第 8 页](experiment.md)
- `[我的]` **算力没有对齐也没有报告**：K=4M 个内层步让 SMER 每个外层迭代的反传次数是基线的 4 倍（M=4 时 16 vs 1 次集成反传），奖励还要每内层步过全部 M 个代理的前向；把 T 或内层步数加给基线（例如 T=40 的 Ens）能否补上差距，原文没有对照。
- `[我的]` **主表全是单次运行，无种子数、方差或重复次数**；表 2 中 I-FGSM 的 ViT 均值 75.6 vs 75.4、Swin-S 63.5 vs 66.6 这类 0.2–3 点的差异没有噪声尺度，不能称显著。
- `[我的]` **数据集不可复核**：只写「ImageNet-compatible datasets [30]」，没有张数、筛选条件与目标标签；[30] 是 ILSVRC2015 的论文，不是 NIPS 2017 对抗样本数据集的标准引用，别篇的 1000 张结果不能直接横比。
- `[我的]` **「强化学习」的成色很薄**：没有策略、价值函数、状态转移或轨迹采样；实际只是把标量奖励 R 经 J_R=−ln(R) 后交给 SGD 更新权重，本质是「用攻击损失做元梯度/在线权重学习」。权重是否归一化、是否可为负、初始化方式、按图还是按数据集共享，原文都未交代。
- `[我的]` **奖励与权重的符号/量纲有歧义**：R 本身是交叉熵损失（越大越差），文中写「maximize R」又说 J_R=−ln(R) 是「最小化的损失」，当 R>1 时 −ln(R)<0，SGD 的最小化方向与「最大化损失」是否一致无法从文中确认；式 (8) 还出现「max J(·) − J_R(·)」这种把损失与奖励相减的写法。
- `[我的]` **公式与算法不一致**：式 (4) 的内层步用 α，算法 1 第 13 行用 β（正文说 β=α）；式 (3) 写 δ*=inf_x G(x) 但 G 的定义在下一段；算法 1 第 9 行用单个模型 logits 乘权重、第 11 行奖励又用全体加权和，两处「当前 logits」口径不同。
- `[我的]` **基线复现偏弱**：AdaEA 在表 1 的 MI-FGSM 对抗训练组只有 37.0，低于 Ens 的 44.0；SVRE 在表 2 的 I-FGSM 的 ViT 均值 49.3，低于 Ens 的 55.8。作者称「identical implementations」，但没有说明是否用了原作者的官方权重与超参，SMER 相对这些基线的优势可能部分来自复现差异。
- `[我的]` **Fig 1(b) 的配置与数字对不上表 2**：图注说「based on TI-DIM」，但图中 Mix 的 CNN 目标 SVRE/AdaEA/SMER 为 73.1/73.3/90.5、ViT 为 41.0/43.0/74.4，而表 2 的混合集成 TI-DIM 均值为 82.0/75.4/95.3 与 55.7/55.6/84.6；图用的集成集合与数据未说明。
- `[我的]` **表 4 的「集成数越多增益越大」被模型集合混杂**：Only CNNs 的 3 模型（Res-18、Inc-v3、BiT-50）与 4 模型（再加 Inc-v4）不是嵌套同一集合的对照，Mix 的 3 行也各不相同；且表 4 只与 AdaEA 比，没有 Ens/SVRE。
- `[我的]` **表 3 题注与内容不符**：题注写「with four attack baselines respectively」，表内只有 TIM 与 TI-DIM 两行；目标攻击的目标标签怎么选、是否每个方法用同一批目标也未写。
- `[我的]` **缺少白盒成功率**：所有表只报黑盒目标的 ASR，没有报对抗样本在 4 个代理上的白盒成功率，无法确认 SMER 在追求迁移性时没有牺牲白盒有效性。

## 待核

- `[待核]` **数据集规模与来源**：§4.1 只写「ImageNet-compatible datasets [30]」，未写张数、是否 1000 张、是否 NIPS 2017 的 1000 张子集、是否筛过「所有模型都分对」。
- `[待核]` **K 的取值与计数方式**：「K are four times of model number」按 M=4 推 K=16，但算法 1 的 k 循环在 t 循环内，每个外层迭代都跑 K 步；表 4 的 M=3/4 时是否 K=12/16 原文未逐一说明。
- `[待核]` **权重的约束与共享范围**：ω 是否 softmax/归一化、是否允许负值、如何初始化（算法 1 第 3 行「Initialize ensemble surrogates ω_f(x)」表述不清）、是否每张图单独优化。
- `[待核]` **奖励变换 J_R=−ln(R) 的推导与符号**：R 为交叉熵损失时，最大化 R 与最小化 −ln(R) 的关系；原文没有给出推导。
- `[待核]` **正文 16.1 与表 1 的 16.2**：§4.2 说 MI-FGSM 相对 SVRE 的输入变换组增量为 16.1%，表 1 为 81.6−65.4=16.2。
- `[待核]` **正文 13.9 与表 4 的 14.0**：§4.5 说三类集成最多领先 AdaEA 12.5%、18.1%、13.9%，表 4 的 Mix 最大差为 85.7−71.7=14.0。
- `[待核]` **Fig 1(b) 的集成配置**：图中 Mix 与 Only CNNs 的代理集合、样本数未写，数字与表 2 不一致。
- `[待核]` **目标攻击的设置**：目标标签如何选、是否每个方法共享、目标攻击的「four attack baselines」为何只剩两行。
- `[待核]` **ASR 定义**：未写是「预测为非真实类」还是「预测为指定类」；非目标攻击按惯例是前者。
- `[待核]` **随机种子与重复次数**：全文未报；所有表格为单次结果。
- `[待核]` **Fig 4(a) 的 discrepancy 数值与定义细节**：倒数余弦相似度是对哪个梯度（当前步 vs 全集成平均）、是否跨模型/跨迭代平均，正文只有文字描述。

## 覆盖

本文 7 节、26 张嵌入图，覆盖 第 1–10 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 3 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 8 页）、[Reference](reference.md)（第 9 页）。
图表：[assets/index.md](assets/index.md)（26 个文件）。
