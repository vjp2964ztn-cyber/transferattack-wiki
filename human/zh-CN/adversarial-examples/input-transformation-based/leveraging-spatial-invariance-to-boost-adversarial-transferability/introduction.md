# 1. 引言

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/paper.pdf#page=1)

随着深度神经网络（DNN）[8, 11, 12, 30] 的持续发展，它们已被成功应用于图像分类 [11]、语义分割 [4, 37]、人脸识别 [25, 31] 等诸多领域，并表现出优异的性能。然而，DNN 内部庞大的参数量使其难以解释，从而带有黑箱性质。近期研究表明 [9, 26]，在合法输入上叠加不可察觉的扰动即可有效误导 DNN。对抗样本的出现，进一步加剧了人们对 DNN 可靠性的担忧。

![图 1(a) 原始图像](../../../../../wiki/adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/assets/page-01-image-01.png)
![图 1(b) 原始图像的热力图](../../../../../wiki/adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/assets/page-01-image-02.png)
![图 1(c) 缩放后的图像](../../../../../wiki/adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/assets/page-01-image-03.png)
![图 1(d) 缩放后图像的热力图](../../../../../wiki/adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/assets/page-01-image-04.png)

**图 1.** 原始图像与缩放后图像在 Inception-v3 模型上用 Grad-CAM 生成的热力图。

对抗攻击通常分为白盒攻击 [9, 13, 20] 与黑盒攻击 [1, 3]。在白盒攻击中，目标模型的架构与参数均可获取，因此攻击者可以轻易地对白盒目标模型发起攻击。但白盒攻击场景过于理想化，因为目标模型通常是不可获取的。相比之下，黑盒攻击更贴近现实：攻击者对目标模型一无所知。近来许多研究发现，通过白盒攻击生成的对抗样本具有可迁移性 [2, 32]，能够成功攻击架构与参数各不相同的其它模型。因此，完全可以用替代模型来实施黑盒攻击。于是，如何提升对抗样本的可迁移性成为一个重要问题。

近期许多研究探索了提升对抗可迁移性的不同途径，包括输入变换 [33, 43, 45]、模型集成 [18, 41]、梯度操纵 [6, 17, 32] 以及改进对抗损失函数 [42]。其中，输入变换方法展现出很大的潜力：在计算梯度之前对输入图像施加随机变换，这一做法能捕获更多样的梯度，显著增强对抗可迁移性。

DNN 具有空间不变性 [14]：无论图像中的物体位置如何变化，总能得到正确的分类结果。如图 1 所示，预训练模型的注意力热力图 [23] 始终聚焦在正确的区域，而目标模型即使面对尺寸被缩小、位置被随机挪动的图像，也依然能准确识别物体，表现出稳健的识别能力。这说明不同区域中都存在与相关类别相关联的权重。然而我们观察到，现有方法在计算对抗扰动时通常保持正确物体的位置不变，未能激活 DNN 在多个位置上的行为模式，导致扰动缺乏多样性。我们认为，正是这一疏漏限制了扰动的多样性，进而造成对抗可迁移性偏低。

受 DNN 空间不变性的启发，我们的目标是激活不同空间位置与不同尺度上的不同行为模式。为此，本文提出一种新的输入变换类攻击，称为空间不变性多样性（Spatial Invariance Diversity，SID）。具体而言，我们采用局部感受野内的空域–频域混合融合机制；融合后的图像随后被下采样到多个尺度，并通过填充把重采样后的图像放置在随机位置上，以构造用于计算梯度的变换图像。这一做法在保留图像整体内容的同时，把局部图像块与全局输入图像融合，从而激活更多行为模式。概括而言，本文的贡献如下：

- 我们设计了一种新的图像变换方法，它不再局限于图像内容的单一位置或单一数量。在保证全局语义的前提下，在多个尺度与多个位置上施加空域–频域自增强，生成更具多样性的图像。
- 我们提出 SID，利用 DNN 的空间不变性，在不同空间尺度与位置上激活 DNN 的不同行为模式，从而提升对抗样本的可迁移性。
- 在 ImageNet 数据集上进行的实验表明，与最先进的输入变换类攻击相比，SID 展现出更优的可迁移性。
