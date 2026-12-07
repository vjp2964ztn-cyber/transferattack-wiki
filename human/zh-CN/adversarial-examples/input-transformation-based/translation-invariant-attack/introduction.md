# 1 引言

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/paper.pdf#page=1)

尽管取得了巨大成功，深度神经网络已被证明对对抗样本高度脆弱 [3, 33, 10]。这类恶意生成的对抗样本只加入很小的扰动，就与正常样本难以区分，却能让深度模型作出荒谬的预测。对抗样本的存在——甚至存在于物理世界 [15, 8, 2]——已在安全敏感的应用中引起担忧，例如自动驾驶、医疗与金融。

图 1 由 PDF 第 1 页的 6 张嵌入位图拼成，从左到右依次为原始图像、FGSM 与 TI-FGSM；归档只保留了单个位图，拼版顺序须回 PDF 第 1 页对照。

![图 1 分格 1](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-01-image-01.png)
![图 1 分格 2](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-01-image-02.png)
![图 1 分格 3](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-01-image-03.png)
![图 1 分格 4](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-01-image-04.png)
![图 1 分格 5](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-01-image-05.png)
![图 1 分格 6](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-01-image-06.png)

**图 1.** 由快速梯度符号法（FGSM）[10] 与本文提出的平移不变 FGSM（TI-FGSM）针对 Inception v3 [32] 模型生成的对抗样本。

攻击深度神经网络已引起越来越多的关注，因为生成的对抗样本可以作为评估不同模型鲁棒性的重要替身 [5]，也可用于提升鲁棒性 [10, 20]。已有若干方法在已知某个模型梯度信息的前提下生成对抗样本，例如快速梯度符号法 [10]、基础迭代法 [15] 与 Carlini & Wagner 方法 [5]，这些被称为白盒攻击。此外，已有工作表明对抗样本具有跨模型迁移性 [19]，即针对一个模型构造的对抗样本能以较高概率骗过另一个模型。迁移性使黑盒攻击在真实应用中可行，并带来严重的安全问题。

对抗样本的威胁推动了对鲁棒模型或防御技术的广泛研究，包括用对抗样本训练 [10, 34, 20]、图像去噪／变换 [18, 37, 11]、有理论证明的防御 [26, 36] 以及其他方法 [24, 30, 28]。非认证类防御虽然展示了对常见攻击的鲁棒性，但它们是靠造成**梯度混淆**（obfuscated gradients）来做到的，而这类防御很容易被新的攻击绕过 [1]。

图 2 是 7 个模型的注意力图拼版（3 个正常训练模型 + 4 个防御模型），PDF 第 2 页把它拆成 16 张嵌入位图，归档后同样丢失了拼版顺序，须回 PDF 第 2 页对照。

![图 2 分格 1](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-01.png)
![图 2 分格 2](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-02.png)
![图 2 分格 3](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-03.png)
![图 2 分格 4](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-04.png)
![图 2 分格 5](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-05.png)
![图 2 分格 6](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-06.png)
![图 2 分格 7](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-07.png)
![图 2 分格 8](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-08.png)
![图 2 分格 9](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-09.png)
![图 2 分格 10](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-10.png)
![图 2 分格 11](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-11.png)
![图 2 分格 12](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-12.png)
![图 2 分格 13](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-13.png)
![图 2 分格 14](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-14.png)
![图 2 分格 15](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-15.png)
![图 2 分格 16](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/assets/page-02-image-16.png)

**图 2.** 与正常训练模型相比，防御模型的判别区域不同。我们用类激活映射 [39] 可视化三个正常训练模型——Inception v3 [32]、Inception ResNet v2 [31]、ResNet 152 [12]——与四个防御模型 [34, 18, 37, 11] 的注意力图。与正常训练模型相比，这些防御模型依赖不同的判别区域做预测，这会影响对抗样本的迁移性。

然而，其中一些防御 [34, 18, 37, 11] 声称对可迁移的对抗样本有抵抗力，使得黑盒攻击难以规避它们。

防御模型之所以能抵抗可迁移的对抗样本，很大程度上是因为一个现象：与正常训练模型相比，这些防御依赖**不同的判别区域**做预测。例如，我们在图 2 中给出若干正常训练模型与防御模型的注意力图，用来表示它们做预测所依据的判别区域。可以看到，正常训练模型的注意力图彼此相似，而防御模型诱导出不同的注意力图。文献 [35] 也报告了类似观察：防御模型在输入空间中的梯度与人眼感知相当一致，而正常训练模型的梯度显得非常嘈杂。防御的这一现象源于两点：要么是在不同数据分布下训练 [34]，要么是在分类之前对输入做了变换 [18, 37, 11]。对于基于迁移性的黑盒攻击 [10, 19, 7]，对抗样本通常只针对**单个输入**、面向一个白盒模型生成。于是生成的对抗样本与该白盒模型在给定输入点处的判别区域或梯度高度相关，难以迁移到那些依赖不同区域做预测的其他防御模型。因此，对抗样本对防御模型的迁移性被大幅削弱。

为缓解模型之间判别区域不同带来的影响、用可迁移的对抗样本规避防御，我们提出一种平移不变攻击方法。具体来说，我们为一个**图像集合**生成对抗样本，该集合由一张正常图像及其若干平移版本构成。我们期望所得的对抗样本对所攻击白盒模型的判别区域不那么敏感，从而有更高概率骗过另一个带防御机制的黑盒模型。然而，要生成这样的扰动，我们需要对集合中所有图像计算梯度，这会带来大得多的计算量。为提升攻击效率，我们进而说明：在一个温和的假设下，本方法可以通过**把未平移图像处的梯度与一个预先定义的核做卷积**来实现。把所提方法与任意基于梯度的攻击方法（例如快速梯度符号法 [10] 等）结合，我们就能以**相近的计算复杂度**得到迁移性更好的对抗样本。

在 ImageNet 数据集 [27] 上的大量实验表明，所提平移不变攻击方法能大幅提升黑盒攻击对防御模型的成功率。我们最好的攻击仅依靠迁移性，规避八个最先进的防御时平均成功率达到 82%，从而说明当前防御并不安全。
