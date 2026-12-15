---
type: Digest
title: 速览：Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks
description: FPA 在 ResNet-50 的卷积层前插一个零参数零 FLOP 的特征图置换层，让梯度穿过被打乱的中间特征；14 目标上 FPA-N 全为最高，但 Average 列 19 行里 14 行与自身 14 列均值不符，按实算 FPA-R 其实低于 LinBP，「FPA-R 超过所有 SOTA」的结论翻转。
status: draft
coverage: full
paper_title: Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks
generated:
  by: workbuddy/agent
  at: 2026-12-12T21:50:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-10T00:00:00+08:00
---

# 速览：Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 5000 张、ε=8/255、T=50、α=2/255、ResNet-50 单代理、I-FGSM 后端下，FPA-N 在卷积层前插入一个零参数零 FLOP 的特征图置换层，把 14 个目标模型（7 CNN + 4 ViT + 3 MLP）的平均成功率从 I-FGSM 的 18.99 抬到 **45.59**（`[作者]`），但这一列均值复算不出——按 14 列实算是 44.06，对 LinBP 的领先因此从 8.06 变成 **10.01** 点。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 出处 | LNCS 版式；PDF 内无会议名、无 DOI、无卷号页码；文件创建于 2025-03-27 | 全文 |
| 代理模型 | ResNet-50，**只有一个** | §4.1 |
| 评测模型 | 7 CNN（VGG-19、Res-152、Inc-v3、DenseNet121、MobileNet-v2、WRN、PNASNet）+ 4 ViT（ViT-B、DeiT-B、Swin-B、BEiT-B）+ 3 MLP（Mixer-B、Res-MLP、gMLP） | §4.1、Table 1 |
| 数据集 | ImageNet 验证集随机取 5000 张正确分类样本 | §4.1 |
| ε / 步数 / 步长 | 8/255、T=50、α=2/255，untargeted ℓ∞ | §4.1 |
| 基线 | 8 个：I-FGSM、MI-FGSM、DIM、TIM、SIM、Admix、SGM、LinBP | §4.1、Table 1 |
| 计算预算是否对齐 | 未逐项对齐，但 FPA 与 I-FGSM 同价：Table 3 里 4.2 / 4.3 分钟 vs 4.2 | Table 3 |
| 随机性 | 5 次独立运行取平均，**未报方差或区间** | §4.1 |

`[我的]` 两个超参设置要先记住，后面判断「策略优劣」全靠它：

- FPA-R：γ=0.3、p=0.2（平均置换 6% 通道），插在**第 5 个卷积块后**；
- FPA-N：γ=0.6、p=0.5（平均 30% 通道），插在**第 2 个卷积块后**。

两者同时改了 γ、p 和插入位置三件事，所以 Table 1 里 FPA-R 与 FPA-N 的差不能只归给「随机置换 vs 邻域置换」。

`[我的]` 这篇的 ε=8/255、T=50 与本库多数论文（ε=16/255、T=10）不同，成功率绝对值不能跨篇横比；本文内部各基线是同一套设置，这一点是干净的。

## 方法

- FP 层：把卷积写成 `Y=Σ P(X)·F`，对 `k ≤ γC` 的通道施加置换矩阵 π，其余通道原样，因此只有内存搬运、零参数零 FLOP —— [Method](method.md)
- FPA-R：每个特征图内的像素位置整图随机打乱，追求全局交互 —— [Method](method.md)
- FPA-N：每个像素与四个邻居之一交换，保留局部结构 —— [Method](method.md)
- 触发方式：每步以概率 p 决定该层是否置换，π 每步重采样；操作可微，直接走自动微分 —— [Method](method.md)
- 更新规则、损失、ε、T 全部沿用 I-FGSM，FPA 只替换「梯度在哪条前向路径上求」 —— [Method](method.md)

