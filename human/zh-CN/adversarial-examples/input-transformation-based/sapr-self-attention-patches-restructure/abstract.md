# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/sapr-self-attention-patches-restructure/paper.pdf#page=1)

视觉 Transformer（ViT）在各类计算机视觉任务上展现出亮眼表现。然而，由 ViT 生成的对抗样本很难迁移到结构不同的其他网络。近期的攻击方法没有考虑 ViT 架构与自注意力机制的特殊性，导致 ViT 生成的对抗样本迁移性较差。我们通过重构输入的嵌入补丁（embedded patches）来攻击 ViT 中独有的自注意力机制。重构后的嵌入补丁让自注意力机制获得更多样的补丁连接，并帮助 ViT 把兴趣区保持在目标物体上。因此，我们提出一种针对 ViT 独有自注意力机制的攻击方法，称为自注意力补丁重构（Self-Attention Patches Restructure，SAPR）。本方法实现简单、效率高，可适用于任何基于自注意力的网络以及基于梯度迁移的攻击方法。我们在结构不同的黑盒模型上评测攻击迁移性。结果表明，我们的方法在白盒 ViT 上生成的对抗样本具有更高迁移性与更高图像质量。我们的研究推进了面向 ViT 的黑盒迁移攻击的发展，并证明了用白盒 ViT 攻击其他黑盒模型的可行性。
