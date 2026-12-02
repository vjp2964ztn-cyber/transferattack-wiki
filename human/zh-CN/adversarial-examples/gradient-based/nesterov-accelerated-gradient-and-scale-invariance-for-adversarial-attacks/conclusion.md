# 5. 结论与未来工作

[中文目录](index.md) · [原始 PDF 第 9 页](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=9)

本文提出 Nesterov 迭代快速梯度符号法（NI-FGSM）与尺度不变攻击方法（SIM），以提升对抗样本的迁移性。NI-FGSM 将 Nesterov 加速梯度引入梯度攻击，SIM 利用模型的尺度不变性实现模型增强。二者可以结合为一种鲁棒的攻击 SI-NI-FGSM。进一步将 SI-NI-FGSM 与基线攻击结合，还可以提高对抗样本的迁移性。大量实验表明，我们的方法对对抗训练模型的攻击成功率更高，也能攻破其他较强的防御机制。

NI-FGSM 表明，其他带动量的优化方法（例如 Adam）也可能用于构造更强的攻击。未来我们将研究如何把这些优化方法引入基于梯度的迭代攻击。本文还观察到深度神经网络的尺度不变性，并利用它设计 SIM 来提高攻击的迁移性。其成因仍有待研究。一种可能的解释是各卷积层中的批归一化缓解了尺度变化的影响。我们将在未来工作中进一步探究这一现象的成因。
