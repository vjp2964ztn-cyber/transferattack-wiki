# 4. 实验

[中文目录](index.md) · [原始 PDF 第 9 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=9)

为验证方法的有效性，我们在 ImageNet 数据集上进行了大量实验。表 1 介绍文中使用的缩写。我们首先在 4.1 节给出实验设置，然后在 4.2 节通过不同攻击方法组合的相反结果来报告 RDIM 与 TIM 之间的内部关系，最后在 4.3 节与 4.4 节比较我们的方法与基线方法的结果。

## 4.1 实验设置

**数据集。** 我们使用 NIPS 2017 对抗竞赛中所用的 ImageNet 兼容数据集<sup>3</sup> [24]，以全面比较我们的方法与基线方法的结果。图像尺寸为 299 × 299 × 3。

**模型。** 我们考虑六个防御模型——Inc-v3ens3、Inc-v3ens4、IncRes-v2ens [29]、高层表示引导去噪器（HGD）[16]、随机缩放与填充输入变换（R&P）[31]，以及 NIPS 2017 对抗竞赛的 rank-3 提交<sup>4</sup>——作为鲁棒的黑盒防御模型。为攻击上述模型，我们还考虑四个正常训练的模型——Inception v3（Inc-v3）[27]、Inception v4（Inc-v4）、Inception ResNet v2（IncRes-v2）[26] 与 ResNet v2-152（Res-v2-152）[13]——作为白盒模型来构造对抗样本。需要说明的是，针对四个正常训练模型构造的对抗样本不知道任何防御策略，将被用来攻击六个防御模型（包括 NIPS 2017 对抗竞赛的前三名防御方案）。

**基线。** 实验中，我们首先用 RDI-FGSM、RDI-MI-FGSM 与 TI-RDIM 探索攻击方法之间的内部关系。然后，在单尺度攻击方式下，我们分别把 TI-RDIM 与 NI-TI-RDIM 和两个基线方法 TI-DIM 与 NI-TI-DIM 比较；在多尺度攻击方式下，我们分别把 DE-TIM 与 DE-NI-TIM 和两个基线方法 SI-TIM 与 SI-NI-TIM 比较。此外，我们在基于集成的攻击中加入 RF-DE-TIM、SI-NI-TIM 与 SI-NI-TI-DIM [17] 作比较。

**超参数。** 我们沿用 TIM [9] 的设置：迭代次数 T = 10，最大扰动 ε = 16，衰减因子 µ = 1.0。对 TIM，核大小设为 15 × 15。对 SI-NI-FGSM，我们沿用 NIM [17] 的设置：尺度副本数 m = 5。对 DEM，多样性尺度表设为 [340, 380, 420, 460, 500]。请注意，所有攻击的超参数设置相同。

**表 1.** 论文中使用的缩写

| 缩写 | 解释 |
|---|---|
| RDI-FGSM | RDIM 与 FGSM 的组合 |
| RDI-MI-FGSM | RDIM 与 MI-FGSM 的组合 |
| TI-RDIM | RDIM、TIM 与 MI-FGSM 的组合 |
| TI-DIM | DIM、TIM 与 MI-FGSM 的组合 |
| NI-TI-RDIM | RDIM、TIM 与 NI-FGSM 的组合 |
| NI-TI-DIM | DIM、TIM 与 NI-FGSM 的组合 |
| DE-TIM | RDIM、DEM、TIM 与 MI-FGSM 的组合 |
| SI-TIM | SIM、DIM、TIM 与 MI-FGSM 的组合 |
| DE-NI-TIM | RDIM、DEM、TIM 与 NI-FGSM 的组合 |
| SI-NI-TIM | SIM、DIM、TIM 与 NI-FGSM 的组合 |
| RF-TI-RDIM | 区域拟合、RDIM、TIM 与 MI-FGSM 的组合 |
| RF-DE-TIM | 区域拟合、RDIM、DEM、TIM 与 MI-FGSM 的组合 |

## 4.2 内部关系

本小节中，我们用 RDI-FGSM、RDI-MI-FGSM 与 TI-RDIM 在不同多样性尺度下攻击 Inc-v3，并在图 5 中展示对六个黑盒模型的成功率。可以看到，RDI-FGSM 与 RDI-MI-FGSM 的成功率随多样性尺度增大而下降，而 TI-RDIM 的成功率起初持续上升，在多样性尺度超过 520 后略有下降。

