# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=1)

可迁移对抗攻击因其对真实应用的现实威胁而受到越来越多的关注。尤其是，特征级对抗攻击是近期的一个分支，它通过破坏中间层特征来提升迁移性。现有方法通常会为特征生成一张导引图（guidance map），其中每个值表示对应特征元素的重要性，随后采用迭代算法据此破坏特征。然而，现有方法中的导引图是固定的，随着迭代过程中图像的变化，它无法持续反映网络的行为。本文提出一种新方法，称为特征动量对抗攻击（Feature-Momentum Adversarial Attack，FMAA），以进一步提升迁移性。我们方法的核心思想是：在每次迭代中利用动量动态地估计导引图，从而有效地破坏类别相关特征。大量实验表明，我们的方法在不同目标模型上显著优于其他当前最优方法。
