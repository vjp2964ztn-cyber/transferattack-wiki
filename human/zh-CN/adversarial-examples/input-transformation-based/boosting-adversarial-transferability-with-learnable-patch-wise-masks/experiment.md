# 4. 实验

[中文目录](index.md) · [原始 PDF 第 6 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=6)

## A. 实验设置

**数据集**。我们沿用先前工作 [2]、[34]、[37] 使用的 ImageNet 兼容数据集<sup>2</sup>，它包含来自 ImageNet [10] 的 1000 幅图像，尺寸为 299 × 299 × 3。

**模型**。我们在六个正常训练的模型上评估所提方法，包括 Inception-v3（Inc-v3）[23]、Inception-v4（Inc-v4）[22]、Inception-ResNet-v2（IRes-v2）[22]、ResNet-101（Res-101）[6] 和 ResNet-152（Res-152），以及三个对抗训练模型，即 adv-Inception-v3（adv-Inc-v3）、ens4-adv-Inception-v3（Inc-v3<sup>ens4</sup>）和 ens-adv-Inception-ResNet-v2（IRes-v2<sup>ens</sup>）[25]。

需要说明，本文使用的所有模型均以开源方式实现，来自 PyTorch 官方预训练模型或开源模型库 timm<sup>3</sup>，我们的代码基于 PyTorch 框架。由于实现不同，所比较的基于迁移的攻击与其原论文中的攻击成功率可能存在小幅差异；但我们确保文中所声称的所有性能都是在相同模型下公平测试得到的。此外，我们还在四种其他先进防御策略上评估我们的方法，包括 R&P [32]、FD [16]、RS [9] 和 NRP [19]。FD、RS、NRP 的净化图像被送入 adv-Inc-v3 以给出最终预测。

<sup>2</sup> https://github.com/cleverhans-lab/cleverhans/tree/master/cleverhans_v3.1.0/examples/nips17_adversarial_competition/dataset
<sup>3</sup> https://github.com/rwightman/pytorch-image-models

**当前最先进方法**。我们选取若干现有的当前最先进攻击，包括基线方法 I-FGSM [11]、先进的梯度计算方法 MI-FGSM [2]、NI-FGSM [13]、VNI-FGSM [26]，以及输入变换攻击 TI-FGSM [3]、DI-FGSM [34] 和 S2I-FGSM [18]。

**超参数**。我们遵循 [2]、[26]、[34] 的设置，在所有实验中最大扰动 ϵ = 16、攻击迭代 T = 10、步长 α = 1.6/255。对 MI-FGSM，按 [2] 的建议设 µ = 1.0。DI-FGSM 的多样概率设为 0.5。TI-FGSM 采用 7 × 7 的高斯核。S2I-FGSM 的频谱变换数按原始设置取 20。对我们的 LPM，设 T<sub>DE</sub> = 10、P = 40、ρ = 0.3、r = 0.1。掩码数设为 12，补丁大小设为 32。用于搜索模型特定区域的攻击迭代 T<sub>m</sub> 设为 10。攻击成功率（Attack Success Rate）作为评价指标，指被目标模型误分类的图像百分比。

## B. 所提方法中超参数的影响

在实验中，我们发现补丁大小在提升迁移性方面起重要作用，并考察了它对结果的影响。不同补丁大小的曲线如图 4（左）所示。补丁大小为 1（即像素级丢弃）对迁移性有负面影响。我们认为像素级丢弃不足以有效剪除模型特定区域，导致梯度较差。随着补丁大小在一定范围内增大，攻击成功率持续提升。基于结果，后续实验将补丁大小设为 32。

除补丁大小 ps 外，掩码数也是重要超参数。图 4（右）展示了调整掩码数（即通过差分进化算法为每幅图像学习多少个补丁级掩码）的结果。可以发现，掩码数越大，生成的对抗样本迁移性越强。综合考虑计算复杂度与攻击成功率，我们将掩码数设为 12。

## C. 消融研究