基于图 5，我们进一步探究 RDIM 与 TIM 之间的内部关系。我们发现，带有竖直和水平条纹的图像即使经过平移不变方法扰动，在攻击 DNN 时也更可能失败。我们在图 2 中给出两组扰动图像。此外，图 3 展示了多样性输入的梯度（这里把梯度可视化为图像），其中带有大量竖直和水平条纹。这三张图表明：DIM 能削弱条纹对 TIM 的影响，从而使这两种方法组合生成的对抗样本更可迁移。然而，DIM 没有意识到一定数量的条纹对 TIM 有益，它设置了变换概率 p，并把最大多样性尺度限制在 330 以避免成功率下降。因此，我们提出**重缩放多样性输入方法**（RDIM）：去掉变换概率 p、设定大得多的多样性尺寸，并在每次迭代把多样性输入重缩放回原始尺寸。图 2、图 3 与图 5 的三组有趣结果说明，RDIM 能削弱条纹对 TIM 的影响，从而使 RDIM 与 TIM 组合生成的对抗样本更可迁移。实验结果验证了 3.2 节的前三条分析。

![图 5(a)：RDI-FGSM 对六个黑盒模型的成功率随多样性尺度（320–520）变化的曲线。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/assets/page-11-image-01.png)

![图 5(b)：RDI-MI-FGSM 对六个黑盒模型的成功率随多样性尺度（320–520）变化的曲线。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/assets/page-11-image-02.png)

![图 5(c)：TI-RDIM 对六个黑盒模型的成功率随多样性尺度（320–520）变化的曲线。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/assets/page-11-image-03.png)

**图 5.** 对六个黑盒模型——Inc-v4、IncRes-v2、Res-v2-152、Inc-v3ens3、Inc-v3ens4 与 IncRes-v2ens——的黑盒攻击成功率（%）。对抗样本分别用 RDI-FGSM、RDI-MI-FGSM 与 TI-RDIM 针对 Inc-v3 构造，多样性尺度范围为 320 到 500（横轴刻度至 520）。

## 4.3 单模型攻击

本小节把单模型攻击实验按时间效率分为两类——单尺度攻击与多尺度攻击，例如所有单尺度攻击方法生成对抗样本的运行时间相近。我们把基于重缩放多样性输入的方法分别与单尺度攻击、多尺度攻击比较黑盒成功率。在单尺度攻击中，我们分别用 TI-DIM、TI-RDIM、NI-TI-DIM 与 NI-TI-RDIM 为四个正常训练模型生成对抗样本，再用六个防御模型防御所构造的对抗样本。表 2 给出 TI-DIM 与 TI-RDIM 的比较，表 3 给出 NI-TI-DIM 与 NI-TI-RDIM 的比较。

从表中可以看出，当集成到最先进的攻击中时，我们的方法 RDIM 能进一步大幅提升针对六个防御模型的成功率。总体上，基于重缩放多样性输入的方法比基线方法高出 2%～14%。这表明 RDIM 优于 DIM，可作为提升对抗样本迁移性的有力方法。

**表 2.** 单模型设定下对六个防御模型的黑盒攻击成功率（%）。对抗样本分别用 TI-DIM 与 TI-RDIM 为 Inc-v3、Inc-v4、IncRes-v2、Res-v2-152 生成。

| 源模型 | 攻击 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens | HGD | R&P | NIPS-r3 |
|---|---|---|---|---|---|---|---|
| Inc-v3 | TI-DIM | 46.6 | 47.6 | 38.1 | 38.1 | 37.4 | 42.8 |
| Inc-v3 | TI-RDIM | 59.1 | 59.0 | 46.1 | 48.3 | 47.5 | 52.1 |
| Inc-v4 | TI-DIM | 48.2 | 48.3 | 39.3 | 41.2 | 40.7 | 42.5 |
| Inc-v4 | TI-RDIM | 61.7 | 62.0 | 50.8 | 53.2 | 51.5 | 55.7 |
| IncRes-v2 | TI-DIM | 61.3 | 60.8 | 59.3 | 59.7 | 60.9 | 62.1 |
| IncRes-v2 | TI-RDIM | 69.5 | 69.0 | 67.1 | 66.8 | 67.7 | 69.7 |
| Res-v2-152 | TI-DIM | 56.2 | 54.9 | 50.1 | 52.6 | 51.1 | 53.1 |
| Res-v2-152 | TI-RDIM | 61.5 | 64.1 | 53.8 | 53.4 | 52.7 | 59.0 |

