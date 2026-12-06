# 5. 结论

[中文目录](index.md) · [原始 PDF 第 8 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/fia-feature-importance-aware-attack/paper.pdf#page=8)

本文中，我们提出特征重要性感知攻击（Feature Importance-aware Attack，FIA）来生成可迁移性高的对抗样本，其有效性已由我们详尽的实验证明。所提 FIA 通过跨多种分类模型的聚合梯度来探索特征重要性，并把这种可迁移信息引入对抗样本的搜索。由此，优化过程被引导去破坏主导模型决策的关键物体感知特征，从而获得显著的可迁移性。我们进行了大量实验，证明 FIA 相比当前先进方法具有优越性能，且本方法可作为评估各种模型鲁棒性的 benchmark。
