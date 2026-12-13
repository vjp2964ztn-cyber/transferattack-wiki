# 附录 A–D

[中文目录](index.md) · [原始 PDF 第 21 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=21)

## A 实现细节

所有实验均遵循 TransferAttack 的数据集设定。CWT 使用官方实现进行评估，而 DeCoWA、SIA、SID 和 OPS 未经修改地取自 TransferAttack 库。我们使用截至 2025 年 3 月可用的仓库版本。为便于复现，报告了包括 `torchvision==0.13.1` 在内的软件版本。

对于 DiffPure，我们使用基于 DDPM 净化的官方 ImageNet 实现。输入的对抗图像在净化前从 $224 \times 224$ 调整到 $256 \times 256$，并在分类前调整回 $224 \times 224$。我们将扩散噪声尺度设为 $t = 400$，使用一个采样步，并采用 ResNet-101 作为下游分类器。评估在 1000 张图像上进行，批大小为 1，随机种子为 1234。

对于前端响应关系分析，我们使用 1000 张 ImageNet 验证图像，每个类别一张。对于每张干净图像，每种方法生成 $N = 21$ 个变换视图。相同的变换视图被输入 ResNet-18 和 ViT-B/16，二者分别作为 CNN 与 Transformer 架构的代表。我们从 ResNet-18 的 `layer1.0.conv2` 与 ViT-B/16 的 `blocks.0` 提取前端响应。对于每张图像和每种方法，我们构建第 3.6 节所定义的 CNN 与 ViT T-FRDM，并计算一个 Gap 值和一个 Corr 值。Gap Mean 与 Corr Mean 是通过在全部 1000 张图像上对相应值取平均得到的。所有方法使用相同的干净图像、变换视图数量和随机种子。

## B 不同数量规模下的完整结果

本节提供第 4.2 节所讨论的数量规模实验的完整数值结果。我们在同一组变换视图数量下评估所有基于输入变换的攻击，即 $N \in \{10, 17, 21, 26, 37, 101\}$。所有方法均使用 ResNet-18 作为白盒源模型，并在十二个目标模型上评估，这些目标模型既包括 CNN 架构，也包括基于 Transformer 的架构。

完整表格给出了与图 4 中趋势可视化相对应的详细攻击成功率。总体而言，增大 $N$ 倾向于提升迁移性，但改善程度在不同变换方法之间有所差异。这支持了在比较基于输入变换的攻击时控制隐式集成规模的必要性。在相同数量规模下，FRO 在 CNN 与基于 Transformer 的目标模型上均持续取得较强性能，证实了所提出变换算子的有效性与可扩展性。

## C 前端响应关系分析

本实验考察 CNN 源模型中由变换诱导的前端响应关系是否在异构的 ViT 前端中得到保留。遵循第 3.6 节，我们为 1000 张 ImageNet 图像生成变换视图，并将相同视图输入 ResNet-18 的前端与 ViT-B/16 的一个早期块。随后我们构建相应的由变换诱导的前端响应相异度矩阵，并使用 Gap 和 Corr 对它们进行比较。Gap Mean 反映 CNN 与 ViT 响应关系之间的平均差异，而 Corr Mean 衡量不同变换视图对之间的相对关系结构是否得到保留。

FRO 取得最低的 Gap Mean，为 0.0550。SID 取得第二低的 Gap Mean，为 0.1020。与 SID 相比，FRO 将 CNN 与 ViT 之间的平均前端响应关系差异降低了约 46.1%。同时，FRO 取得 0.9173 的 Corr Mean，接近 OPS 取得的最高结果 0.9280。

Gap 与 Corr 的比较进一步表明，这两个指标捕捉的是互补的方面。OPS 和 CWT 取得较高的 Corr Mean 值，分别为 0.9280 和 0.9187，但它们的 Gap Mean 值分别为 0.1263 和 0.1340，均显著高于 FRO。SID 表现出不同的行为：尽管其 Gap Mean 为第二低，但它的 Corr Mean 仅为 0.8559。总体而言，FRO 在减小关系值差异与保留响应关系结构之间取得了最佳平衡。

## D 效率：运行时间与 GPU 显存

我们使用每张图像的平均时间与不同采样预算 $N$ 下的峰值 GPU 显存来评估实际效率。结果汇总于表 5。

