---
type: Digest
title: 速览：基于 ViT 的高迁移性黑盒对抗样本生成
description: 基于 ViT 的高迁移性黑盒对抗样本生成 的主张、设定、关键数字与可信边界。翻章节页之前先读这一页。
status: draft
coverage: partial
paper_title: 基于 ViT 的高迁移性黑盒对抗样本生成
generated:
  by: workbuddy/agent
  at: 2026-12-05T16:07:21+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-03T00:00:00+08:00
---

# 速览：基于 ViT 的高迁移性黑盒对抗样本生成

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 T2T-ViT-24 / ViT-B/16 作代理、NIPS2017 的 1000 张 ImageNet 上、ε=8/255、T=50 的 untargeted 设定下，输入侧策略 OptiEncode（Grad-CAM 共识区 ∩ Sobel 高频区增强 + 丢弃非关键 patch）叠加到 MI-FGSM 上，把黑盒 CNN/MLP 的平均 ASR 从 19.83% 提到 25.45%（+5.62 点，ViT-B/16 代理）；ViT→ViT 同构平均提升 8.2–10.66 点。[作者] 报跨架构最高 +15 点（InceptionV3，T2T 代理：54.70%→79.50%）。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | T2T-ViT-24、ViT-B/16（均 ViT）；Grad-CAM 掩码从 4 个模型集合 [DeiT-B/16, ResNet50, T2T-vit-24, ViT-B/16] 取 | [Experiment §4.1，PDF 第 7 页](experiment.md)；[Method 算法 1，PDF 第 6 页](method.md) |
| 评测模型 | 同构：T2T-ViT-24、ViT-B/16、DeiT-B/16、CaiT-S24、Swin-B。跨架构：ResNet50、RepVGG-A0、RexNetv1-10、InceptionV3、MixerMLP-B/16、SwinMLP-B；防御：Inc-v3ens3/ens4、IncRes-v2、IncRes-v2ens、IncV3adv | [§4.2–4.4，PDF 第 8–11 页](experiment.md) |
| 数据集 | NIPS2017 竞赛 1000 张 ImageNet（1000 类各 1 张），全部实验统一用这一份 | [§4.1，PDF 第 7–8 页](experiment.md) |
| ε / 步数 / 步长 | ε=8/255；T=50；步长=(ε×2)/T；untargeted（ASR 定义） | [§4.1，PDF 第 7 页](experiment.md) |
| 基线 | MI-FGSM、TI-FGSM、DI-FGSM、SI-FGSM、NI-FGSM；特有参数：MI 动量 1、TI 核 15×15、DI 概率 0.7、SI 尺度 3 | [§4.1，PDF 第 7 页](experiment.md) |
| 计算预算是否对齐 | 名义对齐：叠加组与基线组同为 T=50、同 ε、同步长；但 OptiEncode 每步多做两次掩码计算（Grad-CAM 需反向、Sobel 边缘检测）且多算 patch 丢弃，作者未计入预算 | [§4.1](experiment.md)、[Method §3，PDF 第 4–6 页](method.md)；`[待核]` |

## 方法

只写改变梯度/更新方向的机制：

