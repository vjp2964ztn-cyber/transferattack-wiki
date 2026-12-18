---
type: Digest
title: '速览：Foolmix: Strengthen the Transferability of Adversarial Examples by Dual-Blending and Direction Update Strategy'
description: 'Foolmix 在每次迭代把图与随机像素块混合、把真标签梯度与随机他类标签梯度混合，并在每轮按 top-k 分类做一次远离原类边界的方向更新；ImageNet 2000 张、ε=16、T=15、单代理下四代理平均黑盒 ASR 71.26%（Foolmix31）对 Admix 61.42%，但每步梯度数 30 对 15 未对齐算力。'
status: draft
coverage: full
paper_title: 'Foolmix: Strengthen the Transferability of Adversarial Examples by Dual-Blending and Direction Update Strategy'
generated:
  by: workbuddy/agent
  at: 2026-12-18T18:10:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-16T00:00:00+08:00
---

# 速览：Foolmix: Strengthen the Transferability of Adversarial Examples by Dual-Blending and Direction Update Strategy

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet ILSVRC2012 验证集 2,000 张、ε=16、T=15、α=1.6、MI-FGSM 框架、untargeted、单代理的设定下，Foolmix31 在 Inc-v3 / RN101 / MN-v3 / RegN 四个代理上的黑盒平均 ASR 分别为 56.8 / 76.1 / 72.5 / 79.6%，四代理合计 **71.26%**，对 Admix 的 61.42% 高 **+9.84 点**（Foolmix13 为 66.21%，+4.79）；组合 TIDIM 后 Inc-v3 代理的 Foolmix-TIDIM31 黑盒平均 **61.32%** 对 Admix-TIDIM 的 52.85%（+8.47，我按 Table IV 复算）。`[我的]` 增益伴随算力差：每步梯度查询数 Foolmix31 = n·m·(1+z) = **30**、Foolmix13 = **20**，Admix = 15、SNIM = 5、DIM/TIM = 1，预算未对齐。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 单模型：Inc-v3、ResNet-101 (RN101)、MobileNet-v3-large (MN-v3)、RegNet-y-32gf (RegN)；防御表另用四个代理等权平均 logits 的集成源 | [§4.1，PDF 第 5–6 页](experiment.md)；[§4.D 与 Table V，PDF 第 7–8 页](experiment.md) |
| 评测模型 | 12 个正常训练模型：4 个代理作白盒，另 8 个黑盒 = VGG16、VGG19、DenseNet-161、EfficientNet-b7 + ViT-B/16、DeiT-B、ConViT-B、PiT-B；防御 = HGD、FD、JPEG、RS、NRP 与 3 个对抗训练模型 Def_linf4 / Def_linf8 / Def_l2-3（ResNet-50） | [§4.1，PDF 第 6 页](experiment.md)；[Table III，PDF 第 6 页](experiment.md)；[Table V，PDF 第 8 页](experiment.md) |
| 数据集 | ILSVRC2012 验证集 2,000 张、1,000 类随机选类，经交叉筛选 100% 被所有模型认对且平均 top-1 置信度 >90%；附加 CIFAR-10 / GTSRB / Food-101 各 2,000 张 | [§4.1，PDF 第 5–6 页](experiment.md)；[§4.H 与 Table XII，PDF 第 12–13 页](experiment.md) |
| ε / 步数 / 步长 | 原文写 ε=16、T=15、α=1.6（=ε/T）、μ=1.0、ℓ∞、untargeted；**原文未标 /255** | [§4.1，PDF 第 6 页](experiment.md)；[Algorithm 1，PDF 第 5 页](method.md) |
| 基线 | DIM（p=0.5）、TIM（7×7 高斯核）、SNIM（m=5）、Admix（m1=5、γ_i=1/2^i、m2=3、η=0.2）、ODIM（p=0.5）及 TIDIM 等组合，均集成进 MI-FGSM | [§4.1，PDF 第 6 页](experiment.md)；[Table IV，PDF 第 7 页](experiment.md) |
| 方法参数 | m=5、δ_i=1/2^i；n×z=3；ζ=0.2；β=1.0；γ=0.1；k=5；随机像素块边长取 1×1；主报 Foolmix13（n=1,z=3）与 Foolmix31（n=3,z=1） | [§4.1，PDF 第 6 页](experiment.md)；[§4.E，PDF 第 8–10 页](experiment.md) |
| 计算预算是否对齐 | **未对齐**：每步梯度数 Foolmix13 = n·m·(1+z) = 1×5×4 = 20，Foolmix31 = 3×5×2 = 30；Admix = m1·m2 = 15；SNIM = 5；DIM/TIM = 1。论文只固定 n×z=3，未做同算力对照 | [式 (4)(5)，PDF 第 4 页](method.md)；[§4.1，PDF 第 6 页](experiment.md)；我按公式计 |
| 无变换对照 | **表中没有纯 MI-FGSM 行**；Table VII 的 β=0,γ=0 是「仅输入混合」不是「无混合」，不能当无变换基线 | [Table III，PDF 第 6 页](experiment.md)；[Table VII，PDF 第 9 页](experiment.md) |