随着 $N$ 增大，所有方法的运行时间都会增加，因为更多的变换视图需要额外的前向与反向计算。在所有采样预算下，FRO 均取得最短的运行时间。在 $N = 101$ 时，FRO 每张图像需要 1.85 秒，而 SIA 为 2.11 秒、CWT 为 3.08 秒，OPS、DeCoWA 和 SID 的运行时间则分别长达 9.50、24.0 和 39.52 秒。这一结果表明，FRO 引入的额外计算开销有限，即使在相对较大的采样预算下仍保持高效。

峰值 GPU 显存受实现策略的强烈影响，并不一定随运行时间成比例增加。FRO、SIA 和 CWT 并行处理变换视图，因此显存消耗随 $N$ 增长而增加。相比之下，OPS、DeCoWA 和 SID 保持几乎恒定的峰值显存，因为它们发布的实现基本以串行方式处理变换视图，以显存效率换取长得多的运行时间。总体而言，FRO 提供了最有利的运行时间性能，同时保持与其他批量并行变换方法相当的显存消耗。

---

**表 3.** 不同方法在不同数量规模下的攻击成功率（%）。（表头英文原文保留：**N method / ResNet-18 ⇒；RN-18、RN-50、RN-101、VGG-16、RegX-50、Inc-v3、Inc-v4、ViT、PiT、Vis.、Swin、CaiT**）

> **译注（与表 1 的冲突）**：本表 $N=21$ 组的 **SID 行**在 10 个共有列上逐格等于表 1（PDF 第 15 页）ResNet-18 块的 **CWT 行**；而同组其余四行（SIA、DeCoWA、OPS、FRO）在 10/10 列上与表 1 完全一致，说明两表同源同一次运行。另，本表的粗体有 3 处与列最大不符，3 处全部落在 CWT 行上（$N=10$ 的 VGG-16 与 Inc-v3、$N=26$ 的 VGG-16）。译文照原文保留表值，引用时须写明取自哪张表。详见 [P-0008](../../../../../wiki/adversarial-examples/thoughts/problems/P-0008-fro-cwt-sid-row-conflict.md)。

