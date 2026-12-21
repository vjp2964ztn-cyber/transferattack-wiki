# 2 相关工作

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/paper.pdf#page=2)

**对抗迁移性。** 深度神经网络（DNN）[Min et al., 2024, Song et al., 2025b] 易受对抗扰动影响这一点最早由 Szegedy 等人 [2013] 揭示，此后引发了大量攻击与防御策略的研究。按攻击者对模型的访问权限，对抗攻击大致分为白盒攻击与黑盒攻击。

白盒攻击假设可以完全访问模型架构与梯度，典型例子包括 FGSM [Goodfellow et al., 2015]、DeepFool [Moosavi-Dezfooli et al., 2016] 与 Carlini & Wagner（C&W）攻击 [Carlini and Wagner, 2017]。相比之下，黑盒攻击在没有这种访问权限的情况下进行，包括基于分数的攻击 [Andriushchenko et al., 2020, Yatsura et al., 2021]、基于决策的攻击 [Chen et al., 2020, Li et al., 2022, Wang et al., 2022b]，以及基于迁移的攻击 [Dong et al., 2018, Lin et al., 2020, Wang et al., 2021a]。基于迁移的攻击因无需查询、跨模型表现强而尤其有吸引力。本文聚焦于增强这一类方法。已有的提升对抗迁移性的方法可分为三类：

**基于梯度的策略。** 这类方法精细化优化路径，使扰动更稳定、更通用。基于动量的攻击如 MI-FGSM [Dong et al., 2018] 与 NI-FGSM [Lin et al., 2020] 提升收敛稳定性；PI-FGSM [Gao et al., 2020] 与 VMI-FGSM [Wang and He, 2021] 引入空间平滑与方差平滑；EMI-FGSM [Wang et al., 2021b] 在多个方向上平均梯度；GIMI-FGSM [Wang et al., 2022a] 从预收敛的梯度初始化动量以提升迁移性。

**输入变换技术。** 这类方法修改输入空间以产生更稳健的对抗样本。DIM [Xie et al., 2019] 施加随机缩放与填充；TIM [Dong et al., 2019] 对平移后的输入做梯度平滑；SIM [Lin et al., 2020] 聚合多尺度梯度；Admix [Wang et al., 2021a] 混合不同类别的样本；SSA [Long et al., 2022] 在频域扰动图像。

![图 1 · 方法总览](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/assets/page-03-image-01.png)

**图 1.** 所提出的攻击策略集成到视觉 Transformer（ViT）中的总览。我们的方法采用基于策略梯度的框架，从操作池中选择不同操作施加到每个 transformer 块。这些操作包括置换注意力头、使其稀疏化、干净 token 正则化、以及激活辅助的 Ghost MoE 分支，以利用 ViT 内部的计算冗余。鲁棒 token 在测试时被学习，以进一步提升对抗迁移性。

**以模型为中心的方法。** 这类方法使代理模型多样化，以减少对抗扰动的过拟合。Liu 等人 [2017] 证明集成攻击能提升迁移性。Ghost 网络 [Li et al., 2020] 用 dropout 模拟模型变化；随机权重平均（stochastic weight averaging）[Xiong et al., 2022] 与高学习率快照（snapshots）[Gubri et al., 2022] 则通过模型演化提供时间维度上的多样性。

**译注**：原文将「基于迁移的攻击」归为黑盒攻击的一个子类，这与本库按「研究问题」而非「攻击者权限」划分子方向的口径不同；本文按自己主张归入 `model-related`，判据见速览「方法」。图 1 的英文图注原文写作 "an operation pool to each transformer block"，译本按字面译出。