## 方法

- `[作者]` **输入混合（Part I 之一）**：`x′ = δ·x + δ̃·p = δ·(x + ζ·p)`，原图为主、随机像素块 p 为从；p 是 [0,1] 均匀随机 RGB 像素块；改 δ_i（m 个尺度）或换 p 得到混合图集。→ [§III-B 式 (3)，PDF 第 4 页](method.md)
- `[作者]` **梯度混合（Part I 之二）**：对每个混合图同时算原标签 y 的梯度与 z 个随机他类标签的整合梯度 `g_lens = (1/z)Σ∇J(δ·(x+ζ·p), l)`，`ḡ_t = (1/(n·m)) Σ_p Σ_i [∇J(δ_i(x+ζ·p), y) − β·g_lens]`；β=1.0 使两类梯度等比例。→ [§III-B 式 (4)(5)，PDF 第 4 页](method.md)
- `[作者]` **更新**：沿用 MI-FGSM，`g_{t+1} = μ·g_t + ḡ_t/‖ḡ_t‖₁`，`x^{adv}_{t+1} = B_ε(x^{adv}_t + α·sign(g_{t+1}))`。→ [Algorithm 1 第 13–15 行，PDF 第 5 页](method.md)
- `[作者]` **方向更新（Part II）**：每轮开头若真类 y 不在 top-k 预测集 Q 中，取 `f_topk = mean_{q∈Q} f_q`、`ω_c = ∇f_c`，算 `d(x_t)=|f_y−f_topk|/‖ω_y−ω_topk‖₁·sign(ω_y−ω_topk)`，再 `x_t ← x_t − γ·d·α·M/mean(|d|)`（M 为最大像素值，k=5、γ=0.1）；目的不是靠近边界（DeepFool 式）而是远离原类边界。→ [§III-C 式 (6)–(9)，PDF 第 5 页](method.md)
- `[作者]` **动机**：高迁移样本的 top-5 预测在不同模型上分歧（Fig.1 / Table I），作者据此假设「潜空间多类特征」更强迁移；随机像素块对各类置信度几乎相同（Fig.2 / Table II）故可一次近似靠近所有他类边界；针对 Admix 需他类图、方向单一、只逃离原类区域三点缺陷。→ [§III-A，PDF 第 2–3 页](method.md)
- `[我的]` **归属**：Part I 的混合发生在每次迭代前向、直接改变梯度估计点，按方向 R4 归 `input-transformation-based`；它与 Admix 同属「他类信息混合」族。Part II 改的是每步更新方向（且不增加前向），`gradient-based` 也可认领；本篇主贡献是「双混合 + 方向更新」联合，故整体按主贡献放本方向并在此说明。随机他类标签混合同时改动了损失目标，按 `advanced-objective` 也能读，但论文自称 transformation-based 且核心对照是 Admix/DIM/TIM，不单列。→ [§I、§III，PDF 第 2–5 页](method.md)

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` 单变换下 Foolmix31 黑盒迁移最强 | Table III 四代理黑盒平均（11 黑盒目标）：Foolmix31 56.8 / 76.1 / 72.5 / 79.6%；Foolmix13 51.6 / 70.2 / 68.4 / 74.6%；Admix 44.8 / 65.7 / 66.3 / 68.9%；ODIM 44.0 / 64.8 / 65.2 / 68.3%。我按表复算四代理合计 Foolmix31 71.26%、Foolmix13 66.21%、Admix 61.42%、ODIM 60.59% | [Table III，PDF 第 6 页](experiment.md) | 单次，未报种子数 | 同 ε、T、数据集与 MI 框架；但每步梯度 30（31）/20（13）对 Admix 15、SNIM 5、DIM/TIM 1，**预算未对齐**；白盒对角元已排除后再平均 |
| `[作者]` 摘要宣称提升 13.2%（CNN）与 16.9%（ViT） | 按其叙述是相对 Admix 的「largest gap」：我逐代理复算，CNN 黑盒均值的最大单代理差为 Inc-v3 的 13.11（≈13.2），ViT 最大为 RegN 的 16.90；**不是四代理平均**（四代理平均差为 CNN +8.53、ViT +12.12） | [Abstract，PDF 第 1 页](abstract.md)；[§IV.B 正文，PDF 第 6–7 页](experiment.md)；[Table III，PDF 第 6 页](experiment.md) | 单次，未报种子数 | 同一张表可复算；摘要措辞易被读成总体平均，引用时必须写「最大单代理」 |
| `[作者]` 与 TIDIM 组合继续领先 | Inc-v3 代理：Foolmix-TIDIM13 / 31 黑盒平均 57.44 / 61.32% 对 Admix-TIDIM 52.85%（+4.59 / +8.47，正文写 4.5 / 8.4）；作者称对 Admix-TIDIM 最大差 CNN 9.1、ViT 7.4（未见逐项复算） | [§IV.C 与 Table IV，PDF 第 7 页](experiment.md) | 单次，未报种子数 | 同 TIDIM 组合与 T；仍叠加了各方法自身梯度预算差，且 TIDIM 自身 1×（DIM+TIM）与 Foolmix 30 倍查询并存 |
| `[作者]` 突破五种防御与三个对抗训练模型 | 单代理 Inc-v3（Table V）：Foolmix-TIDIM31 五防御均值 73.06% 对 Admix-TIDIM 66.18%（+6.88）；三对抗训练均值 15.20 对 11.17。四代理集成源：Foolmix 89.68 对 Admix 85.14（五防御）；19.53 对 14.40（三对抗训练） | [Table V，PDF 第 8 页](experiment.md) | 单次，未报种子数；防御模型未报 clean accuracy | 同源、同 T、同 TIDIM；ASR 差不能完全归给攻击（领域 R2.1） |
| `[作者]` Part II 与各参数消融 | 去掉 Part II（Table VI）：Foolmix13/31 黑盒平均 Inc-v3 48.5/52.8、RN101 67.5/72.9、MN-v3 67.2/70.5、RegN 71.2/76.4；有 Part II 时对应 51.6/56.8、70.2/76.1、68.4/72.5、74.6/79.6。Table VII：仅输入混合（β=0,γ=0）Inc-v3 正常/防御均值 57.8%/8.6%，RN101 82.6/12.7，MN-v3 80.3/12.0，RegN 82.2/10.6，均高于 Admix 对应值；仅梯度混合（ζ=0,γ=0）明显变差；Part II 最多加 6.1%。Table VIII：Foolmix 在所有 (n,z) 设置下高于 AFmix | [Table VI，PDF 第 8 页](experiment.md)；[Table VII，PDF 第 9 页](experiment.md)；[Table VIII，PDF 第 10 页](experiment.md) | 单次，未报种子数 | 同设置；Table VI 的 Part II 对照是同算力（不增前向），是较干净的一条；Table VII 的 57.8 等是各消融中最高者，选择性较强 |
| `[作者]` top-k 与「同错」 | Table X：Foolmix31 的 NA/NSC/AT 在 k=0 为 4.3/7.7/68.2，k=1 为 2.4/10.0/66.2，k=5 为 2.1/5.8/71.3；Table IX「same mistake / 成功攻击全部目标」Foolmix31 为 2/196、2/601、0/466、1/880（Inc-v3/RN101/MN-v3/RegN），Admix 为 25/86、70/310、91/416、110/435 | [Table X、Fig.10，PDF 第 11 页](experiment.md)；[Table IX，PDF 第 10–11 页](experiment.md) | 单次，未报种子数 | 指标为作者自定义；分母不同（成功攻击数差很多），「同错率更低」不能单独归因于潜特征 |
| `[作者]` 其他数据集与感知质量 | Table XII：作者称 Foolmix13/31 对 Admix 在 CIFAR-10 高 5.7/7.8、GTSRB 3.6/4.6、Food-101 6.1/8.2；Table XIII：SSIM 0.38–0.42、PSNR 17.6–18.1、LPIPS 0.50–0.57，与基线同量级，作者称「不以感知质量为代价」 | [Table XII，PDF 第 13 页](experiment.md)；[Table XIII，PDF 第 13 页](experiment.md) | 单次，未报种子数 | 每个数据集重新独立训练 5 个模型，代理与目标同数据集；属同数据集内迁移，不证明跨数据集泛化（领域 R2）；无种子 |

## 局限

- `[作者]` n 与 z 增大带来更高计算成本，3-to-3 后收益有限（§V）；patch size 取 1×1 是消融后的选择（§IV.E，Fig.7–9）。
- `[我的]` **算力不对等是最大局限**。Foolmix31 每步 30 个梯度查询、Foolmix13 20 个，Admix 15 个、SNIM 5 个、DIM/TIM 1 个；Table III/IV/V 的领先没有按 T·N 对齐，也没有墙钟时间。与 Admix 的 +9.84（四代理平均）里混着 2 倍查询；与 DIM/TIM 的差距更含 30 倍查询。按方向 R2.1，只能作趋势引用。
- `[我的]` **摘要的 13.2 / 16.9 是挑最大单代理差**（Inc-v3 的 CNN、RegN 的 ViT），四代理平均只有 +8.53 / +12.12。摘要与正文「largest gap」措辞一并读可理解，单独引摘要数字会高估总体增益。
- `[我的]` **单次结果、无种子与方差**。随机像素块、随机他类标签、top-k 预测都在每步随机；全文未报种子数、重复次数或 std（Table IX 的 0/466 也看不出稳定性）。按方向 R2.2 这是主要不确定来源。
- `[我的]` **缺无变换基线**。Table III 没有纯 MI-FGSM；Table VII 的 β=0,γ=0 是「仅输入混合」，不是无混合。因此无法把 Part I 的总收益拆成「随机像素块」和「多算的梯度」各自贡献（方向 R2.3）。
- `[我的]` **防御侧缺 clean accuracy**。Table V 的 HGD/FD/JPEG/RS/NRP 与三个对抗训练模型的干净精度未报，ASR 升高不能全归给攻击。
- `[我的]` **跨数据集只到同域内迁移**。Table XII 的 CIFAR-10/GTSRB/Food-101 是各自独立训练代理与目标，仍是同数据集内迁移；领域 R2 要求跨数据集才算，故只能作为「其他数据集也有效」的辅助证据，不能称跨域泛化。
- `[我的]` **「同错」与「多类潜特征」是解释不是直接测量**。Table IX 只统计预测是否相同；没有量测潜特征是否真的多类、也无法排除分母与样本难度的影响。顶多支持「Foolmix 的误分类更分散」。

## 待核

- `[待核]` ε=16 与 α=1.6 全文未写「/255」；按 ImageNet 常见口径应为 16/255，但原文只写 ε=16，引用时必须注明原文写法。
- `[待核]` 每步梯度数的精确实现：Foolmix13 为 n·m·(1+z)=20、Foolmix31 为 3×5×2=30，按式 (4)(5) 推；论文未给前向/反传次数或代码链接，是否共享一次前向需复现核对。
- `[待核]` Table III/IV 数值表为图形化表格，PDF 文本层无法抽取；本页均值由我按 PDF 图像逐格誊录后复算（四代理黑盒均值与正文 51.6/56.8、70.2/76.1、68.4/72.5、74.6/79.6 一致）。摘要 13.2/16.9 与逐代理最大差的对应（13.11/16.90）是复原解释，作者未给计算式。
- `[待核]` 随机像素块与随机标签的采样分布未细说：他类标签是否从 999 个非 y 类均匀抽、是否每步重抽、patch 位置是否随机，§III-B/§4.1 只给符号与 n×z=3。
- `[待核]` 官方代码是否公开、实现是否与 Algorithm 1 一致（尤其 Eq.(9) 的 mean(|d|) 归一化与每轮先做 Part II 的触发条件）未见说明。
- `[待核]` Table V 防御模型 clean accuracy 未报；RS/NRP 等认证或预处理防御的干净精度影响无法扣除。
- `[待核]` Table V 的「集成模型设置」用四个代理等权融合 logits 作攻击源，它是否参与过其它实验、如何与单代理结果对齐，正文没有展开；集成源下的 ASR 不能当成单代理数字。

## 覆盖

本文 8 节、11 张图表（Fig.1–11，Table I–XIII 为表格），覆盖第 1–15 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Acknowledge](acknowledge.md)（第 14 页）、[Conclusion](conclusion.md)（第 13 页）、[Reference](reference.md)（第 14 页）。

图表：[assets/index.md](assets/index.md)（21 个文件：11 张裁切图 fig1–fig11 + 10 张 PDF 内嵌图 page-*）。
