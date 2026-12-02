# 4. 实验结果

[中文目录](index.md) · [原始 PDF 第 5 页](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5)

本节给出支撑所提方法优势的实验证据。首先说明实验设置，并考察深度学习模型的尺度不变性。第 4.3 和 4.4 节在常规训练模型和对抗训练模型上将所提方法与基线方法进行比较。第 4.5 节衡量这些方法对其他先进防御方法的有效性。第 4.6 节进一步比较 NI-FGSM 与 MI-FGSM，并与经典攻击进行比较。[作者提供的代码](https://github.com/JHL-HUST/SI-NI-FGSM)

### 算法 1. SI-NI-FGSM

**输入。** 正常样本 $x$ 及其真实标签 $y^{\mathrm{true}}$，损失函数为 $J$ 的分类器 $f$，扰动幅度 $\epsilon$，最大迭代次数 $T$，尺度副本数 $m$ 和衰减因子 $\mu$。

**输出。** 对抗样本 $x^{\mathrm{adv}}$。

| 步骤 | 操作 |
| ---: | --- |
| 1 | 令 $\alpha=\epsilon/T$。 |
| 2 | 令 $g_0=0$，$x_0^{\mathrm{adv}}=x$。 |
| 3 | 对 $t=0,\ldots,T-1$ 执行第 4 至第 11 步。 |
| 4 | 令 $g=0$。 |
| 5 | 按式（6）计算 $x_t^{\mathrm{nes}}$。沿此前累计梯度的方向前移一步。 |
| 6 | 对 $i=0,\ldots,m-1$ 执行第 7 至第 8 步，累加输入图像各尺度副本上的梯度。 |
| 7 | 计算梯度 $\nabla_x J(S_i(x_t^{\mathrm{nes}}),y^{\mathrm{true}})$。 |
| 8 | 累加梯度，令 $g=g+\nabla_x J(S_i(x_t^{\mathrm{nes}}),y^{\mathrm{true}})$。 |
| 9 | 求平均梯度，令 $g=\frac{1}{m}\cdot g$。 |
| 10 | 更新 $g_{t+1}=\mu\cdot g_t+g/\lVert g\rVert_1$。 |
| 11 | 按式（8）更新 $x_{t+1}^{\mathrm{adv}}$。 |
| 12 | 返回 $x^{\mathrm{adv}}=x_T^{\mathrm{adv}}$。 |

![算法 1 原图](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/assets/algorithm-1.png)

## 4.1 实验设置

**数据集。** 从 ILSVRC 2012 验证集中随机选取分属 1,000 个类别的 1,000 张图像。这些图像几乎都能被所有测试模型正确分类。

**模型。** 常规训练模型包括 Inception-v3（Inc-v3）（Szegedy et al., 2016）、Inception-v4（Inc-v4）、Inception-ResNet-v2（IncRes-v2）（Szegedy et al., 2017）和 ResNet-v2-101（Res-101）（He et al., 2016）。对抗训练模型包括 Inc-v3ens3、Inc-v3ens4 和 IncRes-v2ens（Tramr et al., 2018）。

另外，我们纳入其他先进防御模型，包括高层表征引导的去噪器（HGD）（Liao et al., 2018）、随机尺寸调整与填充（R&P）（Xie et al., 2018）、NIPS-r3<sup>[1](#注-1)</sup>、特征蒸馏（FD）（Liu et al., 2019）、通过图像压缩模型净化扰动（ComDefend）（Jia et al., 2019）和随机平滑（RS）（Cohen et al., 2019）。

**基线。** 将本文方法与 DIM（Xie et al., 2019）、TIM 和 TI-DIM（Dong et al., 2019）结合，检验 SI-NI-FGSM 在这些基线上的性能提升。与这三种方法结合的版本依次称为 SI-NI-DIM、SI-NI-TIM 和 SI-NI-TIM-DIM。

**超参数。** 沿用 Dong et al.（2018）的设置，最大扰动 $\epsilon=16$，迭代次数 $T=16$，步长 $\alpha=1.6$。MI-FGSM 的衰减因子采用默认值 $\mu=1.0$。DIM 的变换概率设为 0.5。TIM 使用大小为 $7\times 7$ 的高斯核。SI-NI-FGSM 的尺度副本数设为 $m=5$。

> 译注：本节按原文保留步长 $\alpha=1.6$ 和组合方法名 SI-NI-TIM-DIM。算法 1 和算法 2 的第 1 步给出 $\alpha=\epsilon/T$，代入本节所列的 $\epsilon$ 和 $T$ 得到 1。组合方法在第 3.4 节和表 1–3 写作 SI-NI-TI-DIM。[PDF 第 6 页](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=6) · [PDF 第 8 页](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=8)

## 4.2 尺度不变性

为验证深度神经网络的尺度不变性，我们从 ImageNet 数据集随机选择 1,000 张原始图像，按 0.1 的步幅取 $[0.1,2.0]$ 内的缩放比例。将缩放后的图像输入测试模型 Inc-v3、Inc-v4、IncRes-v2 和 Res-101，计算 1,000 张图像上的平均损失。

从图 1 可以看出，缩放比例处于 $[0.1,1.3]$ 时，损失曲线平滑且稳定，即原始图像与缩放后图像的损失值十分接近。由此，我们假定深度模型在 $[0.1,1.3]$ 范围内具有尺度不变性，并利用这一性质在输入图像的尺度副本上优化对抗扰动。

#### 注 1

[NIPS-r3 的公开仓库](https://github.com/anlthms/nips-2017/tree/master/mmd)

![图 1. 缩放比例与平均损失](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/assets/figure-1.png)

**图 1.** Inc-v3、Inc-v4、IncRes-v2 和 Res-101 在各缩放比例下的平均损失。结果在 1,000 张图像上取平均。横轴为缩放比例，纵轴为平均损失。

## 4.3 攻击单个模型

将 SI-NI-FGSM 分别与 TIM、DIM 和 TI-DIM 结合，在单模型设定下比较这些扩展和基线的黑盒攻击成功率。如表 1 所示，在黑盒设定下，扩展方法的成功率一贯比基线高 10%～35%，在白盒设定下则接近 100%。这说明 SI-NI-FGSM 可用于增强对抗样本的迁移性。

**表 1.** 单模型设定下，各攻击对七个模型的成功率（%）。分别在 Inc-v3、Inc-v4、IncRes-v2 和 Res-101 上生成对抗样本。星号表示白盒攻击。

**（a）TIM 与扩展方法 SI-NI-TIM 的比较。**

| 源模型 | 攻击 | Inc-v3 | Inc-v4 | IncRes-v2 | Res-101 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Inc-v3 | TIM | 100.0\* | 47.8 | 42.8 | 39.5 | 24.0 | 21.4 | 12.9 |
| Inc-v3 | SI-NI-TIM（本文） | 100.0\* | 77.2 | 75.8 | 66.5 | 51.8 | 45.9 | 33.5 |
| Inc-v4 | TIM | 58.5 | 99.6\* | 47.5 | 43.2 | 25.7 | 23.3 | 17.3 |
| Inc-v4 | SI-NI-TIM（本文） | 83.5 | 100.0\* | 76.6 | 68.9 | 57.8 | 54.3 | 42.9 |
| IncRes-v2 | TIM | 62.0 | 56.2 | 97.5\* | 51.3 | 32.8 | 27.9 | 21.9 |
| IncRes-v2 | SI-NI-TIM（本文） | 86.4 | 83.2 | 99.5\* | 77.2 | 66.1 | 60.2 | 57.1 |
| Res-101 | TIM | 59.0 | 53.6 | 51.8 | 99.3\* | 36.8 | 32.2 | 23.5 |
| Res-101 | SI-NI-TIM（本文） | 78.3 | 74.1 | 73.0 | 99.8\* | 58.9 | 53.9 | 43.1 |

**（b）DIM 与扩展方法 SI-NI-DIM 的比较。**

| 源模型 | 攻击 | Inc-v3 | Inc-v4 | IncRes-v2 | Res-101 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Inc-v3 | DIM | 98.7\* | 67.7 | 62.9 | 54.0 | 20.5 | 18.4 | 9.7 |
| Inc-v3 | SI-NI-DIM（本文） | 99.6\* | 84.7 | 81.7 | 75.4 | 36.9 | 34.6 | 20.2 |
| Inc-v4 | DIM | 70.7 | 98.0\* | 63.2 | 55.9 | 21.9 | 22.3 | 11.9 |
| Inc-v4 | SI-NI-DIM（本文） | 89.7 | 99.3\* | 84.5 | 78.5 | 47.6 | 45.0 | 28.9 |
| IncRes-v2 | DIM | 69.1 | 63.9 | 93.6\* | 57.4 | 29.4 | 24.0 | 17.3 |
| IncRes-v2 | SI-NI-DIM（本文） | 89.7 | 86.4 | 99.1\* | 81.2 | 55.0 | 48.2 | 38.1 |
| Res-101 | DIM | 75.9 | 70.0 | 71.0 | 98.3\* | 36.0 | 32.4 | 19.3 |
| Res-101 | SI-NI-DIM（本文） | 88.7 | 84.2 | 84.4 | 99.3\* | 52.4 | 48.0 | 33.2 |

**（c）TI-DIM 与扩展方法 SI-NI-TI-DIM 的比较。**

| 源模型 | 攻击 | Inc-v3 | Inc-v4 | IncRes-v2 | Res-101 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Inc-v3 | TI-DIM | 98.5\* | 66.1 | 63.0 | 56.1 | 38.6 | 34.9 | 22.5 |
| Inc-v3 | SI-NI-TI-DIM（本文） | 99.6\* | 85.5 | 80.9 | 75.7 | 61.5 | 56.9 | 40.7 |
| Inc-v4 | TI-DIM | 72.5 | 97.8\* | 63.4 | 54.5 | 38.1 | 35.2 | 25.3 |
| Inc-v4 | SI-NI-TI-DIM（本文） | 88.1 | 99.3\* | 83.7 | 77.0 | 65.0 | 63.1 | 49.4 |
| IncRes-v2 | TI-DIM | 73.2 | 67.5 | 92.4\* | 61.3 | 46.4 | 40.2 | 35.8 |
| IncRes-v2 | SI-NI-TI-DIM（本文） | 89.6 | 87.0 | 99.1\* | 83.9 | 74.0 | 67.9 | 63.7 |
| Res-101 | TI-DIM | 74.9 | 69.8 | 70.5 | 98.7\* | 52.6 | 49.1 | 37.8 |
| Res-101 | SI-NI-TI-DIM（本文） | 86.4 | 82.6 | 84.6 | 99.0\* | 72.6 | 66.8 | 56.4 |

![表 1 原图](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/assets/table-1.png)

## 4.4 攻击模型集成

沿用 Liu et al.（2016）的做法，我们同时攻击多个模型来展示方法的表现。具体而言，使用 TIM、SI-NI-TIM、DIM、SI-NI-DIM、TI-DIM 和 SI-NI-TI-DIM 分别攻击由常规训练模型 Inc-v3、Inc-v4、IncRes-v2 和 Res-101 构成的等权集成。

表 2 显示，在各项实验中，本文方法相对基线提高了攻击成功率。整体而言，在黑盒设定下，本文方法比基线高 10%～30%。将 SI-NI-FGSM 与 TI-DIM 结合的 SI-NI-TI-DIM，在对抗训练模型上的平均攻击成功率达到 93.5%。这表明面对 SI-NI-TI-DIM 的黑盒攻击，这些先进的对抗训练模型提供的鲁棒性有限。

**表 2.** 多模型设定下，各攻击对七个模型的成功率（%）。星号表示被白盒攻击的模型。

| 攻击 | Inc-v3\* | Inc-v4\* | IncRes-v2\* | Res-101\* | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| TIM | 99.9 | 99.3 | 99.3 | 99.8 | 71.6 | 67.0 | 53.2 |
| SI-NI-TIM（本文） | 100.0 | 100.0 | 100.0 | 100.0 | 93.2 | 90.1 | 84.5 |
| DIM | 99.7 | 99.2 | 98.9 | 98.9 | 66.4 | 60.9 | 41.6 |
| SI-NI-DIM（本文） | 100.0 | 100.0 | 100.0 | 99.9 | 88.2 | 85.1 | 69.7 |
| TI-DIM | 99.6 | 98.8 | 98.8 | 98.9 | 85.2 | 80.2 | 73.3 |
| SI-NI-TI-DIM（本文） | 99.9 | 99.9 | 99.9 | 99.9 | 96.0 | 94.3 | 90.3 |

![表 2 原图](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/assets/table-2.png)

## 4.5 攻击其他先进防御模型

除了常规训练和对抗训练模型，我们还衡量本文方法对其他先进防御的有效性。这些防御包括 NIPS 竞赛排名前三的方案，即第一名高层表征引导的去噪器（HGD）（Liao et al., 2018）、第二名随机尺寸调整与填充（R&P）（Xie et al., 2018）和第三名 NIPS-r3，以及当时新提出的三种方法，即特征蒸馏（FD）（Liu et al., 2019）、通过图像压缩模型净化扰动（ComDefend）（Jia et al., 2019）和随机平滑（RS）（Cohen et al., 2019）。

我们将 SI-NI-TI-DIM 与 NIPS 2017 竞赛排名第一的攻击方案 MI-FGSM（Dong et al., 2018），以及当时先进的攻击方法 TI-DIM（Dong et al., 2019）进行比较。首先分别用 MI-FGSM、TI-DIM 和 SI-NI-TI-DIM 在 Inc-v3、Inc-v4、IncRes-v2 和 Res-101 的集成上生成对抗样本，再对这些防御进行攻击以评估样本。

如表 3 所示，SI-NI-TI-DIM 的平均攻击成功率为 90.3%，比先进基线高 14.7 个百分点。只在常规训练模型上生成样本，再依靠样本的迁移性，SI-NI-TI-DIM 就能欺骗对抗训练模型和采用其他先进防御机制的模型。这给更鲁棒的深度学习模型的开发提出了新的安全问题。[附录 B](appendix.md#b-对抗样本可视化) 展示了由 SI-NI-TI-DIM 生成的一些对抗样本。

**表 3.** 各攻击对先进防御方法的成功率（%）。

| 攻击 | HGD | R&P | NIPS-r3 | FD | ComDefend | RS | 平均 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MI-FGSM | 36.9 | 29.3 | 40.8 | 51.6 | 47.5 | 27.1 | 38.9 |
| TI-DIM | 84.8 | 75.3 | 80.7 | 83.5 | 79.1 | 50.3 | 75.6 |
| SI-NI-TI-DIM（本文） | 96.1 | 91.3 | 94.4 | 95.4 | 93.3 | 71.4 | 90.3 |

![表 3 原图](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/assets/table-3.png)

## 4.6 进一步分析

**NI-FGSM 与 MI-FGSM。** 我们进一步分析 NI-FGSM 与 MI-FGSM（Dong et al., 2018）的区别。在 Inc-v3 上迭代 4 至 16 次，生成对抗样本，再迁移攻击 Inc-v4 和 IncRes-v2。如图 2 所示，在相同迭代次数下，NI-FGSM 的成功率高于 MI-FGSM。达到同一成功率时，NI-FGSM 需要的迭代次数更少。这些结果表明，NI-FGSM 具有更好的迁移性，其前瞻机制也能加快对抗样本的生成。

![图 2. 不同迭代次数下的攻击成功率](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/assets/figure-2.png)

**图 2.** NI-FGSM 和 MI-FGSM 在不同迭代次数下的攻击成功率（%）。对抗样本在 Inc-v3 上生成，攻击目标分别为（a）Inc-v3、（b）Inc-v4 和（c）IncRes-v2。横轴为迭代次数，纵轴为攻击成功率。

**与经典攻击的比较。** 我们进一步与 FGSM（Goodfellow et al., 2014）、I-FGSM（Kurakin et al., 2016）、PGD（Madry et al., 2018）和 C&W（Carlini & Wagner, 2017）等经典攻击比较。如表 4 所示，在白盒设定下，我们的方法与 C&W 的攻击成功率均为 100%。在黑盒设定下，我们的方法明显优于其他方法。

**表 4.** 各攻击对不同模型的成功率（%）。使用 FGSM、I-FGSM、PGD、C&W、NI-FGSM 和 SI-NI-FGSM 在 Inc-v3 上生成对抗样本。星号表示被白盒攻击的模型。

| 攻击 | Inc-v3\* | Inc-v4 | IncRes-v2 | Res-101 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens | 平均 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| FGSM | 67.1 | 26.7 | 25.0 | 24.4 | 10.5 | 10.0 | 4.5 | 24.0 |
| I-FGSM | 99.9 | 20.7 | 18.5 | 15.3 | 3.6 | 5.8 | 2.9 | 23.8 |
| PGD | 99.5 | 17.3 | 15.1 | 13.1 | 6.1 | 5.6 | 3.1 | 20.9 |
| C&W | 100.0 | 18.4 | 16.2 | 14.3 | 3.8 | 4.7 | 2.7 | 22.9 |
| NI-FGSM（本文） | 100.0 | 52.6 | 51.4 | 41.0 | 12.9 | 12.8 | 6.4 | 39.6 |
| SI-NI-FGSM（本文） | 100.0 | 76.0 | 73.3 | 67.6 | 31.6 | 30.0 | 17.4 | 56.6 |

![表 4 原图](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/assets/table-4.png)