`[我的]` 机制上它改的是**梯度求值路径**：拿掉 FP 层，梯度就退回普通 I-FGSM 梯度。按本方向判据（LPAA 那条先例）归 gradient-based，不归 input transformation——论文自己也写「Unlike prior methods that focus on input transformations... FPA adopts transformations directly in the feature space」。

## 结果

| 论文声称 | 数值 | 复算 | 定位 |
|---|---|---|---|
| FPA-N 平均 45.59，超次优 LinBP 8.06 点 | 45.59 | 14 列均值 **44.06**，对 LinBP（实算 34.05）**+10.01** | Table 1、§4.2 |
| 「FPA-R 也超过所有 SOTA」 | 37.70 > LinBP 37.53 | 实算 **33.71 < 34.05**，结论翻转 | Table 1、§4.2 |
| FPA-N 在 14 个目标上全为最高 | — | **成立**，14 列逐格核对无例外 | Table 1 |
| 摘要：CNN 最高 +7.68 | 7.68 | ✓ PNASNet 39.74 − LinBP 32.06 | Table 1 |
| 摘要：ViT 最高 +14.57 | 14.57 | ✓ Swin-B 25.80 − LinBP 11.23 | Table 1 |
| 摘要：MLP 最高 +14.48 | 「on Res-MLP」 | **数值属于 Mixer-B**（30.16 − 15.68）；Res-MLP 对最强基线是 15.95 | Table 1、§4.2 |
| 贡献列表：异质 8–26 点、同质 2–30 点 | — | 异质对最强基线 13.3–16.0；同质 2.2–4.3；对 I-FGSM 分别 20.6–23.7 与 20.8–31.3。**两组区间都不对应** | §1 |
| 组合：MI-FGSM 加 FPA-N 平均 +20.04 | 20.04 | 用表列均值算对（47.87 − 27.83），但基线均值本身有误；按实算 26.48 是 **21.39** | Table 2、§4.2 |
| 组合：DeiT-B 上 +22.63 | 22.63 | ✓ 5.86 → 28.49 | Table 2 |
| 运行时间：FPA-R 4.2、FPA-N 4.3 分钟 | — | ✓ 与 I-FGSM 4.2 同价，支撑「零 FLOP」 | Table 3 |

`[我的]` 三件事按重要性排：

1. **Average 列不可复现，且影响结论**。Table 1 的 10 行、Table 2 的 9 行，共 19 行里有 **14 行**的 Average 不等于该行 14 个数字的算术平均，偏差从 −1.10 到 +4.39（Table 1 的 10 行**全部**不符，偏差 −1.10 到 +3.99）。Table 2 里新加的 6 行有 5 行自洽（误差 <0.01），从 Table 1 抄来的 3 行基线（MI-FGSM、DIM、Admix）沿用错误均值，另有一行 Admix+FPA-N 差 4.39。**错误的传播路径很清楚**：表 2 的 +FPA-R / +FPA-N 行都算对了，只有照抄表 1 的基线行带着旧偏差，说明表 1 的 Average 用了另一组模型列表，之后被表 2 继承。但 FPA-N 自己的 45.59 也不对（实算 44.06），所以不能简单说是抄旧值。
2. **FPA-R 的结论会翻转**。正文写「Even FPA-R... surpasses all existing SOTA methods in overall performance」，依据是 37.70 对 37.53。按 14 列实算是 33.71 对 34.05，FPA-R 反而低 0.34。FPA-N 的领先不受影响（44.06 对 34.05），所以方法主张还在，但「两个变体都超过 SOTA」不成立。
3. **摘要的 14.48 张冠李戴**。14.48 恰好是 Mixer-B 的差（30.16 − 15.68），正文却写成「+14.48% on Res-MLP」。Res-MLP 上 FPA-N 对最强基线（SGM 15.48）是 15.95，对 LinBP 是 16.58。三个数里只有模型名错，但这三个数正是摘要用来概括「异质架构」的。

## 局限

