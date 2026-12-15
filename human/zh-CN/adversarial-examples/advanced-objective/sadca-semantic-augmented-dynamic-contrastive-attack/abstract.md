# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=1)

随着视觉-语言预训练（vision-language pre-training, VLP）模型的快速发展和广泛应用，它们对对抗攻击的脆弱性已成为一个关键问题。一般而言，对抗样本可以被设计成具有可迁移性，既能攻击不同模型，也能跨多种任务迁移。然而，现有面向语言-视觉模型的攻击主要依赖静态的跨模态交互，并且只关注破坏正样本图文对，导致跨模态破坏有限、迁移性较差。为解决这一问题，我们提出语义增强的动态对比攻击（Semantic-Augmented Dynamic Contrastive Attack, SADCA），通过渐进式、语义引导的扰动提升对抗迁移性。SADCA 通过对抗图像与文本之间的动态交互，逐步破坏跨模态对齐。其做法是建立包含对抗样本、正样本与负样本的对比学习机制，以强化所得扰动的语义不一致性。此外，我们经验性地发现，传统迁移攻击中常用的输入变换同样有益于 VLP 模型，这促使我们提出一个语义增强模块，以提升对抗样本的多样性与泛化性。在多个数据集与模型上的大量实验表明，SADCA 显著提升了对抗迁移性，并持续超过 SOTA 方法。代码已发布在 <https://github.com/LiYuanBoJNU/SADCA>。
