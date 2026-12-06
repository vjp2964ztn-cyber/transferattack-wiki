# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/danaa-double-adversarial-neuron-attribution/paper.pdf#page=1)

**摘要。** 尽管深度神经网络在许多领域都取得了优异的成果，但它们容易受到攻击样本（attacking samples）的干扰，从而产生错误的判断。特征级攻击（feature-level attacks）是有效的攻击类型之一，它针对隐藏层中学习到的特征，以提高其跨不同模型的可迁移性。然而据观察，可迁移性在很大程度上受神经元重要性估计结果的影响。本文提出了一种双重对抗神经元归因（double adversarial neuron attribution）攻击方法，称为“DANAA”，以获得更准确的特征重要性估计。在我们的方法中，模型输出基于一条对抗性非线性路径被归因到中间层。其目标是衡量单个神经元的权重，并保留那些对可迁移性更为重要的特征。我们在基准数据集上进行了广泛的实验，以证明本方法达到了当前最优（state-of-the-art）的性能。我们的代码可在以下地址获取：https://github.com/Davidjinzb/DANAA。

**关键词：** 可迁移性 · 对抗攻击 · 基于归因的攻击