**表 3.** 单模型设定下对六个防御模型的黑盒攻击成功率（%）。对抗样本分别用 NI-TI-DIM 与 NI-TI-RDIM 为 Inc-v3、Inc-v4、IncRes-v2、Res-v2-152 生成。

| 源模型 | 攻击 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens | HGD | R&P | NIPS-r3 |
|---|---|---|---|---|---|---|---|
| Inc-v3 | NI-TI-DIM | 50.0 | 48.7 | 36.7 | 37.5 | 36.5 | 42.6 |
| Inc-v3 | NI-TI-RDIM | 53.4 | 52.6 | 39.8 | 42.3 | 41.0 | 46.3 |
| Inc-v4 | NI-TI-DIM | 52.5 | 52.7 | 40.1 | 43.2 | 40.7 | 42.5 |
| Inc-v4 | NI-TI-RDIM | 57.9 | 56.5 | 45.3 | 48.9 | 47.6 | 50.7 |
| IncRes-v2 | NI-TI-DIM | 61.1 | 60.2 | 60.3 | 60.7 | 61.2 | 62.7 |
| IncRes-v2 | NI-TI-RDIM | 66.1 | 65.5 | 62.8 | 65.8 | 64.3 | 66.0 |
| Res-v2-152 | NI-TI-DIM | 56.1 | 55.9 | 51.2 | 50.1 | 49.1 | 53.7 |
| Res-v2-152 | NI-TI-RDIM | 60.1 | 60.4 | 59.9 | 52.4 | 51.4 | 57.6 |

在多尺度攻击中，我们同样分别用 SI-TIM、DE-TIM、SI-NI-TIM 与 DE-NI-TIM 为四个正常训练模型生成对抗样本，再用六个防御模型评估所构造的对抗样本。表 4 给出 SI-TIM 与 DE-TIM 的比较，表 5 给出 SI-NI-TIM 与 DE-NI-TIM 的比较。

从表中可以看出，当集成到最先进的攻击中时，我们的方法 DEM 能进一步大幅提升针对六个防御模型的成功率。总体上，结合 DEM 的方法比基线方法高出 11%～24%。特别地，使用 DE-TIM（我们的方法与 TIM 的组合）攻击 IncRes-v2 模型时，生成对抗样本对全部六个防御模型的成功率均不低于 78%。在表 2、表 3、表 4 与表 5 中需要说明的是，为非防御模型构造的对抗样本可以欺骗六个防御模型，成功率达 78% 以上。这些结果不仅验证了 RDIM 与 DEM 的有效性，也表明当前防御远不能满足实际安全需求。

**表 4.** 单模型设定下对六个防御模型的黑盒攻击成功率（%）。对抗样本分别用 SI-TIM 与 DE-TIM 为 Inc-v3、Inc-v4、IncRes-v2、Res-v2-152 生成。

| 源模型 | 攻击 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens | HGD | R&P | NIPS-r3 |
|---|---|---|---|---|---|---|---|
| Inc-v3 | SI-TIM | 48.4 | 51.2 | 37.5 | 36.3 | 34.6 | 40.0 |
| Inc-v3 | DE-TIM | 70.1 | 70.3 | 58.0 | 61.2 | 59.3 | 64.2 |
| Inc-v4 | SI-TIM | 51.2 | 50.9 | 42.9 | 41.9 | 39.5 | 42.5 |
| Inc-v4 | DE-TIM | 71.1 | 69.2 | 59.6 | 64.2 | 63.4 | 65.1 |
| IncRes-v2 | SI-TIM | 68.8 | 66.1 | 65.4 | 60.6 | 59.4 | 62.7 |
| IncRes-v2 | DE-TIM | 79.8 | 79.5 | 78.2 | 80.0 | 79.3 | 80.1 |
| Res-v2-152 | SI-TIM | 54.7 | 55.3 | 48.0 | 45.2 | 43.4 | 48.4 |
| Res-v2-152 | DE-TIM | 77.5 | 75.8 | 69.4 | 73.9 | 71.8 | 75.0 |

**表 5.** 单模型设定下对六个防御模型的黑盒攻击成功率（%）。对抗样本分别用 SI-NI-TIM 与 DE-NI-TIM 为 Inc-v3、Inc-v4、IncRes-v2、Res-v2-152 生成。

