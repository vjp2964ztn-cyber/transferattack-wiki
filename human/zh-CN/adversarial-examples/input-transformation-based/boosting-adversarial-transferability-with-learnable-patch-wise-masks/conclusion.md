# 6. 结论

[中文目录](index.md) · [原始 PDF 第 9 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=9)

在本文中，我们认为模型特定判别区域导致对源模型过拟合，从而降低对抗迁移性。随后，我们提出一种基于差分进化算法的学习策略来搜索补丁级掩码（LPM），该掩码用于在计算对抗扰动时剪除模型特定区域。LPM 作为一种预处理操作，可与现有的基于梯度的方法结合，有效提升这些方法的迁移攻击成功率。在集成攻击设定下，所提方法针对七种先进防御机制取得了 93.01% 的平均成功率，证明了我们方法的有效性。
