# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/paper.pdf#page=1)

以不可察觉的扰动构造出的对抗样本，揭示了深度神经网络（DNN）一处严重的脆弱性。更要紧的是，对抗样本的可迁移性使攻击者无需掌握目标模型的任何信息，就能诱使模型给出不合理的预测。DNN 具有空间不变性，即物体的位置不影响分类结果。然而，现有的输入变换类对抗攻击只关注单一位置上的行为模式，未能充分利用 DNN 在多个位置上表现出的空间不变性，从而限制了对抗样本的可迁移性。为此，本文提出一种基于多尺度、多位置输入变换的攻击方法，称为空间不变性多样性（Spatial Invariance Diversity，SID）。具体而言，SID 先在局部感受野内施加空域–频域混合融合机制，随后通过多尺度空间下采样与随机变换引入位置扰动，由此构造出一组输入，激活 DNN 多样的行为模式，得到有效的对抗扰动。在 ImageNet 数据集上的大量实验表明，SID 的可迁移性优于当前最先进的输入变换类攻击。此外，SID 可以灵活地与其它输入变换类或梯度类攻击结合，进一步提升对抗样本的可迁移性。代码见 <https://github.com/TheMoss7/SID>。
