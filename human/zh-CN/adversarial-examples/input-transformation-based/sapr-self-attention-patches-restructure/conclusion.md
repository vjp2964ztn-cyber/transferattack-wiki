# 5 结论

[中文目录](index.md) · [原始 PDF 第 6 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/sapr-self-attention-patches-restructure/paper.pdf#page=6)

我们的工作聚焦于 ViT 生成的对抗样本在结构不同黑盒模型上的迁移性。我们通过重构输入的嵌入补丁来攻击 ViT 独有的自注意力机制。重构后的嵌入补丁让自注意力机制获得更多样的补丁连接，并帮助 ViT 把兴趣区保持在目标物体上。我们还提出一种针对 ViT 独有自注意力机制的攻击方法，称为自注意力补丁重构（Self-Attention Patch Restructuring，SAPR）。大量实验表明，我们的 SAPR 方法能有效提升 ViT 生成对抗样本的迁移性与图像质量。我们的方法提升了 ViT 生成的对抗样本在结构不同黑盒模型上的迁移性。本方法实现简单但效率高，适用于任何基于自注意力的网络。我们使利用白盒 ViT 模型攻击未知结构的黑盒模型成为可能，并证明了这种威胁在 ViT 中出现的可能性。从长远看，我们的工作将支持进一步研究构建更鲁棒的深度学习模型来防御我们所提出的攻击，从而消除短期风险。
