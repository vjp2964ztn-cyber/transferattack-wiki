# 附录 A 补充评测

[中文目录](index.md) · [原始 PDF 第 11 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/paper.pdf#page=11)

本节提供更多实验结果，以全面评估所提出的 SAFER。实验设置与正文保持一致。

## A.1 在 ViT 模型上的评测

为更好地验证本方法的优越性，除用 Inc-v3 生成对抗样本攻击五个不同 ViT 之外，我们还分别用在 Inc-v4、Res-152、VGG-16 上生成的对抗样本评测攻击成功率。如表 6 所示，SAFER 在不同源模型上都能生成更可迁移的对抗样本：在 Inc-v4、Res-152、VGG-16 上分别平均领先最佳基线 2.5%、3.5%、3.7%。当以 Res-152 为源模型、Swin-T 为目标模型时，本方法的攻击成功率比最佳基线高 5.4%。这些结果进一步支持了本方法的优越性。

**表 6：五个常用 ViT 模型上的攻击成功率（%）。** 对抗样本分别在 Inc-v4、ResNet-152、VGG-16 上生成。最优结果加粗。

| 源模型 | 方法 | PiT-B | CaiT-S | DeiT-B | Visformer-S | Swin-T |
| --- | --- | --- | --- | --- | --- | --- |
| Inc-v4 | MIM | 20.2 | 19.0 | 16.0 | 25.0 | 27.0 |
| Inc-v4 | FIA | 40.0 | 38.2 | 31.2 | 54.8 | 51.0 |
| Inc-v4 | RPA | 46.5 | 47.2 | 40.5 | 60.7 | 57.5 |
| Inc-v4 | NAA | 48.8 | 48.0 | 43.2 | 57.5 | 57.8 |
| Inc-v4 | SAFER | 51.2 | 50.2 | 44.8 | 61.5 | 60.2 |
| Res-152 | MIM | 20.8 | 20.0 | 18.8 | 29.2 | 27.7 |
| Res-152 | FIA | 35.5 | 37.0 | 33.8 | 54.2 | 48.8 |
| Res-152 | RPA | 45.2 | 42.0 | 41.5 | 60.7 | 56.5 |
| Res-152 | NAA | 46.8 | 48.8 | 46.0 | 61.3 | 58.8 |
| Res-152 | SAFER | 50.8 | 51.5 | 47.8 | 65.0 | 64.2 |
| VGG-16 | MIM | 47.8 | 54.2 | 54.0 | 65.5 | 60.0 |
| VGG-16 | FIA | 57.2 | 69.8 | 68.5 | 84.8 | 69.0 |
| VGG-16 | RPA | 70.2 | 78.8 | 77.5 | 92.5 | 80.2 |
| VGG-16 | NAA | 74.2 | 76.5 | 76.5 | 87.8 | 83.2 |
| VGG-16 | SAFER | 74.5 | 83.5 | 82.5 | 93.2 | 83.2 |

## A.2 在防御方法上的评测

沿用正文的实验设置与八种防御机制，我们进一步报告在 Inc-v4、Res-152、VGG-16 三个额外源模型上生成的对抗样本的攻击成功率，见表 7。在攻击八种不同防御方法时，SAFER 在所有测试方法中成功率最高。与四个基线取得的最好结果相比，本方法与它们有显著差距：在 Inc-v4、Res-152、VGG-16 上分别平均领先 2.6%、2.8%、3.3%。具体而言，以 Res-152 为源模型时，SAFER 比最佳基线明显高出 0.5%～7.0%。这些结果充分说明本方法能对现有防御方法构成有效威胁。

**表 7：八种先进防御方法上的攻击成功率（%）。** 对抗样本分别在 Inc-v4、Res-152、VGG-16 上生成。最优结果加粗。

| 源模型 | 方法 | HGD | R&P | NIPS-r3 | JPEG | Bit-Red | FD | RS | NRP |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Inc-v4 | MIM | 7.1 | 10.7 | 13.5 | 30.2 | 25.9 | 42.6 | 28.3 | 6.8 |
| Inc-v4 | FIA | 17.2 | 21.2 | 30.2 | 69.8 | 52.3 | 64.2 | 32.3 | 7.2 |
| Inc-v4 | RPA | 23.8 | 25.8 | 36.8 | 73.9 | 57.6 | 65.4 | 31.9 | 12.7 |
| Inc-v4 | NAA | 29.2 | 32.0 | 40.1 | 74.6 | 57.9 | 66.8 | 31.9 | 17.2 |
| Inc-v4 | SAFER | 30.1 | 34.8 | 43.0 | 79.8 | 61.4 | 68.7 | 33.4 | 19.3 |
| Res-152 | MIM | 15.8 | 14.7 | 16.7 | 37.6 | 30.5 | 47.6 | 29.6 | 10.3 |
| Res-152 | FIA | 34.5 | 30.5 | 40.6 | 76.2 | 56.1 | 70.6 | 35.4 | 15.6 |
| Res-152 | RPA | 42.3 | 38.1 | 49.4 | 79.6 | 59.4 | 76.4 | 35.5 | 19.8 |
| Res-152 | NAA | 49.4 | 45.8 | 53.1 | 80.3 | 60.3 | 78.3 | 35.8 | 21.3 |
| Res-152 | SAFER | 50.9 | 46.3 | 54.7 | 84.6 | 67.3 | 81.9 | 36.5 | 24.0 |
| VGG-16 | MIM | 75.2 | 51.9 | 80.3 | 88.6 | 82.3 | 85.4 | 34.8 | 28.9 |
| VGG-16 | FIA | 89.3 | 72.3 | 89.9 | 90.4 | 86.6 | 86.8 | 37.9 | 36.4 |
| VGG-16 | RPA | 92.8 | 80.9 | 93.6 | 94.3 | 89.7 | 89.1 | 43.5 | 38.7 |
| VGG-16 | NAA | 89.6 | 76.8 | 92.6 | 93.4 | 87.8 | 90.0 | 42.3 | 37.1 |
| VGG-16 | SAFER | 93.6 | 84.8 | 98.2 | 98.7 | 92.3 | 93.4 | 48.1 | 39.4 |

## A.3 与基于梯度的攻击组合

基于梯度的攻击是基于迁移的攻击的重要组成部分，受到广泛研究。为进一步验证兼容性，我们选取三种有代表性的梯度方法 EMI [46]、GMI [42]、VMI [44] 作为主干，集成到特征级攻击中。我们沿用这些工作的默认设置，并选 Inc-v3 作为源模型。如表 8 所示，虽然与 SAFER 组合会使白盒攻击成功率略有下降，但黑盒条件下的成功率有明显提升。与其它基线相比，SAFER 的成功率更高，对 EMI、GMI、VMI 分别比最佳基线高出 4.7%、3.5%、3.1%。这些结果凸显了 SAFER 良好的可迁移性与兼容性。

**表 8：与三种梯度优化攻击（EMI、GMI、VMI）组合时各攻击的成功率（%）。** 对抗样本在 Inc-v3 上生成。`*` 表示白箱模型。最优结果加粗。

| 主干 | 方法 | Inc-v3 | Inc-v4 | IncRes-v2 | Res-152 | VGG-16 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EMI | EMI | 100.0\* | 70.1 | 66.0 | 52.2 | 56.5 | 21.9 | 23.7 | 11.1 |
| EMI | FIA-EMI | 98.3\* | 85.1 | 82.2 | 75.7 | 75.4 | 39.8 | 41.3 | 22.7 |
| EMI | RPA-EMI | 97.9\* | 84.2 | 84.0 | 79.3 | 76.4 | 47.9 | 49.5 | 28.7 |
| EMI | NAA-EMI | 96.1\* | 83.2 | 81.2 | 75.3 | 75.6 | 54.2 | 56.1 | 36.4 |
| EMI | SAFER-EMI | 98.3\* | 87.1 | 87.1 | 80.3 | 82.1 | 56.2 | 57.0 | 37.3 |
| GMI | GMI | 100.0\* | 51.5 | 48.6 | 38.5 | 47.8 | 15.7 | 16.9 | 7.7 |
| GMI | FIA-GMI | 98.9\* | 87.5 | 84.3 | 79.0 | 76.9 | 34.4 | 36.3 | 18.1 |
| GMI | RPA-GMI | 98.4\* | 87.8 | 85.3 | 80.1 | 78.6 | 42.1 | 43.7 | 23.8 |
| GMI | NAA-GMI | 97.7\* | 85.9 | 83.8 | 77.8 | 75.9 | 48.4 | 50.1 | 31.7 |
| GMI | SAFER-GMI | 97.9\* | 88.3 | 87.8 | 81.7 | 81.1 | 50.2 | 49.8 | 31.2 |
| VMI | VMI | 100.0\* | 68.8 | 66.5 | 55.6 | 57.3 | 31.5 | 34.5 | 19.6 |
| VMI | FIA-VMI | 98.1\* | 87.1 | 83.8 | 78.3 | 78.2 | 50.2 | 51.4 | 31.9 |
| VMI | RPA-VMI | 97.8\* | 87.4 | 85.2 | 80.6 | 79.8 | 58.6 | 58.4 | 39.8 |
| VMI | NAA-VMI | 96.5\* | 85.3 | 83.4 | 77.6 | 77.6 | 60.0 | 60.5 | 45.8 |
| VMI | SAFER-VMI | 98.3\* | 88.5 | 86.4 | 81.0 | 81.8 | 64.7 | 64.7 | 47.2 |

## A.4 与输入变换类攻击组合的补充结果

我们对基线与 SAFER 与三种输入变换类方法（DIM、Admix、SSA）的组合做了更全面的实验，设置与正文相同，测试在 Inc-v4、Res-152、VGG-16 上生成的对抗样本的成功率，结果分别见图 7、图 8、图 9。可以看到，多数情况下 SAFER 与基线的性能相当。具体而言，以 VGG-16 为源模型、IncRes-v2ens 为目标模型时，本方法的成功率更高，比最佳基线提升 1.9%～2.2%。考虑到 IncRes-v2ens 是所有目标模型中鲁棒性最强的，这一结果很好地说明了本方法的有效性，也进一步验证了 SAFER 与各类输入变换类攻击及深度模型的良好兼容性。

*图 7：与 DIM、Admix、SSA 组合时各攻击的成功率（%），对抗样本在 Inc-v4 上生成。原文为三组柱状图，无数值表。*

*图 8：与 DIM、Admix、SSA 组合时各攻击的成功率（%），对抗样本在 Res-152 上生成。原文为三组柱状图，无数值表。*

*图 9：与 DIM、Admix、SSA 组合时各攻击的成功率（%），对抗样本在 VGG-16 上生成。原文为三组柱状图，无数值表。*

# 附录 B　SAFER 与 SSA 的比较

尽管 SAFER 与 SSA [26] 在频域扰动图像上采用了相似的策略，两者仍在三个关键方面存在区别。

**动机。** SSA 旨在产生多样的频谱显著图；SAFER 则意在破坏语义特征与抽象特征，以计算突出关键特征的权重矩阵。

**方法。** SSA 引入高斯噪声并随机缩放频谱；SAFER 在频域施加 Self-Mix，并在计算权重矩阵时对干净图像施加 BlockMix。该权重矩阵是构造新的特征级损失的基础，用于生成更可迁移的对抗样本。

**性能。** SAFER 比 SSA 高出 11.1%，并且可以与 SSA 结合以获得更好性能（见图 3(c)）。

*译注：附录未给出该 11.1% 对应的表格，SSA 的单独数值只出现在图 3 的柱状图中，无法从文本核对。*

# 附录 C　可视化

本研究中，我们力求在由高、低频成分承载的抽象特征与语义特征之间取得扰动平衡。为更好地呈现这一关系并揭示抽象与语义内容，我们通过分别显示高频或低频成分来可视化这两方面。给定 $299\times 299\times 3$ 的输入图像，我们把频域中从 0 到 $\tau$ 的左上方形区域划为低频成分，其余部分（$\tau$ 到 299）为高频成分，其中 $\tau=40$ 或 $100$。结果见图 10。可以看到，由低频带恢复的图像含有更丰富的语义信息，而由高频带恢复的图像呈现纹理、边缘等细节，且随频率升高越发难以辨认。此外，只需很小一部分低频成分即可得到质量尚可的图像，这进一步印证低频成分在整个频谱中只占很小比例。

*图 10：高、低频成分的可视化（H-Freq 与 L-Freq）。原文为 PDF 第 14 页的整页位图，抽取后得到 25 个碎片，未标注子图号，按归档顺序列出，需回看原页。*

![page-14-image-01.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-01.png)
![page-14-image-02.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-02.png)
![page-14-image-03.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-03.png)
![page-14-image-04.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-04.png)
![page-14-image-05.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-05.png)
![page-14-image-06.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-06.png)
![page-14-image-07.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-07.png)
![page-14-image-08.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-08.png)
![page-14-image-09.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-09.png)
![page-14-image-10.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-10.png)
![page-14-image-11.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-11.png)
![page-14-image-12.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-12.png)
![page-14-image-13.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-13.png)
![page-14-image-14.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-14.png)
![page-14-image-15.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-15.png)
![page-14-image-16.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-16.png)
![page-14-image-17.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-17.png)
![page-14-image-18.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-18.png)
![page-14-image-19.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-19.png)
![page-14-image-20.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-20.png)
![page-14-image-21.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-21.png)
![page-14-image-22.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-22.png)
![page-14-image-23.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-23.png)
![page-14-image-24.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-24.png)
![page-14-image-25.png · PDF 第 14 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-14-image-25.png)