- `[作者]` **Grad-CAM 共识掩码**：用 ViT 的类激活图取判别区，作者称 ViT 的关注区是其它架构关注区的子集，故该图覆盖跨架构共享区；据此生成掩码 M_GC，对非掩码区像素按 X′=X⊙M+X⊙(1−M)·λ_GC 衰减（λ_GC=0.7）。→ [Method §3.1，PDF 第 4–5 页](method.md)
- `[作者]` **Sobel 高频掩码**：作者称网络优先学习高频边缘、对抗扰动的高频分量跨模型迁移更强，故用 Sobel 边缘图 M_Sobel 增强该区（X′=X′_GC+X′_GC⊙M_Sobel·λ_Sobel，λ=0.7），并称 CNN 与 ViT 都依赖底层边缘纹理。→ [Method §3.2，PDF 第 5–6 页](method.md)
- `[作者]` **交集策略**：扰动施加于 Grad-CAM 区 ∩ Sobel 区，作者的理论是同时满足「对代理模型决策敏感」与「架构共享」。消融给出交集优于仅 Grad-CAM 与并集各 1.7 点（平均 82.3% vs 80.6%），但差集 (-) 达 82.0%——差集与交集几乎持平，与作者的理论叙事不完全一致。→ [§4.5 表 4，PDF 第 12 页](experiment.md)
- `[作者]` **丢弃非关键 patch**：仅在前向传播丢弃非关键区图像块，使这些区在反向传播里梯度信号减弱、保留区增强；不改变最终扰动的像素完整性。→ [Method §3.3，PDF 第 6 页](method.md)
- `[我的]` 这些是**输入侧前置变换**，不改变更新规则本身——算法 1 第 ⑩ 步仍是标准 FGSM/MI-FGSM 的 g=∇J、X+αg。归类到 input-transformation-based 而非 gradient-based，按方向 R4：「变换是否在每次迭代前向里发生」成立，且「论文声称它改变了梯度本身」也成立（丢弃 patch 命在梯度信号上）。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` ViT→ViT 同构提升 | T2T 代理平均 +8.2 点、ViT-B/16 代理平均 +10.66 点 | [§4.2 表 1，PDF 第 8–9 页](experiment.md) | 单次，未报种子/方差 | 同一 T=50、ε、步长；叠加在同一基线上，名义同预算 |
| `[作者]` ViT→CNN/MLP 跨架构提升（MI-FGSM 基线） | ViT-B/16 代理：平均 19.83%→25.45%（+5.62）；T2T 代理：27.67%→36.45%（+8.78）；单个最高 InceptionV3 54.70%→79.50%（+24.8） | [§4.3 表 2，PDF 第 9–10 页](experiment.md) | 单次，未报种子/方差 | 同上预算口径；与 DI-FGSM 叠加项的增益更大（48.92%→69.15%，+20.23） |
| `[作者]` 与 SE/PNA/FPR 叠加仍有增益 | 「多数目标上不低于或优于单独 SE/PNA」「OptiEncode+FPR 多目标最高」；图 7 称低轮数已超单个方法高轮数 | [§4.3 图 4，PDF 第 10 页](experiment.md)、[§4.5 图 7，PDF 第 12 页](experiment.md) | 图读数，未列表；定性为主 | `[待核]` 是否同预算、谁先谁后、种子数均未在正文说清 |
| `[作者]` 抗 Feature Squeezing（4-bit 量化） | ASR 下降：基线 5.8%/5.5% vs +OptiEncode 1.6%/1.0% | [§4.6 表 7，PDF 第 13 页](experiment.md) | 单次，未报方差 | 同一代理 T2T、同一组 4 个受害模型 |
| `[作者]` λ 敏感性 | λ_GC=0.7 与 λ_Sobel=0.7 时平均 ASR 均最高（37.0%） | [§4.5 表 5–6，PDF 第 13 页](experiment.md) | 单次、单点搜索 | 4 个受害模型，同 T/ε |
| `[我的]` 最强增益来自 DI-FGSM 叠加而非 MI-FGSM | 跨架构表 2 中 DI+OptiEncode 的 +20.23 点远大于 MI 的 +5.62 | [§4.3 表 2，PDF 第 9–10 页](experiment.md) | 单次 | 同一张表内可比；但作者结论只说「平均提升 10%」未突出这一差异 |

## 局限

- `[作者]` 未来工作要在更多数据集和视觉任务上评估，并从理论上刻画共识区与迁移性的关系；即当前只在一个数据集、一类任务（分类）上验证。[Conclusion，PDF 第 14 页](conclusion.md)
- `[我的]` **只报一次 ASR，无种子数、无方差**。按领域 R2 与方向 R2.2，单次实现的增益是否落在随机变换噪声内无法判断。掩码取自 4 个模型集合（含 ResNet50），但 Sobel 是确定的、Grad-CAM 依赖具体权重版本——换权重、换种子是否稳定未知。
- `[我的]` **预算口径未清**：叠加组每步多两次掩码计算（Grad-CAM 反向 + Sobel），作者未给耗时或额外前向数。按方向 R2.1 需对齐 T·N 或明写「算力不对等」，论文只对齐了迭代轮数 T 与 ε。
- `[我的]` **消融的理论自洽性有裂缝**：交集策略的理论是「决策敏感 ∩ 架构共享」，但表 4 的差集 (-) 平均 82.0% 几乎等于交集 82.3%，且 VGG16 上差集 86.1% 反超交集 80.6%。若「共享」真关键，差集（即只保留 Grad-CAM 独有、去掉 Sobel 命中区）不应这么强。
- `[我的]` 同构与跨架构的基线不一致：ViT→ViT 用 MI/TI/DI/SI/NI 五基线，跨架构比较又引入与 SE/PNA/FPR 的叠加，平均值口径不同，不能直接横比「同构 10 点 vs 跨架构 15 点」。

## 待核

- `[待核]` 随机种子数与重复次数：全文未见，表 1–7 均为单点 ASR。
- `[待核]` OptiEncode 每步的额外计算量：Grad-CAM 掩码是否在攻击开始前只算一次（算法 1 步骤 ① 在循环外）还是每步重算？若是前者，额外算力主要是前向的 patch 丢弃与掩码乘法，需实测。
- `[待核]` 计算预算是否真的对齐：是否需要把 DI-FGSM 的随机变换次数 N 与 OptiEncode 的掩码开销一起计入，才能与纯基线公平比较。
- `[待核]` 图 4 中 SE/PNA/FPR 及与 OptiEncode 两两组合的具体数值与预算；正文只给定性描述「多数目标上不低于 SE/PNA」「OptiEncode+FPR 多目标最高」，数值在图中，未在文本层核到；表 3是集成攻击（Ens-MI/DI-FGSM）对比，不是这一组。
- `[待核]` 表 4 差集 (-) 与交集 (∩) 几乎持平是否与「交集最优」的理论冲突；需要原文表格图像复核列对齐（期刊文本层按列铺开，可能有错位）。
- `[待核]` 防御模型 IncV3adv 的 clean accuracy 未报，按领域 R2「防御模型未报 clean accuracy」其 ASR 变化不能单独归给攻击方法。

## 覆盖

本文 7 节、7 张图表，覆盖 第 1–15 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 2 页）、[Related Work](related-work.md)（第 3 页）、[Method](method.md)（第 4 页）、[Experiment](experiment.md)（第 7 页）、[Conclusion](conclusion.md)（第 14 页）、[Reference](reference.md)（第 14 页）。
图表：[assets/index.md](assets/index.md)（7 个文件）。