为探究所提的基于差分进化算法的学习策略的有效性，我们进行了消融研究，结果如图 5 所示。RMI-FGSM 表示采用随机补丁级掩码的 MI-FGSM（随机生成一组与 LPM 数量和大小相同的掩码，其他设置与 §4.A 所述的 LPM-MI-FGSM 相同）。LPM-MI-FGSM1、LPM-MI-FGSM2、LPM-MI-FGSM3 表示采用可学习补丁级掩码的 MI-FGSM，模拟模型数分别为 1（ResNet-50）、2（ResNet-50 与 VGG-16）和 3（ResNet-50、VGG-16 与 DenseNet-161）。从结果可见，采用学到的补丁级掩码的攻击优于随机掩码和无掩码，证明了所提可学习策略在搜索图像模型特定区域、提升对抗迁移性方面的有效性。例如，RMI-FGSM 在 adv-Inc-v3 上的成功率为 34.4%，而所提基于学习的攻击 LPM-MI-FGSM1 为 35.2%。随着模拟模型数增加，LPM-MI-FGSM1 在 adv-Inc-v3 上的攻击成功率达到 36.6%。IRes-v2 和 Res-152 的结果也遵循这一趋势。

![图 5：在 Inc-v3 上生成的对抗图像对四个模型的攻击成功率。RI-FGSM 表示采用随机补丁级掩码的 I-FGSM。LPM-I-FGSM1、LPM-I-FGSM2、LPM-I-FGSM3 表示采用学到的补丁级掩码的 I-FGSM，模拟模型数分别为 1、2、3。（译注：正文 §4.C 将其写作基于 MI-FGSM 的变体并记作 36.6% 属 LPM-MI-FGSM1，与此图图例不一致，见速览「待核」。）](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/assets/fig-ablation-de.png)

## D. 迁移性比较

我们基于现有先进方法（即 I-FGSM [11]、TI-FGSM [3]、DI-FGSM [34]、MI-FGSM [2] 和 S2I-FGSM [18]）进行实验，并用我们的 LPM 增强这些方法。结果列于表 I、表 II 和表 III。从表中可见，LPM 能有效增强现有当前最先进方法在攻击白盒模型时的表现。更重要的是，所提方法能显著提升迁移攻击的成功率。具体而言，当以 Inc-v3 作为白盒模型生成对抗样本时，LPM-I-FGSM、LPM-TI-FGSM、LPM-DI-FGSM、LPM-MI-FGSM 和 LPM-S2I-FGSM 分别取得 27.66%、28.63%、36.96%、42.74% 和 49.13% 的平均迁移成功率，相比原始攻击性能分别提升 2.45%、3.26%、6.17%、6.17% 和 7.04%。这表明我们的 LPM 能进一步提升现有方法的对抗迁移性。

**表 I**：I-FGSM [11]、TI-FGSM [3]、DI-FGSM [34]、MI-FGSM [2]、S2I-FGSM [18] 及其经我们方法（LPM）增强版本的攻击成功率（%）。对抗样本由 Inc-v3 生成。∗ 表示被攻击的白盒模型。

| 攻击 | Inc-v3 | IRes-v2 | Inc-v4 | Res-101 | Res-152 | adv-Inc-v3 | Inc-v3<sup>ens4</sup> | IRes-v2<sup>ens</sup> | R&P | FD | RS | NRP | Avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| I-FGSM | 100∗ | 16.7 | 26.7 | 24.1 | 21.5 | 20.3 | 10.6 | 8.9 | 5.9 | 22.9 | 17.1 | 27.8 | 25.21 |
| LPM-I-FGSM | 100∗ | 21.2 | 33.3 | 30.2 | 28.8 | 21.5 | 11.0 | 8.3 | 5.6 | 25.2 | 18.1 | 28.7 | 27.66 |
| TI-FGSM | 100∗ | 16.8 | 24.8 | 21.0 | 19.6 | 20.8 | 11.6 | 9.9 | 7.8 | 26.5 | 18.0 | 27.6 | 25.37 |
| LPM-TI-FGSM | 100∗ | 22.4 | 34.6 | 28.6 | 24.3 | 22.3 | 13.8 | 11.4 | 8.0 | 30.7 | 19.4 | 28.0 | 28.63 |
| DI-FGSM | 99.7∗ | 29.8 | 46.4 | 33.2 | 32.9 | 22.3 | 12.7 | 10.9 | 7.3 | 27.7 | 17.9 | 28.7 | 30.79 |
| LPM-DI-FGSM | 100∗ | 44.6 | 59.5 | 47.7 | 45.3 | 25.6 | 17.4 | 12.0 | 10.6 | 32.4 | 19.6 | 28.8 | 36.96 |
| MI-FGSM | 100∗ | 40.1 | 48.3 | 43.1 | 41.0 | 31.4 | 16.8 | 14.1 | 10.5 | 36.3 | 24.6 | 32.6 | 36.57 |
| LPM-MI-FGSM | 100∗ | 51.5 | 60.7 | 56.1 | 53.7 | 36.6 | 20.9 | 16.5 | 12.4 | 43.3 | 26.8 | 34.4 | 42.74 |
| S2I-FGSM | 99.5∗ | 53.1 | 61.6 | 42.0 | 44.3 | 35.3 | 27.2 | 18.5 | 15.9 | 48.5 | 23.9 | 35.3 | 42.09 |
| LPM-S2I-FGSM | 100∗ | 67.2 | 73.0 | 58.7 | 56.9 | 40.7 | 32.2 | 23.0 | 20.8 | 55.3 | 25.7 | 36.1 | 49.13 |

