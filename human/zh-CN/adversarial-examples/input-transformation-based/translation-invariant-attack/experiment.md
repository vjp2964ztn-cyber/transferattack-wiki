# 4 实验

[中文目录](index.md) · [原始 PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/paper.pdf#page=5)

本节给出实验结果，以证明所提方法的有效性。我们先在 4.1 节说明实验设定，然后在 4.2 节验证卷积神经网络的平移不变性。接着在 4.3 节与 4.4 节分别做两个实验，研究不同核与不同核尺寸的影响。最后在 4.5 节与 4.6 节把所提方法与基线方法做比较。

## 4.1 实验设定

我们使用一个与 ImageNet 兼容、由 1,000 张图像构成的数据集开展实验（脚注 2：https://github.com/tensorflow/cleverhans/tree/master/examples/nips17_adversarial_competition/dataset ）。该数据集曾在 NIPS 2017 对抗赛中使用。我们纳入八个已显示在 ImageNet 数据集上对黑盒攻击鲁棒的防御模型，即

- Inc-v3ens3、Inc-v3ens4、IncRes-v2ens [34]；
- 高层表示引导去噪器（HGD，NIPS 2017 防御赛第 1 名）[18]；
- 通过随机缩放与填充做输入变换（R&P，NIPS 2017 防御赛第 2 名）[37]；
- 通过 JPEG 压缩或全变差最小化（TVM）做输入变换 [11]；
- NIPS 2017 防御赛第 3 名（NIPS-r3，脚注 3：https://github.com/anlthms/nips-2017/tree/master/mmd ）。

为基于迁移性攻击这些防御，我们还纳入四个正常训练模型——Inception v3（Inc-v3）[32]、Inception v4（Inc-v4）、Inception ResNet v2（IncRes-v2）[31] 与 ResNet v2-152（Res-v2-152）[13]——作为生成对抗样本的白盒模型。

实验中，我们把本方法整合进快速梯度符号法（FGSM）[10]、动量迭代快速梯度符号法（MI-FGSM）[7] 与多样性输入法（DIM）[38]。我们没有纳入基础迭代法 [15] 与 C&W 方法 [5]，因为它们不擅长生成可迁移的对抗样本 [7]。与平移不变方法结合后的攻击分别记作 TI-FGSM、TI-MI-FGSM 与 TI-DIM。

超参数设置：所有实验中最大扰动取 $\epsilon = 16$，像素取值在 $[0, 255]$ 内（译注：原文如此写，故 $\epsilon$ 是 16/255）。对迭代式攻击方法，迭代次数设为 10，步长 $\alpha = 1.6$。对 MI-FGSM 与 TI-MI-FGSM，采用默认衰减因子 $\mu = 1.0$。对 DIM 与 TI-DIM，变换概率设为 0.7。请注意，每种攻击方法与其平移不变版本的设置完全相同，因为本方法不关心具体的攻击流程。

## 4.2 CNN 的平移不变性

本节先验证卷积神经网络的平移不变性。我们取数据集中的原始 1,000 张图像，沿每个维度把它们平移 −10 到 10 个像素。我们把原始图像与平移图像分别送入 Inc-v3、Inc-v4、IncRes-v2 与 Res-v2-152。每个输入图像的损失由模型给出。我们对每个位置上所有平移图像的损失取平均，并在图 3 中给出这些损失曲面。

**图 3.** 我们给出 Inc-v3、Inc-v4、IncRes-v2 与 Res-v2-152 在每个位置上针对平移图像的损失曲面。（译注：图 3 在 PDF 第 5 页。该图在 PDF 里被切成 2,708 个 50×N 的窄条逐条嵌入，逐张归档只会得到读不出内容的碎片，所以归档时跳过了这些碎片，**本页没有图 3 的图片文件**；要看图须翻 PDF 第 5 页。图 3 是四个 3D 损失曲面，(a) Inc-v3、(b) Inc-v4、(c) Inc-Res-v2、(d) Res-v2-152，坐标轴为 x、y 各从 −10 到 10，竖轴为 Loss，取值约 0–0.5。原文的全部数值信息只在曲面上，文本层里没有。）

可以看到，当每个维度的平移从 −10 变到 10 时，损失曲面大体上是光滑的。于是我们可以做这样的假设：平移不变性在**小范围**内近似成立。在我们的攻击中，沿每个维度平移不超过 10 个像素，原始图像与平移图像的损失值会非常接近。因此我们认为，平移图像作为模型输入与对应的原始图像几乎相同。

## 4.3 不同核的结果

本节给出所提平移不变攻击方法在不同核选择下的实验结果。我们用 TI-FGSM、TI-MI-FGSM 与 TI-DIM 攻击 Inc-v3 模型，分别配三种核，即 3.2.2 节介绍的均匀核、线性核与高斯核。表 1 报告了黑盒攻击对我们研究的八个防御模型的成功率，这里的成功率指以生成的对抗图像为输入时对应防御模型的**误分类率**。

可以看到，对 TI-FGSM，线性核的结果优于均匀核与高斯核。而对更强的攻击（如 TI-MI-FGSM 与 TI-DIM），高斯核取得与线性核相近甚至更好的结果。不过线性核与高斯核都比均匀核更有效。这说明我们应当按 3.2.2 节的讨论，设计成**平移量越大权重越低**的核。后续实验中我们简单采用高斯核。

**表 1.** 不同核选择下黑盒攻击对八个防御的成功率（%）。对抗样本分别由 TI-FGSM、TI-MI-FGSM 与 TI-DIM 针对 Inc-v3 构造，核分别为均匀核、线性核与高斯核。

| 攻击 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens | HGD | R&P | JPEG | TVM | NIPS-r3 |
|---|---|---|---|---|---|---|---|---|
| TI-FGSM · 均匀 | 25.0 | 27.9 | 21.1 | 15.7 | 19.1 | 24.8 | 32.3 | 21.9 |
| TI-FGSM · 线性 | 30.7 | 32.4 | 24.2 | 20.9 | 23.3 | 28.1 | 34.6 | 25.8 |
| TI-FGSM · 高斯 | 28.2 | 28.9 | 22.3 | 18.4 | 19.8 | 25.5 | 30.7 | 24.5 |
| TI-MI-FGSM · 均匀 | 30.0 | 32.2 | 22.8 | 21.7 | 22.8 | 26.4 | 32.7 | 25.9 |
| TI-MI-FGSM · 线性 | 35.8 | 35.0 | 26.8 | 25.5 | 23.4 | 29.0 | 35.8 | 27.5 |
| TI-MI-FGSM · 高斯 | 35.8 | 35.1 | 25.8 | 25.7 | 23.9 | 28.2 | 34.9 | 26.7 |
| TI-DIM · 均匀 | 32.6 | 34.6 | 25.6 | 24.1 | 27.2 | 30.2 | 34.9 | 28.8 |
| TI-DIM · 线性 | 45.2 | 47.0 | 34.9 | 35.6 | 35.2 | 38.5 | 43.6 | 39.7 |
| TI-DIM · 高斯 | 46.9 | 47.1 | 37.4 | 38.3 | 36.8 | 37.0 | 44.2 | 41.4 |

## 4.4 核尺寸的影响

核 $W$ 的尺寸对提升黑盒攻击成功率也起关键作用。如果核尺寸等于 $1 \times 1$，基于平移不变性的攻击就退化为它们的原版。因此我们做消融实验来考察核尺寸的影响。

我们用 TI-FGSM、TI-MI-FGSM 与 TI-DIM 攻击 Inc-v3 模型，配高斯核，核长从 1 到 21、步长为 2。图 4 给出对五个防御模型——IncRes-v2ens、HGD、R&P、TVM 与 NIPS-r3——的成功率。

**图 4.** 黑盒攻击对 IncRes-v2ens、HGD、R&P、TVM 与 NIPS-r3 的成功率（%）。对抗样本针对 Inc-v3 生成，核长从 1 到 21。(a) TI-FGSM、(b) TI-MI-FGSM、(c) TI-DIM。（译注：图 4 在 PDF 第 6 页，是矢量折线图，没有对应的位图附件；横轴 Kernel Length 取 1、3、5、7、9、11、13、15、17、19、21，纵轴 Success Rate 0–50，五条曲线对应上面五个防御。原文的具体数值只在曲线上。）

成功率起初持续上升，在核尺寸超过 $15 \times 15$ 之后趋于稳定。因此后续实验把核尺寸设为 $15 \times 15$。

我们还在图 5 中给出用不同核尺寸的 TI-FGSM 针对 Inc-v3 模型生成的对抗图像。由于核带来的平滑效应，可以看到核越大时对抗扰动越平滑。

图 5 由 PDF 第 7 页的 16 张嵌入位图构成：2 张示例图（一张桥梁场景、一张巴黎圣母院）各对应 8 个核长（1、3、5、7、9、11、13、15），在 PDF 里排成 8 列 × 2 行。归档只保留了单个位图，行列位置已丢失，须回 PDF 第 7 页对照。

![图 5 分格 1](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-01.png)
![图 5 分格 2](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-02.png)
![图 5 分格 3](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-03.png)
![图 5 分格 4](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-04.png)
![图 5 分格 5](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-05.png)
![图 5 分格 6](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-06.png)
![图 5 分格 7](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-07.png)
![图 5 分格 8](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-08.png)
![图 5 分格 9](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-09.png)
![图 5 分格 10](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-10.png)
![图 5 分格 11](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-11.png)
![图 5 分格 12](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-12.png)
![图 5 分格 13](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-13.png)
![图 5 分格 14](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-14.png)
![图 5 分格 15](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-15.png)
![图 5 分格 16](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-07-image-16.png)

**图 5.** 用不同核尺寸的 TI-FGSM 针对 Inc-v3 生成的对抗样本。

## 4.5 单模型攻击

本节比较基于平移不变性的攻击与基线攻击的黑盒成功率。我们先分别用 FGSM、MI-FGSM、DIM 以及它们与平移不变攻击方法结合后的扩展版本 TI-FGSM、TI-MI-FGSM、TI-DIM，针对 Inc-v3、Inc-v4、IncRes-v2 与 Res-v2-152 做对抗攻击。这组实验采用 $15 \times 15$ 高斯核。然后我们仅依靠迁移性，用生成的对抗样本攻击我们所考虑的那八个防御模型。表 2 报告 FGSM 与 TI-FGSM 的黑盒成功率，表 3 对应 MI-FGSM 与 TI-MI-FGSM，表 4 对应 DIM 与 TI-DIM。

从这些表中可以观察到：无论用哪种攻击算法、无论被攻击的白盒模型是哪个，使用所提方法后对防御的成功率都大幅提升。总体而言，基于平移不变性的攻击一致地比基线攻击高出 5%～30%。特别地，当用 TI-DIM（我们的方法与 DIM 的组合）攻击 IncRes-v2 模型时，所得的对抗样本对防御的成功率约为 60%（见表 4）。这说明当前防御对黑盒攻击是脆弱的，也验证了所提方法的有效性。虽然我们只把攻击方法的结果与基线方法在防御模型上做比较，但我们的攻击在白盒设定下、以及针对正常训练模型的黑盒设定下，仍保持与基线攻击相同的成功率——这些结果将在附录中给出。

我们在图 1 中给出用 FGSM 与 TI-FGSM 针对 Inc-v3 模型生成的两张对抗图像。可以看到，TI-FGSM 先把梯度与核 $W$ 卷积、再作用于原始图像，由此生成的对抗扰动比 FGSM 生成的平滑得多。这种平滑效应在其他基于平移不变性的攻击中同样存在。

**表 2.** 黑盒攻击对八个防御的成功率（%）。对抗样本分别针对 Inc-v3、Inc-v4、IncRes-v2 与 Res-v2-152 构造，方法为 FGSM 与 TI-FGSM。

| 代理 | 攻击 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens | HGD | R&P | JPEG | TVM | NIPS-r3 |
|---|---|---|---|---|---|---|---|---|---|
| Inc-v3 | FGSM | 15.6 | 14.7 | 7.0 | 2.1 | 6.5 | 19.9 | 18.8 | 9.8 |
| Inc-v3 | **TI-FGSM** | **28.2** | **28.9** | **22.3** | **18.4** | **19.8** | **25.5** | **30.7** | **24.5** |
| Inc-v4 | FGSM | 16.2 | 16.1 | 9.0 | 2.6 | 7.9 | 21.8 | 19.9 | 11.5 |
| Inc-v4 | **TI-FGSM** | **28.2** | **28.3** | **21.4** | **18.1** | **21.6** | **27.9** | **31.8** | **24.6** |
| IncRes-v2 | FGSM | 18.0 | 17.2 | 10.2 | 3.9 | 9.9 | 24.7 | 23.4 | 13.3 |
| IncRes-v2 | **TI-FGSM** | **32.8** | **33.6** | **28.1** | **25.4** | **28.1** | **32.4** | **38.5** | **31.4** |
| Res-v2-152 | FGSM | 20.2 | 17.7 | 9.9 | 3.6 | 8.6 | 24.0 | 22.0 | 12.5 |
| Res-v2-152 | **TI-FGSM** | **34.6** | **34.5** | **27.8** | **24.4** | **27.4** | **32.7** | **38.1** | **30.1** |

**表 3.** 黑盒攻击对八个防御的成功率（%）。对抗样本分别针对 Inc-v3、Inc-v4、IncRes-v2 与 Res-v2-152 构造，方法为 MI-FGSM 与 TI-MI-FGSM。

| 代理 | 攻击 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens | HGD | R&P | JPEG | TVM | NIPS-r3 |
|---|---|---|---|---|---|---|---|---|---|
| Inc-v3 | MI-FGSM | 20.5 | 17.4 | 9.5 | 6.9 | 8.7 | 20.3 | 19.4 | 12.9 |
| Inc-v3 | **TI-MI-FGSM** | **35.8** | **35.1** | **25.8** | **25.7** | **23.9** | **28.2** | **34.9** | **26.7** |
| Inc-v4 | MI-FGSM | 22.1 | 20.1 | 12.1 | 9.6 | 12.1 | 26.0 | 24.8 | 15.6 |
| Inc-v4 | **TI-MI-FGSM** | **36.7** | **39.2** | **28.7** | **27.8** | **28.0** | **31.6** | **38.4** | **29.5** |
| IncRes-v2 | MI-FGSM | 31.3 | 27.2 | 19.7 | 19.6 | 18.6 | 31.6 | 34.4 | 22.7 |
| IncRes-v2 | **TI-MI-FGSM** | **50.7** | **51.7** | **49.3** | **45.1** | **45.2** | **45.9** | **55.4** | **46.2** |
| Res-v2-152 | MI-FGSM | 25.1 | 23.7 | 13.3 | 15.1 | 14.6 | 31.2 | 24.5 | 18.0 |
| Res-v2-152 | **TI-MI-FGSM** | **39.9** | **37.7** | **32.8** | **31.8** | **31.1** | **38.3** | **41.2** | **34.4** |

**表 4.** 黑盒攻击对八个防御的成功率（%）。对抗样本分别针对 Inc-v3、Inc-v4、IncRes-v2 与 Res-v2-152 构造，方法为 DIM 与 TI-DIM。

| 代理 | 攻击 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens | HGD | R&P | JPEG | TVM | NIPS-r3 |
|---|---|---|---|---|---|---|---|---|---|
| Inc-v3 | DIM | 24.2 | 24.3 | 13.0 | 9.7 | 13.3 | 30.7 | 24.4 | 18.0 |
| Inc-v3 | **TI-DIM** | **46.9** | **47.1** | **37.4** | **38.3** | **36.8** | **37.0** | **44.2** | **41.4** |
| Inc-v4 | DIM | 28.3 | 27.5 | 15.6 | 14.6 | 17.2 | 38.6 | 29.1 | 14.1 |
| Inc-v4 | **TI-DIM** | **48.6** | **47.5** | **38.7** | **40.3** | **39.3** | **43.5** | **45.6** | **41.9** |
| IncRes-v2 | DIM | 41.2 | 40.0 | 27.9 | 32.4 | 30.2 | 47.2 | 41.7 | 37.6 |
| IncRes-v2 | **TI-DIM** | **61.3** | **60.1** | **59.5** | **58.7** | **61.4** | **55.7** | **66.2** | **61.5** |
| Res-v2-152 | DIM | 40.5 | 36.0 | 24.1 | 32.6 | 26.4 | 42.4 | 36.8 | 34.4 |
| Res-v2-152 | **TI-DIM** | **56.1** | **55.5** | **49.5** | **51.8** | **50.4** | **50.8** | **55.7** | **52.9** |

## 4.6 基于集成的攻击

本节进一步给出针对**模型集成**生成对抗样本时的结果。Liu 等人 [19] 已表明，同时攻击多个模型可以提升所生成对抗样本的迁移性。原因在于：如果一个样本对多个模型都保持对抗性，它就更可能迁移到另一个黑盒模型。

我们采用文献 [7] 提出的集成方法，即融合不同模型的 logit 激活。我们以相等的集成权重，分别用 FGSM、TI-FGSM、MI-FGSM、TI-MI-FGSM、DIM 与 TI-DIM 攻击由 Inc-v3、Inc-v4、IncRes-v2 与 Res-v2-152 构成的集成。基于平移不变性的攻击同样使用 $15 \times 15$ 高斯核。

表 5 给出黑盒攻击对八个防御的结果。所提方法在所有实验中都把成功率提升到基线攻击之上。需要指出：TI-DIM 生成的对抗样本仅依靠迁移性，就能以平均 82% 的成功率骗过最先进的防御；而这些对抗样本是针对**不知道防御策略**的正常训练模型生成的。本文的结果表明，当前防御远未达到真正的安全，无法部署到真实应用中。

**表 5.** 黑盒攻击对八个防御的成功率（%）。对抗样本针对 Inc-v3、Inc-v4、IncRes-v2 与 Res-v2-152 的集成构造，方法为 FGSM、TI-FGSM、MI-FGSM、TI-MI-FGSM、DIM 与 TI-DIM。

| 攻击 | Inc-v3ens3 | Inc-v3ens4 | IncRes-v2ens | HGD | R&P | JPEG | TVM | NIPS-r3 | 按行均值 |
|---|---|---|---|---|---|---|---|---|---|
| FGSM | 27.5 | 23.7 | 13.4 | 4.9 | 13.8 | 38.1 | 30.0 | 19.8 | 21.4 |
| TI-FGSM | 39.1 | 38.8 | 31.6 | 29.9 | 31.2 | 43.3 | 39.8 | 33.9 | 36.0 |
| MI-FGSM | 50.5 | 48.3 | 32.8 | 38.6 | 32.8 | 67.7 | 50.1 | 43.9 | 45.6 |
| TI-MI-FGSM | 76.4 | 74.4 | 69.6 | 73.3 | 68.3 | 77.2 | 72.1 | 71.4 | 72.8 |
| DIM | 66.0 | 63.3 | 45.9 | 57.7 | 51.7 | 82.5 | 64.1 | 63.7 | 61.9 |
| **TI-DIM** | **84.8** | **82.7** | **78.0** | **82.6** | **81.4** | **83.4** | **79.8** | **83.1** | **82.0** |

（译注：最后一列「按行均值」是译文加上的，原文表 5 没有这一列；它按八个防御求平均，用来核对正文与摘要里的「82%」——TI-DIM 的八格均值是 81.97。单代理设定下的对应数字见表 4：Inc-v3 代理 46.9、Inc-v4 代理 48.6、IncRes-v2 代理 61.3、Res-v2-152 代理 56.1（均为 Inc-v3ens3 列），四个代理里最高的单格是 IncRes-v2 代理对 TVM 的 66.2。所以「82%」只在四模型集成下成立。）
