---
type: Spec
title: Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks · 阅读约定
description: 本篇的 Average 列不可复现（Table 1 十行全错、Table 2 只错继承来的基线行）、FPA-R 与 FPA-N 三项超参同时不同、`p` 在 §3.1 与 §4.3 有两处互斥读法、机制与最好变体矛盾，另有 GPU 型号矛盾与无防御实验；归属判据与通用规则继承上级。
status: draft
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-12T21:50:00+08:00
review_after: 2027-06-01
---

# Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks

全库通用规则见 [知识库宪法](../../../../spec.md)；方向门槛见 [本方向判据](../spec.md)。

本层只记本篇特有的陷阱，通用规则不下沉到这里。

## R4 归属

归 `gradient-based`，不归 `input-transformation-based`，理由是**置换发生在特征空间而非输入**：

- FP 层插在卷积层之前，作用对象是特征图 `X`，不是图像 `x`；被优化的变量仍是 `x*`。
- 按方向层判据「拿掉这个改动后，梯度还是原来那个梯度吗」：拿掉 FP 层，梯度退回普通 I-FGSM 梯度，所以它改的是**梯度求值路径**，进本方向。这与 LPAA 的先例一致——LPAA 的掩码作用在输入上，但因为它改变了梯度求值点，同样归本方向。
- 论文自己划的界也是这条：§3.2(b) 写「Unlike prior methods that focus on input transformations (e.g., resizing, scaling), FPA adopts transformations directly in the feature space」。把它写进 input-transformation-based 会让该方向「变换作用在输入上」的前提失效。

不进 `model-related`：虽然动机是「CNN 缺长程依赖」这类架构性质，但该方向的边界判据是「把攻击算法固定不动、只换模型，主张还成立吗」——FPA 的主张离开它自己插入的层就不存在，因此不归该方向。架构差异只作为动机记在本文，不作为归属依据。

`[我的]` 边界情形：若后续论文把置换/打乱直接作用在输入图像上（例如按块打乱像素），应归 input-transformation-based，不能因为「都是打乱」沿用本页。

## R2 本篇不算证据

1. **Average 列**。Table 1 的 10 行**全部**不等于该行 14 个数字的算术平均（偏差 −1.10 到 +3.99）；Table 2 的 9 行有 4 行不符（+1.35、+2.85、+2.18、+4.39），合计 14/19。Table 2 里那三行基线是从 Table 1 照抄的，偏差也一起抄了过来，而表 2 中 +FPA-R / +FPA-N 的行除 `Admix+FPA-N` 外都算对了。任何平均值都必须自己按 14 列重算后再用。
2. **FPA-R 超过 SOTA 的说法**。正文依据 37.70 对 37.53；按 14 列实算是 33.71 对 34.05，方向相反。只有 FPA-N 的领先（44.06 对 34.05）站得住。
3. **摘要的「+14.48% on Res-MLP」**。14.48 是 Mixer-B 的差；Res-MLP 上是 15.95（对 SGM）或 16.58（对 LinBP）。模型名与数值不匹配。
4. **贡献列表的「异质 8–26 点、同质 2–30 点」**。按 Table 1 的四种算法（对最强基线 / 对 I-FGSM × 异质 / 同质）都落不进这两个区间。
5. **「对防御机制也有效」**。全文没有防御实验，`defense` 一词只出现在结论的一句和一条参考文献标题里。
6. **单次运行的差值**。5 次运行只报均值、不报方差；FPA-R 与 LinBP 的差（0.17 或重算后 −0.34）都在未测量的噪声量级内。
7. **跨篇横比**。本篇 ε=8/255、T=50，与本库多数论文的 16/255、10 次不同，成功率不能与它们并列。

## R3 引用定位陷阱

1. **Table 1 是两段拼版**。左半是 7 个 CNN，右半是 7 个 ViT/MLP 加 Average，两段的行序一致但列名只在各自段的表头出现；逐列引用要写清是哪个目标模型。
2. **FPA-R 与 FPA-N 的超参不同**。R：γ=0.3、p=0.2、第 5 个卷积块后；N：γ=0.6、p=0.5、第 2 个卷积块后。引用任一结果必须带上对应超参，否则「FPA 的成功率」是空的。
3. **`γC` 是通道数不是比例**。式 (5) 里 `k ≤ γC` 的 `C` 是通道总数，`γ` 才是比例；平均置换通道比例是 `γ·p`（R 为 6%，N 为 30%）。
4. **`p` 有两处互斥的读法**。§3.1 写「with a probability p and a channel ratio γ」，读起来像逐像素概率；§4.3 写「p controls the likelihood that a feature map undergoes the FP operation」，是逐特征图的伯努利门。按 §4.1 的 6% = γ·p 判断，后者才对。引用 p 的语义时必须指明取的是哪一处。
5. **Table 3 缺 LinBP**。效率对比里没有 Table 1 的第二名，引用「开销最低」时不能顺带说「优于所有基线」。
6. **Fig. 1 用的是 Table 1 的数**。三个柱值 49.35 / 8.76 / 4.38 与 Table 1 的 DenseNet121 / Mixer-B / ViT-B 完全相同，它是结果图而不是独立的动机实验。

## R5 禁止

1. **把 FPA 写成输入变换类方法**。置换作用于特征图，不作用于图像；写成 DIM 一类会误导归因，也与论文自己的划界相反。
2. **把「长程依赖」当作已证明的机制**。表现最好的 FPA-N 做的是局部邻居交换，论文没有任何感受野、注意力距离或特征相似度的度量；这条只能标 `[作者]`。
3. **用 Average 列做跨方法排序**。该列不可复现，且会让 FPA-R 与 LinBP 的次序翻转。
4. **把「zero-FLOP」读成「零开销」**。FP 层本身不耗 FLOP，但每次迭代仍要做一次完整前向与反传；Table 3 的 4.2 / 4.3 分钟是这么来的。