（译注：表中 Avg 列为含白盒对角 100% 在内的 12 列均值；该口径与「迁移成功率」不同，见速览「局限/待核」。）

**表 II**：同表 I，但对抗样本由 IRes-v2 生成。

| 攻击 | IRes-v2 | Inc-v3 | Inc-v4 | Res-101 | Res-152 | adv-Inc-v3 | Inc-v3<sup>ens4</sup> | IRes-v2<sup>ens</sup> | R&P | FD | RS | NRP | Avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| I-FGSM | 99.7∗ | 24.3 | 23.8 | 19.8 | 17.5 | 21.7 | 9.8 | 10.7 | 5.5 | 23.9 | 17.0 | 27.5 | 25.10 |
| LPM-I-FGSM | 100∗ | 27.2 | 26.5 | 23.0 | 20.0 | 21.8 | 11.1 | 10.6 | 6.7 | 26.5 | 18.4 | 28.7 | 26.71 |
| TI-FGSM | 99.5∗ | 26.6 | 26.3 | 19.4 | 18.4 | 22.6 | 11.2 | 13.0 | 7.6 | 30.4 | 17.6 | 27.9 | 26.71 |
| LPM-TI-FGSM | 100∗ | 30.5 | 30.3 | 24.5 | 21.4 | 23.7 | 12.3 | 14.0 | 8.0 | 32.5 | 19.4 | 29.4 | 28.83 |
| DI-FGSM | 98.4∗ | 39.7 | 41.5 | 28.6 | 27.2 | 25.0 | 13.9 | 13.5 | 8.1 | 32.0 | 18.7 | 29.6 | 31.35 |
| LPM-DI-FGSM | 100∗ | 49.7 | 52.4 | 37.2 | 35.4 | 27.1 | 15.8 | 16.1 | 10.7 | 36.3 | 20.5 | 30.0 | 35.93 |
| MI-FGSM | 99.6∗ | 49.8 | 48.0 | 44.5 | 40.2 | 34.5 | 18.3 | 20.6 | 11.6 | 39.6 | 27.5 | 34.4 | 39.05 |
| LPM-MI-FGSM | 100∗ | 63.1 | 59.2 | 54.7 | 50.9 | 38.2 | 21.4 | 23.8 | 14.2 | 45.8 | 29.6 | 34.9 | 44.65 |
| S2I-FGSM | 99.2∗ | 59.2 | 58.2 | 41.0 | 40.6 | 40.2 | 27.7 | 28.3 | 18.6 | 54.3 | 25.0 | 36.3 | 44.05 |
| LPM-S2I-FGSM | 99.9∗ | 64.7 | 64.1 | 49.3 | 48.7 | 43.8 | 27.4 | 29.6 | 21.6 | 58.6 | 26.8 | 36.5 | 47.58 |

**表 III**：同表 I，但对抗样本由 Res-152 生成（原文表头为 Res-152）。∗ 表示被攻击的白盒模型。

