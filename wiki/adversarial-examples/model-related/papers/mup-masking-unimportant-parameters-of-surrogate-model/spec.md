---
type: Spec
title: mup-masking-unimportant-parameters-of-surrogate-model · 本层规则
description: MUP 的归属边界（改代理权重而非更新规则）、三代理 Average 口径不同、正文与表 II 的两处数值冲突、掩码率 r 的调参前提与算力未对齐。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-24T19:30:00+08:00
review_after: 2027-06-01
---

# mup-masking-unimportant-parameters-of-surrogate-model · 本层规则

全库通用规则见 [spec](../spec.md)；方向判据见 [方向层](../../spec.md)。本层只写 MUP 这篇论文特有的边界：归属、Average 口径、正文与表格冲突、掩码率与计算开销。

## R4 归属

进本层的是本文的原文分节、表 I–II、Fig 1–4、速览与算法 1——可被引用的一手对象及其入口。归 `model-related`，判据落到具体行为：

- **MUP 改的是代理模型的权重使用方式，不是攻击更新规则**：算法 1 第 3–5 步用一阶 Taylor 重要度 `V = |∂L(x_t,y,θ)/∂θ ⊙ θ|`（式 5）选出自代理输入的最小 `r×|V|` 个参数，第 6 步用 `θ⊙M` 计算输入梯度 `δ_{t+1}`，第 7–8 步的动量累积与 sign/projection 更新与 MIM 逐字相同；MUP-SIM（式 6）与 MUP-TAIG-R（式 7）也只替换第 6 步的模型为 `θ⊙M`。拿掉 MUP 后梯度退回普通 MIM/SIM/TAIG-R，不进 gradient-based / advanced-objective。
- **核心主张是「预训练代理的参数质量决定迁移性」**：作者把代理比作训练数据、把掩码不重要参数比作数据清洗，攻击优化器固定不动、只换被掩码的代理模型，主张仍成立——按方向层 R4 进 model-related。与同方向 [ViT 冗余攻击](../harnessing-computation-redundancy-vits/spec.md) 和 [FPR](../fpr-forward-propagation-refinement/spec.md) 同属代理精修，但机制不同：那两篇改代理的前向计算路径（丢弃/置换/多样化中间量），MUP 改的是代理权重的逐迭代二元掩码，且掩码由输入与标签共同决定。
- **GN 是对照方法，不是本文贡献**：Ghost Network 手工注入 dropout 层随机屏蔽神经元，MUP 用输入相关的重要度选择性屏蔽单个参数（作者称 synapse）。两者在表 I/II 的对比只用于说明「选哪些参数掩码」的差别，不把 GN 的设定复制进本方向的其他页。

不进本层的是「为什么 Taylor 重要度优于绝对值重要度」的因果解释。图 4 只给出「绝对值不升反降、Taylor 提升」一组对照，作者归因于梯度项的输入依赖性；写成普适结论属超出原文，应进 `thoughts/`。

## R2 不算证据

