# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=1)

多模态大语言模型（MLLMs）已在各类视觉-语言任务上取得显著性能。近期进展使这些模型能够把多张图像作为输入处理。然而，多图 MLLM 的脆弱性仍未被探索。现有对抗攻击聚焦于单图设定，且常假设白盒威胁模型，这在许多真实场景中并不现实。本文提出 LAMP，一种面向多图 MLLM、学习通用对抗扰动（Universal Adversarial Perturbations, UAPs）的黑盒方法。LAMP 施加基于注意力的约束，阻止模型有效聚合跨图像信息。LAMP 还引入一种新颖的跨图传染约束（cross-image contagious constraint），迫使被扰动的 token 影响干净 token，从而在不需要修改全部输入的情况下扩散对抗效应。此外，索引注意力抑制损失（index-attention suppression loss）实现了鲁棒的位置无关攻击。实验结果表明，LAMP 优于 SOTA 基线，并在多个视觉-语言任务和模型上取得最高的攻击成功率。
