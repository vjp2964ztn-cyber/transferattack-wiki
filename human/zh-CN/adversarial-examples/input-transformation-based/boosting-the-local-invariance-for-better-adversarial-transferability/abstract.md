# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/paper.pdf#page=1)

摘要——基于迁移的攻击通过在代理模型上生成对抗样本、直接攻击受害模型，对真实世界应用构成了重大威胁。尽管已有大量方法被提出以增强对抗迁移性，但现有工作往往忽视了对抗扰动与输入图像之间的内在关系。在本工作中，我们发现：对于给定的干净图像与模型，对抗扰动往往表现出较差的平移不变性，这归因于局部不变性。通过实证分析，我们证明了对抗扰动相对于输入图像的局部不变性与其跨模型迁移性之间存在正相关关系。基于这一发现，我们提出了一种通用的对抗迁移性增强技术，称为 LI-Boost（局部不变性增强方法，Local Invariance Boosting approach）。在标准 ImageNet 数据集上的大量实验表明，LI-Boost 显著增强了五类基于迁移的攻击，即基于梯度的攻击、基于输入变换的攻击、模型相关攻击、高级目标函数攻击与集成攻击。这些提升不仅体现在传统 CNN、ViT 与防御机制上，也体现在真实世界的商用视觉 API 系统与视觉-语言模型上。我们的方法为未来提升跨模型对抗迁移性的研究提供了一个有前景的方向。我们的代码可在 https://github.com/Trustworthy-AI-Group/TransferAttack 获取。

索引词——对抗样本，对抗攻击，对抗迁移性，跨架构攻击。