| 攻击 | Res-152 | Inc-v3 | IRes-v2 | Inc-v4 | Res-101 | adv-Inc-v3 | Inc-v3<sup>ens4</sup> | IRes-v2<sup>ens</sup> | R&P | FD | RS | NRP | Avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| I-FGSM | 100∗ | 27.8 | 14.6 | 26.1 | 87.5 | 19.9 | 10.8 | 8.8 | 7.0 | 22.2 | 19.0 | 27.8 | 30.96 |
| LPM-I-FGSM | 100∗ | 34.0 | 18.3 | 31.5 | 95.7 | 20.7 | 11.2 | 9.8 | 7.3 | 23.0 | 19.9 | 28.5 | 33.33 |
| TI-FGSM | 100∗ | 31.5 | 17.5 | 26.7 | 88.2 | 22.2 | 12.4 | 10.4 | 10.0 | 28.4 | 22.3 | 28.0 | 33.13 |
| LPM-TI-FGSM | 100∗ | 41.0 | 24.8 | 37.7 | 95.6 | 23.9 | 16.2 | 12.8 | 11.3 | 31.2 | 24.6 | 29.8 | 37.41 |
| DI-FGSM | 100∗ | 53.3 | 33.3 | 51.9 | 95.8 | 23.6 | 14.9 | 11.8 | 11.4 | 28.6 | 21.9 | 29.4 | 39.66 |
| LPM-DI-FGSM | 100∗ | 71.5 | 45.9 | 69.3 | 99.5 | 25.9 | 18.8 | 14.7 | 14.1 | 32.0 | 24.1 | 30.7 | 45.54 |
| MI-FGSM | 100∗ | 52.2 | 36.7 | 46.8 | 96.3 | 30.2 | 18.3 | 15.0 | 12.4 | 32.8 | 31.1 | 34.1 | 42.16 |
| LPM-MI-FGSM | 100∗ | 64.9 | 45.7 | 57.8 | 98.9 | 31.6 | 20.7 | 17.6 | 14.9 | 37.4 | 34.1 | 36.6 | 46.68 |
| S2I-FGSM | 100∗ | 72.6 | 62.8 | 71.4 | 98.7 | 41.3 | 33.8 | 27.7 | 29.5 | 53.3 | 33.7 | 37.5 | 55.19 |
| LPM-S2I-FGSM | 100∗ | 78.2 | 65.9 | 76.3 | 99.2 | 43.4 | 36.1 | 32.6 | 31.6 | 56.7 | 34.6 | 38.6 | 57.77 |

## E. 与现有方法结合

动量项能够稳定更新方向、提升对抗迁移性 [2]。Lin 等人 [13] 表明平移不变（TI）[3]、多样输入（DI）[34] 和尺度不变（SI）[13] 的组合（DTS）能进一步提升攻击成功率。Liu 等人 [15] 发现同时攻击多个模型能有效提升对抗图像的迁移性。这里我们将它们全部与现有当前最先进方法结合，采用模型集成攻击——对 Inc-v3、IRes-v2 和 ResNet-152 的 logit 输出求平均来计算损失以生成对抗样本，结果列于表 IV。可以看到，我们的 LPM 能进一步增强现有方法 MI-FGSM-DTS [2]、NI-FGSM-DTS [13]、VNI-FGSM-DTS [26] 和 S2I-MI-FGSM-DTS [18] 的对抗迁移性，攻击成功率分别提升 5.39%、6.68%、1.58% 和 0.41%。这是显著的改进，表明我们的方法具有良好的可扩展性，可与现有方法结合以进一步提升迁移性。攻击效果如图 6 所示。

**表 IV**：集成攻击设定下针对七种防御方法的攻击成功率（%）。DTS 表示 TI-FGSM [3]、DI-FGSM [34] 与 SI-FGSM [13] 的组合。对抗样本由 Inc-v3、IRes-v2 和 Res-101 的集成生成，各权重为 1/3。

| 攻击 | Inc-v4 | Res-152 | adv-Inc-v3 | Inc-v3<sup>ens4</sup> | IRes-v2<sup>ens</sup> | R&P | FD | RS | NRP | Avg |
|---|---|---|---|---|---|---|---|---|---|---|
| MI-FGSM-DTS | 94.5 | 98.0 | 83.4 | 87.9 | 80.5 | 85.6 | 93.1 | 78.5 | 55.0 | 80.57 |
| LPM-MI-FGSM-DTS | 98.1 | 99.5 | 89.8 | 93.1 | 87.0 | 90.5 | 96.7 | 86.1 | 58.5 | 85.96 |
| NI-FGSM-DTS | 96.2 | 98.5 | 83.7 | 90.1 | 82.1 | 85.3 | 93.5 | 78.7 | 41.8 | 79.31 |
| LPM-NI-FGSM-DTS | 98.2 | 99.7 | 88.6 | 94.3 | 87.7 | 91.7 | 96.2 | 85.9 | 57.5 | 85.99 |
| VNI-FGSM-DTS | 93.9 | 96.7 | 89.6 | 90.9 | 85.2 | 86.9 | 96.3 | 86.5 | 74.5 | 87.13 |
| LPM-VNI-FGSM-DTS | 95.9 | 98.0 | 92.3 | 92.6 | 88.1 | 88.2 | 96.7 | 85.1 | 78.0 | 88.71 |
| S2I-MI-FGSM-DTS | 96.9 | 97.5 | 95.8 | 95.6 | 92.7 | 94.1 | 97.7 | 92.4 | 79.9 | 92.60 |
| LPM-S2I-MI-FGSM-DTS | 98.0 | 97.8 | 96.3 | 96.4 | 93.1 | 94.5 | 98.2 | 94.3 | 78.3 | 93.01 |

