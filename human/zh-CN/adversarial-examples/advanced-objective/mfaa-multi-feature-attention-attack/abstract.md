# 摘要

[中文目录](index.md) · [查看原始 PDF（第 1 页）](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/paper.pdf#page=1)

对抗样本因具备迁移性，对深度神经网络构成了严重威胁。现有的基于迁移的攻击，往往试图通过破坏模型的本征特征来提升对抗样本的迁移性。然而，以往工作通常采用单维度的或相加式的重要性估计，无法准确表征特征。本文提出**多特征注意力攻击**（Multi-Feature Attention Attack, MFAA），它融合多层特征表示来破坏与类别相关的特征，从而提升对抗样本的迁移性。

首先，MFAA 引入**层聚合梯度**（layer-aggregation gradient, LAG）来获得导引图（guidance map），导引图反映多个尺度上特征的重要性。其次，基于导引图生成**集成注意力**（ensemble attention, EA），在保留物体特有特征的同时抵消模型特有特征。第三，对 EA 迭代地施加扰动，以获得高迁移性的对抗样本。

在标准 ImageNet 数据集上的实验表明，MFAA 生成的对抗样本能有效攻击不同网络。与当前最先进的迁移攻击相比，在单模型攻击下，本方法将带防御黑盒模型的平均攻击成功率从 88.5% 提升到 94.1%；在集成攻击下，从 86.6% 提升到 95.1%。代码见 github.com/KWPCCC/MFAA。

**索引词**：对抗样本、神经网络、计算机视觉、AI 安全。

*译注：摘要的集成基线 86.6% 与正文 Table IV 的 89.6% 不一致，详见速览「待核」。*
