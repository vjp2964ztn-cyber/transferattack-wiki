# 1. 引言

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/naa-neuron-attribution-based-attack/paper.pdf#page=1)

深度神经网络（DNN）已部署在自动驾驶、医疗诊断等许多安全关键的真实应用中。然而近期研究表明，DNN 容易受到对抗攻击 [30]：这类攻击在干净图像上加入人类不可察觉的扰动，使 DNN 误判。因此，事先设计有效的攻击算法来发现 DNN 的缺陷十分必要，这是提升其鲁棒性的第一步。

对抗攻击通常分为白盒攻击与黑盒攻击。白盒攻击者可以获取目标模型的结构与参数来构造对抗样本；黑盒攻击者无法访问模型结构与参数。真实应用中 DNN 通常部署在黑盒场景下，因此本文关注黑盒攻击。

黑盒攻击大致分为基于查询和基于迁移两类。基于查询的方法通过查询近似梯度信息 [1, 14, 32] 来生成对抗样本；现实中不允许大量查询，因此这类方法不实用。研究者转而采用高效的迁移式攻击 [6, 7, 9, 19, 38]：先用白盒攻击攻击本地代理模型，再把得到的对抗样本直接迁移到目标模型。特征级迁移攻击不再直接操纵本地模型的最终输出，而是破坏其中间特征图。由于不同 DNN 之间共享最关键的特征 [8, 22]，特征级攻击在缓解过拟合、合成迁移性更强的对抗样本方面展现出潜力 [33]。

*Corresponding author.*

![图 1 · PDF 第 1 页（分格 1）](../../../../../wiki/adversarial-examples/advanced-objective/papers/naa-neuron-attribution-based-attack/assets/page-01-image-01.png)
![图 1 · PDF 第 1 页（分格 2）](../../../../../wiki/adversarial-examples/advanced-objective/papers/naa-neuron-attribution-based-attack/assets/page-01-image-02.png)
![图 1 · PDF 第 1 页（分格 3）](../../../../../wiki/adversarial-examples/advanced-objective/papers/naa-neuron-attribution-based-attack/assets/page-01-image-03.png)
![图 1 · PDF 第 1 页（分格 4）](../../../../../wiki/adversarial-examples/advanced-objective/papers/naa-neuron-attribution-based-attack/assets/page-01-image-04.png)
![图 1 · PDF 第 1 页（分格 5）](../../../../../wiki/adversarial-examples/advanced-objective/papers/naa-neuron-attribution-based-attack/assets/page-01-image-05.png)
![图 1 · PDF 第 1 页（分格 6）](../../../../../wiki/adversarial-examples/advanced-objective/papers/naa-neuron-attribution-based-attack/assets/page-01-image-06.png)

**图 1.** 干净图像与由本方法生成的对抗图像上的模型注意力可视化。与干净图像相比，源模型和目标模型的注意力在对抗图像上都发生了显著变化。

然而，现有特征级迁移攻击的迁移性仍然有限，原因是依赖不恰当的神经元重要性度量。NRDM [22] 把所有神经元都视为重要神经元，试图在攻击后最大化神经元激活的畸变。但中间层中存在促进正确预测的正特征和抑制正确预测的负特征；最大化特征畸变会同时破坏正负特征，而生成对抗样本时应当增强负特征。FDA [8] 用平均激活值区分神经元重要性的极性，但除符号外仍给所有神经元相同的重要性。FIA [33] 用神经元激活与反向传播梯度的乘积衡量重要性；然而原始输入上的反向传播梯度存在饱和问题 [5]。

为解决现有特征级迁移攻击的这些缺陷，本文提出基于神经元归因的攻击（Neuron Attribution-based Attack, NAA），基于更准确的神经元重要性度量执行特征级攻击。具体而言，受神经元归因方法 [5] 启发，我们先尝试把模型输出完整归因到中间层的每个神经元。这保证归因结果具有完备性：所有神经元归因结果之和等于输出值。因此，归因结果能同时考虑重要性的极性与量级，准确反映每个神经元对输出的贡献。从图 1 可见，我们的方法找到的重要特征位于老鼠而非湖面上，说明该方法能准确找到更重要的特征，从而构造迁移性更强的对抗样本。然而直接使用神经元归因方法计算量过大，难以实现。我们随后设计一种近似方案来降低计算成本。最后，我们按归因结果对每个神经元加权，并着力最小化加权后的特征输出。大量实验证实了我们方法的有效性。本文贡献如下：

- 我们将神经元归因方法用于特征级攻击中更好地衡量神经元重要性，并进一步设计神经元归因的近似，大幅降低时间消耗、提升攻击效率。
- 基于所提出的神经元重要性度量，我们设计了一种新的特征级攻击——基于神经元归因的攻击（NAA），以克服现有特征级攻击的缺陷并提升对抗样本的迁移性。
- 全面的实验验证了方法的有效性与效率。我们能在攻击无防御模型和有防御模型上取得当前最优性能。