- `[作者]` 承认白箱不在本文范围（全篇只报黑箱成功率，没有代理模型自身的 ASR）。
- `[作者]` 结论写「demonstrating substantial gains ... against state-of-the-art deep neural networks and **robust defense mechanisms**」，但全文**没有任何防御实验**（`defense` 一词只出现在这句和一条参考文献标题里）。这句没有证据。
- `[我的]` **机制与最好的变体自相矛盾**。论文把收益归给「建立长程依赖、让 CNN 像 ViT」，但表现最好的 FPA-N 做的是「与四个邻居之一交换」，是纯局部操作；图 2(b) 的插图也明写「preserving the local spatial relationships」。如果局部交换更有效，那「长程依赖」就不是解释。全篇没有任何直接度量（感受野、注意力距离、特征相似度）来检验这条机制。
- `[我的]` **策略比较被三个超参混杂**。FPA-R（γ=0.3、p=0.2、第 5 块）与 FPA-N（γ=0.6、p=0.5、第 2 块）同时差三项，Table 1 里 37.70 对 45.59 的 7.9 点差不能记给「邻域 vs 随机」。Fig. 4 的三条曲线里，γ 和 p 是分开扫的，但没有把 FPA-R 调到 FPA-N 那组超参再比。
- `[我的]` 论文自己在 §3.2 列了第三条理由「Implicit Ensemble Effect」——每次迭代换一个置换等价于在随机扰动过的模型上取梯度平均。这其实是集成效应，和「长程依赖」是两种解释，论文没有设计对照把两者分开（例如注入同量级随机噪声但不置换）。
- `[我的]` **只有一个代理模型**（ResNet-50）。论文称 FPA 是 architecture-agnostic，但从未在 ViT 或 MLP 代理上做过。
- `[我的]` 5 次运行只报均值，没有方差或置信区间；FPA-R 与 LinBP 的 0.17 点差、以及重算后 0.34 点的反向差，都在未测量的噪声量级内。
- `[我的]` Table 3 的效率对比缺 LinBP——它才是 Table 1 的第二名（37.53）。SGM 在表里但 LinBP 不在，而正文的「second-best method」指的就是 LinBP。

## 待核

- **Average 列的来源**：19 行里 14 行与自身 14 列均值不符，偏差无固定偏移（−1.10 到 +4.39）。可能是逐格数字与均值来自不同一次运行，PDF 里无法判定。引用任何平均值前须自己按 14 列重算。
- **`p` 有两处互斥读法**：§3.1 写「with a probability p and a channel ratio γ」，像逐像素概率；§4.3 写「p controls the likelihood that a feature map undergoes the FP operation」，是逐特征图的伯努利门。按 §4.1 的「6% of channels = γ·p」判断后者才对（π 作用时是整幅置换），§3.1 的措辞应视为不严谨。引用 p 的语义时要指明取的是哪一处。
- **GPU 型号前后矛盾**：§4.1 写「NVIDIA V100 GPU」，§4.4 写「NVIDIA RTX 3080 GPU」，Table 3 的墙钟时间只能对应其中一台。
- **贡献列表的两组区间**（异质 8–26 点、同质 2–30 点）在 Table 1 上找不到对应口径，四组可能的算法（对最强基线 / 对 I-FGSM，分异质与同质）都不落在这两个区间。
- **Fig. 4 只有曲线没有数值**，γ、p、层位置三个消融的「FPA-N 不敏感」结论只能靠读图。
- **Fig. 1 不是独立的动机实验**：它的三个数（49.35、8.76、4.38）与 Table 1 的 DenseNet121、Mixer-B、ViT-B 完全相同，是把本文自己的结果画成了「动机」。
- 种子数：5 次运行的种子未给，方差未报。
- 出处：LNCS 版式但无会议信息，按 2025 投稿/预印本处理，正式出处待补。

## 覆盖

本文 7 节、9 张图表，覆盖第 1–12 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 3 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 6 页）、[Conclusion](conclusion.md)（第 10 页）、[Reference](reference.md)（第 10 页）。
图表：[assets/index.md](assets/index.md)（9 个文件）。
