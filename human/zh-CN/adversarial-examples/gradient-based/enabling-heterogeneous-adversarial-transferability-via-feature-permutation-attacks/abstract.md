# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/gradient-based/papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=1)

黑盒设定下的对抗攻击实用性很强，其中基于迁移的攻击在生成对抗样本（adversarial examples，AEs）方面最为有效，这些样本能从代理模型迁移到未见过的目标模型。然而，当迁移跨越异质架构——例如卷积神经网络（CNN）、多层感知机（MLP）与视觉 Transformer（ViT）——时，其性能会因根本性的架构差异而显著下降。为此，我们提出**特征置换攻击**（Feature Permutation Attack，FPA），这是一种零 FLOP、无参数的方法，用于提升跨多种架构的对抗迁移性。FPA 引入一种新的特征置换（feature permutation，FP）操作，它在选定的特征图中重排像素值，以模拟长程依赖，从而有效地让 CNN 的行为更接近 ViT 与 MLP。这一操作提升了特征多样性，既改善了异质架构之间的迁移性，也改善了同质 CNN 内部的迁移性。在 14 个当前最优架构上的广泛评测显示，FPA 在攻击成功率上取得最大绝对增益：CNN 上 7.68%，ViT 上 14.57%，MLP 上 14.48%，超过了现有的黑盒攻击。此外，FPA 的泛化性很强，可以无缝集成到其他基于迁移的攻击中以进一步提升其性能。我们的结果确立了 FPA 作为一种稳健、高效、计算轻量的策略，用于提升跨异质架构的对抗迁移性。

**关键词**：对抗机器学习 · 对抗样本 · 黑盒攻击 · 异质对抗迁移性

**译注**：摘要中的三个增益是「各类架构上的最大值」而非均值。7.68% 取自 PNASNet（FPA-N 39.74% 对 LinBP 32.06%），14.57% 取自 Swin-B（25.80% 对 LinBP 11.23%），这两个可复算；14.48% 复算不出自 Res-MLP——Res-MLP 上 FPA-N 为 31.43%，对最强的基线 SGM（15.48%）是 15.95%，对 LinBP（14.85%）是 16.58%，而 14.48% 恰好等于 Mixer-B 的 30.16% 减 DIM 的 15.68%。详见[实验章](experiment.md)译注。
