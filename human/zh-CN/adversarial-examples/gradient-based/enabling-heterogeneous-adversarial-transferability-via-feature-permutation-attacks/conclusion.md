# 5 结论

[中文目录](index.md) · [原始 PDF 第 10 页](../../../../../wiki/adversarial-examples/gradient-based/papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=10)

本文应对的是代理模型与目标模型架构异质时对抗迁移性这一关键挑战。为此我们提出特征置换攻击（Feature Permutation Attack，FPA）——一个简单、高效且效果显著的方案。FPA 通过有策略地置换选定特征图中的像素值来强化长程特征依赖，且完全不引入额外参数或 FLOP。

FPA 从两个关键途径提升对抗迁移性：（1）通过增加特征多样性，提升跨基于 CNN 的目标模型的迁移性；（2）通过模拟 ViT 与 MLP 的全局特征建模行为，促进从 CNN 到这些架构的迁移。大量实验确认了 FPA 的有效性，展示了在攻击当前最优的深度神经网络与稳健防御机制时攻击成功率的大幅提升。

凭借其资源高效、架构无关与即插即用的设计，FPA 是对现有基于迁移攻击策略的多面增强，为未来的对抗研究提供了一个有前景的方向。

**译注**：结论中的「稳健防御机制」在全文没有对应实验。归档 PDF 里 `defense` 一词只出现两处：本段这一句，以及参考文献 [6]（TIM）标题中的「Evading defenses」。§4 的 14 个目标模型全是常规训练的分类器，没有对抗训练模型，也没有任何防御方法。因此这一句只能读作展望，不能作为「对防御有效」的证据。
