# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/ensemble-based/papers/svre/paper.pdf#page=1)

黑盒对抗攻击因其在深度学习安全领域的实际应用而受到广泛关注。同时它又非常困难，因为攻击者无法访问目标模型的网络结构或内部权重。基于「如果一个样本对多个模型仍是对抗样本，那么它更可能把攻击能力迁移到其他模型」这一假设，基于集成的对抗攻击方法高效且被广泛用于黑盒攻击。然而，集成攻击的方式鲜有研究，现有集成攻击只是把所有模型的输出均匀地融合。本文将迭代式集成攻击视为一个随机梯度下降优化过程，其中不同模型上的梯度方差可能导致较差的局部最优。为此，我们提出一种新的攻击方法，称为随机方差缩减集成（stochastic variance reduced ensemble，SVRE）攻击，它能降低集成模型的梯度方差，充分发挥集成攻击的潜力。在标准 ImageNet 数据集上的实证结果表明，所提方法能提升对抗迁移性，并显著优于现有集成攻击。代码见 https://github.com/JHL-HUST/SVRE 。

**译注**：摘要写「standard ImageNet dataset」，§4.1 实际使用的是 1000 张 ImageNet-compatible 图像；「significantly」没有统计检验支撑——只有 SVRE 做了 5 个随机种子平均且未报标准差，Ens 列为单次结果。
