---
type: Digest
title: 速览：Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability
description: 把 ViT 的计算冗余（注意力权重丢弃、头置换、干净 token、ghost MoE、测试时 robust token）当攻击面，用 REINFORCE 在线为每层选操作，挂到 MI-FGSM 上。ViT-B 代理黑盒 7 目标均值 85.03% 对 PGN 74.91%（+10.11 点）；论文 Avg 列三种代理混用 8 列/7 列两种口径；Global robust token 在 1–100 个时全部低于基线最多 32.21 点；无种子数、无权重来源与预处理链。
status: draft
coverage: partial
paper_title: Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability
generated:
  by: workbuddy/agent
  at: 2026-12-21T16:18:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-19T00:00:00+08:00
---

# 速览：Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet-1k、1000 张、ε=16/255、T=10、单代理 ViT-B/16 下，把 ViT 的注意力/FFN 冗余当作攻击面并用 REINFORCE 每层选操作，论文表报 Avg 86.9%（PGN 77.8%）；`[我的]` 去掉白盒列后黑盒 7 目标均值 Ours 85.03、PGN 74.91，差 **+10.11 点**；论文 Avg 列还报不出逐格均值（见待核），且增益来自模型内部计算被扰动，不是梯度更新规则本身。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | ViT-B/16、PiT-B、Swin-T 三种，分别做主实验；均为 ViT 族 | [§5，PDF 第 8 页](experiment.md) |
| 评测模型 | 8 个：4 CNN（ResNet-50、VGG-16、MobileNetV2、Inception-v3）+ 4 Transformer（ViT-B/16、PiT-B、Visformer-S、Swin-T）；另 4 个 VLLM（LLaVA-v1.5-7B、Qwen2.5-VL-7B-Instruct、InternVL 2.5-8B、DeepSeek-VL-7B-Chat） | [§3.2，PDF 第 4 页](method.md)；[§5 Fig 6，PDF 第 9 页](experiment.md) |
| 数据集 | ImageNet-1k，随机抽 1000 张；VLLM 实验另给 1000 个候选标签名做提示选择 | [§3.2，PDF 第 4 页](method.md)；[§5，PDF 第 9 页](experiment.md) |
| ε / 步数 / 步长 | ε=16/255、动量衰减因子=1、T=10；步长 α 未给具体值，按 MI-FGSM 更新式 (3) | [§3.2，PDF 第 4 页](method.md)；[§3.1 式 (3)，PDF 第 3 页](method.md) |
| 基线 | MI-、NI-、EMI-、VMI-FGSM、PGN、DTA、TGR、GNS、FPR；Swin-T 代理下 TGR/GNS/FPR 因无实现而排除 | [§5 与表 2 题注，PDF 第 8 页](experiment.md) |
| 计算预算是否对齐 | `[我的]` 未对齐、也未报：REINFORCE 每步采样 s<O 个操作、ghost MoE 每步对 q~U(1,E) 个 dropout 专家取平均、robust token 还要做测试时对抗训练；论文全程未给额外前向/反传次数或墙钟时间，与只做 T=10 次单前向的基线不可按算力横比 | [§3.3、§4，PDF 第 4–7 页](method.md)；[§5，PDF 第 8 页](experiment.md) |

## 方法

