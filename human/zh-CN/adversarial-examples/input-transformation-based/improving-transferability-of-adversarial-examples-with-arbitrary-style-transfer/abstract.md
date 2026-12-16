# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=1)

深度神经网络容易受到对抗样本的攻击：在干净输入上施加人眼不可察觉的扰动即可构造对抗样本。尽管许多攻击方法在白盒设置下能达到很高的成功率，它们在黑盒设置下的迁移性却很弱。近年来，已有多种方法被提出以提升对抗迁移性，其中输入变换是最有效的一类。在本工作中，我们注意到现有基于输入变换的方法主要采用同一域内的变换数据做增广。受领域泛化（domain generalization）启发，我们希望利用来自不同域的数据增广来进一步提升迁移性。具体而言，一个风格迁移网络能够改变图像低层视觉特征的分布，同时为人类保留语义内容。因此，我们提出一种新的攻击方法，称为风格迁移方法（Style Transfer Method，STM）：它利用一个提出的任意风格迁移网络把图像变换到不同的域。为避免风格化图像对分类网络造成语义信息不一致，我们细调风格迁移网络，并把加了随机噪声的生成图像与原始图像混合，以维持语义一致性并提升输入多样性。在 ImageNet-compatible 数据集上的大量实验表明，与我们对比的当前最优输入变换类攻击相比，所提方法在正常训练模型与对抗训练模型上都能显著提升对抗迁移性。代码见 https://github.com/Zhijin-Ge/STM 。
