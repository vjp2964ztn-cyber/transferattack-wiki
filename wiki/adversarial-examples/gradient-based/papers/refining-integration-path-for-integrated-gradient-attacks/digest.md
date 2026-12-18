---
type: Digest
title: 速览：Improving Integrated Gradient-based Transferable Adversarial Examples by Refining
  the Integration Path
description: Improving Integrated Gradient-based Transferable Adversarial Examples by Refining
  the Integration Path 的主张、设定、关键数字与可信边界。翻章节页之前先读这一页。
status: draft
coverage: full
paper_title: Improving Integrated Gradient-based Transferable Adversarial Examples by Refining
  the Integration Path
generated:
  by: workbuddy/agent
  at: 2026-12-18T18:34:41+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-16T00:00:00+08:00
---

# 速览：Improving Integrated Gradient-based Transferable Adversarial Examples by Refining the Integration Path

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

[我的] 在 ILSVRC2012 验证集 1,000 张、RN-18 代理、ε=16 / K=10 / α=1.6、每步辅助输入 N=6 的设定下，MuMoDIG 在 13 个留出目标（含 5 个防御）上的平均攻击成功率为 73.9%，比 MIG 的 50.8% 高 23.1 点（[Experiment 表 1](experiment.md)）；相对其他复合攻击的最大平均增益是 MN-v3 代理下对 SIA 的 +8.4 点，只在六组代理中的五组领先（[Experiment 表 2](experiment.md)）。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 代理模型 | 3 CNN（RN-18、DN-121、MN-v3）+ 3 ViT（PiT-T、DeiT-T、Swin-T） | [Experiment](experiment.md)「Models and defenses」 |
| 评测模型 | 4 CNN（RN-18、RN-101、RNX-50、DN-121）+ 4 ViT（ViT-B、PiT-B、Visformer-S、Swin-T）；5 防御（AT/RN-50、HGD、NRP、Bit、JPEG）；另测百度云 API（100 张） | [Experiment](experiment.md)「Models and defenses」、[Fig. 7](assets/fig7-baidu-api.png) |
| 数据集 | ILSVRC2012 验证集抽 1,000 张；无跨数据集迁移实验 | [Experiment](experiment.md)「Dataset and attack baselines」 |
| ε / 步数 / 步长 | [作者] ε=16、K=10、α=1.6、μ=1.0（未标「/255」）；[待核] 按 16/255≈0.0627 与 1.6/255≈0.00627 理解 | [Experiment](experiment.md)「Parameters」 |
| 基线 | IG 系：MIG；复合攻击：GRA、SSA、SIA；附录补 PAM、NAA；组合：SGM、PNAPO | [Experiment](experiment.md)、[Appendix](appendix.md) 表 7 |
| 预算是否对齐 | 每步辅助输入总数 N=6 对所有方法相同；MuMoDIG 取 NT=6、NB=1、NI=1；但表 1 的 MuIG/MuMoIG 行写 NB=6、NI=6（N=36）且表 4 单变量扫到 50，与 MIG 不对齐；单图墙钟时间 MIG 0.21s、SIA 0.20s、MuMoDIG 0.28s（RTX 4060） | [Experiment](experiment.md)「Parameters」 |

## 方法

只列改变梯度估计/更新方向的机制，逐条链到原文：

- [我的] 用多条积分路径替代 MIG 的单一黑色基线路径：MuIG 把基线从固定黑图改为服从分布并取期望，Eb[IG(x_t)]（[Method 式 (4)](method.md)）。
- [作者] 任意基线会与梯度符号冲突而破坏更新方向；因此定义单调积分路径（插值点逐元素非降）并提出命题 1：生成对抗样本时路径应单调（证明见 [Appendix](appendix.md)）。
- [作者] 用下界量化（LBQ）产生基线：每个通道按像素值升序排列，随机取 NR−1 个分点，把每段替换为该段最小值，使基线逐元素不超过输入；带此基线的 MuIG 记为 MuMoIG（[Method](method.md)、[Fig. 4](assets/fig4-lbq-baselines.png)）。
- [作者] 插值点处相邻梯度余弦相似度过高，积累相似梯度不能减轻代理过拟合；于是每次随机选 RP（resizing and padding）或 AF（affine transformation）做输入变换来增加路径多样性（[Method 式 (5)](method.md)、[Fig. 5](assets/fig5-gradient-cosine.png)）。
- [作者] 变换后的路径未必单调，最终 MuMoDIG 丢掉非单调路径（MuMoDIGall 保留，用作对照），仍叠加动量，并改用 −log f(x) 作损失（[Method 式 (6)(7)](method.md)）。

## 结果

