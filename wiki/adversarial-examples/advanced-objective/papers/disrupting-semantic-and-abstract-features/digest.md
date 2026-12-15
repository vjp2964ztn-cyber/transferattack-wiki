---
type: Digest
title: 速览：Disrupting Semantic and Abstract Features for Better Adversarial Transferability
description: SAFER 用 BlockMix 加频谱 Self-Mix 估 FIA 式权重矩阵；论文所有「平均领先」都是含白箱的 8 列口径，Table 8 实际对的是 RPA 而非更强基线 NAA，Table 5 的消融百分比在任何列子集下都复现不出。
status: draft
coverage: full
paper_title: Disrupting Semantic and Abstract Features for Better Adversarial Transferability
generated:
  by: workbuddy/agent
  at: 2026-12-12T20:50:00+08:00
sources:
- id: pdf
  resource: paper.pdf
  title: 原始 PDF
stale_after: 2027-06-01T00:00:00+08:00
---

# 速览：Disrupting Semantic and Abstract Features for Better Adversarial Transferability

> 先读这一页，再决定翻哪一节。`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是 PDF 里确认不了的。

## 一句话

在 ImageNet 兼容集 1000 张、ε=16、T=10、N=30、Inc-v3 单代理下，SAFER 先 BlockMix 再对频谱 Self-Mix，用这 30 个变换副本估 FIA 式权重矩阵；对 NAA 的领先按论文自己的含白箱 8 列口径是 3.1 点，只算 7 个黑箱是 3.4 点（`[作者]` 3.1，`[我的]` 重算 3.4），代价是白箱从 100.0 掉到 97.8。

## 设定

| 项 | 值 | 定位 |
|---|---|---|
| 出处 | ACM MM '25（2025-10-27~31，Dublin）；PDF 内无 DOI、无卷号页码 | 页眉 |
| 代理模型 | Inc-v3 主表；Inc-v4 / Res-152 / VGG-16 见附录 | §4.1、Table 1、Table 6–7 |
| 评测模型 | 4 个常规 CNN + 3 个对抗训练集成；5 个 ViT；8 种防御 | Table 1–3 |
| 数据集 | ImageNet 兼容集 1000 张，299×299×3 | §4.1 |
| ε / 步数 / 步长 | 16、T=10、α=1.6、decay μ=1.0 | §4.1 |
| 基线 | 统一 MIM 作 backbone，叠 FIA / RPA / NAA | §4.1 |
| 算力是否对齐 | 对齐：全部 feature-level 方法 ensemble number N=30 | §4.1 |

`[我的]` 这次梯度预算的对比是干净的，不像 SID 那样混着 20 倍查询差。代价在单次变换的开销：SAFER 每轮要 BlockMix 加 Self-Mix 加一次反传，FIA 只做一次 dropout，N 相同但单步成本更高，论文未折算成实际耗时。

`[我的]` 平均口径要单独记：论文正文所有「average margin」都是 **8 列平均，含白箱那一格**。Table 1 的 8 列是 Inc-v3、Inc-v4、IncRes-v2、Res-152、VGG-16、Inc-v3ens3、Inc-v3ens4、IncRes-v2ens，代理模型自身那格带 `*`。这也是「3.1% 对不上 3.4%」的真正原因，不是算错。

## 方法

- BlockMix：切成 5×5 块，以 1−p 的概率把块换成异类图像的块，破坏语义 —— [Method](method.md)
- Self-Mix：DCT 后随机旋转 β∈[−π/4,π/4]，与原谱相加再 IDCT，`D⁻¹[D(x)+μ·R(D(x),β)]` —— [Method](method.md)
- 权重矩阵：对 N=30 个变换副本求 f_k 梯度平均、L2 归一化，取 k=Mix5b（沿用 FIA）—— [Method](method.md)
- 目标与更新：`L=Σ(Δ⊙f_k(x_adv))`，仍用 MIM 更新 —— [Method](method.md)
- 超参：n_b=5、p=0.9、μ=0.4、β 每步重采样 —— §4.1、Fig. 5

`[我的]` 真正的新东西只有权重矩阵怎么估，优化器、目标形式、层选择全部照搬 FIA。论文自己写「use the same strategy as FIA」，所以收益归因只能落在变换上。

## 结果

「8 列」= 含白箱那一格；「黑箱列」= 去掉代理模型自身那一格（Table 1 为 7 列，Table 4 为 5–6 列）。

| 论文声称 | 按 8 列（含白箱）复算 | 按黑箱列复算 | 定位 |
|---|---|---|---|
| 超 NAA 平均 3.1%（Inc-v3） | **3.08** | 3.40 | Table 1 |
| 五 ViT 最低 43.8%，超最佳基线 2.6–5.9% | 逐格 2.6 / 3.9 / 4.4 / 5.9 / 4.7，完全吻合 | 同（ViT 无白箱） | Table 2 |
| 八防御全面超 RPA 与 NAA（未给数） | 对 NAA 逐列 2.1 / 0.9 / 1.8 / 5.8 / 5.5 / 5.4 / 1.7 / 0.9，均值 3.01 | 同 | Table 3 |
| 集成 3.2 / 3.5 / 2.5 / 3.4% | 3.24 / 2.92 / 2.56 / 3.54 | 4.48 / 3.62 / 2.78 / 4.23 | Table 4 |
| 附录 ViT 2.5 / 3.5 / 3.7% | 2.52 / 3.52 / 3.74，全部吻合 | 同 | Table 6 |
| 附录八防御 2.6 / 2.8 / 3.3% | 2.60 / 2.74 / 4.86 | 同 | Table 7 |
| 组合 DIM / Admix / SSA：3.9 / 3.0 / 2.8% | 只有柱高，未复算 | — | Fig. 3 |
| 组合 SGM / LinBP / BPA：2.1 / 0.7 / 2.4% | 只有柱高，未复算 | — | Fig. 4 |
| 组合 EMI / GMI / VMI：4.7 / 3.5 / 3.1% | 4.69 / 3.53 / 3.12，但**对的是 RPA** | 对 NAA 只有 3.41 / 2.09 / 3.24 | Table 8 |
| 消融 BlockMix +16.3、Self-Mix +32.6 | 18.35 / 29.07 | 21.51 / 33.80 | Table 5 |

`[我的]` 三处结论，按可引用程度排序：

1. **平均口径已定案**。论文的 3.1、3.2、2.5、3.4、2.5、3.5、3.7、2.6、2.8 全部是含白箱的 8 列平均，逐格复算误差都在 0.05 以内。引用时必须带口径：写「3.1%」是作者值，写「黑箱 3.4%」是重算值，两者不是矛盾。
2. **Table 8 的对照基线与正文不符**。正文说「surpasses the best baseline method by 4.7%, 3.5%, and 3.1%」，但按 8 列平均，EMI 与 GMI 两个分块上 NAA 都比 RPA 高（69.76 对 68.49、68.91 对 67.48），只有 VMI 分块 RPA 略高（73.45 对 73.34）。而 4.7 / 3.5 / 3.1 三个数恰好等于对 RPA 的差值。也就是说这两格的「best baseline」取错了，实际对最强基线只有 3.4 / 2.1 / 3.2。Table 7 的同类声称没有这个问题：VGG-16 那格的 3.3 确实对应 RPA，因为该源上 RPA（77.83）高于 NAA（76.20）。
3. **Table 5 的消融百分比复现不出**。我穷举了 8 列的全部 255 个非空子集，没有任何一组的 BlockMix 差值落在 16.3、Self-Mix 差值落在 32.6；8 列是 18.35 / 29.07，7 黑箱是 21.51 / 33.80，4 个常规 CNN 是 26.70 / 36.98，3 个集成是 14.60 / 29.57。结合「Table 5 的 MIM 基线比 Table 1 低 0.4–0.7」，这两组数最可能来自更早一次重跑。

`[我的]` 与库内工作的关系：SAFER 的 Self-Mix 与 [SSA](../../../input-transformation-based/papers/frequency-domain-model-augmentation/index.md) 的谱变换同源（附录 B 专门做了区分），权重矩阵形式与 [FIA](../fia-feature-importance-aware-attack/index.md) 一致，基线 [NAA](../naa-neuron-attribution-based-attack/index.md) 同属把注意力放到中层特征的路线。Table 1 里 NAA 的白箱只有 97.0、SAFER 97.8，两者都低于 [MI-FGSM](../../../gradient-based/papers/boosting-adversarial-attacks-with-momentum/index.md) 的 100.0，这条「特征级攻击用白箱换黑箱」的取舍在 [P2FA](../p2fa-pixel2feature-attack/index.md) 那一页同样成立。

## 局限

- `[作者]` 承认 feature-level 攻击会略降白箱：MIM 100.0、SAFER 97.8，换取黑箱大幅提升。
- `[作者]` 正文无局限节，结论只讲 superior transferability。
- `[我的]` 层选择 k=Mix5b 直接沿用 FIA，Fig. 6 只给层深曲线，没有「同层、换方法」的交叉对照。按方向 R2 第 2 条，特征目标与代理本就耦合，这里的公平性靠所有基线用同一层撑着，而不是靠对照证明。
- `[我的]` 单独 BlockMix 到 77.5、单独 Self-Mix 到 70.9（VGG-16），合并 77.5，不是两项收益相加。说明两者作用在同一处，即权重矩阵，而不是互补。论文把这解释成「平衡」，但没有给出破坏比例的直接度量。
- `[我的]` 单数据集、单 ε、单 T，β 与 μ 的最优值只在 Inc-v3 上调过，换代理模型或 ViT 是否仍最优未测。附录 Table 6/7 虽然换了三个源模型，但超参仍是 Inc-v3 上选的。
- `[我的]` 每步要跑 N=30 次变换，单步成本至少是 FIA 的 30 倍（FIA 也取 N=30，但只需 dropout，不需 DCT/IDCT 与块置换）。论文只对齐了副本数，没给墙钟时间。

## 待核

- **Table 5 的 16.3 / 32.6 来源不明**：任何列子集都复现不出，且该表 MIM 基线（VGG-16 38.9 / Inc-v4 41.8 / Res-152 32.6）与 Table 1 的同一行（39.6 / 42.4 / 33.0）不一致，论文未说明是否重跑。
- **Table 4「留出 Res-152」那一块对不上**：实算 8 列 2.92（黑箱 6 列 3.62），声称 3.5；其余三块 3.24 / 2.56 / 3.54 与 3.2 / 2.5 / 3.4 都能对上。可能是分块顺序与我的读法不同，也可能是该块另有算法。
- **附录 B 的「对 SSA 高 11.1%」找不到对应表**。Fig. 3(c) 里 SAFER 相对 NAA 只高约 3 点（与 Table 1 的 3.4 一致），相对 SSA 单独（Vanilla 柱）的差在多数目标模型上远大于 11，所以 11.1 既不是对 NAA 的差，也不是对 SSA 的差。
- **Fig. 3、Fig. 4 的组合实验只有柱高**，没有数值表；正文的 3.9 / 3.0 / 2.8 与 2.1 / 0.7 / 2.4 无法逐格核对。
- 种子数与重复次数：全文未报，所有表应为单次运行。
- Fig. 5（μ、p 扫描）与 Fig. 6（层深）只有曲线，μ=0.4 与 p=0.9 的最优点靠读图确认。

## 覆盖

本文 8 节、34 张图表，覆盖第 1–14 页。

章节页：[Abstract](abstract.md)（第 1 页）、[Introduction](introduction.md)（第 1 页）、[Related Work](related-work.md)（第 2 页）、[Method](method.md)（第 3 页）、[Experiment](experiment.md)（第 5 页）、[Conclusion](conclusion.md)（第 9 页）、[Reference](reference.md)（第 9 页）、[Appendix](appendix.md)（第 11 页）。
图表：[assets/index.md](assets/index.md)（34 个文件）。
