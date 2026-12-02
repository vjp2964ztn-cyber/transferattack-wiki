# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=1)

在正常输入上施加人眼难以察觉的扰动，即可构造对抗样本，而深度学习模型容易受到这类样本的影响。在黑盒设定下，现有方法生成的对抗样本往往难以迁移到其他采用防御机制的模型。本文把对抗样本的生成视为优化过程，提出两种提升迁移性的方法，即 Nesterov 迭代快速梯度符号法（NI-FGSM）与尺度不变攻击方法（SIM）。

NI-FGSM 将 Nesterov 加速梯度引入迭代攻击，通过前瞻更新提升对抗样本的迁移性。SIM 基于我们对深度学习模型尺度不变性的观察，在输入图像的多个尺度副本上优化对抗扰动，以减少对被攻击白盒模型的“过拟合”，生成迁移性更强的对抗样本。NI-FGSM 和 SIM 可以自然结合，构成一种鲁棒的梯度攻击，以生成更易迁移到防御模型的对抗样本。在 ImageNet 数据集上的实验表明，相比当时先进的梯度攻击，我们的方法具有更强的迁移性，攻击成功率也更高。
