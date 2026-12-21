---
type: Spec
title: learning-with-bilevel-minimax-optimization · 本层规则
description: BMAT 的归属判据（改初始化与梯度动态、不改目标与代理身份）、相对增益与绝对点数的口径陷阱、SWM 收益只落在 Transformer victim 的证据边界。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-21T15:14:31+08:00
review_after: 2027-06-01
---

# learning-with-bilevel-minimax-optimization · 本层规则

全库通用规则见 [spec](../spec.md)；方向判据见 [方向层](../../spec.md)。本层只写这篇论文特有的三处：归属边界、百分比口径、SWM 的收益结构。

## R4 归属

进本层的是 BMAT 的原文分节、表 1–9、Fig 1–5 与速览——可被引用的一手对象及其入口。BMAT 归 `gradient-based`，不归 advanced-objective / model-related / ensemble-based，判据落到具体行为：

- **不改目标函数**：最终 transfer（算法 1 第 14–15 行）是标准 sign/projection 梯度上升，交叉熵目标未变；内层 minimax 的 f=−Ls−τR 只是用来产生代理适配后的梯度，不是最终被优化的目标。把优化器换成朴素梯度上升，内层消失、BMAT 主张不成立——按方向 R4 这条恰好说明它不靠「目标形式更好」。
- **不换模型身份**：SWM 的 ω 是每 batch 从预训练 ω₀ 恢复的 soft weights，只做局部适配、不累积成新权重来源；伪代理 P 复用同一白盒代理或其贝叶斯版，不是第二个独立代理。因此不进 model-related / ensemble-based。
- **改的是初始化与梯度动态**：外层学 δ（trajectory seeding）、IGA 用共轭梯度近似超梯度，拿掉这两处后梯度退回普通 I-FGSM 从零初始化——与库内 [GI](../boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/spec.md) 的先例一致，进 gradient-based。

不进本层的是「bilevel-minimax 框架是否真的优于更强的白盒优化」这个判断。表 8 给出了 PGD 加到 K=40 仍饱和的对照，可作证据；但把它写成普遍结论属超出原文，应进 `thoughts/`。

## R2 不算证据

1. **「平均增益 23.28%」不是 23 个百分点**。表 1 的 24 个组合逐格复算：绝对增量 +5.07 点、相对增益 22.92%。23.28% 只对相对口径成立。[表 1，PDF 第 9 页](paper.pdf#page=9)。引用时必须写「相对增益 23%」或「绝对 +5 点」，不得写「+23 点」。
2. **Fig 1 的 26.2% / 16 base attackers 不算可用证据**。它与正文 23.28% / 24 组合在组合数与幅度上都不一致，Fig 1 未给组合清单。[Fig 1，PDF 第 2 页](paper.pdf#page=2)。在口径澄清前只能标 `[待核]`。
3. **SWM 的有效性不能只引 Transformer 侧**。表 5 显示加 SWM 让 CNN victim mIoU 在两组代理下 8/8 全部变差（+0.14~+0.68），Transformer victim 2/2 变好（−0.58~−1.81）。正文只写「complementary gains on transformer victims」。任何「SWM 有效」的引用必须同时给出两侧。[表 5，PDF 第 12 页](paper.pdf#page=12)。
4. **摘要的「2× mIoU reduction」只在 Segformer 代理一档成立**。用 FCN / DLV3-R50（CNN）代理时增益小得多。「up to」是最好一档，不能写成普遍 2×。[表 4，PDF 第 11 页](paper.pdf#page=11)。
5. **「不额外增加反传」不等于算力相当**。方法节称 SWM「one backward pass、no extra backward passes compared to VTA」，但表 9 实测 Fast 是 DI-MI 的 4.3× 时间、3× 显存；IGA 的共轭梯度迭代不在 BP 计数里。引算力时以表 9 实测为准。[表 9，PDF 第 14 页](paper.pdf#page=14)。
6. **单次结果、未报种子数不能支撑显著性**。表 1–9 全是单次，分割 mIoU 在 0.1~0.7 的改善量级（表 5）没有区间，无法与噪声区分。
7. **表 3 的 Avg 列不是 PDF 给出的数**。PDF 文本层没有 Avg ASR 逐格数值，14.41（Ours BP=40）是我按 4 个分组列均值复算。引用须标明是复算值。

## R3 引用

1. **`γC` 类符号陷阱在本篇是 `τ` 与 `c/√T`**：τ 是内层自然精度正则的权重（消融取 0.1 或 0.5），c/√T 是理论里的步长调度；两者都不是可行变比例，不得写成「τ 比例」。
2. **`ϕ*`(δ) 是有限步内层响应不是全局最优**。式 (4) 明确写 `ϕ*(δ)` 是式 (3) 在 `ϕ₀=δ` 种子下诱导的 finite-step inner response，引用超梯度推导时不能按精确极小值理解。[PDF 第 6 页](paper.pdf#page=6)。
3. **表 1 的「base attacker」有两个语义**：既指 PGD/SI/MI 等基础攻击，也指挂上 BMAT 后产生的变体（正文称 24 combinations）；「16 base attackers」（Fig 1）与「9 base attackers / 24 variants」（§4.1）并存，引用须带口径。
4. **图 3 的代理模型自相矛盾**：图注写 Segformer，紧邻正文写 DLV3-R50。引用该图的可视化结论前须定版本。

## R5 禁止

1. **禁止把「23.28%」写成「23 个百分点」或「绝对提升 23%」**。
2. **禁止把 SWM 写成「普遍提升」或只引 Transformer 增益**；必须同时给 CNN victim 的退化。
3. **禁止把「up to 2× mIoU reduction」写成全设定普遍 2×**，或写成「所有代理上 mIoU 减半」。
4. **禁止把 BMAT 归入 advanced-objective / ensemble-based / model-related**；归属理由见 R4，改写前须先推翻那三条判据。
5. **禁止在原文块内修正图 3 的代理模型矛盾或 Table 9 的口径**；差异留在速览「待核」，原文不可编辑。
6. **禁止把理论学习界（Theorem 1 的 O(1/√T)）写成迁移性的理论保证**；那是驻点界，不是黑盒迁移界。