| 源模型 | 攻击 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens | HGD | R&P | NIPS-r3 |
|---|---|---|---|---|---|---|---|
| Inc-v3 | SI-NI-TIM | 52.1 | 52.8 | 40.7 | 39.5 | 37.3 | 44.4 |
| Inc-v3 | DE-NI-TIM | 66.4 | 66.8 | 52.7 | 56.2 | 55.4 | 59.2 |
| Inc-v4 | SI-NI-TIM | 55.6 | 54.1 | 44.7 | 43.1 | 41.4 | 46.3 |
| Inc-v4 | DE-NI-TIM | 67.3 | 65.2 | 56.4 | 60.9 | 59.2 | 62.7 |
| IncRes-v2 | SI-NI-TIM | 68.6 | 66.5 | 64.1 | 57.9 | 58.4 | 61.9 |
| IncRes-v2 | DE-NI-TIM | 77.5 | 75.5 | 74.2 | 75.1 | 76.2 | 77.9 |
| Res-v2-152 | SI-NI-TIM | 57.6 | 55.8 | 48.7 | 47.9 | 46.2 | 53.3 |
| Res-v2-152 | DE-NI-TIM | 74.5 | 74.8 | 67.5 | 69.3 | 68.6 | 73.0 |

## 4.4 基于集成的攻击

本小节进一步展示为模型集成构造的对抗样本的表现。与 4.3 节类似，我们把基于集成的攻击实验分为单尺度攻击与多尺度攻击。我们为 Inc-v3、Inc-v4、IncRes-v2 与 Res-v2-152 的等权集成生成对抗样本。

在单尺度攻击中，我们分别用 TI-DIM、TI-RDIM、NI-TI-DIM 与 RF-TI-RDIM 生成对抗样本，并通过攻击六个防御模型来评估构造的对抗样本的有效性。表 6 给出对六个防御模型的黑盒攻击结果。结果表明，所提出的 RDIM 也能在基于集成的攻击中把成功率提升到基线攻击之上。

在多尺度攻击中，我们进一步分别用 SI-NI-TIM、SI-NI-TI-DIM、DE-NI-TIM、DE-TIM 与 RF-DE-TIM 生成对抗样本，然后用六个防御模型防御生成的对抗样本。

**表 6.** 多模型设定下对六个防御模型的黑盒攻击成功率（%）。对抗样本用 TI-DIM、TI-RDIM、NI-TI-DIM 与 RF-TI-RDIM 为 Inc-v3、Inc-v4、IncRes-v2、Res-v2-152 的集成生成。

| 攻击 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens | HGD | R&P | NIPS-r3 |
|---|---|---|---|---|---|---|
| TI-DIM | 83.8 | 83.1 | 78.5 | 83.0 | 81.7 | 83.7 |
| TI-RDIM | 85.0 | 84.9 | 79.1 | 82.1 | 81.2 | 83.9 |
| NI-TI-DIM | 86.4 | 84.9 | 79.4 | 82.3 | 81.0 | 84.2 |
| RF-TI-RDIM | 91.3 | 90.1 | 82.0 | 87.9 | 86.1 | 90.7 |

**表 7.** 多模型设定下对六个防御模型的黑盒攻击成功率（%）。对抗样本用 SI-NI-TIM、SI-NI-TI-DIM、DE-NI-TIM、DE-TIM 与 RF-DE-TIM 为 Inc-v3、Inc-v4、IncRes-v2、Res-v2-152 的集成生成。

| 攻击 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens | HGD | R&P | NIPS-r3 |
|---|---|---|---|---|---|---|
| SI-NI-TIM | 79.5 | 79.1 | 70.3 | 73.4 | 71.5 | 77.2 |
| SI-NI-TI-DIM | 87.2 | 85.6 | 77.7 | 82.3 | 81.6 | 84.5 |
| DE-NI-TIM | 81.5 | 79.6 | 69.8 | 76.1 | 74.8 | 78.6 |
| DE-TIM | 91.2 | 90.7 | 88.2 | 90.5 | 90.1 | 91.1 |
| RF-DE-TIM | 94.7 | 94.5 | 89.1 | 93.2 | 92.7 | 93.9 |

表 7 表明，我们的方法 DEM 与区域拟合可以很容易地集成到最先进的攻击方法中，并提升对抗样本的迁移性。实验结果验证了 3.2 节的第四条分析。特别地，我们的最佳攻击 RF-DE-TIM 平均以 93% 的成功率骗过六个防御模型。如此高的成功率意味着，亟需研究新的防御方法来抵御对抗样本。

---

<sup>3</sup> https://github.com/tensorflow/cleverhans/tree/master/examples/nips17_adversarial_competition/dataset
<sup>4</sup> https://github.com/anlthms/nips-2017/tree/master/mmd
