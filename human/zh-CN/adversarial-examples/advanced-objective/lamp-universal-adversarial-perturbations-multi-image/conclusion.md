# 结论

[中文目录](index.md) · [原始 PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=7)

本文研究如何学习能够跨不同目标多图 MLLM 模型、数据集和下游任务迁移的通用对抗扰动（UAPs）。我们提出一种新颖的 UAP 学习方法 LAMP，利用 LLM 主干的自注意力模块引入多种约束。我们提出新颖的「传染」约束，使攻击者能通过自注意力感染干净 token 来学习扰动。我们还提出索引注意力抑制目标，使攻击保持位置无关。我们在不同的目标 MLLM 和下游任务上测试了所提方法，结果显示了该方法的优越性。
