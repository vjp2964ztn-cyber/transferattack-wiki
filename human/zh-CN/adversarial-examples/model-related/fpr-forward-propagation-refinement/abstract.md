# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/paper.pdf#page=1)

视觉 Transformer（ViT）已广泛应用于各种计算机视觉与视觉-语言任务。为了洞察它们在实际场景中的鲁棒性，ViT 上的可迁移对抗样本得到了广泛研究。提升对抗迁移性的一种典型做法是精修代理模型。然而，已有的 ViT 工作把代理精修限定在反向传播上。本文转而关注前向传播精修（Forward Propagation Refinement, FPR），具体精修 ViT 的两个关键模块：注意力图与 token 嵌入。对于注意力图，我们提出注意力图多样化（Attention Map Diversification, AMD），它使一部分注意力图多样化，并在反向传播中隐式地施加有益的梯度消失。对于 token 嵌入，我们提出动量 token 嵌入（Momentum Token Embedding, MTE），它累积历史的 token 嵌入，以稳定 Attention 块与 MLP 块中的前向更新。我们在从 ViT 迁移到多种 CNN 与 ViT 的对抗样本上做了大量实验，结果表明 FPR 相比当前最好的（反向）代理精修方法平均最多高出 7.0%。我们还验证了它对常见防御的优越性以及与其他迁移方法的兼容性。代码与附录见 https://github.com/RYC-98/FPR 。

**关键词**：对抗迁移性 · 视觉 Transformer · 前向传播精修 · 注意力图 · token 嵌入

**译注**：摘要的「7.0% 平均」对应表 2 中 ViT-B 代理的 Average 列，而该列排除白盒结果，是 12 个黑盒目标的均值；正文把同一数值写成「六个 CNN 上的平均」，属口径不一致，详见第 4 章译注与速览。原文的「implicitly imposes beneficial gradient vanishing」指 AMD 通过 softmax 让注意力图元素趋于 0/1，从而使流经它的梯度隐式趋零，并非直接截断梯度。
