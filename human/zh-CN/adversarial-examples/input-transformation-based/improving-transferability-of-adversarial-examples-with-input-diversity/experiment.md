# 4. 实验

[中文目录](index.md) · [原始 PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-input-diversity/paper.pdf#page=4)

## 4.1. 实验设置

**数据集**。攻击那些本来就被分错的图像意义不大。因此我们从 ImageNet 验证集中随机选取 5000 张被我们测试的所有网络都正确分类的图像，构成测试集。所有图像事先统一缩放到 299×299×3。

**网络**。我们考虑四个正常训练的网络，即 Inception-v3（Inc-v3）[35]、Inception-v4（Inc-v4）[34]、ResNet-v2-152（Res-152）[13] 和 Inception-ResNet-v2（IncRes-v2）[34]；以及三个对抗训练的网络 [37]，即 ens3-adv-Inception-v3（Inc-v3<sub>ens3</sub>）、ens4-adv-Inception-v3（Inc-v3<sub>ens4</sub>）和 ens-adv-Inception-ResNet-v2（IncRes-v2<sub>ens</sub>）。所有网络均可公开获取，正常训练模型的代码在 https://github.com/tensorflow/models/tree/master/research/slim ，对抗训练模型的代码在 https://github.com/tensorflow/models/tree/master/research/adv_imagenet_models 。

**实现细节**。各攻击者的参数沿用 [16] 的默认设置：步长 *α* = 1，总迭代次数 *N* = min(ϵ + 4, 1.25ϵ)。我们把每个像素的最大扰动设为 ϵ = 15，这对人眼仍然不可察觉 [23]。动量项的衰减因子 *μ* 按 [9] 取 1。对随机变换函数 *T*(*X*; *p*)，概率 *p* 取 0.5，即攻击者对原始输入与变换输入给予同等关注。对变换操作 *T*(·)，输入 *X* 先被随机缩放到 *rnd*×*rnd*×3 的图像，其中 *rnd* ∈ [299, 330)，再以随机方式填充到 330×330×3。

## 4.2. 攻击单个网络

我们首先在单个网络上做对抗攻击。我们只在正常训练的网络构造对抗样本，然后在全部七个网络上测试。成功率见表 1，其中对角块表示白盒攻击，非对角块表示黑盒攻击。行是我们发起攻击的网络，列是我们测试的网络。

从表 1 一眼可以看出，M-DI2-FGSM 在所有黑盒模型上都以较大幅度优于其他所有基线攻击，同时在所有白盒模型上保持高成功率。例如，若在 IncRes-v2 上构造对抗样本，M-DI2-FGSM 在 Inc-v4（正常训练的黑盒模型）上的成功率为 67.4%，在 Inc-v3<sub>ens3</sub>（对抗训练的黑盒模型）上为 25.1%，而像 MI-FGSM 这样的强基线对应的成功率只有 45.9% 与 15.3%。这有力地说明了把输入多样性与动量结合起来对提升对抗样本迁移性的效果。

接着我们比较 I-FGSM 与 DI2-FGSM 的成功率，以单独考察多样化输入模式的作用。用输入多样性生成对抗样本后，DI2-FGSM 显著提升了 I-FGSM 在具挑战性的黑盒模型上的成功率，无论该模型是否经过对抗训练，同时保持白盒模型上的高成功率。例如，若在 Res-152 上构造对抗样本，DI2-FGSM 在 Res-152（白盒模型）上为 99.2%，在 Inc-v3（正常训练的黑盒模型）上为 53.8%，在 Inc-v3<sub>ens4</sub>（对抗训练的黑盒模型）上为 11.1%，而 I-FGSM 对应的成功率只有 99.1%、20.8% 与 4.6%。与 FGSM 相比，DI2-FGSM 在正常训练的黑盒模型上也取得高得多的成功率，在对抗训练的黑盒模型上则性能相当。此外，我们在图 3 中可视化了随机选取的 5 对生成对抗图像及其干净原图。这些可视化结果表明，所生成的对抗扰动是人眼不可察觉的。

需要指出的是，所提出的输入多样性并不只适用于快速梯度符号法。为说明其泛化性，我们也在 C&W 攻击 [4] 中加入了输入多样性。该实验在 1000 张被正确分类的图像上进行。C&W 的参数为：最大迭代次数 250，学习率 0.01，置信度 10。如表 2 所示，我们的方法 D-C&W 在黑盒模型上相对 C&W 取得了显著的性能提升。

**表 1**：攻击单个网络时在七个网络上的成功率。对角块为白盒攻击，非对角块为挑战性大得多的黑盒攻击。实验结果表明，所提出的输入多样性策略大幅提升了对生成的对抗样本的迁移性。

| 模型 | 攻击 | Inc-v3 | Inc-v4 | IncRes-v2 | Res-152 | Inc-v3<sub>ens3</sub> | Inc-v3<sub>ens4</sub> | IncRes-v2<sub>ens</sub> |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Inc-v3 | FGSM | 64.6% | 23.5% | 21.7% | 21.7% | 8.0% | 7.5% | 3.6% |
| Inc-v3 | I-FGSM | 99.9% | 14.8% | 11.6% | 8.9% | 3.3% | 2.9% | 1.5% |
| Inc-v3 | DI2-FGSM（本文） | 99.9% | 35.5% | 27.8% | 21.4% | 5.5% | 5.2% | 2.8% |
| Inc-v3 | MI-FGSM | 99.9% | 36.6% | 34.5% | 27.5% | 8.9% | 8.4% | 4.7% |
| Inc-v3 | M-DI2-FGSM（本文） | 99.9% | 63.9% | 59.4% | 47.9% | 14.3% | 14.0% | 7.0% |
| Inc-v4 | FGSM | 26.4% | 49.6% | 19.7% | 20.4% | 8.4% | 7.7% | 4.1% |
| Inc-v4 | I-FGSM | 22.0% | 99.9% | 13.2% | 10.9% | 3.2% | 3.0% | 1.7% |
| Inc-v4 | DI2-FGSM（本文） | 43.3% | 99.7% | 28.9% | 23.1% | 5.9% | 5.5% | 3.2% |
| Inc-v4 | MI-FGSM | 51.1% | 99.9% | 39.4% | 33.7% | 11.2% | 10.7% | 5.3% |
| Inc-v4 | M-DI2-FGSM（本文） | 72.4% | 99.5% | 62.2% | 52.1% | 17.6% | 15.6% | 8.8% |
| IncRes-v2 | FGSM | 24.3% | 19.3% | 39.6% | 19.4% | 8.5% | 7.3% | 4.8% |
| IncRes-v2 | I-FGSM | 22.2% | 17.7% | 97.9% | 12.6% | 4.6% | 3.7% | 2.5% |
| IncRes-v2 | DI2-FGSM（本文） | 46.5% | 40.5% | 95.8% | 28.6% | 8.2% | 6.6% | 4.8% |
| IncRes-v2 | MI-FGSM | 53.5% | 45.9% | 98.4% | 37.8% | 15.3% | 13.0% | 8.8% |
| IncRes-v2 | M-DI2-FGSM（本文） | 71.2% | 67.4% | 96.1% | 57.4% | 25.1% | 20.7% | 14.9% |
| Res-152 | FGSM | 34.4% | 28.5% | 27.1% | 75.2% | 12.4% | 11.0% | 6.0% |
| Res-152 | I-FGSM | 20.8% | 17.2% | 14.9% | 99.1% | 5.4% | 4.6% | 2.8% |
| Res-152 | DI2-FGSM（本文） | 53.8% | 49.0% | 44.8% | 99.2% | 13.0% | 11.1% | 6.9% |
| Res-152 | MI-FGSM | 50.1% | 44.1% | 42.2% | 99.0% | 18.2% | 15.2% | 9.0% |
| Res-152 | M-DI2-FGSM（本文） | 78.9% | 76.5% | 74.8% | 99.2% | 35.2% | 29.4% | 19.0% |

> 图 3（第 5 页）：随机选取的干净图像及其对应对抗样本的可视化。这些对抗样本均在 Inception-v3 上用我们提出的 DI2-FGSM 生成，每个像素的最大扰动 ϵ = 15。

**表 2**：用 C&W 攻击单个网络时在七个网络上的成功率。实验结果表明，所提出的输入多样性策略可以增强 C&W 攻击，生成迁移性更强的对抗样本。

| 模型 | 攻击 | Inc-v3 | Inc-v4 | IncRes-v2 | Res-152 | Inc-v3<sub>ens3</sub> | Inc-v3<sub>ens4</sub> | IncRes-v2<sub>ens</sub> |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Inc-v3 | C&W | 100.0% | 5.7% | 5.3% | 5.1% | 3.0% | 2.5% | 1.1% |
| Inc-v3 | D-C&W（本文） | 100.0% | 16.8% | 13.0% | 11.2% | 5.8% | 3.9% | 2.1% |
| Inc-v4 | C&W | 15.1% | 100.0% | 9.2% | 7.8% | 4.4% | 3.5% | 1.9% |
| Inc-v4 | D-C&W（本文） | 29.3% | 100.0% | 20.1% | 15.4% | 7.1% | 5.3% | 3.1% |
| IncRes-v2 | C&W | 15.8% | 11.2% | 99.9% | 8.6% | 6.3% | 3.6% | 3.4% |
| IncRes-v2 | D-C&W（本文） | 33.9% | 25.6% | 100.0% | 19.4% | 11.2% | 7.3% | 4.0% |
| Res-152 | C&W | 11.4% | 6.9% | 6.1% | 100.0% | 4.4% | 4.1% | 2.3% |
| Res-152 | D-C&W（本文） | 33.0% | 27.7% | 24.4% | 100.0% | 13.1% | 9.3% | 5.7% |

## 4.3. 攻击网络集成

尽管表 1 的结果表明动量与输入多样性可以显著提升对抗样本的迁移性，但在黑盒设定下攻击对抗训练的网络时，它们仍然相对较弱，例如在 IncRes-v2<sub>ens</sub> 上最高的黑盒成功率只有 19.0%。因此我们沿用 [21] 的策略，同时攻击多个网络，以进一步提升迁移性。这里我们使用全部七个网络：在六个网络的集成上生成对抗样本，然后在集成网络与留出网络上分别测试，分别使用 I-FGSM、DI2-FGSM、MI-FGSM 与 M-DI2-FGSM。FGSM 因在白盒模型上成功率太低而略去。所有集成模型赋予相同权重，即 *w*<sub>k</sub> = 1/6。

结果汇总于表 3：上半部分是集成网络上的成功率（白盒设定），下半部分是留出网络上的成功率（黑盒设定）。在具挑战性的黑盒设定下，我们观察到 M-DI2-FGSM 在所有网络上生成的对抗样本迁移性都优于其他方法。例如，以 Inc-v3<sub>ens3</sub> 作为留出模型时，M-DI2-FGSM 能以 44.6% 的成功率骗过 Inc-v3<sub>ens3</sub>，而 I-FGSM、DI2-FGSM 与 MI-FGSM 的成功率分别只有 12.9%、36.3% 与 22.8%。此外，与 MI-FGSM 相比，仅使用多样化输入模式（即 DI2-FGSM）在留出模型为对抗训练网络时能取得高得多的成功率，在留出模型为正常训练网络时则取得相当的成功率。

在白盒设定下，与 I-FGSM 和 MI-FGSM 相比，DI2-FGSM 与 M-DI2-FGSM 在集成模型上的成功率略低（但仍然很高）。原因是同时攻击多个网络比攻击单个模型难得多。不过，如果把变换概率 *p* 取更小的值、增大总迭代次数 *N* 或使用更小的步长 *α*，白盒成功率可以提升（见 §4.4）。

**表 3**：集成攻击的成功率。对抗样本在六个网络的集成上生成，并在集成网络（白盒设定）与留出网络（黑盒设定）上测试。符号“-”表示留出网络。可以看到，所提出的 M-DI2-FGSM 在所有黑盒模型上都显著优于其他所有攻击。

| 测试对象 | 攻击 | -Inc-v3 | -Inc-v4 | -IncRes-v2 | -Res-152 | -Inc-v3<sub>ens3</sub> | -Inc-v3<sub>ens4</sub> | -IncRes-v2<sub>ens</sub> |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 集成 | I-FGSM | 96.6% | 96.9% | 98.7% | 96.2% | 97.0% | 97.3% | 94.3% |
| 集成 | DI2-FGSM（本文） | 88.9% | 89.6% | 93.2% | 87.7% | 91.7% | 91.7% | 93.2% |
| 集成 | MI-FGSM | 96.9% | 96.9% | 98.8% | 96.8% | 96.8% | 97.0% | 94.6% |
| 集成 | M-DI2-FGSM（本文） | 90.1% | 91.1% | 94.0% | 89.3% | 92.8% | 92.7% | 94.9% |
| 留出 | I-FGSM | 43.7% | 36.4% | 33.3% | 25.4% | 12.9% | 15.1% | 8.8% |
| 留出 | DI2-FGSM（本文） | 69.9% | 67.9% | 64.1% | 51.7% | 36.3% | 35.0% | 30.4% |
| 留出 | MI-FGSM | 71.4% | 65.9% | 64.6% | 55.6% | 22.8% | 26.1% | 15.8% |
| 留出 | M-DI2-FGSM（本文） | 80.7% | 80.6% | 80.7% | 70.9% | 44.6% | 44.5% | 39.4% |

## 4.4. 消融实验

本节做一系列消融实验，研究不同参数的影响。这里只考虑攻击网络集成，因为它比攻击单个网络强得多，能更准确地评估网络鲁棒性。所有实验中每个像素的最大扰动 ϵ 均设为 15。

**变换概率 *p***。我们首先研究变换概率 *p* 对白盒与黑盒成功率的影响。设定步长 *α* = 1、总迭代次数 *N* = min(ϵ + 4, 1.25ϵ)，变换概率 *p* 在 0 到 1 之间变化。回顾图 2 的关系：若 *p* = 0，M-DI2-FGSM（或 DI2-FGSM）退化为 MI-FGSM（或 I-FGSM）。

图 4 给出了各网络上的成功率。我们观察到，随着 *p* 增大，DI2-FGSM 与 M-DI2-FGSM 都取得更高的黑盒成功率但更低的白盒成功率。此外，对所有攻击而言，若 *p* 较小（即只使用少量变换输入），黑盒成功率可以显著提升，而白盒成功率只小幅下降。这一现象揭示了把变换输入加入攻击过程的重要性。

> 图 4（第 6 页）：DI2-FGSM（a）与 M-DI2-FGSM（b）在不同变换概率 *p* 下的成功率。“Ensemble”（白盒设定）为虚线，“Hold-out”（黑盒设定）为实线。

图 4 的趋势也为实践中构造强对抗攻击提供了有用建议。例如，如果你知道黑盒模型是一个与任何现有网络都完全不同的新网络，可以取 *p* = 1 以达到最大迁移性；如果黑盒模型是新网络与现有网络的混合，可以取一个适中的 *p*，在预设的白盒成功率（例如白盒成功率必须大于等于 90%）下最大化黑盒成功率。

**总迭代次数 *N***。接着研究总迭代次数 *N* 对白盒与黑盒成功率的影响。设定变换概率 *p* = 0.5、步长 *α* = 1，总迭代次数 *N* 在 15 到 31 之间变化，结果绘于图 5。对 DI2-FGSM 而言，黑盒与白盒成功率都随 *N* 增大而持续上升。M-DI2-FGSM 也有类似趋势，但在对抗训练模型上的黑盒成功率例外，即做更多迭代并不能为对抗训练模型带来额外的迁移性。此外我们观察到，随着 *N* 增大，M-DI2-FGSM 与 DI2-FGSM 之间的成功率差距会缩小。

> 图 5（第 6 页）：DI2-FGSM（a）与 M-DI2-FGSM（b）在不同总迭代次数 *N* 下的成功率。“Ensemble”（白盒设定）为虚线，“Hold-out”（黑盒设定）为实线。

**步长 *α***。最后研究步长 *α* 对白盒与黑盒成功率的影响。设定变换概率 *p* = 0.5。为了让较小的步长 *α* 也能达到最大扰动 ϵ，我们把总迭代次数设为与步长成反比，即 *N* = ϵ/*α*。结果绘于图 6。我们观察到，若使用更小的步长，DI2-FGSM 与 M-DI2-FGSM 的白盒成功率都能提升。在黑盒设定下，DI2-FGSM 的成功率对步长不敏感，而 M-DI2-FGSM 的成功率仍能随步长减小而提升。

> 图 6（第 6 页）：DI2-FGSM（a）与 M-DI2-FGSM（b）在不同步长 *α* 下的成功率。“Ensemble”（白盒设定）为虚线，“Hold-out”（黑盒设定）为实线。

## 4.5. NIPS 2017 对抗竞赛

为在实践中验证所提出攻击方法的有效性，我们复现了 NIPS 2017 对抗竞赛 [18] 中的顶级防御提交与官方基线，用于测试迁移性。受资源限制，我们只考虑前 3 名防御提交，即 TsAIL [19]、iyswim [38] 和 Anil Thomas（代码见 https://github.com/anlthms/nips-2017/tree/master/mmd ），以及 3 个官方基线，即 Inc-v3<sub>adv</sub>、IncRes-v2<sub>ens</sub> 和 Inc-v3。

需要说明的是，第 1 名与第 3 名方案在防御时使用了与我们（随机缩放＋填充）明显不同的图像变换。例如，第 1 名方案 TsAIL 用一个图像去噪网络来移除对抗扰动；第 3 名方案 Anil Thomas 则在防御流程中串入一系列图像变换，如 JPEG 压缩、旋转、平移与缩放。测试集包含 5000 张图像，尺寸均为 299×299×3，其标签与 ImageNet 标签一致。

**生成对抗样本**。生成对抗样本时沿用 [18] 的流程：(1) 把数据集等分为 50 个批次；(2) 对每个批次，从集合 {4/255, 8/255, 12/255, 16/255} 中随机选取最大扰动 ϵ；(3) 在对应的 ϵ 约束下为每个批次生成对抗样本。

**攻击者设置**。攻击者设置沿用 [9]：攻击八个不同模型的集成，即 Inc-v3、Inc-v4、IncRes-v2、Res-152、Inc-v3<sub>ens3</sub>、Inc-v3<sub>ens4</sub>、IncRes-v2<sub>ens</sub> 和 Inc-v3<sub>adv</sub> [17]。集成权重设为前七个模型各 1/7.25、Inc-v3<sub>adv</sub> 为 0.25/7.25。总迭代次数 *N* = 10，衰减因子 *μ* = 1。这一 MI-FGSM 配置在 NIPS 2017 对抗攻击竞赛中获得了第 1 名。对 DI2-FGSM 与 M-DI2-FGSM，我们根据图 4 的趋势取 *p* = 0.4。

**结果**。结果汇总于表 4。我们还报告了 MI-FGSM 的官方成绩（记为 MI-FGSM*）作为参照，以验证我们的实现。MI-FGSM 与 MI-FGSM* 之间的性能差异源于攻击过程中引入的最大扰动幅值的随机性。与 MI-FGSM 相比，DI2-FGSM 在顶级防御方案上的成功率更高，而在基线模型上略低，因而这两种攻击方法的平均成功率相近。把多样化输入与动量项结合起来后，这一增强攻击 M-DI2-FGSM 取得 73.0% 的平均成功率，远优于其他方法。例如，NIPS 竞赛中的 top-1 攻击提交 MI-FGSM 平均成功率只有 66.4%。我们相信这种优越的迁移性在我们未评测的其他防御提交上也能观察到。

**表 4**：在 NIPS 2017 对抗竞赛 [18] 的顶级防御方案与官方基线上的成功率。`*` 表示竞赛中报告的官方成绩。所提出的 M-DI2-FGSM 达到 73.0% 的平均成功率，以较大幅度超出该竞赛 top-1 攻击提交 6.6%。

| 攻击 | TsAIL | iyswim | Anil Thomas | Inc-v3<sub>adv</sub> | IncRes-v2<sub>ens</sub> | Inc-v3 | 平均 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| I-FGSM | 14.0% | 35.6% | 30.9% | 98.2% | 96.4% | 99.0% | 62.4% |
| DI2-FGSM（本文） | 22.7% | 58.4% | 48.0% | 91.5% | 90.7% | 97.3% | 68.1% |
| MI-FGSM | 14.9% | 45.7% | 46.6% | 97.3% | 95.4% | 98.7% | 66.4% |
| MI-FGSM* | 13.6% | 43.2% | 43.9% | 94.4% | 93.0% | 97.3% | 64.2% |
| M-DI2-FGSM（本文） | 20.0% | 69.8% | 64.4% | 93.3% | 92.4% | 97.9% | 73.0% |

## 4.6. 讨论

我们简要讨论为什么所提出的多样化输入模式有助于生成迁移性更好的对抗样本。一个假设是：由于使用相同的训练数据集（如 ImageNet），不同网络的决策边界共享相似的内在结构。例如图 1 所示，面对对抗样本时不同网络会犯相似的错误。通过在每次攻击迭代中引入多样化模式，优化过程产生的对抗样本对小幅变换更鲁棒。这些对抗样本在网络决策边界的某个区域内是有害的，因而提高了骗过其他网络的机会，即它们比现有方法取得更好的黑盒成功率。今后我们计划从理论上或实证上验证这一假设。

## 原文图表

![page-05-image-01.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-input-diversity/assets/page-05-image-01.png)
![page-05-image-02.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-input-diversity/assets/page-05-image-02.png)
![page-05-image-03.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-input-diversity/assets/page-05-image-03.png)
![page-05-image-04.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-input-diversity/assets/page-05-image-04.png)
![page-05-image-05.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-input-diversity/assets/page-05-image-05.png)
![page-05-image-06.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-input-diversity/assets/page-05-image-06.png)
![page-05-image-07.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-input-diversity/assets/page-05-image-07.png)
![page-05-image-08.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-input-diversity/assets/page-05-image-08.png)
![page-05-image-09.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-input-diversity/assets/page-05-image-09.png)
![page-05-image-10.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-input-diversity/assets/page-05-image-10.png)
