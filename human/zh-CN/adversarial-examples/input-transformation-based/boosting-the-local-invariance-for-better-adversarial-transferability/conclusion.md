# VI. 结论

[中文目录](index.md) · [原始 PDF 第 12 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/paper.pdf#page=12)

本研究引入对抗扰动的局部不变性，并通过实验证明：对抗扰动在代理模型上的局部不变性，与其在不同受害模型之间的迁移性呈正相关。基于这一发现，我们提出 LI-Boost，一种旨在增强对抗扰动在单一模型上的局部不变性、以获得更好对抗迁移性的新方法。通过在 ImageNet 数据集上开展的大量实验，我们在多种基于迁移的攻击上验证了 LI-Boost 的有效性，涵盖 CNN、ViT、防御机制、商业视觉 API 系统与视觉语言模型。我们的发现不仅凸显了所提方法的有效性，也为推进对抗攻击的潜在途径提供了有价值的见解。LI-Boost 的一个局限是采样 N 个扰动所带来的计算开销。未来工作将探索超参数的自适应机制，并在 AI 安全中扩展局部不变性原则。

> 译注：本 PDF 在结论之后直接进入参考文献，未设独立的致谢（Acknowledgment）章节，也未出现基金资助说明、基金编号或项目名；第 1 页仅有作者单位与通信作者脚注。因此译本不设「致谢」页，也不代拟致谢内容。
