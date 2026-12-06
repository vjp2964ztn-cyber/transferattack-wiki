# 4. 实验评估

[中文目录](index.md) · [原始 PDF 第 5 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/paper.pdf#page=5)

在本节中，我们首先介绍实验设置，包括模型、数据集与参数设定。随后对所提出的攻击方法进行评估分析，结果表明我们的方法在多种环境下都能显著提升迁移性。我们对参数和设定进行了消融研究。

## 4.1 实验设置

### 4.1.1 模型与数据集

为评估我们的方法与主流方法之间的性能差异，我们选取了四个常规分类模型，包括 Inception v3（Inc-v3）[46]、Inception v4（Inc-v4）[47]、Inception Resnet v2（IncRes-v2）[47]、Resnet v2-152（Res-152）[7]。此外，还选取了两个经过对抗训练的模型辅助测试，即 Inc-v3𝑒𝑛𝑠4 与 IncRes-v2𝑒𝑛𝑠 [20,41]。我们还选取了五种先进的防御方法，包括随机缩放与填充（Random Resize and Padding, R&P）[44]、NIPS-r3、特征蒸馏（Feature Distillation, FD）[45]、压缩防御（Compression Defense, ComDefend）[48] 和 JPEG [49]。接下来，实验所用数据集从 ILSVRC 2012 验证集中随机选取，包含分属不同类别的 1000 张图像。为能够准确表征攻击方法的有效性，本文所选图像几乎能被所有受测模型正确分类。

### 4.1.2 基线方法

我们选取基于动量的 MIM [23]，该方法也将用于我们的方法中。同时，我们选取四种特征攻击 NRDM [39]、FDA [40]、FIA [28]、NAA [29]、SFVA [38] 作为基线比较方法。FIA 是我们的基线。其中，SFVA 是最先进的攻击方法。此外，为展示我们方法的通用性，我们还选取基于输入变换的方法 DIM 与 PIM 用于组合攻击实验 [34,35]。在输入变换组合实验中，我们加入了出色的输入变换方法 Admix 作为比较基线 [36]。

### 4.1.3 参数设定

为公平起见，我们遵循 NAA 的参数设定。最大扰动 𝜖 = 16，步长 𝛼 = 1.6，迭代次数 𝑇 = 10；对 MIM，衰减因子 𝜇 = 1.0。在输入变换方法中，DIM 的变换概率为 0.7，PIM 的放大因子为 2.5，核大小为 3。在 FIA 中，pd = 0.3，聚合梯度的集合数 𝑁 = 30。NAA 的合成步数为 30。在所提出的 SFVA 中，我们令掩码概率 P = 0.1，候选尺寸集合 S = 0、20、40、60、80，并使用随机噪声补丁；设定随机样本的最大范围 𝜇 = 0.5、方差因子 𝛾 = 1。在所提出的 BFA 中，我们设定拟合迭代步长为 30；拟合图像扰动为 28，控制正、负因子权重的 𝜔 设为 1.2。关于特征级攻击提取模型的中间层，我们选择相同的层：Inc-v3 取 Mixed 5b，Inc-v4 取 Mixed 5d，IncRes-V2 使用 Conv 4a，Res-152 使用第二个块的最后一层。

> 译注：文中 16、1.6 沿用原文的 0–255 尺度写法，即 16/255、1.6/255。

## 4.2 攻击结果

在本节中，我们对所提出的攻击方法进行全面评估。攻击实验分别在常规模型与对抗训练模型上进行。具体而言，我们首先在单个常规训练的神经网络下执行七种攻击方法，并在另外三个常规训练的神经网络以及两个对抗训练模型上测试由此生成的对抗样本，以检验攻击方法的迁移性，即攻击成功率。此外，我们还进行了组合攻击测试，将基于特征的方法与输入变换方法组合起来进行实验，以检验泛化能力。

### 4.2.1 单次攻击比较实验结果

常规训练模型的攻击测试结果如表 1 所示。表中的列是攻击模型与行为测试模型。当攻击模型与测试模型相同时，表示白盒攻击；不同时则为黑盒攻击。我们的攻击方法 BFA 在 Inc-v3 上生成对抗样本，在另外三个常规训练模型上分别取得 95.8%、91.7% 和 80.9% 的攻击成功率。这优于 NAA 的 84.8%、79.1% 和 67.0%，也优于当前最先进的方法 SFVA 的 89.4%、86.7% 和 74.8%。在 Inc-v3 与 Res-152 模型上生成的对抗样本，在所有其他模型上都实现了超过 90% 的迁移性。在 Inc-v4 与 IncRes-v2 模型上生成的对抗样本，仅在 Res-152 上未达到 90% 以上，但全都超过了我们的基线比较方法。同时，我们提出的方法在白盒攻击上表现同样出色，几乎全部达到 100%，并优于比较基线。实验表明，在常规模型上与基线方法相比，我们以攻击黑盒特征为主导的提出方法，在白盒与黑盒两方面均优于比较基线。

在对抗训练模型上，我们提出的方法相对比较基线具有同样的优势。例如，在 Inc-v3 上生成的对抗样本，在 𝐼𝑛𝑐 − 𝑣3𝑎𝑑𝑣 与 𝐼𝑛𝑐𝑅𝑒𝑠 − 𝑣2𝑒𝑛𝑠 上分别取得 65.7% 与 39.2% 的攻击成功率，相对 60.2% 与 39.0% 的基线也具有显著优势。在相同的实验设定下，我们提出的黑盒特征驱动的攻击方法相对基线具有全方位的显著优势，能更有效地提升迁移性。

### 4.2.2 组合攻击实验结果

这类基于输入变换的方法在攻击中起到增强数据的作用。因此，我们选择输入变换方法进行组合攻击。此外，我们加入了出色的输入变换方案 Admix 作为比较基线。在我们的实验中，我们选择 PIM 与 DIM 的输入变换方法进行组合攻击实验。基于动量的 MIM 方法分别与 PIM 和 DIM 输入变换结合，以体现这两种输入变换方法对迁移性的增强。将 Admix 作为一种出色的数据增强方法与 PIM 和 DIM 结合进行比较。此外，我们还将若干特征攻击方法与 PIM 和 DIM 结合，包括我们的基线 FIA 以及我们的方法 BFA。

实验结果如表 2 所示。通过与表 2 的对比分析可以看出，基于中间层特征的方法能够自然地与输入变换方法结合，从而进一步提升攻击的迁移性。在具体比较中，在结合相同输入变换的情况下，我们的方法提升 1.5% 至 2.5%，我们的基线 FIA 提升 6% 至 10%。由于迁移性的提升是非线性的，我们的基线迁移性更高，更难以进一步提升。即便如此，在结合输入变换后的实验结果中，我们的方法仍然显著优于所有比较基线，包括当前最先进的 SFVA。

这一出色的数据表现充分证明了我们所提出方法的有效性，它与输入变换类攻击方法结合后仍优于有竞争力的基准。这进一步展示了我们所提出的黑盒特征驱动攻击方法的优异性能，能够有效提升迁移性。

### 4.2.3 攻击其他先进防御模型

为使实验更加充分，我们还评估了所提出的 BFA 与其他基线攻击针对具有先进防御机制模型的性能。我们首先以 Inc-v3 为源模型，采用输入变换方法（即 PIM 与 DIM）为所有基线方法生成对抗样本；随后在先进防御模型上测试对抗样本的预测准确率，如表 3 所示。我们提出的方法取得 84.4% 的平均攻击成功率，比 NAA 与 FIA 高出 9.6% 以上，比当前最先进的特征级攻击 SFVA 高出 2.6%。这对当前最先进的防御方法构成了威胁。

### 4.2.4 不可感知性分析实验

在对抗攻击中，不可感知性也是衡量攻击方法性能的重要指标之一。我们选取两种图像质量指标——峰值信噪比（PSNR）与结构相似度（SSIM）[50,51]——来量化不可感知性。我们分别计算了 1000 张攻击前与攻击后图像的 PSNR 与 SSIM。实验结果如表 4 所示，其中 MIM 在 PSNR 与 SSIM 两个指标上均取得最佳性能。我们所提出的方法 BFA 在 PSNR 上仅比 MIM 低 0.43，在 SSIM 上与 MIM 持平。总之，由于我们提出的方法与比较方法都是在 𝑙∞ 上进行攻击，在相同扰动尺寸下，攻击的不可感知性几乎相同。我们在图 4 中将我们的攻击 BFA 与当前最先进的攻击 SFVA 进行了可视化。由图 4 可见，我们的攻击 BFA 在不可感知性上与 SFVA 相似。总之，我们提出了一种在相似图像质量下具有更高迁移性的方法。

**表 1（Table 1）. 针对所研究的六个模型的非定向对抗攻击成功率（%）。对抗样本分别针对 Inc-v3、Inc-v4、IncRes-v2 和 Res-152，使用 MIM、NRDM、FDA、FIA、NAA、SFVA 和 BFA 生成。**

| Model | Attack | Inc-v3 | Inc-v4 | IncRes-v2 | Res-152 | Inc-v3𝑎𝑑𝑣 | IncRes-v2𝑒𝑛𝑠 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Inc-v3 | MIM | 99.3ᵃ | 48.4 | 40.0 | 27.2 | 33.5 | 14.9 |
| Inc-v3 | NRDM | 91.1ᵃ | 62.8 | 54.0 | 42.1 | 29.5 | 10.0 |
| Inc-v3 | FDA | 92.4ᵃ | 67.5 | 62.5 | 47.5 | 44.3 | 17.8 |
| Inc-v3 | FIA | 98.9ᵃ | 83.9 | 74.6 | 64.5 | 54.2 | 29.0 |
| Inc-v3 | NAA | 99.0ᵃ | 84.8 | 79.1 | 67.0 | 60.2 | 39.0 |
| Inc-v3 | SFVA | 99.1ᵃ | 89.4 | 86.7 | 74.8 | 64.2 | 34.4 |
| Inc-v3 | BFA (Ours) | 99.9ᵃ | 95.8 | 91.7 | 80.9 | 65.7 | 39.2 |
| Inc-v4 | MIM | 53.8 | 98.2ᵃ | 42.4 | 28.2 | 33.8 | 16.6 |
| Inc-v4 | NRDM | 65.6 | 96.4ᵃ | 54.8 | 46.5 | 28.4 | 12.0 |
| Inc-v4 | FDA | 68.6 | 98.3ᵃ | 54.6 | 43.8 | 33.7 | 14.6 |
| Inc-v4 | FIA | 83.1 | 99.4ᵃ | 75.2 | 60.1 | 49.1 | 28.2 |
| Inc-v4 | NAA | 83.4 | 99.3ᵃ | 78.7 | 63.1 | 53.6 | 34.6 |
| Inc-v4 | SFVA | 90.7 | 98.3ᵃ | 85.8 | 80.3 | 53.5 | 31.6 |
| Inc-v4 | BFA (Ours) | 92.7 | 100.0ᵃ | 86.5 | 72.1 | 52.5 | 35.8 |
| IncRes-v2 | MIM | 57.9 | 55.1 | 99.3ᵃ | 28.9 | 39.1 | 22.8 |
| IncRes-v2 | NRDM | 57.1 | 55.3 | 85.2ᵃ | 40.6 | 32.3 | 12.4 |
| IncRes-v2 | FDA | 59.1 | 58.3 | 77.2ᵃ | 37.1 | 48.4 | 18.5 |
| IncRes-v2 | FIA | 76.1 | 75.5 | 98.6ᵃ | 50.0 | 57.9 | 37.1 |
| IncRes-v2 | NAA | 75.2 | 72.8 | 91.8ᵃ | 52.4 | 58.5 | 44.9 |
| IncRes-v2 | SFVA | 86.3 | 82.9 | 95.8ᵃ | 62.8 | 67.9 | 49.9 |
| IncRes-v2 | BFA (Ours) | 88.6 | 90.1 | 99.7ᵃ | 68.2 | 65.0 | 47.6 |
| Res-152 | MIM | 53.5 | 52.0 | 39.0 | 100.0ᵃ | 34.0 | 18.2 |
| Res-152 | NRDM | 61.5 | 63.7 | 46.4 | 94.0ᵃ | 27.4 | 11.3 |
| Res-152 | FDA | 61.4 | 64.6 | 49.4 | 94.2ᵃ | 33.5 | 14.2 |
| Res-152 | FIA | 83.4 | 85.2 | 76.5 | 99.6ᵃ | 53.5 | 39.6 |
| Res-152 | NAA | 88.1 | 87.1 | 81.6 | 100.0ᵃ | 56.6 | 39.8 |
| Res-152 | SFVA | 91.7 | 86.6 | 75.5 | 100.0ᵃ | 48.6 | 38.0 |
| Res-152 | BFA (Ours) | 95.4 | 93.9 | 89.5 | 100.0ᵃ | 56.0 | 42.9 |

ᵃ 表示白盒攻击。（原文脚注：a Indicates the white-box attacks.）

**表 2（Table 2）. 通过 MIM、NRDM、FDA、Admix、FIA、NAA、SFVA 和 BFA 分别与 PIM 和 DIM 结合，在四个常规训练模型与两个对抗训练模型上的攻击成功率（%）。PIDIM 表示 PIM 与 DIM。对抗样本分别在 Inc-v3、Inc-v4、IncRes-v2 和 Res-v2 上生成。最优结果加粗。**

| Model | Attack | Inc-v3 | Inc-v4 | IncRes-v2 | Res-152 | Inc-v3𝑎𝑑𝑣 | IncRes-v2𝑒𝑛𝑠 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Inc-v3 | MIM+PIDIM | 99.6ᵃ | 72.3 | 67.3 | 48.3 | 43.3 | 21.7 |
| Inc-v3 | NRDM+PIDIM | 96.0ᵃ | 75.1 | 66.2 | 56.4 | 36.1 | 11.6 |
| Inc-v3 | FDA+PIDIM | 96.7ᵃ | 72.6 | 69.9 | 53.6 | 48.9 | 19.0 |
| Inc-v3 | Admix+PIDIM | 99.7ᵃ | 89.4 | 82.6 | 69.0 | 62.9 | 46.0 |
| Inc-v3 | FIA+PIDIM | 99.4ᵃ | 93.7 | 88.2 | 77.5 | 69.2 | 43.2 |
| Inc-v3 | NAA+PIDIM | 99.7ᵃ | 90.9 | 89.3 | 75.2 | 66.8 | 49.3 |
| Inc-v3 | SFVA+PIDIM | 100.0ᵃ | 94.9 | 90.3 | 79.0 | 63.0 | 40.8 |
| Inc-v3 | BFA (Ours)+PIDIM | 100.0ᵃ | 97.0 | 93.9 | 86.0 | 70.8 | 44.3 |
| Inc-V4 | MIM+PIDIM | 72.7 | 98.4ᵃ | 64.9 | 45.2 | 42.3 | 23.7 |
| Inc-V4 | NRDM+PIDIM | 73.2 | 98.8ᵃ | 60.2 | 50.8 | 32.3 | 13.3 |
| Inc-V4 | FDA+PIDIM | 70.3 | 99.0ᵃ | 59.6 | 49.3 | 40.5 | 16.6 |
| Inc-V4 | Admix+PIDIM | 84.7 | 99.9ᵃ | 83.1 | 67.7 | 50.5 | 39.5 |
| Inc-V4 | FIA+PIDIM | 90.4 | 99.9ᵃ | 86.4 | 72.9 | 58.4 | 37.4 |
| Inc-V4 | NAA+PIDIM | 90.7 | 100.0ᵃ | 85.9 | 72.7 | 60.0 | 40.2 |
| Inc-V4 | SFVA+PIDIM | 91.9 | 100.0ᵃ | 86.4 | 75.7 | 55.2 | 34.2 |
| Inc-V4 | BFA (Ours)+PIDIM | 95.2 | 100.0ᵃ | 91.9 | 80.3 | 62.2 | 38.6 |
| IncRes-v2 | MIM+PIDIM | 73.9 | 74.7 | 99.7ᵃ | 50.2 | 48.6 | 33.4 |
| IncRes-v2 | NRDM+PIDIM | 68.3 | 66.5 | 92.9ᵃ | 50.7 | 39.5 | 13.4 |
| IncRes-v2 | FDA+PIDIM | 63.1 | 63.8 | 84.3ᵃ | 45.0 | 50.8 | 20.3 |
| IncRes-v2 | Admix+PIDIM | 82.7 | 80.8 | 97.5ᵃ | 59.2 | 61.1 | 49.6 |
| IncRes-v2 | FIA+PIDIM | 88.8 | 89.7 | 98.2ᵃ | 70.7 | 71.7 | 57.4 |
| IncRes-v2 | NAA+PIDIMD | 80.3 | 78.2 | 94.7ᵃ | 60.8 | 66.8 | 53.9 |
| IncRes-v2 | SFVA+PIDIM | 87.3 | 86.1 | 98.0ᵃ | 67.8 | 65.4 | 55.9 |
| IncRes-v2 | BFA (Ours)+PIDIM | 90.4 | 91.6 | 99.5ᵃ | 73.4 | 70.4 | 60.6 |
| Res-152 | MIM+PIDIM | 82.8 | 80.5 | 70.5 | 100.0ᵃ | 46.2 | 28.6 |
| Res-152 | NRDM+PIDIM | 74.9 | 77.1 | 61.9 | 97.9ᵃ | 32.6 | 13.3 |
| Res-152 | FDA+PIDIM | 66.5 | 68.8 | 56.0 | 96.9ᵃ | 41.0 | 17.9 |
| Res-152 | Admix+PIDIM | 88.7 | 86.2 | 82.3 | 99.9ᵃ | 60.2 | 41.9 |
| Res-152 | FIA+PIDIM | 91.7 | 90.9 | 87.1 | 100.0ᵃ | 64.1 | 43.8 |
| Res-152 | NAA+PIDIM | 92.6 | 91.3 | 87.3 | 100.0ᵃ | 65.1 | 50.6 |
| Res-152 | SFVA+PIDIM | 93.0 | 91.7 | 89.0 | 100.0ᵃ | 65.8 | 49.3 |
| Res-152 | BFA (Ours)+PIDIM | 96.4 | 95.9 | 92.9 | 100.0ᵃ | 68.5 | 52.3 |

ᵃ 表示白盒攻击。（原文脚注：a Indicates the white-box attacks.）

**表 3（Table 3）. 对抗样本在六种先进防御机制上的攻击成功率（%）。对抗样本在 Inc-v3 模型上生成。最优结果加粗。**

| Model | Attack | NIPS-r3 | FD | JPEG | R&P | ComDefend | Average |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Inc-v3 | FIA+PIDIM | 60.2 | 79.7 | 86.2 | 48.4 | 86.7 | 72.2 |
| Inc-v3 | NAA+PIDIM | 64.7 | 84.0 | 85.1 | 53.6 | 84.2 | 74.8 |
| Inc-v3 | SFVA+PIDIM | 80.7 | 91.4 | 92.1 | 56.6 | 87.0 | 81.6 |
| Inc-v3 | BFA (Ours)+PIDIM | 82.0 | 97.2 | 93.9 | 57.3 | 91.4 | 84.4 |

**表 4（Table 4）. 两项指标下的不可感知性。源模型为 Inc-v3。**

| | MIM | NRDM | FDA | FIA | NAA | SFVA | BFA (Ours) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PSNR | 26.81 | 26.43 | 25.92 | 26.39 | 26.34 | 26.38 | 26.38 |
| SSIM | 0.64 | 0.61 | 0.61 | 0.64 | 0.64 | 0.64 | 0.64 |

**图 4（Fig. 4）. The visual analysis was compared with the state-of-the-art method SFVA. The source model used to produce the adversarial examples was Inc-v3. We have expanded the perturbation by a factor of 5 for display in order to make the perturbation more significant.**（图 4：与当前最先进的方法 SFVA 进行可视化对比。用于生成对抗样本的源模型为 Inc-v3。为使扰动更显著，我们将扰动放大 5 倍进行展示。）

[原始 PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/paper.pdf#page=7)

![page-07-image-01.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/assets/page-07-image-01.png)
![page-07-image-02.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/assets/page-07-image-02.png)
![page-07-image-03.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/assets/page-07-image-03.png)
![page-07-image-04.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/assets/page-07-image-04.png)
![page-07-image-05.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/assets/page-07-image-05.png)
![page-07-image-06.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/assets/page-07-image-06.png)
![page-07-image-07.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/assets/page-07-image-07.png)
![page-07-image-08.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/assets/page-07-image-08.png)
![page-07-image-09.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/assets/page-07-image-09.png)
![page-07-image-10.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/assets/page-07-image-10.png)
![page-07-image-11.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/assets/page-07-image-11.png)
![page-07-image-12.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/assets/page-07-image-12.png)
![page-07-image-13.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/assets/page-07-image-13.png)
![page-07-image-14.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/assets/page-07-image-14.png)
![page-07-image-15.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/assets/page-07-image-15.png)

## 4.3 消融研究

在本节中，我们对影响 BFA 性能的四个因素进行消融。首先是用什么类型的方法生成具有更高迁移性的拟合图像；其次是模型不同中间层对迁移性的影响；然后是用于生成拟合图像的每次迭代的扰动强度，它关系到拟合图像白盒特征被破坏的程度，以及拟合梯度迭代次数 𝑁。最后是计算损失时控制正、负因子权重的 𝜔。

### 4.3.1 拟合图像生成方法的影响

我们选取 I-FGM、I-FGSM、MI-FGSM 和 VMI-FGSM 四种攻击分别生成拟合图像。MI-FGSM 的迁移性高于 I-FGSM/I-FGM，VMI-FGSM 的迁移性高于 MI-FGSM。图 5 表明，使用迁移性更高的攻击来生成拟合图像，反而导致我们所提出的攻击 BFA 的迁移性降低。通过分析可知，迁移性高的攻击对白盒攻击的破坏较小，不利于我们增强黑盒特征。为更好地适配我们所提出的方法，我们对 I-FGM 进行了优化，详细方法见第 3.3 节。

**图 5（Fig. 5）. The attack success rate (%) of the proposed method BFA in different methods of generating fitted images with the source model Inc-v3.**（图 5：源模型为 Inc-v3 时，所提出的方法 BFA 在不同拟合图像生成方法下的攻击成功率（%）。）

### 4.3.2 损失函数的影响

不同的损失函数与拟合梯度搭配也会产生不同的性能。我们分别将我们的损失函数 𝐿1 与 NAA 的损失函数 𝐿2、FIA 的损失函数 𝐿3 进行比较实验。由图 6 可见，这三种损失函数的性能总体差别不大。然而，我们使用的损失 𝐿1 在性能上略优于 𝐿2 与 𝐿3。𝐿1、𝐿2 和 𝐿3 损失函数由下式给出：

$$
\mathbf{L}_1 = \sum_{F \ge 0} F - \omega \cdot \sum_{F < 0} -F \tag{12}
$$

$$
\mathbf{L}_2 = \sum \Delta \odot (f_k(x) - f_k(x_{blank})) \tag{13}
$$

$$
\mathbf{L}_3 = \sum \Delta \odot (f_k(x)) \tag{14}
$$

**图 6（Fig. 6）. The effect of different loss functions on attack success with the source model is Inc-v3.**（图 6：源模型为 Inc-v3 时，不同损失函数对攻击成功率的影响。）

### 4.3.3 目标层的影响

DNN 的浅层可能专用于构建基础特征集，早期中间层的特征具有通用性。不同 DNN 的较后层会受到深度、结构等方面的影响，因而其提取的特征存在一定程度的变异性。因此，我们选择提取较早的层进行特征攻击。如图 7 所示，我们在 Inc-v3 模型上生成一个对抗样本，并分别选择浅层、中间层和深层所代表的层进行特征攻击。由图可见，选择不同层时白盒攻击的成功率几乎都是 100%，主要差异在迁移性黑盒攻击上。对 Conv2d 1a、Conv2d 2b 和 Conv2d 3b 进行特征攻击的迁移性明显低于中间层 Mixed 5b。中间层 Mix 5b 之后更深的层 Mixed 6a 与 Mixed 7a 又呈现出明显的下降趋势。因此，攻击中间层特征可获得最佳迁移性。

**图 7（Fig. 7）. The attack success rate (%) of the proposed method BFA in different feature layers with the source model Inc-v3.**（图 7：源模型为 Inc-v3 时，所提出的方法 BFA 在不同特征层上的攻击成功率（%）。）

[原始 PDF 第 9 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/black-box-feature-attacks/paper.pdf#page=9)

### 4.3.4 拟合迭代步长与扰动尺寸的影响

拟合迭代步长与生成拟合图像的扰动尺寸是影响拟合梯度的两个因素。更精确的拟合梯度使我们能更高效地破坏黑盒特征。随着迭代次数增加，所生成拟合图像的白盒特征被破坏得更多，从而提升拟合图像黑盒特征的权重。拟合图像黑盒特征的权重越高，拟合梯度的方向就越精确。如图 8 所示，我们在 Inc-v3 上生成对抗样本，对拟合迭代次数进行消融研究。拟合迭代次数在 0 到 100 区间内，迁移性有明显的上升趋势；在 100 到 200 区间内，迁移性缓慢上升，并且在 Res-152 与 IncRes-v2 模型上振荡区域趋于平缓。随着拟合迭代次数增加，计算开销也相应增加。为与基线方法保持一致（to maintain uniformity with the baseline method），我们将拟合迭代次数设为 30。

另一方面，原始图像是以 𝑙2 参数生成的拟合图像。拟合图像更高的扰动强度也会影响白盒特征破坏的强度。如图 9 所示，我们同样在 Inc-v3 上生成对抗样本，对拟合图像的扰动强度进行消融研究。由图可见，当拟合图像的扰动强度处于 0 到 10 区间时，所生成对抗样本的迁移性显著提升；当拟合图像的扰动强度处于 10 到 28 区间时，所生成对抗样本呈振荡上升趋势，但上升缓慢。拟合迭代次数的增加不会增加计算开销。因此，我们认为拟合图像的扰动强度 28 是最优的。

**图 8（Fig. 8）. The success rate (%) of the proposed method BFA attack at different fitting iteration steps with Inc-v3 as the source model.**（图 8：以 Inc-v3 为源模型时，所提出的方法 BFA 攻击在不同拟合迭代步长下的成功率（%）。）

**图 9（Fig. 9）. The success rate (%) of the proposed method BFA attack at different fitting perturbations with Inc-v3 as the source model.**（图 9：以 Inc-v3 为源模型时，所提出的方法 BFA 攻击在不同拟合扰动下的成功率（%）。）

### 4.3.5 损失因子权重 𝜔 的影响

最后，正、负损失因子的权重由 𝜔 控制。对于损失函数，不同的误差可能具有不同的重要性。因此，我们按正负将计算得到的损失因子分为正因子与负因子。我们通过在负因子上设置权重 𝜔 来调节正、负因子的权重。如图 10 所示，我们同样在 Inc-v3 上生成对抗样本，对权重 𝜔 进行消融研究。由图可见，权重 𝜔 的影响较小（the effect of weight 𝜔 is smaller），但 𝜔 取 1.2 时的迁移性优于其他取值。因此，我们认为 𝜔 取 1.2 为最佳。

**图 10（Fig. 10）. The success rate (%) of the proposed method BFA attack with different loss factor weights 𝜔 with source model Inc-v3.**（图 10：源模型为 Inc-v3 时，所提出的方法 BFA 攻击在不同损失因子权重 𝜔 下的成功率（%）。）

*译注：§4.3 各图的曲线数值仅存在于原图（Fig 5–10）中，文本层无法读取，故译文仅按作者对曲线的文字结论译出，未补充具体百分点。*
