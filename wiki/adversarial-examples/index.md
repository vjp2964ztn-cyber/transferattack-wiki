# 对抗样本

> 本层规则：[spec.md](spec.md)；未写明的条款继承上层。

这里关注对抗样本如何在不同模型间迁移，以及哪些实验能够解释这种迁移。 每篇论文按主要贡献归入一个类型。涉及多种技术时可从主方向进入论文，再沿章节的 related 找到其他证据。跨方向的评测口径、实现待核项和研究假设集中在领域的 thoughts。

## 目录

* [Advanced objective](advanced-objective/index.md) - 通过损失项、特征目标或扰动约束改变优化目标的研究。
* [Ensemble-based](ensemble-based/index.md) - 多个代理怎样选取与组合，以及组合在留出模型上的表现。
* [Generation-based](generation-based/index.md) - 独立生成器的训练设定、测试流程与测试时迁移。
* [Gradient-based](gradient-based/index.md) - 梯度如何估计、归一化并用于逐步更新，以及这些变化如何影响迁移。
* [Input transformation-based](input-transformation-based/index.md) - 优化中的输入变换、采样方式与变换条件下的迁移性证据。
* [Model-related](model-related/index.md) - 单个代理模型的架构、权重与输入处理如何影响跨模型比较。
* [跨方向思考](thoughts/index.md) - 跨方向的阅读笔记、研究假设、待核问题和评测资料。

## 条目

* [术语表](glossary.md) - 核对代理模型、受害模型、迁移率与常见方法缩写，统一平均值和百分比的报告口径。
