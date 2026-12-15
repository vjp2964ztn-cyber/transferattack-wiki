# 4 实验

[中文目录](index.md) · [原始 PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/paper.pdf#page=8)

## 4.1 实验设定

**数据集。** 沿用先前工作 [4,5,9,10]，我们在 ImageNet 兼容数据集（脚注 5：https://github.com/cleverhans-lab/cleverhans/tree/master/cleverhans_v3.1.0/examples/nips17_adversarial_competition/dataset ）上开展实验，该数据集包含 1000 张分辨率为 299×299×3 的图像。

**模型。** 我们选取六个流行的正常训练模型：Inception-v3（Inc-v3）[38]、Inception-v4（Inc-v4）[37]、Inception-Resnet-v2（IncRes-v2）[37]、Resnet-v2-50（Res-50）、Resnet-v2-101（Res-101）与 Resnet-v2-152（Res-152）[15]。防御方面，我们考虑九个对黑盒攻击鲁棒的防御模型：Inc-v3ens3、Inc-v3ens4、IncRes-v2ens [42]、HGD [21]、R&P [51]、NIPS-r3 [41]、JPEG [14]、RS [17] 与 NRP [29]。

**对比方法。** 为展示所提出的谱模拟攻击的有效性，我们与多种最先进的攻击方法比较，包括 MI-FGSM [4]、DI-FGSM [53]、TI-FGSM [5]、PI-FGSM [10]、SI-NI-FGSM [22]、VT-FGSM [45]、FI-FGSM [47] 与 Admix [46]。此外我们还比较这些方法的组合版本，例如 TI-DIM（TI-FGSM、MI-FGSM 与 DI-FGSM 的组合）与 SI-NI-TI-DIM。

**参数设置。** 所有实验中最大扰动 $\epsilon = 16$（**原文未写 /255**），迭代次数 $T = 10$，步长 $\alpha = \epsilon/T = 1.6$。MI-FGSM 的衰减因子 $\mu = 1.0$；DI-FGSM 的变换概率 $p = 0.5$；TI-FGSM 的核长 $k = 7$；PI-FGSM 的放大因子 $\beta = 10$、投影因子 $\gamma = 16$，核长对正常训练模型取 $k_w = 3$、对防御模型取 $k_w = 7$；SI-NI-FGSM 的副本数 $m_1 = 5$；VT-FGSM 的超参 $\beta = 1.5$、采样样本数 20；FI-FGSM 的丢弃概率对正常训练模型 $p_d = 0.3$、对防御模型 $p_d = 0.1$，集成规模 30；Admix 的副本数 $m_1 = 5$（脚注 6：注意 Admix 默认配备 SI-FGSM）、采样数 $m_2 = 3$、掺混比例 $\eta = 0.2$。对我们提出的 S2I-FGSM，$M$ 的调节因子 $\rho = 0.5$，$\xi$ 的标准差 $\sigma$ 直接取 $\epsilon$ 的值，谱变换次数 $N = 20$（关于 $\rho$、$\sigma$ 与 $N$ 的讨论见补充材料 B 节）。组合版本的参数设置相同。

## 4.2 攻击正常训练模型

本节考察正常训练模型的脆弱性。我们首先在表 1 中把 S2I-FGSM 与 MI-FGSM [4]、DI-FGSM [53]、PI-FGSM [10] 比较。一眼可见，S2I-FGSM 在所有黑盒模型上都持续超过知名基线攻击。例如攻击 Inc-v3 时，MI-FGSM、DI-FGSM 与 PI-FGSM 分别只有 47.2%、38.2% 与 49.6% 的对抗样本迁移到 IncRes-v2，而我们的 S2I-FGSM 能达到高得多的 58.9% 成功率。这有力地验证了所提方法对抗正常训练模型的高度有效性。

此外我们还报告了带动量项 [4] 的方法的结果。如表 1 所示，所提方法与最先进方法之间的性能差距仍然很大。值得注意的是，我们的 S2I-MI-FGSM 构造的对抗样本平均能取得 88.8% 的成功率，分别超过 SI-NI-FGSM、VT-MI-FGSM 与 FI-MI-FGSM 7.3%、12.2% 与 6.3%。这也说明我们的方法与现有攻击的组合能显著增强对抗样本的迁移性。

**表 1**：六个正常训练模型上的攻击成功率（%）。对抗样本分别通过 Inc-v3、Inc-v4、IncRes-v2 与 Res-152 构造。"*" 表示白盒攻击。

| 代理 | 攻击 | Inc-v3 | Inc-v4 | IncRes-v2 | Res-152 | Res-50 | Res-101 | 平均 |
|---|---|---|---|---|---|---|---|---|
| Inc-v3 | MI-FGSM | 100.0* | 50.6 | 47.2 | 40.6 | 46.9 | 41.7 | 54.5 |
| Inc-v3 | DI-FGSM | 99.7* | 48.3 | 38.2 | 31.8 | 39.0 | 33.8 | 48.5 |
| Inc-v3 | PI-FGSM | 100.0* | 56.5 | 49.6 | 45.0 | 50.1 | 44.7 | 57.7 |
| Inc-v3 | **S2I-FGSM（本文）** | 99.7* | **65.0** | **58.9** | **50.3** | **56.2** | **53.3** | **63.9** |
| Inc-v3 | SI-NI-FGSM | 100.0* | 76.0 | 75.8 | 67.7 | 73.0 | 69.4 | 77.0 |
| Inc-v3 | VT-MI-FGSM | 100.0* | 75.0 | 69.6 | 62.7 | 67.1 | 63.1 | 72.9 |
| Inc-v3 | FI-MI-FGSM | 98.8* | 83.6 | 80.0 | 72.7 | 80.2 | 74.9 | 81.7 |
| Inc-v3 | **S2I-MI-FGSM（本文）** | 99.6* | **88.2** | **85.8** | **81.0** | **83.4** | **81.3** | **86.6** |
| Inc-v4 | MI-FGSM | 62.0 | 100.0* | 46.2 | 41.4 | 47.7 | 42.8 | 56.7 |
| Inc-v4 | DI-FGSM | 54.1 | 99.1* | 36.3 | 31.4 | 33.7 | 30.4 | 47.5 |
| Inc-v4 | PI-FGSM | 60.3 | 100.0* | 45.9 | 44.1 | 50.3 | 42.7 | 57.2 |
| Inc-v4 | **S2I-FGSM（本文）** | **70.2** | 99.6* | **57.1** | **48.1** | **56.5** | **47.7** | **63.2** |
| Inc-v4 | SI-NI-FGSM | 83.8 | 99.9* | 78.2 | 73.3 | 77.0 | 73.9 | 81.0 |
| Inc-v4 | VT-MI-FGSM | 77.8 | 99.8* | 71.5 | 64.1 | 65.7 | 64.4 | 73.9 |
| Inc-v4 | FI-MI-FGSM | 84.9 | 94.7* | 78.0 | 75.4 | 78.0 | 75.7 | 81.1 |
| Inc-v4 | **S2I-MI-FGSM（本文）** | **90.3** | 99.6* | **86.5** | **83.1** | **83.3** | **81.0** | **87.3** |
| IncRes-v2 | MI-FGSM | 60.4 | 52.8 | 99.4* | 45.9 | 49.1 | 46.3 | 59.0 |
| IncRes-v2 | DI-FGSM | 56.5 | 49.1 | 97.8* | 35.6 | 38.3 | 37.1 | 52.4 |
| IncRes-v2 | PI-FGSM | 62.6 | 57.9 | 99.5* | 47.0 | 51.4 | 47.9 | 61.1 |
| IncRes-v2 | **S2I-FGSM（本文）** | **76.0** | **67.7** | 98.3* | **56.2** | **59.8** | **58.4** | **69.4** |
| IncRes-v2 | SI-NI-FGSM | 86.4 | 82.3 | 99.8* | 76.8 | 79.6 | 76.4 | 83.4 |
| IncRes-v2 | VT-MI-FGSM | 79.3 | 75.6 | 99.5* | 66.8 | 69.5 | 69.5 | 76.7 |
| IncRes-v2 | FI-MI-FGSM | 81.9 | 77.9 | 89.2* | 72.3 | 75.2 | 75.0 | 78.6 |
| IncRes-v2 | **S2I-MI-FGSM（本文）** | **89.8** | **89.0** | 98.4* | **84.9** | **86.0** | **84.3** | **88.7** |
| Res-152 | MI-FGSM | 54.7 | 50.1 | 45.5 | 99.4* | 84.0 | 86.5 | 70.0 |
| Res-152 | DI-FGSM | 57.3 | 51.5 | 47.2 | 99.3* | 83.1 | 85.1 | 70.6 |
| Res-152 | PI-FGSM | 63.2 | 55.1 | 47.8 | 99.7* | 82.8 | 84.8 | 72.2 |
| Res-152 | **S2I-FGSM（本文）** | **66.8** | **62.8** | **57.4** | 99.7* | **92.8** | **94.4** | **79.0** |
| Res-152 | SI-NI-FGSM | 75.3 | 72.9 | 70.2 | 99.7* | 94.5 | 94.9 | 84.6 |
| Res-152 | VT-MI-FGSM | 73.7 | 69.4 | 66.4 | 99.5* | 93.1 | 93.8 | 82.7 |
| Res-152 | FI-MI-FGSM | 83.7 | 82.1 | 78.6 | 99.4* | 93.6 | 94.2 | 88.6 |
| Res-152 | **S2I-MI-FGSM（本文）** | **88.1** | **86.9** | **86.3** | 99.7* | **97.5** | **97.6** | **92.7** |

**图 2**：在 Inc-v3 [38]、Inc-v4 [37]、IncRes-v2 [37] 与 Res152 [15] 上攻击的对比。干净图像的真实标签是 American coot，在 top-5 置信度分布图中标为橙色。对抗样本通过 Inc-v3 [38] 由 I-FGSM [18]、SI-FGSM [22] 与我们提出的 S2I-FGSM 分别构造。值得注意的是，我们的方法能同时成功攻击白盒模型与所有黑盒模型。归档把这张图拆成 4 个图像对象，按文件顺序对应四个代理：

![图 2 第 1 列](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-09-image-01.png)
![图 2 第 2 列](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-09-image-02.png)
![图 2 第 3 列](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-09-image-03.png)
![图 2 第 4 列](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-09-image-04.png)

## 4.3 攻击防御模型

尽管许多攻击方法能轻易骗过正常训练的模型，但它们在攻击带防御机制的模型时可能失效。为进一步验证所提方法的优越性，我们针对防御模型开展了一系列实验。考虑到攻击的原始版本对防御模型效果较差，我们采用更强的 DIM、TI-DIM、PI-TI-DI-FGSM、SI-NI-TI-DIM、VT-TI-DIM、FI-TI-DIM 与 Admix-TI-DIM 作为对比方法，与我们提出的 S2I-TI-DIM、S2I-SI-DIM 与 S2I-SI-TI-DIM 比较。

**单模型攻击。** 我们首先考察通过单一替代模型构造的对抗样本的迁移性。从表 2 的结果可以看到，我们的算法能显著增强现有攻击。例如，假设通过 Inc-v3 生成对抗样本，TI-DIM 在九个防御模型上只取得 39.0% 的平均成功率，而我们提出的 S2I-TI-DIM 能取得约 2 倍的迁移性，即超过 TI-DIM 35.7%。这展示了所提方法对抗防御模型的显著有效性。

**表 2**：九个防御模型上的攻击成功率（%）。对抗样本分别通过 Inc-v3、Inc-v4、IncRes-v2 与 Res-152 构造。

| 代理 | 攻击 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens | HGD | R&P | NIPS-r3 | JPEG | RS | NRP | 平均 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Inc-v3 | TI-DIM | 43.2 | 42.1 | 27.9 | 36.0 | 30.2 | 37.4 | 56.7 | 55.8 | 22.0 | 39.0 |
| Inc-v3 | PI-TI-DI-FGSM | 43.5 | 46.3 | 35.3 | 33.9 | 35.2 | 39.9 | 47.6 | 74.9 | 37.0 | 43.7 |
| Inc-v3 | SI-NI-TI-DIM | 55.0 | 53.0 | 36.5 | 37.0 | 37.9 | 48.5 | 72.3 | 55.2 | 32.7 | 47.6 |
| Inc-v3 | VT-TI-DIM | 61.3 | 60.4 | 46.6 | 53.9 | 47.8 | 53.3 | 68.3 | 62.4 | 36.1 | 54.5 |
| Inc-v3 | FI-TI-DIM | 61.8 | 59.6 | 49.2 | 51.7 | 48.3 | 55.0 | 71.3 | 64.5 | 38.0 | 55.5 |
| Inc-v3 | Admix-TI-DIM | 75.3 | 72.1 | 56.7 | 65.8 | 59.8 | 66.0 | 83.7 | 70.5 | 45.3 | 66.1 |
| Inc-v3 | **S2I-TI-DIM（本文）** | **81.5** | **81.2** | **69.8** | **77.8** | **70.1** | **77.2** | **86.7** | 71.8 | **56.0** | **74.7** |
| Inc-v3 | **S2I-SI-DIM（本文）** | 83.8 | 81.8 | 64.8 | 71.1 | 68.9 | 77.4 | **91.8** | 72.6 | 52.3 | 73.8 |
| Inc-v3 | **S2I-SI-TI-DIM（本文）** | **88.6** | **87.8** | **77.9** | **81.1** | **77.6** | **83.3** | 91.3 | 71.0 | 55.1 | **79.3** |
| Inc-v4 | TI-DIM | 38.4 | 38.1 | 27.7 | 33.7 | 29.5 | 33.0 | 51.2 | 55.0 | 19.0 | 36.2 |
| Inc-v4 | PI-TI-DI-FGSM | 42.3 | 43.8 | 32.5 | 33.0 | 33.9 | 36.7 | 46.0 | 74.8 | 32.3 | 41.7 |
| Inc-v4 | SI-NI-TI-DIM | 60.2 | 56.9 | 43.8 | 46.0 | 46.5 | 52.7 | 73.7 | 56.3 | 32.5 | 52.1 |
| Inc-v4 | VT-TI-DIM | 57.7 | 57.2 | 46.9 | 55.1 | 48.9 | 50.4 | 63.3 | 59.1 | 34.9 | 52.6 |
| Inc-v4 | FI-TI-DIM | 61.0 | 58.4 | 50.6 | 53.6 | 51.7 | 55.1 | 67.7 | 62.6 | 38.6 | 55.5 |
| Inc-v4 | Admix-TI-DIM | 77.3 | 74.1 | 63.8 | 73.4 | 67.1 | 71.4 | 82.6 | 67.2 | 48.0 | 69.4 |
| Inc-v4 | **S2I-TI-DIM（本文）** | 78.7 | 78.0 | 69.9 | 76.6 | 71.9 | 77.1 | 83.5 | 73.4 | 55.0 | 73.8 |
| Inc-v4 | **S2I-SI-DIM（本文）** | 86.0 | 83.7 | 72.4 | 78.4 | 76.8 | 81.7 | **91.2** | 73.9 | 60.9 | 78.3 |
| Inc-v4 | **S2I-SI-TI-DIM（本文）** | **88.7** | **87.7** | **81.7** | **86.1** | **83.5** | **86.3** | 90.8 | **75.0** | 59.6 | **82.2** |
| IncRes-v2 | TI-DIM | 48.0 | 43.6 | 38.9 | 43.9 | 40.5 | 43.2 | 57.3 | 57.3 | 24.7 | 44.2 |
| IncRes-v2 | PI-TI-DI-FGSM | 49.7 | 51.1 | 46.0 | 40.1 | 45.9 | 47.8 | 50.6 | 78.0 | 41.0 | 50.0 |
| IncRes-v2 | SI-NI-TI-DIM | 71.8 | 62.8 | 55.6 | 53.2 | 59.6 | 64.7 | 82.0 | 60.6 | 41.0 | 61.3 |
| IncRes-v2 | VT-TI-DIM | 65.9 | 60.1 | 58.2 | 60.3 | 57.6 | 60.1 | 70.1 | 61.2 | 36.9 | 58.9 |
| IncRes-v2 | FI-TI-DIM | 58.1 | 54.4 | 53.5 | 52.6 | 52.2 | 56.8 | 64.2 | 64.4 | 39.8 | 55.1 |
| IncRes-v2 | Admix-TI-DIM | 85.3 | 82.0 | 79.5 | 82.4 | 79.6 | 82.4 | 85.9 | 74.2 | 59.7 | 79.0 |
| IncRes-v2 | **S2I-TI-DIM（本文）** | 82.6 | 79.9 | 79.2 | 79.5 | 79.3 | 81.2 | 86.1 | 74.2 | 61.6 | 78.2 |
| IncRes-v2 | **S2I-SI-DIM（本文）** | 90.3 | 88.6 | 83.7 | 86.6 | 84.1 | 86.9 | **92.0** | 75.5 | **69.0** | 84.1 |
| IncRes-v2 | **S2I-SI-TI-DIM（本文）** | **92.1** | **91.0** | **90.6** | **90.8** | **89.2** | **90.9** | 93.3 | **79.2** | 73.4 | **87.8** |
| Res-152 | TI-DIM | 55.1 | 52.3 | 42.5 | 55.6 | 46.5 | 52.3 | 64.9 | 61.2 | 32.2 | 51.4 |
| Res-152 | PI-TI-DI-FGSM | 54.3 | 56.2 | 45.3 | 43.7 | 46.2 | 48.9 | 55.2 | 78.1 | 47.7 | 52.8 |
| Res-152 | SI-NI-TI-DIM | 68.6 | 64.0 | 52.4 | 58.9 | 56.8 | 64.2 | 80.1 | 67.5 | 42.3 | 61.6 |
| Res-152 | VT-TI-DIM | 64.3 | 61.4 | 54.9 | 60.7 | 54.8 | 59.4 | 69.3 | 67.9 | 41.2 | 59.3 |
| Res-152 | FI-TI-DIM | 70.1 | 66.0 | 59.5 | 63.9 | 60.8 | 66.0 | 77.5 | 71.0 | 47.2 | 64.7 |
| Res-152 | Admix-TI-DIM | 83.7 | 81.4 | 73.7 | 81.2 | 77.0 | 80.1 | 87.8 | 75.0 | 59.5 | 77.7 |
| Res-152 | **S2I-TI-DIM（本文）** | **86.6** | **83.9** | **79.0** | **85.3** | **81.8** | **85.5** | **90.6** | **80.9** | **66.1** | **82.2** |
| Res-152 | **S2I-SI-DIM（本文）** | 89.3 | 84.4 | 77.9 | 86.6 | 82.7 | 86.3 | 92.8 | 76.4 | 65.9 | 82.5 |
| Res-152 | **S2I-SI-TI-DIM（本文）** | 92.5 | 88.6 | 85.3 | 88.6 | 87.8 | 89.8 | 92.4 | 83.6 | 72.0 | 86.7 |

**集成攻击。** 我们还报告了同时攻击多个模型集成 [23] 的结果，以展示所提方法的有效性。具体来说，对抗样本通过 Inc-v3、Inc-v4、IncRes-v2 与 Res-152 的集成构造。与表 2 的结果类似，表 3 中我们的 S2I-SI-TI-DIM 仍然持续超过最先进方法。值得注意的是，S2I-SI-TI-DIM 能取得 95.4% 的平均成功率（译注：原文此处写「outperforms SI-NI-TI-DIM, VT-TI-DIM, FI-TI-DIM and Admix-TI-DIM by 23.1%, 12.4%, 16.1%, 17.1% and 5.6%」，四个方法给了五个百分比，与表 3 实算不符；按表实算应为 12.3 / 16.1 / 17.1 / 5.6）。这也说明当前防御机制对精心设计的对抗样本仍然脆弱，远不能满足真实安全的需求。

**表 3**：九个防御模型上的攻击成功率（%）。对抗样本通过 Inc-v3、Inc-v4、IncRes-v2 与 Res-152 的集成构造，各模型权重为 1/4。

| 攻击 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens | HGD | R&P | NIPS-r3 | JPEG | RS | NRP | 平均 |
|---|---|---|---|---|---|---|---|---|---|---|
| TI-DIM | 79.2 | 75.3 | 69.3 | 80.4 | 73.9 | 76.7 | 87.5 | 68.3 | 43.1 | 72.6 |
| PI-TI-DI-FGSM | 75.0 | 76.0 | 67.7 | 69.5 | 68.0 | 72.6 | 77.8 | 83.4 | 60.8 | 72.3 |
| SI-NI-TI-DIM | 90.2 | 87.9 | 80.0 | 83.2 | 83.5 | 87.8 | 94.3 | 81.4 | 59.2 | 83.1 |
| VT-TI-DIM | 85.0 | 82.3 | 78.3 | 83.9 | 79.4 | 81.9 | 88.5 | 74.5 | 59.7 | 79.3 |
| FI-TI-DIM | 83.1 | 83.6 | 74.6 | 84.9 | 76.5 | 78.6 | 90.2 | 72.2 | 61.2 | 78.3 |
| Admix-TI-DIM | 93.9 | 92.9 | 90.3 | 94.0 | 91.3 | 92.0 | 95.6 | 82.4 | 76.0 | 89.8 |
| **S2I-TI-DIM（本文）** | 94.6 | 94.3 | 92.5 | 94.3 | 93.1 | 94.3 | 95.8 | 87.4 | 83.5 | 92.2 |
| **S2I-SI-DIM（本文）** | 96.5 | 96.3 | 94.2 | 95.8 | 94.9 | 96.0 | 97.4 | 88.2 | 87.3 | 94.1 |
| **S2I-SI-TI-DIM（本文）** | **96.7** | **96.7** | **95.2** | **96.3** | **95.7** | **96.5** | **96.9** | **92.2** | **92.2** | **95.4** |

## 4.4 消融研究

本节分析所提方法各方面的影响。

**频域 vs. 空域。** 对我们提出的 S2I-FGSM，变换施加在频域。为验证频域变换（即我们的谱变换）在缩小模型间差距上比空域变换（即去掉谱变换中的 DCT/IDCT）更有效，我们做了消融。如图 3（左）所示，无论攻击哪个替代模型，基于频域变换构造的对抗样本的迁移性都持续高于空域变换。值得注意的是，攻击 Inc-v3 时，基于频域变换的攻击（即 S2I-FGSM）以 15.0% 的较大幅度超过基于空域变换的攻击。这有力地验证了频域能捕捉更多模型间的本质差异，从而比空域产生更多样的替代模型。

**图 3**：六个正常训练模型（见 4.1 节）上的平均攻击成功率（%）。对抗样本分别通过 Inc-v3、Inc-v4、IncRes-v2 与 Res-152 构造。左：频域变换的影响。右：$\xi$ 与 $M$ 的影响。（译注：本图为矢量绘图，未归档为图片，数值只在图中。）

**$\xi$ 与 $M$ 的影响。** 为分析谱变换中每个随机变量（即 $\xi$ 与 $M$）的作用，我们在图 3（右）中做了实验。从结果可以看到，$\xi$ 与 $M$ 都有助于提升对抗样本的迁移性。原因是它们都能在一定程度上操纵谱显著图，尽管实现的角度不同。因此，同时利用两者时，所提出的谱变换能模拟更多样的替代模型，从而显著增强攻击。

**关于 DCT/IDCT 的块尺寸。** 先前工作 [6,19] 通常先把图像切成 $n \times n$ 的小块再施加 DCT/IDCT。然而这一范式对我们的方法是否合适并不清楚。因此我们考察块尺寸对迁移性的影响。具体来说，我们把块尺寸从 8×8 调到 299×299（整图尺寸），并在图 4 中报告 S2I-FGSM 的攻击成功率。从结果可以看到，更大的块更适合我们的方法。特别地，当块尺寸与整图尺寸相同时攻击成功率达到峰值。因此，我们的实验不预先切块，直接对整幅图像施加 DCT/IDCT 得到其频谱（DCT/IDCT 的时间分析见补充材料 C 节）。

**图 4**：S2I-FGSM 在正常训练模型（左）与防御模型（右）上关于 DCT/IDCT 块尺寸的攻击成功率（%）。对抗样本通过 Inc-v3 生成。（译注：本图为矢量绘图，未归档为图片。）

**注意力偏移。** 为更好地理解攻击的有效性，我们用 Grad-CAM [35] 比较干净图像与对抗样本的注意力图。如图 5 所示，所提方法能有效地把模型注意力从关键物体转移到其他不匹配的区域。因此受害模型不可避免地捕捉到其他无关特征，从而导致误分类。

**图 5**：注意力偏移的可视化。我们对 Res-152 [15] 施加 Grad-CAM [35]，可视化干净图像（第 1 行）与对抗图像（第 2 行）的注意力图。对抗样本通过 Inc-v3 由我们的 S2I-FGSM 构造。结果表明我们的对抗样本能偏移模型的注意力。归档把这张图拆成 14 个图像对象（对应 14 个类别列），按文件顺序列出：

![图 5 列 1](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-14-image-01.png)
![图 5 列 2](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-14-image-02.png)
![图 5 列 3](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-14-image-03.png)
![图 5 列 4](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-14-image-04.png)
![图 5 列 5](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-14-image-05.png)
![图 5 列 6](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-14-image-06.png)
![图 5 列 7](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-14-image-07.png)
![图 5 列 8](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-14-image-08.png)
![图 5 列 9](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-14-image-09.png)
![图 5 列 10](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-14-image-10.png)
![图 5 列 11](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-14-image-11.png)
![图 5 列 12](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-14-image-12.png)
![图 5 列 13](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-14-image-13.png)
![图 5 列 14](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-14-image-14.png)