- `[作者]` **注意力权重稀疏化**：softmax 前给注意力 logits 乘随机二元掩码 M∈{0,1}^{N×N}，丢弃比例 r；r≤0.4 时白盒仍高，过度稀疏则白盒黑盒同降。→ [§3.3 式 (4)、Fig 2，PDF 第 4–5 页](method.md)
- `[作者]` **注意力头置换**：每次迭代对 QK 头做随机置换 π、V 投影保持不变，层被选概率 p、层内被置换头比例 r；p、r 越大一般越强，但 p=0.5/r=1.0 的过度混乱会退化。→ [§3.3 式 (5)、Fig 3，PDF 第 5 页](method.md)
- `[作者]` **干净 token 正则**：每个 transformer block 在对抗 token 旁拼接少量来自干净样本的 token 作稳定锚点；r=0.3–0.5 一致提升，r>0.4 收益递减。→ [§3.3 Fig 4，PDF 第 6 页](method.md)
- `[作者]` **ghost MoE FFN**：每个专家是对原 FFN 施加不同 dropout mask 得到的稀疏子网络，共享参数、激活神经元不同，推理取 q~U(1,E) 个专家的平均；E 增大一致变好，drop rate 0.3 最优、0.5 退化。→ [§3.3 式 (6)、Fig 5，PDF 第 6 页](method.md)
- `[作者]` **测试时 robust token**：在 token 序列尾追加 Nr 个可训练 token，先对抗训练 zr（min_zr max_δ L）再攻击；在线逐样本版开销大，离线版在小校准集 D 上学一组通用 zr。ViT 追加尾部、PiT 沿矩阵右边和下边 pad、Swin 无 CLS 则直接插入注意力层。→ [§3.3 式 (7)(8)、表 1，PDF 第 6–7 页](method.md)；[§5，PDF 第 8–9 页](experiment.md)
- `[作者]` **learn to redundantize**：随机初始化逐层逐操作的采样矩阵 M∈R^{L×O}，每次迭代每层按 M 采 s<O 个操作施加到代理 ViT，用 REINFORCE 最大化期望对抗损失来更新 M（式 9–10）。→ [§4，PDF 第 7 页](method.md)
- `[我的]` 归属 `model-related`：六种操作全在**代理模型内部计算**上（注意力掩码、头置换、token 序列、FFN dropout、测试时 token 学习），外层攻击更新仍是式 (3) 的标准 sign/projection 梯度上升、目标函数未改；把策略学习拿掉后梯度仍是 MI-FGSM 的梯度，不进 gradient-based。它不是换代理架构或换权重来源，而是**在同一代理上放大架构自带的冗余**，符合本方向「核心发现是某种架构的迁移特性」。VLLM 迁移是跨架构评测，不是多代理集成，不进 ensemble-based。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| `[作者]` ViT-B/16 代理下 SOTA | 论文 Avg 86.9% 对 PGN 77.8%；`[我的]` 去掉白盒列后 7 个黑盒目标均值 Ours 85.03、PGN 74.91，差 **+10.11 点**；白盒列 Ours 99.7 对 PGN 97.6；论文 Avg 列 86.9/77.8 与逐格 8 列均值 86.86/77.75 相近 | [表 2，PDF 第 8 页](experiment.md) | 单次、未报种子数 | 同 ε=16、T=10、1000 张、同 8 目标；`[我的]` 论文 Avg 含白盒列，按领域 R2.3 白盒黑盒必须分开报，引用黑盒增益须自行去掉白盒列 |
| `[作者]` PiT-B 代理「再提升 12 点」 | 论文 Avg 87.4% 对 PGN 75.1%；`[我的]` 去掉白盒 PiT-B 列后黑盒 7 列均值 Ours 87.36、PGN 75.11，差 **+12.24 点**；论文 Avg 列 Ours 87.4 恰与黑盒 7 列均值吻合，但 PGN 75.1 同样等于黑盒 7 列均值——该档 Avg 疑似按黑盒算；MobileNetV2 93.6 对 78.4、VGG-16 91.7 对 77.5 | [表 2，PDF 第 8 页](experiment.md) | 单次 | 同上；`[我的]` 正文把 +12 点归给「轻量化 CNN」，但黑盒 7 列里 CNN 只占 4 列 |
| `[作者]` Swin-T 代理 SOTA | 论文 Avg 88.9% 对 PGN 85.3%；`[我的]` 去掉白盒 Swin-T 列后黑盒 7 列均值 Ours 88.93、PGN 83.27，差 **+5.66 点**；论文 Avg 列 88.9/85.3 与黑盒 7 列均值吻合，但逐格 8 列均值为 90.09/85.28；TGR/GNS/FPR 因无实现未列 | [表 2，PDF 第 8 页](experiment.md) | 单次 | 增益最小的一档；`[我的]` 基线不全，PGN 之外的 ViT 专攻击缺席，不能称「全面超过 ViT 专攻击」 |
| `[作者]` robust token 最多提升 14% | `[我的]` 表 1 是**百分点**不是相对百分比：Dynamic 400 个 68.33 对 MI-FGSM 54.09 = **+14.24 点**；10 个已 +4.36 点。Global 400 个 69.76 = +15.67 点 | [表 1，PDF 第 7 页](method.md) | 单次 | 8 目标平均、同 ε/T；`[我的]` 正文写「14%」「over 4%」混用百分点与相对百分比 |
| `[作者]` Global token 200 个才起效 | `[我的]` 表 1：Global 在 1/10/20/50/100 个时分别为 28.45/21.88/22.09/27.03/50.58，**全部低于** MI-FGSM 54.09，最多低 32.21 点（10 个时）；直到 200 个 66.40 才超过 | [表 1，PDF 第 7 页](method.md) | 单次 | 正文只说「only begin to take effect with 200 tokens」，未给低数量档的退化量；引用必须同时给出两侧 |
| `[作者]` VLLM 上平均领先 PGN 2.2% | 图读数，无精确表格；Qwen 领先 5.5%、InternVL 领先 2.6% | [Fig 6，PDF 第 9 页](experiment.md) | 仅图读数、单次 | ViT-B/16 生成、1000 候选标签提示选择；`[我的]` 无数值表、无种子，2.2% 只能作趋势 |

