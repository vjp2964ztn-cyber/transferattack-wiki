# 1 引言

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf#page=1)

深度神经网络（DNN）在许多任务上取得了卓越表现 [9, 16, 29]，但仍易受对抗样本影响：微小到人眼不可察觉的扰动就能导致错误预测 [14, 19]。这一脆弱性在自动驾驶 [5] 与人脸识别 [2, 53] 等安全关键应用中带来严重风险，因此研究对抗样本、提升 DNN 的可靠性与鲁棒性十分重要。

根据攻击者对目标模型的了解程度，对抗样本生成方法可分为白盒攻击与黑盒攻击。白盒设定下，攻击者可以完全访问模型架构、参数与训练数据，更容易生成对抗样本 [4, 19]。黑盒设定下，攻击者只有有限知识，攻击更困难。黑盒攻击通常分为基于查询与基于迁移两类。基于查询的攻击 [1, 3] 需要对目标模型发起大量查询；基于迁移的攻击 [7, 10, 13] 在代理模型上生成对抗样本再迁移到目标。由于实践中往往无法大量查询，基于迁移的攻击受到更多关注。

已有大量研究致力于提升对抗样本的迁移性。FGSM 的迭代版本 I-FGSM [19] 采用多步损失最大化。尽管这提升了白盒设定的表现，却降低了迁移性，说明朴素的迭代优化会对代理模型过拟合 [7]。为缓解这一点，后续工作引入辅助策略，例如用邻域信息稳定更新方向 [39, 52]、平滑损失地形 [11, 13]、施加输入变换以获得多样梯度 [22, 46]，或集成多个模型 [48]。然而这些方法仍在全局扰动空间中优化，受代理模型梯度约束，难以跳出局部最优并进一步提升迁移性。

本文提出局部扰动增强攻击（LPAA），以缓解对抗样本对代理模型的过拟合。我们的方法不依赖全局扰动，而是通过局部扰动构造多个子空间。这一设计避免优化因在全局空间沿单一梯度路径前进而被困在局部最优。为在这些子空间内有效探索并跳出局部最优，我们引入增强系数来动态扩展扰动搜索范围。此外，为提升初始表现并缓解对初始扰动的敏感性，我们加入专门的扰动初始化策略，为后续攻击过程提供高迁移性的起始方向。与现有随机邻域采样策略 [13, 52] 相比，LPAA 可视为一种基于扰动的邻域采样策略；其独特优势在于有策略地利用扰动的方向与幅度两个特性，而现有方法通常依赖随机邻域采样。图 1 给出了一个展示 LPAA 误分类能力的例子。在 CNN 与 ViT 上的大量实验表明，LPAA 生成的对抗样本具有很高迁移性，持续优于当前最先进方法。

综上，本文贡献如下：

- 我们证明对扰动的朴素迭代优化可能过拟合到代理模型。为此提出局部扰动增强策略，利用扰动的多个增广子空间来缓解过拟合并提升迁移性。
- 我们提出一种新的扰动初始化策略，提升初始表现并缓解迭代更新对初始扰动的敏感性。该策略提供高迁移性的起始方向，从而提升对抗攻击的整体迁移性。
- 我们提出局部扰动增强攻击（LPAA）框架。大量实验表明，与现有基线相比，LPAA 显著提升迁移性；它与基于输入变换的方法兼容，可进一步提升迁移性。
- LPAA 可视为一种基于扰动的邻域采样策略，同时利用扰动的方向特性与幅度特性，相对现有攻击方法带来明显改进。

![图 1 分格 1](../../../../../wiki/adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/assets/page-01-image-01.png)
![图 1 分格 2](../../../../../wiki/adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/assets/page-01-image-02.png)
![图 1 分格 3](../../../../../wiki/adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/assets/page-01-image-03.png)
![图 1 分格 4](../../../../../wiki/adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/assets/page-01-image-04.png)
![图 1 分格 5](../../../../../wiki/adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/assets/page-01-image-05.png)
![图 1 分格 6](../../../../../wiki/adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/assets/page-01-image-06.png)
![图 1 分格 7](../../../../../wiki/adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/assets/page-01-image-07.png)
![图 1 分格 8](../../../../../wiki/adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/assets/page-01-image-08.png)
![图 1 分格 9](../../../../../wiki/adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/assets/page-01-image-09.png)
![图 1 分格 10](../../../../../wiki/adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/assets/page-01-image-10.png)
![图 1 分格 11](../../../../../wiki/adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/assets/page-01-image-11.png)
![图 1 分格 12](../../../../../wiki/adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/assets/page-01-image-12.png)

**图 1.** DenseNet-121 [18] 上干净图像与由 GRA [52]、PGN [13] 及其与 LPAA 的组合（GRA + LPAA、PGN + LPAA）以及 LPAA 单独生成的对抗样本的注意力图 [32]。对抗样本在 ResNet-50 [16] 上生成。尽管视觉上高度相似，只有 GRA + LPAA、PGN + LPAA 与 LPAA 造成误分类。

**译注**：上述 12 张图是 PDF 第 1 页的嵌入位图，拼版顺序在文本层已丢失，须回原页对照。原文页脚另注明本文为 CVPR 开放获取版，由计算机视觉基金会提供，除水印外与录用版相同，最终版见 IEEE Xplore。