| $N$ | 方法 | RN-18 | RN-50 | RN-101 | VGG-16 | RegX-50 | Inc-v3 | Inc-v4 | ViT | PiT | Vis. | Swin | CaiT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | SIA | 100 | 88.4 | 80.5 | 98.4 | 86.1 | 87.0 | 89.6 | 40.0 | 52.2 | 72.2 | 73.4 | 54.0 |
| | DeCoWA | 99.7 | 80.4 | 74.8 | 95.5 | 78.7 | 86.7 | 87.5 | 47.3 | 52.0 | 68.6 | 70.8 | 56.3 |
| | OPS | 99.5 | 79.8 | 75.2 | 95.2 | 79.9 | 88.7 | 88.8 | 48.0 | 51.6 | 65.3 | 70.0 | 55.0 |
| | CWT | 100 | 91.0 | 86.8 | 99.2 | 90.5 | 94.4 | 93.5 | 53.0 | 61.2 | 79.4 | 79.7 | 65.1 |
| | SID | 100 | 89.7 | 86.7 | 98.1 | 89.2 | 93.2 | 94.5 | 55.6 | 63.0 | 78.8 | 80.3 | 65.9 |
| | FRO | 100 | 91.8 | 88.8 | 99.0 | 92.0 | 94.1 | 95.2 | 63.0 | 71.4 | 84.3 | 84.7 | 73.5 |
| 17 | SIA | 100 | 90.9 | 86.1 | 99.1 | 89.7 | 89.6 | 92.9 | 45.2 | 57.8 | 75.8 | 76.5 | 57.5 |
| | DeCoWA | 99.9 | 84.3 | 81.0 | 97.0 | 83.9 | 90.2 | 90.4 | 53.6 | 59.2 | 73.6 | 74.9 | 62.6 |
| | OPS | 99.9 | 85.6 | 83.4 | 96.6 | 86.2 | 93.5 | 93.6 | 55.5 | 59.9 | 73.0 | 75.8 | 64.4 |
| | CWT | 100 | 92.8 | 89.6 | 99.3 | 92.7 | 94.8 | 95.2 | 57.7 | 68.1 | 83.2 | 83.5 | 70.3 |
| | SID | 100 | 92.2 | 90.4 | 98.7 | 92.0 | 95.7 | 96.3 | 60.3 | 66.6 | 84.1 | 83.1 | 71.8 |
| | FRO | 100 | 94.7 | 92.1 | 99.4 | 93.2 | 96.7 | 96.7 | 66.1 | 76.3 | 88.8 | 88.2 | 77.6 |
| 21 | SIA | 100 | 92.3 | 87.1 | 99.2 | 90.7 | 90.8 | 93.3 | 47.0 | 58.7 | 76.5 | 77.1 | 59.8 |
| | DeCoWA | 99.9 | 85.8 | 82.0 | 98.0 | 84.9 | 90.6 | 91.4 | 53.7 | 60.0 | 75.0 | 76.5 | 64.1 |
| | OPS | 99.9 | 87.5 | 84.6 | 96.7 | 87.6 | 94.7 | 94.8 | 58.3 | 62.1 | 75.9 | 79.0 | 67.4 |
| | CWT | 100 | 94.2 | 90.8 | 99.3 | 92.9 | 95.2 | 95.6 | 58.7 | 68.2 | 84.9 | 83.0 | 71.0 |
| | SID | 100 | 93.2 | 90.3 | 99.0 | 93.0 | 96.2 | 96.9 | 62.2 | 68.2 | 83.7 | 83.8 | 72.0 |
| | FRO | 100 | 95.6 | 92.4 | 99.5 | 94.1 | 96.3 | 96.8 | 69.1 | 76.4 | 89.9 | 90.0 | 78.9 |
| 26 | SIA | 100 | 92.3 | 88.5 | 99.4 | 91.8 | 91.2 | 93.1 | 48.3 | 58.9 | 78.6 | 79.4 | 61.6 |
| | DeCoWA | 99.9 | 86.8 | 82.5 | 98.5 | 86.3 | 91.8 | 93.5 | 56.4 | 62.6 | 77.5 | 79.7 | 65.3 |
| | OPS | 99.9 | 89.1 | 88.1 | 97.9 | 89.3 | 95.5 | 95.4 | 59.9 | 64.7 | 79.6 | 80.7 | 70.9 |
| | CWT | 100 | 94.3 | 90.9 | 99.5 | 93.8 | 95.5 | 96.2 | 59.3 | 70.4 | 85.1 | 84.3 | 72.4 |
| | SID | 100 | 93.9 | 92.0 | 99.0 | 94.3 | 96.4 | 97.3 | 65.2 | 69.6 | 85.6 | 85.6 | 73.9 |
| | FRO | 100 | 95.8 | 93.3 | 99.5 | 95.1 | 97.0 | 97.1 | 70.4 | 77.2 | 90.3 | 90.4 | 80.4 |
| 37 | SIA | 100 | 93.8 | 90.5 | 99.3 | 92.6 | 92.7 | 94.2 | 50.5 | 62.4 | 80.2 | 80.7 | 63.0 |
| | DeCoWA | 100 | 88.2 | 85.0 | 98.9 | 88.5 | 93.4 | 93.6 | 59.0 | 66.2 | 80.0 | 78.7 | 68.8 |
| | OPS | 100 | 90.2 | 89.5 | 98.1 | 91.2 | 96.2 | 96.2 | 64.9 | 68.1 | 82.9 | 84.8 | 74.0 |
| | CWT | 100 | 95.5 | 93.0 | 99.5 | 94.7 | 96.5 | 96.5 | 61.6 | 71.5 | 87.3 | 87.2 | 74.2 |
| | SID | 100 | 94.1 | 93.0 | 99.2 | 94.5 | 96.2 | 98.2 | 66.3 | 71.4 | 86.9 | 87.2 | 75.8 |
| | FRO | 100 | 96.4 | 94.3 | 99.6 | 95.8 | 97.6 | 97.3 | 71.6 | 79.9 | 91.4 | 91.8 | 82.1 |
| 101 | SIA | 100 | 94.9 | 92.3 | 99.4 | 94.7 | 93.7 | 94.8 | 51.9 | 65.4 | 83.8 | 84.3 | 66.2 |
| | DeCoWA | 100 | 91.0 | 90.8 | 99.2 | 91.3 | 94.8 | 96.2 | 65.3 | 70.0 | 84.8 | 84.6 | 72.7 |
| | OPS | 100 | 94.0 | 94.4 | 99.2 | 95.2 | 98.4 | 97.8 | 75.3 | 77.1 | 88.7 | 88.3 | 82.6 |
| | CWT | 100 | 96.6 | 94.0 | 99.6 | 96.2 | 96.6 | 97.5 | 65.4 | 74.7 | 89.3 | 88.1 | 77.9 |
| | SID | 100 | 96.2 | 94.8 | 99.4 | 96.1 | 97.6 | 98.4 | 71.3 | 74.8 | 89.9 | 89.3 | 79.2 |
| | FRO | 100 | 97.6 | 96.4 | 99.8 | 96.8 | 98.3 | 98.1 | 76.1 | 82.9 | 93.4 | 95.0 | 85.0 |