1. **三代理的 Average 列 victim 集合不同，不可直接横比**。表 I/II 题注与 §4.2 明确：Inc-v3、Inc-v4 代理的 Average 是「除自身外的 8 个受害模型」均值，DN121 代理是「全部 9 个受害模型」均值（DN121 不在受害模型列表中）。因此 DN121 的 59.9 / 88.6 与 Inc-v3 的 28.5 / 60.5 不是同一组目标的平均，跨代理比较必须逐格对齐受害模型。[表 I–II，PDF 第 6 页](paper.pdf#page=6)；[§4.2，PDF 第 5 页](paper.pdf#page=5)。
2. **正文 §4.2 的「4.2%」与表 II 的 +5.2 点冲突**。正文写 Inc-v4 代理下 MUP 对 TAIG-R 平均提升 4.2%，表 II 为 61.4→66.6，按显示值复算 **+5.2 点**；同句里 Inc-v3 的 4.9%（60.5−55.6=4.9）与 DN121 的 2.9%（88.6−85.7=2.9）与表格一致。引用 Inc-v4 的增益须写「表 II 显示 5.2 点，正文写 4.2%，口径未解释」。[§4.2，PDF 第 6 页](paper.pdf#page=6)；[表 II，PDF 第 6 页](paper.pdf#page=6)。
3. **正文把 GN 对 Inc-v3 代理 SIM 的下降写成 1.1%，表 II 是 −4.1 点**。表 II 中 SIM 37.7→GN-SIM 33.6；正文「decreases the attack success rates of SIM and TAIG-R by 1.1% and 4.7%」仅 TAIG-R 的 −4.7 与表相符。引用时按表格复算值，不沿用 1.1%。[§4.2，PDF 第 5 页](paper.pdf#page=5)；[表 II，PDF 第 6 页](paper.pdf#page=6)。
4. **主结果表无种子数与方差**。表 I、表 II 与图 3、图 4 全篇未报随机种子、重复次数或误差棒；MUP 相对基线的 2.9–11.3 点领先无法与单次噪声区分。[表 I–II，PDF 第 6 页](paper.pdf#page=6)；[图 3–4，PDF 第 7 页](paper.pdf#page=7)。
5. **六个防御模型未报 clean accuracy**。按领域 R2，防御本身降精度时，ASR 变化不能全归给攻击；表 I/II 只给 Inc-v3ens3/ens4、IncRes-v2ens、HGD、R&P（表中写 R&D）、NIPS-r3 的 ASR，没有干净样本精度。[表 I–II，PDF 第 6 页](paper.pdf#page=6)。
6. **算力未对齐**。MUP 每迭代先用未掩码的 `θ` 计算 `∂L/∂θ`（式 5，需一次额外反向传播到参数），再用 `θ⊙M` 计算 `∂L/∂x`（算法 1 第 6 步）；论文未报时间、显存或额外反向次数，与固定代理的 MIM/SIM/TAIG-R 及 GN 不可按算力横比。[§3.A 与算法 1，PDF 第 3–4 页](paper.pdf#page=3)。
7. **单数据集内评测、无跨数据集迁移**。全部实验只在 NIPS 2017 的 ImageNet-compatible 数据集上，ε 与步数固定（ε=16、N=10），不能据此称跨数据集可迁移。[§4.1，PDF 第 5 页](paper.pdf#page=5)。

## R3 引用

1. **掩码率 r 按代理单独给定**：Inc-v3 取 15%，Inc-v4 取 30%，DN121 取 25%；作者称其与受害模型无关，Fig 3 显示同一代理下不同受害模型的饱和区高度重叠，因此可用任一公开模型搜索 r。但换代理仍须重调，且「用公开受害模型调 r」与「受害模型未知」的假设之间存在需说明的边界。[§4.1，PDF 第 5 页](paper.pdf#page=5)；[§4.3 图 3，PDF 第 6–7 页](paper.pdf#page=6)。
2. **`r` 是掩码比例，不是 dropout 概率**：算法 1 第 4–5 步取 `V` 中第 `r×|V|` 小的值为阈值 τ，令 `M = V > τ`，即精确屏蔽该比例的参数；GN 的 dropout 才是随机采样。[算法 1，PDF 第 4 页](paper.pdf#page=4)。
3. **`V` 是输入相关的**：`V = |∂L(x_t,y,θ)/∂θ ⊙ θ|` 中的梯度依赖当前对抗样本 `x_t` 与真值标签 `y`，与绝对值基线 `V_i = |θ_i|` 的区别正是这个梯度项；图 4 的绝对值变体在三个代理上均为负增益（85.7→85.3、55.6→54.0、61.4→59.2），仅说明这组对照下需要输入相关项。[§3.A 式 (5)，PDF 第 3 页](paper.pdf#page=3)；[§4.3 图 4，PDF 第 7 页](paper.pdf#page=7)。

## R5 禁止

1. **禁止把三个代理的 Average 列当作同一组受害模型的均值横比**；Inc-v3/Inc-v4 是 8 个、DN121 是 9 个。
2. **禁止引用正文 §4.2 的「4.2%」与「1.1%」而不标出与表 II 的冲突**；表格复算分别是 +5.2 点与 −4.1 点。
3. **禁止把 MUP 归入 gradient-based / advanced-objective / ensemble-based**；归属理由见 R4，改写前须先推翻那三条判据。
4. **禁止在原文块内修正正文与表 II 的数值冲突，或把表中的 `R&D` 直接改成 `R&P`**；§4.1 定义为 resizing and padding (R&P)，表 I/II 与图 3 题注写 R&D，属于原文内的命名不一致，差异留在速览「待核」。
5. **禁止从 Fig 3 的曲线图目测读数当作精确 ASR 引用**；正文只给「先升、饱和、快速下降」的方向性描述，具体数值以表 I/II 为准。
