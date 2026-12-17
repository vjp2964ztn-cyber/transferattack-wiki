# 6. 结论

[中文目录](index.md) · [原始 PDF 第 9 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=9)

本文回顾了一些中间层攻击，并指出：受限于两阶段训练方案，所得的中间层扰动会偏离方向引导，而这种偏离会严重损害所生成对抗样本的攻击性能。为克服这一局限，我们开发了一种在单阶段优化中执行攻击的方法，保证所得的中间层扰动相对方向引导具有更大的幅值，并恰好沿着能有效提高模型预测损失的方向。所开发的方法在计算梯度时采用中间层扰动衰减。在 ImageNet 与 CIFAR-10 上的大量实验结果表明，我们的方法在攻击各种受害模型（包括卷积模型、多层感知机模型、vision transformer 与鲁棒模型）时均以较大优势优于当前最优方法。此外，我们还表明该方法可以方便地与先前方法组合，以生成迁移性更强的对抗样本。
