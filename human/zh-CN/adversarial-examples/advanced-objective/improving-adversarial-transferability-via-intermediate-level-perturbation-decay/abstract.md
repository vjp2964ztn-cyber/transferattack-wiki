# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=1)

中间层攻击试图沿对抗方向大幅扰动特征表示，在生成可迁移对抗样本方面已展现出良好性能。现有这一类方法通常被构造为两个分离的阶段：先确定一个方向引导，再放大中间层扰动在该方向引导上的标量投影。由此得到的扰动在特征空间中不可避免地会偏离该引导，而本文揭示，这种偏离可能导致攻击性能次优。为解决这一问题，我们提出一种在单阶段优化中生成对抗样本的新型中间层方法。具体而言，所提方法称为中间层扰动衰减（intermediate-level perturbation decay，ILPD），它同时鼓励中间层扰动处于有效的对抗方向上，并具有较大的幅值。深入讨论验证了该方法的有效性。实验结果表明，在攻击 ImageNet 上的各种受害模型时，它平均高出当前最优方法 +10.07%，在 CIFAR-10 上平均高出 +3.88%。代码见 https://github.com/qizhangli/ILPD-attack 。
