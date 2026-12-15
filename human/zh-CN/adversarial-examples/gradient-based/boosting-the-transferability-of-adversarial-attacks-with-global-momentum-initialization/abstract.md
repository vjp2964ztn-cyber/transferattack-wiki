# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/gradient-based/papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=1)

深度神经网络（DNN）容易受到对抗样本的攻击：在良性输入上加入人眼不可察觉的扰动就能构造出对抗样本。同时，对抗样本具有跨模型迁移性，使实用的黑盒攻击成为可能。然而，现有方法仍达不到理想的迁移攻击性能。本文聚焦梯度优化与梯度一致性，分析了**梯度消除现象**与**局部动量最优困境**。为解决这些问题，我们提出全局动量初始化（Global Momentum Initialization，GI），提供全局动量知识来缓解梯度消除。具体而言，我们在攻击之前执行**梯度预收敛**，并在该阶段进行**全局搜索**。GI 能与现有迁移攻击方法无缝结合：在多种高级防御机制下，相比当时最先进的方法平均提升 6.4% 的迁移攻击成功率。最终，GI 在图像与视频两个攻击域都表现出很强的迁移性；特别是在图像域攻击高级防御方法时，平均攻击成功率达到 95.4%。代码见 https://github.com/Omenzychen/Global-Momentum-Initialization 。

（译注：「平均 6.4%」对应正文表 6 中 VNI-CT-FGSM 的 89.0% 提升到 GI-VNI-CT-FGSM 的 95.4%；「95.4%」是**四模型集成攻击九个防御**的均值，不是单代理设定。原文摘要未标注这两点的设定，详见第 4.5 节与表 6。）
