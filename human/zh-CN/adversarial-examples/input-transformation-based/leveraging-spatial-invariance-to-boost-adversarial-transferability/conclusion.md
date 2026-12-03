# 5. 结论

[中文目录](index.md) · [原始 PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/paper.pdf#page=8)

我们发现，调整图像内容的位置能够激活 DNN 针对输入图像的多样行为模式，而忽视这些模式会限制对抗样本的可迁移性。为此，本文提出一种新的输入变换类攻击，称为空间不变性多样性（Spatial Invariance Diversity，SID）。该方法通过随机调整全局图像内容的位置并施加局部图像融合，在不同尺度与不同位置上激活 DNN 的多样行为模式，从而得到多样的对抗扰动。大量实验表明，SID 能有效提升对抗样本的可迁移性。从空间不变性的角度出发，SID 通过激活多样行为模式来提升对抗样本的可迁移性，为对抗攻击提供了新的思路。
