# 引言

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/gradient-based/papers/multianda/paper.pdf#page=1)

尽管深度神经网络（DNN）在计算机视觉与自然语言处理等广泛任务上表现优异，大量工作 [8, 14, 39, 50, 51] 表明 DNN 对对抗攻击存在不可忽视的脆弱性：攻击者构造难以察觉的扰动合成恶意输入，触发模型产生意外的预测。模型鲁棒性与稳定性的这种严重退化，极大地阻碍了 DNN 在安全或安全关键领域的应用 [1, 2, 11]。所幸，研究如何构造强力的对抗样本有助于评估基于 DNN 的系统，并通过设计对抗训练 [14, 29] 等防御策略来增强其鲁棒性。

本文关注黑盒、基于迁移的威胁模型。相应的对抗攻击算法旨在合成能够成功欺骗未知 DNN 的对抗样本，而无法访问任何模型架构与输出信息。研究者通过最大化替代模型的非凹损失函数来实施这类攻击，例如用一步 [14] 或迭代多步 [20] 的梯度上升优化。然而，先前工作表明，生成的对抗样本往往过拟合替代模型，很难攻击其他模型 [21]；同时它们通常对微小的变换敏感 [4, 26, 27]。

因此，研究者探索了各种数据增广策略 [4, 9, 25, 49] 与改进的 SGA 优化方法 [8, 17, 25, 45] 来增强迁移攻击的性能。尽管如此，这些努力在未知 DNN 架构（尤其是用防御策略训练的模型）上的泛化能力仍然有限。这表明，从单张图像出发的确定性优化过程不足以充分探索高维扰动空间。此外，Madry 等人 [29] 提出的投影梯度下降（PGD）方法在合法图像附近用随机重启初始化攻击算法；但这些随机样本只是对原始输入的同质偏离，缺乏多样性 [10]，限制了对抗样本的迁移性。

为解决这些问题，本文提出多重渐近正态分布攻击（Multiple Asymptotically Normal Distribution Attacks，MultiANDA），一种从学到的分布推断扰动并显式刻画它的新方法。首先，我们利用随机梯度上升（SGA）的良好性质——渐近正态性 [5, 18, 28, 30]——构造单次 ANDA，学习对抗扰动真正的最优后验分布。具体而言，ANDA 计算并存储优化轨迹上迭代的一二阶矩，把对抗扰动的分布近似为高斯分布。此外，我们在 ANDA 上应用深度集成策略 [22]，构造混合高斯来近似贝叶斯后验；由于每个高斯位于不同的吸引域，MultiANDA 进一步提升了攻击的泛化性能，并带来更多样的对抗样本。如图 1 所示，与基线方法相比，我们方法构造的扰动更集中在物体的语义与决定性区域。具体而言，本文的贡献如下：

- 我们提出 MultiANDA，一种实现基于迁移的对抗攻击的近似贝叶斯推断方法。我们学习扰动分布，而不是为每个输入样本寻找一个特定的对抗样本；因此，对真实扰动后验的良好近似提升了生成对抗样本的泛化性（即迁移性）。
- 我们通过随机图像平移，把原本从单个输入出发的确定性攻击过程改造成随机对抗攻击过程，从而利用 SGA 的渐近正态性更好地学习扰动分布。采用深度集成策略（近似贝叶斯边缘化 [47] 的有效机制），MultiANDA 利用攻击轨迹上的几何信息，准确而高效地估计扰动的后验分布。
- 学到的扰动分布允许为单个输入抽取任意数量的对抗样本。我们通过实验验证，采样得到的对抗样本与单次生成的对抗样本具有可比的高攻击成功率，即使在防御模型上也是如此。这一结果说明我们的方法在设计基于对抗训练的防御策略方面具有巨大潜力。
- 大量实验结果表明，所提方法在有无先进防御的深度学习模型上优于十种最先进的黑盒攻击。值得注意的是，MultiANDA 在攻击先进防御模型时更具优势。因此，ANDA 与 MultiANDA 有望成为未来新防御方法的基准。我们的代码见 https://github.com/CLIAgroup/ANDA 。

## 图 1

图 1 在归档中对应 12 张嵌入图（第 1 页，2 行 × 6 列；列标题在 PDF 文本层）。第 1 行是骗过全部所选正常训练模型的蜂鸟样本，第 2 行是骗过全部所选防御模型的紫花样本：

| | x_adv(VMI-FGSM) | δ(VMI-FGSM) | x_adv(ANDA) | δ(ANDA) | x_adv(MultiANDA) | δ(MultiANDA) |
|---|---|---|---|---|---|---|
| 第 1 行（正常模型） | ![图 1 第 1 行 x_adv(VMI-FGSM)](../../../../../wiki/adversarial-examples/gradient-based/papers/multianda/assets/page-01-image-12.png) | ![图 1 第 1 行 δ(VMI-FGSM)](../../../../../wiki/adversarial-examples/gradient-based/papers/multianda/assets/page-01-image-03.png) | ![图 1 第 1 行 x_adv(ANDA)](../../../../../wiki/adversarial-examples/gradient-based/papers/multianda/assets/page-01-image-06.png) | ![图 1 第 1 行 δ(ANDA)](../../../../../wiki/adversarial-examples/gradient-based/papers/multianda/assets/page-01-image-01.png) | ![图 1 第 1 行 x_adv(MultiANDA)](../../../../../wiki/adversarial-examples/gradient-based/papers/multianda/assets/page-01-image-10.png) | ![图 1 第 1 行 δ(MultiANDA)](../../../../../wiki/adversarial-examples/gradient-based/papers/multianda/assets/page-01-image-08.png) |
| 第 2 行（防御模型） | ![图 1 第 2 行 x_adv(VMI-FGSM)](../../../../../wiki/adversarial-examples/gradient-based/papers/multianda/assets/page-01-image-02.png) | ![图 1 第 2 行 δ(VMI-FGSM)](../../../../../wiki/adversarial-examples/gradient-based/papers/multianda/assets/page-01-image-04.png) | ![图 1 第 2 行 x_adv(ANDA)](../../../../../wiki/adversarial-examples/gradient-based/papers/multianda/assets/page-01-image-07.png) | ![图 1 第 2 行 δ(ANDA)](../../../../../wiki/adversarial-examples/gradient-based/papers/multianda/assets/page-01-image-05.png) | ![图 1 第 2 行 x_adv(MultiANDA)](../../../../../wiki/adversarial-examples/gradient-based/papers/multianda/assets/page-01-image-11.png) | ![图 1 第 2 行 δ(MultiANDA)](../../../../../wiki/adversarial-examples/gradient-based/papers/multianda/assets/page-01-image-09.png) |

**图 1.** 由 ANDA/MultiANDA 生成的对抗样本的扰动可视化，这些样本骗过了全部所选正常训练模型（第 1 行）与防御模型（第 2 行）。

**译注**：图 1 在归档中是 12 张独立嵌入图（`page-01-image-01..12.png`），上面按 PDF 第 1 页的图片坐标还原为 2 行 × 6 列；文件序号是 pypdf 的字典序，不等于版面顺序。白底多的 δ 格（如 `-08`、`-01`）只说明扰动像素稀疏，不能读出扰动量或成功率。原文 §4.2 说「ANDA 与 MultiANDA 的扰动比 VMI-FGSM 更集中在物体语义区域」，但图 1 只有两个单样本、无定量指标。
