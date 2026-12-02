# 1. 引言

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=1)

已有研究表明，深度学习模型容易受到对抗样本影响（Goodfellow et al., 2014；Szegedy et al., 2014）。这类样本在正常输入上施加人眼难以察觉的扰动，使模型产生错误分类。对抗样本具有迁移性，即在当前模型上构造的样本也可能欺骗其他未知模型。对抗样本既能用于检验模型的鲁棒性（Arnab et al., 2018），也能通过对抗训练提升鲁棒性（Goodfellow et al., 2014）。因此，如何生成高迁移性的对抗样本是一项重要问题，并受到越来越多研究的关注（Liu et al., 2016；Dong et al., 2018；Xie et al., 2019；Dong et al., 2019；Wang et al., 2019）。

已有多种基于梯度的攻击用于生成对抗样本，包括单步攻击（Goodfellow et al., 2014）和迭代攻击（Kurakin et al., 2016；Dong et al., 2018）。在白盒设定下，可以利用当前模型的信息，现有攻击通常能取得很高的成功率。在黑盒设定下，成功率往往较低，尤其是面对采用对抗训练（Madry et al., 2018；Song et al., 2019）或输入修改（Liao et al., 2018；Xie et al., 2018）等防御机制的模型时。多数现有方法难以生成对这类防御模型有效的黑盒对抗样本。

本文将对抗样本的生成视为优化过程，提出两种提升迁移性的方法，即 Nesterov 迭代快速梯度符号法（NI-FGSM）与尺度不变攻击方法（SIM）。

- 在常规优化中，Nesterov 加速梯度（Nesterov, 1983）的表现优于普通动量（Sutskever et al., 2013）。受此启发，我们将它引入迭代梯度攻击，利用前瞻更新提升对抗样本的迁移性。我们预计，NI-FGSM 可以替换动量迭代梯度方法（Dong et al., 2018）中累积梯度的部分并改善其表现。
- 我们发现深度学习模型具有尺度不变性，并提出 SIM，在输入图像的尺度副本上优化对抗扰动。这可以减少对被攻击白盒模型的“过拟合”，使样本更容易迁移到其他黑盒模型。
- 将 NI-FGSM 和 SIM 与已有的梯度攻击方法结合，例如输入多样化方法（Xie et al., 2019），可以进一步提高对抗样本的攻击成功率。

在 ImageNet 数据集（Russakovsky et al., 2015）上的大量实验表明，对于常规训练和对抗训练模型，我们的方法都取得了比基线攻击更高的成功率。表现最好的方法 SI-NI-TI-DIM 将尺度不变 Nesterov 迭代 FGSM 与平移不变的输入多样化方法结合，在黑盒设定下对对抗训练模型的平均成功率达到 93.5%。我们还在当时最新的鲁棒防御方法上进行评估（Liao et al., 2018；Xie et al., 2018；Liu et al., 2019；Jia et al., 2019；Cohen et al., 2019）。结果表明，与当时先进的梯度攻击相比，我们的方法能够生成迁移性更强的对抗样本。