## 局限

- `[作者]` 表 2 的 Swin-T 代理档排除了 TGR/GNS/FPR，理由是实现不可用；VLLM 实验的图只有柱状图，没有数值表。→ [表 2 题注，PDF 第 8 页](experiment.md)；[Fig 6，PDF 第 9 页](experiment.md)
- `[我的]` **论文 Avg 列把白盒目标混进去，且三种代理口径不统一**：ViT-B 档 Avg 86.9/77.8 等于 8 列逐格均值（含白盒），PiT-B 档 87.4/75.1 与 Swin-T 档 88.9/85.3 却等于黑盒 7 列均值。与领域 R2.3「白盒与黑盒分开报」冲突，同表混用两种口径未说明原因。引用 Avg 前必须先确认是哪一档、按哪种口径。
- `[我的]` **Global robust token 的低数量档是负收益**，最多 −32.21 点，正文只写「200 才起效」不写此前的退化；「robust token 有效」必须区分 Dynamic / Global 与 token 数。
- `[我的]` **算力完全未量化**：REINFORCE 的策略采样、ghost MoE 的 q 个专家平均、测试时对抗训练都增加前向/反传，论文未报次数或时间；与 T=10 的基线横比测的是算力，不纯粹是方法。
- `[我的]` **增益幅度随代理架构变化很大**：ViT-B +10.11 点、PiT-B +12.24 点、Swin-T +5.66 点（黑盒 7 列复算），不能写成「三种代理一致大幅领先」。
- `[我的]` **六个操作的贡献靠逐图消融，没有联合分组消融**：Fig 2–5 与表 1 各只开关一个操作，最终的 learn-to-redundantize 策略同时选多个操作，但没给「策略 vs 固定最优操作 vs 随机操作」的对照，无法判断收益来自策略学习还是来自操作集合本身。

## 待核

- `[待核]` **种子数与方差完全未报**。表 1、表 2、Fig 2–6 全是单次结果；多种随机采样（注意力掩码、头置换、dropout mask、策略采样）叠加下没有区间，无法判断 2.2% 的 VLLM 增益或 4.45 点的 Swin 增益是否在噪声内。
- `[待核]` **模型权重来源、版本、参数量、输入分辨率与预处理链均未报**。表 2 只写模型名，本方向 R9 要求逐项记录；同名 ViT-B/16 用官方权重还是自训、224 还是 384 输入，都会改变数字。
- `[待核]` **步长 α 未给数值**，只写 ε=16/255、动量=1、T=10；按公式 (3) 通常 α=ε/T，但论文未确认。
- `[待核]` **策略学习的超参未报**：采样矩阵 M 的初始化分布、每步采样数 s、REINFORCE 的基线/学习率、E 与 q 的默认值、校准集 D 的规模与来源，均未在正文给出。
- `[待核]` **ε=16/255 是方法节验证实验的设置，表 2 主实验是否沿用未明写**；§5 只说「following settings in previous work」，未逐项列出。
- `[待核]` **表 1 的「average attack success rates of the models」未给模型清单**，是 8 目标还是别的集合不明；按 direction R3，缺模型集时该数字不能作论据。
- `[待核]` **表 2 的 Avg 列口径不统一**：ViT-B 档 Avg（86.9/77.8）等于 8 列逐格均值，PiT-B（87.4/75.1）与 Swin-T（88.9/85.3）档 Avg 等于黑盒 7 列均值；同表混用两种口径，未说明原因。引用 Avg 前须先确认是哪一档。
- `[待核]` **代码未发布/未链接**。论文与 arXiv 页均无代码地址，实现细节（尤其各操作的每层施加位置）无法核对。

## 覆盖

本文 8 节、12 张图表，覆盖 第 1–15 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 8 页）、[Conclusion](conclusion.md)（第 9 页）、[Reference](reference.md)（第 10 页）、[Appendix](appendix.md)（第 15 页）。
图表：[assets/index.md](assets/index.md)（12 个文件）。
