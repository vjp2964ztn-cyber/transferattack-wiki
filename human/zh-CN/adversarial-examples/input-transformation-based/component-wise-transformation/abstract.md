# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/component-wise-transformation/paper.pdf#page=1)

深度神经网络（DNN）极易受到对抗样本的影响，这在安全敏感的应用中构成了重大挑战。在各种对抗攻击策略中，基于输入变换的攻击在提升对抗迁移性方面已经展现出显著的效果。然而，现有方法虽然在同一架构内取得了可观的成果，在不同架构之间仍然表现不佳。这一局限的来源是：同一架构的模型可能关注物体的不同区域，而跨架构时这种差异更为明显。遗憾的是，现有方法未能有效地引导模型去关注这些多样的区域。

为解决这一问题，本文提出一种新的基于输入变换的攻击方法，称为分块变换（Component-Wise Transformation, CWT）。CWT 对单个图像块施加插值与选择性旋转，确保每一张变换后的图像都突出不同的目标区域，从而提升对抗样本的迁移性。在标准 ImageNet 数据集上的大量实验表明，CWT 在 CNN 与 Transformer 两类模型上的攻击成功率与稳定性均持续优于当前最先进的方法。
