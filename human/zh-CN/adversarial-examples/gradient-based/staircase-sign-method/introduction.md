# 引言

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/gradient-based/papers/staircase-sign-method/paper.pdf#page=1)

随着深度神经网络（DNN）在各类任务上取得显著性能，DNN 的鲁棒性正成为当前研究的热点。然而，DNN 容易受到对抗样本 [2,12,37,40,51] 的影响：这些样本只添加了相对较小的扰动，却能成功欺骗最先进的 DNN [14,15,38,39]。更糟的是，在物理世界中进行攻击 [20,36,50,52,53] 也是可行的，这不可避免地在自动驾驶等真实应用中引发担忧。

为更好地评估 DNN 的鲁棒性，已有多种工作致力于寻找 DNN 的脆弱性。具体来说，白盒攻击如 Deepfool [29]、Carlini & Wagner（C&W）方法 [3] 与自适应自动攻击（Adaptive Auto Attack，A3）[26]，在完全掌握受害模型（原文括注「a.k.a. black-box model」）信息（如梯度与结构）时可以达到令人印象深刻的性能。然而，部署的 DNN 出于安全考虑通常对未授权用户是透明的（原文如此），因此攻击者无法基于受害模型的任何知识。于是，借助对抗样本的跨模型迁移性 [9,28,30,32,40,44,45] 是一种常见做法。也就是说，通过已知白盒模型（又称代理模型）构造的对抗样本对其他未知黑盒模型同样危险，这使得基于黑盒迁移的攻击成为可能。在这一领域，Goodfellow 等人 [12] 假设 DNN 的脆弱性源于其线性本质。由于原始梯度幅值极小（例如梯度中的最小单位约 10⁻⁹），而数字图像通常每像素用 8 比特表示，他们提出快速梯度符号法（FGSM）[12]，使每个像素只需单步就能被完全扰动。按惯例，后续基于迁移的迭代攻击方法 [5,10,24,46,49] 都基于符号法（SM）来提升对抗攻击。

然而，SM 存在一个局限：它忽略了梯度向量中各个单元之间的差异。如图 2(a) 所示，由符号函数得到的更新方向只表示损失函数在每个像素处的偏导数是正、负还是零。由于迁移性现象主要源于不同模型在同一数据点周围的决策边界相似，朴素地应用 SM 会导致较差的梯度估计（如图 2(c) 所示）。因此，对抗样本（尤其是目标攻击的对抗样本）可能偏离代理模型与受害模型都能被欺骗的全局最优攻击区域，从而降低迁移性。

受此启发，我们提出阶梯符号法（Staircase Sign Method，S2M），以有效利用代理模型的梯度，从而更接近黑盒模型与白盒模型的梯度。技术上，我们的方法先用符号函数粗略得到代理模型的梯度方向，再通过阶梯符号函数为每个像素启发式地分配不同权重。简言之，我们只是处理加在图像上的符号扰动。因此，S2M 可以普遍地集成到 FGSM 算法族中。基于 I-FGSM [21]，我们提出其变体 I-FGS2M（算法 1），它也可以作为迭代攻击基线，与现有方法结合，例如输入多样性（Input diversity）[49]、Poincaré 空间损失 [22] 与 Patch-wise++ 方法 [11]。总结起来，我们的主要贡献如下：

- 据我们所知，我们首次从经验与实验上指出符号法（SM）在基于迁移的攻击中存在「差的梯度估计」局限，它使对抗样本偏离全局最优攻击区域。
- 我们提出一种新的阶梯符号法（S2M）来缓解该问题。值得注意的是，我们的方法简单而有效，并可集成到 FGSM 算法族中。
- 在 ImageNet 数据集 [34] 上的大量实验证明了所提攻击的有效性：在白盒与黑盒两种方式下，它们都持续优于朴素 FGSM 族的非目标与目标攻击。

![图 1 · 示例图带第 1 行（Clean / I-FGSM / I-FGS2M(Ours)）](../../../../../wiki/adversarial-examples/gradient-based/papers/staircase-sign-method/assets/page-01-image-01.png)
![图 1 · 示例图带第 2 行（Clean / I-FGSM / I-FGS2M(Ours)）](../../../../../wiki/adversarial-examples/gradient-based/papers/staircase-sign-method/assets/page-01-image-02.png)

**图 1.** 我们分别用 I-FGSM 与所提 I-FGS2M 生成对抗样本。我们的方法能成功欺骗受害模型，把生成的对抗样本分类为预设的目标标签。图中两行依次为：Brake 95% / Brake 42% / Water bottle 25%；Electric locomotive 87% / Electric locomotive 34% / Megalith 19%。

**译注**：

- 原文「with the complete knowledge of the victim model (a.k.a. black-box model)」括注与上下文相反：白盒设定下受害模型是已知的，括注应为 white-box model，原文如此照录。
- 原文「deployed DNNs are usually transparent to unauthorized users for security」字面为「透明」，但上下文语义应为「不透明（opaque）」；译本按原文照录并在此说明。
- 图 1 在归档中是两条 1182×382 的图带（`page-01-image-01.png`、`page-01-image-02.png`），每条 3 格，标签与置信度印在图内。