| 论文声称 | 数值 | 定位 | 证据强度 | 可比性 |
|---|---|---|---|---|
| [作者] 相比最新 IG 攻击最高提升 37.3% | 复算为表 2 中两格单模型差：PiT-T 代理 → ViT-B（32.2→69.5）与 Swin-T 代理 → JPEG（35.7→73.0）；表 1 的均值差为 73.9−50.8=23.1 | [Abstract](abstract.md)、[Experiment 表 1/2](experiment.md) | 单次、无种子/方差 | 表 1 同 N=6；表 2 同 N=6，白盒星号列不计入 Mean |
| [作者] 相比其他先进攻击最高提升 8.4% | 复算为表 2 六个 Mean 列中的最大差：MN-v3 代理 MuMoDIG 61.7 vs SIA 53.3；Swin-T 代理 MuMoDIG 73.0 低于 GRA 74.5 | [Abstract](abstract.md)、[Experiment 表 2](experiment.md) | 单次、无种子/方差 | 同一代理下比较，但均值含不同目标集 |
| [作者] 逐步加入路径改动的收益 | RN-18 代理 Mean：MIG 50.8 → MuIG 13.6 → MuMoIG(NB=1) 53.0 → MuMoIG(NB=6) 56.4 → MuMoDIGall 61.6 → MuMoDIG 73.9 | [Experiment 表 1](experiment.md) | 单次 | MuIG 与 MuMoIG(NB=6) 的 NB·NI=36，不是 N=6 的公平行 |
| [作者] 与 SGM/PNAPO 可叠加 | RN-18：SGM 61.0/36.4（CNN/ViT）、MuMoDIG 90.0/62.3、组合 91.1/66.3；PiT-T：PNAPO 58.7/55.5、MuMoDIG 81.4/79.4、组合 83.4/82.0 | [Experiment 表 3](experiment.md) | 单次 | 两组目标集只写「CNNs/ViTs」，未在表内列明 |
| [作者] 先验参数影响 | NT 从 1→50 使平均 ASR 59.2→82.8，NB 59.2→75.0，NI 59.2→67.9；固定 N=6 时最佳组合 NT=6、NB=1、NI=1（90.0/62.3） | [Experiment 表 4/5](experiment.md) | 单次 | 表 4 单变量扫动时 N 随之变化，不是等预算消融 |
| [作者] 真实系统可用 | 百度云 API 100 张：MuMoDIG ASR 91.0%，GRA 74.0%，SIA 87.0% | [Experiment Fig. 7](assets/fig7-baidu-api.png) | 100 张、单次 | 未报告查询预算与标签口径 |

## 局限

- `[作者]` 只说把 IG 技术直接迁移到攻击里需要非平凡改动；未列出 MuMoDIG 失效的场景（[Conclusion](conclusion.md)）。
- `[我的]` 只在 ImageNet 训练/评测，无跨数据集迁移，按领域 R2 只能称「在该设置下有效」；防御模型未报 clean accuracy，AT/HGD/NRP/Bit/JPEG 的成功率变化不能单独归给攻击。
- `[我的]` 无种子数、无重复次数或方差；一次 1,000 张的结果不足以断言 23.1 点或 8.4 点显著。
- `[我的]` 表 1 逐行改动中 MuIG(NB=6,NI=6) 与 MuMoIG(NB=6,NI=6) 的帮助输入数 N=36，与其余行的 N=6 不同，不能用它证明「单调/多样性」单独带来多少；表 4 同样扫动了 N。
- `[我的]` 附录命题 1 的证明用单像素特例和「过拟合发生前」的假设来说明符号冲突，未给出一般情形下的界；表 2 中 Swin-T 代理下 GRA 74.5 高于 MuMoDIG 73.0，「几乎全部领先」有反例。
- `[我的]` 损失改用 −log f(x) 只写「slightly better」未给数字；动量项的单独贡献没有开关对照。

## 待核

- [待核] ε=16、α=1.6 未写「/255」，需看官方代码 `https://github.com/RYC-98/MuMoDIG` 确认实际像素尺度与裁剪方式。
- [待核] 摘要的 37.3% 与 8.4% 分别是单格与 Mean 列的最大值，正文没有明确标注是哪一格/哪一列；本页数值为复算定位。
- [待核] 初始点是否随机、随机种子、每代理是否重复实验均未报告。
- [待核] 表 3、表 5、表 6、表 7 的「CNNs/ViTs」分组平均具体包含哪些目标模型未在表内定义。
- [待核] LBQ 随机分点、RP/AF 采样是否固定种子；每步梯度调用数与墙钟时间的完整对照未给。
- [待核] 百度云 API 评测的 100 张图选取方式、查询次数与标签口径未说明。
- [待核] 表 2 防御的 clean accuracy、AT 的训练配方版本未报告。

## 覆盖

本文 9 节、24 张图表，覆盖第 1–10 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 2 页）、[Experiment](experiment.md)（第 5 页）、[Acknowledge](acknowledge.md)（第 7 页）、[Conclusion](conclusion.md)（第 7 页）、[Reference](reference.md)（第 8 页）、[Appendix](appendix.md)（第 10 页）。
图表：[assets/index.md](assets/index.md)（24 个文件）。