![图 6：良性图像（左）、由 S2I-MI-FGSM-DTS 生成的对抗样本（中）和由我们的 LPM-S2I-MI-FGSM-DTS 生成的对抗样本（右）。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/assets/page-08-image-01.png)

![图 6（续）](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/assets/page-08-image-02.png)

![图 6（续）](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/assets/page-08-image-03.png)

![图 6（续）](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/assets/page-08-image-04.png)

![图 6（续）](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/assets/page-08-image-05.png)

![图 6（续）](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/assets/page-08-image-06.png)

![图 6（续）](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/assets/page-08-image-07.png)

![图 6（续）](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/assets/page-08-image-08.png)

![图 6（续）](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/assets/page-08-image-09.png)

## 5. 对视觉 Transformer 模型的攻击

为全面评估所提方法，我们在视觉 Transformer（ViT）上进行实验。选取八个 ViT，即 ViT-B [39]、PiT-B [42]、DeiT-B [43]、ViT-S [39]、PiT-S [42]、Visformer-S [38]、LeViT-256 [41] 和 ConViT-B [40]。所有 ViT 均在 ImageNet 上预训练。我们采用模型集成攻击，使用 Inc-v3、IRes-v2 和 Res-101 作为白盒模型生成对抗样本，结果列于表 V。可以看到，LPM 能有效提升现有方法 MI-FGSM-DTS [2]、NI-FGSM-DTS [13]、VNI-FGSM-DTS [26] 和 S2I-MI-FGSM-DTS [18] 的平均攻击成功率，分别提升 7.29%、6.13%、1.85% 和 0.55%。表 V 的结果说明所提方法对 ViT 同样适用，并表明当前 ViT 易受对抗样本威胁。

**表 V**：集成攻击设定下针对 ViT 的攻击成功率（%）。DTS 表示 TI [3]、DI [34] 与 SI [13] 的组合。对抗样本由 Inc-v3、IRes-v2 和 Res-101 的集成生成，各权重为 1/3。

| 攻击 | ViT-B | ViT-S | DeiT-S | PiT-B | PiT-S | Visformer-S | LeViT-256 | ConViT-B | Avg |
|---|---|---|---|---|---|---|---|---|---|
| MI-FGSM-DTS | 67.2 | 79.1 | 64.4 | 75 | 83.2 | 87.8 | 87.2 | 68.2 | 76.51 |
| LPM-MI-FGSM-DTS | 74.8 | 85.2 | 73.4 | 82.6 | 89.7 | 93.4 | 93.7 | 77.6 | 83.80 |
| NI-FGSM-DTS | 67.3 | 78.8 | 66.0 | 75.6 | 84.4 | 90.0 | 89.3 | 69.6 | 77.63 |
| LPM-NI-FGSM-DTS | 74.1 | 85.0 | 73.3 | 82.6 | 89.8 | 94.2 | 94.6 | 76.5 | 83.76 |
| VNI-FGSM-DTS | 77.0 | 84.5 | 64.2 | 68.7 | 81.5 | 84.8 | 85.2 | 69.0 | 76.86 |
| LPM-VNI-FGSM-DTS | 78.9 | 86.1 | 65.4 | 70.9 | 83.6 | 86.6 | 88.5 | 69.7 | 78.71 |
| S2I-MI-FGSM-DTS | 83.6 | 89.9 | 76.7 | 83.2 | 89.6 | 92.1 | 92.9 | 79.3 | 85.91 |
| LPM-S2I-MI-FGSM-DTS | 84.2 | 90.8 | 77.4 | 84.1 | 89.9 | 92.5 | 93.2 | 79.6 | 86.46 |

## A. 性能与效率的权衡

