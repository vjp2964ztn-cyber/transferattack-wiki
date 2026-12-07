# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/augmentation-in-hypothesis-space/paper.pdf#page=1)

对抗样本能用细微扰动误导深度神经网络，使其给出错误预测。值得注意的是，针对某一个模型构造的对抗样本也能骗过其他模型，这一现象被称为对抗样本的迁移性。为了提升迁移性，已有研究设计了越来越复杂的机制，但取得的提升相对有限，且往往难以适配其他模态，进一步限制了这些方法的可扩展性。在本工作中，我们观察到模型的泛化性与对抗样本的迁移性之间存在一种镜像关系。受此观察启发，我们提出一种基于增广的攻击，称为 OPS（Operator-Perturbation-based Stochastic optimization，算子—扰动随机优化）：它用输入变换算子与随机扰动构造一个随机优化问题，并求解该问题以生成迁移性更好的对抗样本。在图像与 3D 点云上的大量实验表明，OPS 在性能与开销两方面都显著优于现有的最先进方法，体现了该方法的普适性与优越性。代码见 https://github.com/the-full/OPS 。
