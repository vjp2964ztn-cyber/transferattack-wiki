# 5. 结论

[中文目录](index.md) · [原始 PDF 第 9 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/paper.pdf#page=9)

本文指出，当前的特征级攻击通常只关注破坏语义信息来计算特征重要性权重矩阵，往往忽略了与高频信息相关的抽象特征的扰动。已有研究表明，深度神经网络在很大程度上依赖高频成分进行准确识别。基于这一点，我们提出语义与抽象特征破坏（SAFER），目标是同时扰动抽象特征与语义特征，以获得更好的可迁移性。具体而言，本方法用 BlockMix 破坏语义内容，用频谱上的 Self-Mix 扰动抽象特征。实验结果表明，SAFER 生成的对抗样本具有更优的迁移性，优于基线方法。

*译注：原文结论最后一句在 PDF 第 9 页末栏被截断（抽取止于 "with superior"），本译文按语义补全为「更优的迁移性，优于基线方法」；完整原句需回看 PDF 第 9 页。*