在本小节中，我们讨论 LPM 的性能与效率之间的权衡。作为一种预处理方法，LPM 的时间消耗主要集中在搜索模型特定区域（DE）的过程中。DE 算法的时间复杂度由以下超参数决定：DE 迭代次数 T<sub>DE</sub>（算法 1 第 2 步）、种群规模 P（算法 1 第 4 步）和攻击迭代次数 T<sub>m</sub>（算法 1 第 6 步）。由于由 P 带来的时间成本可通过并行化处理种群来避免，我们主要讨论 DE 迭代次数 T<sub>DE</sub> 和攻击迭代次数 T<sub>m</sub> 的影响。T<sub>DE</sub> 和 T<sub>m</sub> 决定了能否选出合适的个体掩码，并缓解由随机性导致的性能不稳定。实验在 NVIDIA GeForce RTX 3080 上基于 LPM-I-FGSM 进行。

表 VI 的结果表明，T<sub>DE</sub> 和 T<sub>m</sub> 会明显影响时间成本。当 T<sub>DE</sub> 和 T<sub>m</sub> 减小时，时间成本相应降低。与此同时，攻击性能在一定范围内仅有小幅波动，仍保持有竞争力的表现，例如相比原始设置，T<sub>DE</sub> = 5、T<sub>m</sub> = 8 是一个性价比更高的方案。因此，可根据实际需求为 LPM 选择不同的 DE 算法超参数设置。

**表 VI**：不同 T<sub>DE</sub> 和 T<sub>m</sub> 下 LPM 的攻击成功率（%）与时间成本（s），其余设置同前。时间成本指对单幅图像搜索一个可学习掩码的时间。对抗样本由 Inc-v3 生成。T<sub>DE</sub> = 0 表示在 DE 迭代为 0 时应用生成的补丁级掩码，等价于随机生成的掩码。

| T<sub>DE</sub> | T<sub>m</sub> | IRes-v2 | Inc-v4 | Res-101 | Res-152 | 时间（s） |
|---|---|---|---|---|---|---|
| 0 | - | 19.3 | 30.8 | 27.4 | 23.8 | 2.7 |
| 5 | 5 | 21.2 | 32.9 | 28.7 | 25.8 | 3.8 |
| 5 | 8 | 21.2 | 35.0 | 29.8 | 27.0 | 6.5 |
| 5 | 10 | 22.9 | 32.5 | 28.5 | 26.7 | 8.3 |
| 10 | 5 | 22.1 | 33.1 | 29.8 | 25.6 | 7.5 |
| 10 | 8 | 22.1 | 34.1 | 30.9 | 27.0 | 11.9 |
| 10 | 10 | 21.2 | 33.3 | 30.2 | 28.8 | 14.9 |

## B. 梯度聚集的量化

为衡量我们方法对梯度聚集的影响，我们引入聚类系数 [7]、[29] 来度量良性图像与经我们 DE 算法加掩码图像的显著图 [21] 的聚集程度。

图 1(a) 表明，由于模型特定区域的存在，显著图呈现杂乱分布。当这些模型特定区域被掩码时，显著图变得聚集（图 1(b)）。因此，我们可以用一幅图像中显著图的聚集程度来反映我们关于模型特定的假设是否成立。这里引入局部聚类系数 [7]、[29] 来计算定量证据。在显著图中，若某像素大于某一阈值，则视为一个顶点。我们为每个顶点计算 C<sub>i</sub>，它表示一个顶点的邻居彼此接近成团的程度。C<sub>i</sub> 定义如下：

$$
C = \frac{1}{N}\sum_{i=1}^{N} C_i,\quad C_i = \frac{2|\{e_{jk}: v_j, v_k \in L_i\}|}{k_i(k_i - 1)}, \tag{10}
$$

其中 N 是顶点总数，L<sub>i</sub> 表示与顶点 v<sub>i</sub> 直接相连的顶点集合。v<sub>j</sub> 和 v<sub>k</sub> 是属于 L<sub>i</sub> 的两个顶点。e<sub>jk</sub> 表示连接顶点 v<sub>j</sub> 与 v<sub>k</sub> 的边，k<sub>i</sub> 表示顶点 v<sub>i</sub> 的邻居数。|·| 表示边的数量。

我们还计算了三个 DNN 模型（即 ResNet-50、Inception-v3 和 VGG-16）生成的显著图的平均聚类系数。表 VII 的结果显示，加掩码图像的聚集程度高于良性图像，这意味着我们的掩码剪除了模型特定区域，并导致显著图更加聚集。

**表 VII**：三个 DNN 模型的平均聚类系数。

| 显著图 | Inc-v3 | VGG-16 | Res-50 |
|---|---|---|---|
| 良性图像 | 0.179 | 0.153 | 0.20 |
| 加掩码图像 | 0.212 | 0.190 | 0.23 |
