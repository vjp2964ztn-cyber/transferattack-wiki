# 引言

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/ensemble-based/papers/ghost-networks/paper.pdf#page=1)

近年来，卷积神经网络（CNN）在多种视觉任务上大幅提升了性能，包括图像识别（He et al. 2016b; Krizhevsky, Sutskever, and Hinton 2012; Simonyan and Zisserman 2015）、目标检测（Ren et al. 2015; Girshick 2015）与语义分割（Chen et al. 2018）等。然而，已有观察（Szegedy et al. 2014; Goodfellow, Shlens, and Szegedy 2015）表明，向输入图像添加人眼不可察觉的扰动，就能让 CNN 做出错误预测，即使原图本可被正确分类。这些有意生成的图像通常称为对抗样本（Goodfellow, Shlens, and Szegedy 2015; Kurakin, Goodfellow, and Bengio 2017a; Zhou et al. 2018）。本文关注为黑盒攻击学习可迁移的对抗样本。

聚焦迁移性，已有许多尝试，例如攻击替代模型（Papernot, McDaniel, and Goodfellow 2016），或攻击多个替代模型的集成（Liu et al. 2017; Dong et al. 2018; Zhou et al. 2018）。其中基于集成的攻击比非集成方法取得好得多的性能，因此受到广泛关注。竞赛中几乎所有名列前茅的提交都使用基于集成的攻击（Kurakin et al. 2018）。

然而，基于集成的攻击计算开销昂贵，难以高效地生成可迁移对抗样本。第一，为了获得好的（即低测试误差）且多样的（即收敛到不同局部极小值）模型，人们通常要从零开始独立训练它们。第二，为利用它们的互补性，现有方法采用密集聚合方式融合这些网络的输出（如 logits）。因此，竞赛中的攻击方法（如 Kurakin et al. 2018）受高昂计算代价限制，通常最多只集成十个网络。然而，高效地攻击一个巨大的模型集成至关重要。

如何在不增加额外开销的情况下提升对抗样本的迁移性，仍是一项有挑战的任务。Baluja and Fischer、Poursaeed et al.、Xiao et al.（2018; 2017; 2018）指出重训网络可以获得高迁移性。Chen et al.、Bhagoji et al.、Guo, Frank, and Weinberger（2017; 2018; 2018）提出不依赖替代模型的基于查询的黑盒攻击，但这需要从目标模型获取大量信息。总之，获取并整合来自多个模型的信息以逼近目标模型，是获得更好迁移性的关键。然而，多数工作低效且不足以学习具有强迁移性的对抗样本。本文解决这一问题。

本文提出一种高效替代方案——幽灵网络（Ghost Networks）。如图 1 所示，其基本原理是在一个基网络（从零训练的网络）之上生成大量虚拟模型。所谓「虚拟」是指这些网络不被存储也不被训练（因此称为幽灵网络）；它们是通过对基网络的某些中间结构实时施加侵蚀（erosion）生成的。然而，随着模型数量增加，标准集成（Liu et al. 2017）会因复杂度而成为问题。为此，我们提出纵向集成（Longitudinal Ensemble），一种专门面向幽灵网络的融合方法：在攻击迭代过程中进行隐式集成，从而在不牺牲计算效率的情况下轻松生成对抗样本。

总结起来，本文贡献分三方面：1）本文首次探索网络侵蚀来学习可迁移对抗样本，而不只依赖多网络集成。2）我们观察到，用于集成的不同网络数量（内在网络数）对迁移性至关重要，但不必独立训练不同模型；幽灵网络可以是一种极低复杂度的有竞争力替代。3）幽灵网络具有通用性：它看似是多模型攻击的集成方法，也可用于只能访问一个已训练模型的单模型攻击；此外它兼容多种网络结构、攻击方法与对抗设置。

大量实验结果表明，本文方法作为计算廉价的插件提升了对抗样本的迁移性。特别是通过复现 NeurIPS 2017 对抗竞赛（Kurakin et al. 2018），本文工作大幅超过第一名攻击提交，展示了其有效性与效率。

![图 1 · 幽灵网络生成可迁移对抗样本的示意（干净图）](../../../../../wiki/adversarial-examples/ensemble-based/papers/ghost-networks/assets/page-01-image-01.png)
![图 1 · 基模型攻击结果](../../../../../wiki/adversarial-examples/ensemble-based/papers/ghost-networks/assets/page-01-image-02.png)
![图 1 · 幽灵网络攻击结果](../../../../../wiki/adversarial-examples/ensemble-based/papers/ghost-networks/assets/page-01-image-03.png)

**图 1.** 所提幽灵网络在学习可迁移对抗样本方面的能力示意。基模型是 ResNet-50，用它生成对抗样本并生成幽灵网络；评测在 Inception v3 上进行。图中从左到右/从上到下为：干净图（Angora 91%）、基模型攻击结果（Angora 82%，弱迁移性）、幽灵网络攻击结果（Strainer 77%，强迁移性）。

**译注**：图 1 的箭头、模型框与类别标签是 PDF 矢量层，归档的 3 张 PNG 只含兔子照片本身；图中百分比是单样本预测置信度，不是攻击成功率。原文图注把 Transferability 拼成「Transferbility」，译文按语义译出。
