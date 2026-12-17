# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=1)

我们提出一个三阶段流程：重缩放多样性输入（resized-diverse-inputs, RDIM）、多样性集成（diversity-ensemble, DEM）与区域拟合（region fitting），三者协同生成可迁移的对抗样本。我们首先探讨现有攻击方法之间的内部关系，并提出能够利用该关系的 RDIM。随后我们提出 DEM——RDIM 的多尺度版本——来生成多尺度梯度。在前两步之后，我们在迭代过程中把值拟合（value fitting）转变为区域拟合（region fitting）。RDIM 与区域拟合不需要额外的运行时间，且这三个步骤可以很好地集成到其他攻击中。我们的最佳攻击平均骗过六个黑盒防御，成功率达 93%，高于最先进的基于梯度的攻击。此外，我们重新审视现有攻击，而不是简单地在旧方法上堆叠新方法以换取更好的性能。期望我们的发现能成为探索攻击方法之间内部关系的起点。代码见 https://github.com/278287847/DEM 。

**关键词：** 对抗样本，内部关系，区域拟合，重缩放多样性输入，多样性集成