---

**表 4.** 在 1000 张 ImageNet 图像上的 CNN–ViT 前端响应关系结果。更低的 Gap Mean 与更高的 Corr Mean 表示更好的性能。（表头英文原文保留：**Method / Gap Mean ↓ / Corr Mean ↑**）

| 方法 | Gap Mean ↓ | Corr Mean ↑ |
|---|---|---|
| FRO | 0.0550 | 0.9173 |
| SID | 0.1020 | 0.8559 |
| SIA | 0.1158 | 0.8018 |
| OPS | 0.1263 | 0.9280 |
| CWT | 0.1340 | 0.9187 |
| DeCoWA | 0.1927 | 0.8703 |

---

**表 5.** 不同采样预算 $N$ 下的运行时间（每张图像的秒数）与峰值 GPU 显存（MB）。（表头英文原文保留：**N = 10 / N = 17 / N = 21 / N = 26 / N = 37 / N = 101；Method / Time / Mem**）

| 方法 | $N = 10$ Time | $N = 10$ Mem | $N = 17$ Time | $N = 17$ Mem | $N = 21$ Time | $N = 21$ Mem | $N = 26$ Time | $N = 26$ Mem | $N = 37$ Time | $N = 37$ Mem | $N = 101$ Time | $N = 101$ Mem |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SIA | 0.2632 | 2200 | 0.3704 | 2530 | 0.4320 | 2678 | 0.5405 | 2822 | 0.7692 | 3500 | 2.11 | 5662 |
| DeCoWA | 2.42 | 2154 | 3.92 | 2154 | 4.724 | 1844 | 6.10 | 2154 | 8.56 | 2154 | 24.0 | 2154 |
| OPS(10,5,4) | 0.9615 | 1860 | 1.60 | 1880 | 2.022 | 1884 | 2.56 | 1886 | 3.34 | 1874 | 9.50 | 1892 |
| CWT | 0.3509 | 2214 | 0.5556 | 2544 | 0.6667 | 2706 | 0.7692 | 2846 | 1.09 | 3532 | 3.08 | 5740 |
| SID | 3.73 | 1856 | 6.49 | 1866 | 8.23 | 1866 | 10.19 | 1868 | 14.28 | 1868 | 39.52 | 1868 |
| FRO | 0.2128 | 2198 | 0.3226 | 2530 | 0.3860 | 2678 | 0.4505 | 2822 | 0.6667 | 3504 | 1.85 | 5660 |

---

**图 7.** 在一张代表性的 ImageNet 图像上，不同方法的变换视图及由变换诱导的前端响应关系的定性比较。每一行对应一种变换方法，各列依次展示代表性的变换视图、CNN T-FRDM、ViT T-FRDM，以及它们逐元素的绝对差异（GAP）。所有 CNN 与 ViT T-FRDM 共享同一色标，而所有 GAP 图共享另一套公共色标。GAP 列中颜色越深，表示 CNN 与 ViT 前端之间的响应关系差异越小。（图注英文原文保留：**Figure 7: Qualitative comparison of transformed views and transformation-induced frontend response relations for different methods on a representative ImageNet image. Each row corresponds to one transformation method, while the columns show representative transformed views, the CNN T-FRDM, the ViT T-FRDM, and their element-wise absolute gap, respectively. All CNN and ViT T-FRDMs share the same color scale, whereas all GAP maps share another common color scale. Darker values in the GAP column indicate smaller response-relation discrepancies between the CNN and ViT frontends.**）

![page-25-image-01.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-01.png)
![page-25-image-02.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-02.png)
![page-25-image-03.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-03.png)
![page-25-image-04.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-04.png)
![page-25-image-05.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-05.png)
![page-25-image-06.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-06.png)
![page-25-image-07.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-07.png)
![page-25-image-08.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-08.png)
![page-25-image-09.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-09.png)
![page-25-image-10.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-10.png)
![page-25-image-11.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-11.png)
![page-25-image-12.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-12.png)
![page-25-image-13.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-13.png)
![page-25-image-14.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-14.png)
![page-25-image-15.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-15.png)
![page-25-image-16.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-16.png)
![page-25-image-17.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-17.png)
![page-25-image-18.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-18.png)
![page-25-image-19.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-19.png)
![page-25-image-20.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-20.png)
![page-25-image-21.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-21.png)
![page-25-image-22.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-22.png)
![page-25-image-23.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-23.png)
![page-25-image-24.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-24.png)
![page-25-image-25.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-25.png)
![page-25-image-26.png](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-25-image-26.png)
