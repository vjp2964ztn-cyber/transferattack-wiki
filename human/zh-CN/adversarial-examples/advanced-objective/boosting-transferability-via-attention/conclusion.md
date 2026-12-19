# 6. 结论

[中文目录](index.md) · [查看原始 PDF（第 8 页）](../../../../../wiki/adversarial-examples/advanced-objective/papers/boosting-transferability-via-attention/paper.pdf#page=8)

本文提出一种注意力引导迁移攻击，用于在不获取目标模型任何反馈信息的情况下，针对黑盒 DNN 合成对抗样本。所提出策略利用源模型的注意力来正则化对抗样本的搜索方向，从而集中于破坏不同模型都依赖的关键特征，展现出显著的迁移性。我们进行了大量实验验证本方法的有效性，并确认其相对当前最先进基准的优越性。因此，本攻击能够更忠实地揭示深度模型的脆弱性，并可作为检验防御时的强基准。
