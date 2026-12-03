# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/paper.pdf#page=1)

对抗样本对深度神经网络（DNN）构成严重威胁，而它在黑盒设定下的可迁移性催生了基于迁移的攻击，使攻击真实部署的 DNN 应用成为可能。其中，特征级攻击根据由变换图像计算出的特征重要性权重矩阵扰动中间层特征，已获得广泛关注。本文发现，现有特征级攻击主要操纵语义信息来推导权重矩阵。受若干工作的启发——这些工作发现 CNN 更关注高频成分（即抽象特征，如纹理、边缘等）——我们验证了在高频空间中对图像做变换同样能提升可迁移性。基于这一发现，我们提出一种平衡的方法，称为语义与抽象特征破坏（Semantic and Abstract FEatures disRuption，SAFER）。具体而言，SAFER 在计算权重矩阵时，对输入图像施加 BlockMix、对频谱施加 Self-Mix，以突出关键特征。借助这样的权重矩阵，攻击者可以同时破坏语义特征与抽象特征，从而提升可迁移性。在 ImageNet 数据集上的大量实验也验证了本方法在提升对抗迁移性方面的有效性。

**CCS 概念**：• 计算方法学 → 图像处理。

**关键词**：对抗攻击，对抗迁移性，黑盒攻击。
