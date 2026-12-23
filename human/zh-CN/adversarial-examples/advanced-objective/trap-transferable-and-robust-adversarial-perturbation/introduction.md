# 1. 引言

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=1)

深度神经网络（DNN）在各种计算机视觉任务中取得了显著成功，包括图像分类 [17, 34, 11]、目标跟踪 [12, 16, 20]、检测 [29, 26]、语义分割 [24, 3, 5] 等。遗憾的是，这些 DNN 很容易被某些包含人工构造但不显眼扰动图像所干扰并输出错误结果。这类刻意构造的扰动被称为对抗扰动 [38]，在过去几年吸引了大量研究关注 [38, 10, 19, 27, 4, 6, 7, 43]。一般而言，对抗扰动生成（即对抗攻击）方法可分为两类：白盒攻击与黑盒攻击。白盒攻击通常假设攻击者能够访问目标模型的架构与梯度信息；相反，黑盒攻击假设攻击者除最终预测外几乎一无所知。在黑盒场景下，对抗攻击方法通常要求所生成扰动具备高可迁移性 [23]，这对攻击成功率至关重要。近年来已有大量文献研究这一有趣性质 [27, 6, 49, 13, 47, 14]。此外，衡量对抗样本在面对各种干扰时性能下降程度的性质称为鲁棒性，这也是真实世界系统中的实际关切 [2, 9, 40, 30, 35, 1, 8]。

在本文中，我们从网络层级的视角探索生成兼具高可迁移性与鲁棒性的对抗扰动。直观上，一个深度网络架构可按层级划分为三个主要阶段：输出阶段、中间阶段与输入阶段。现有大多数对抗攻击方法只在其中一个阶段进行操作，各阶段相对正交，因而可以互补，以获得更高的可迁移性与鲁棒性。

遗憾的是，据我们所知，尚无方法能够在输出阶段进行操作并提升可迁移性。我们认为这一现象源于 DNN 模型在输出阶段的过度特化，这是机器学习中一个经典而典型的泛化问题。因此，本文也不在该阶段投入精力。

对于中间阶段，已有文献 [33, 31, 49, 15, 13, 21, 45, 14, 25] 探索扰动中间特征空间以提升对抗样本的可迁移性。[13] 提出了一种专门优化可迁移性的新范式：利用给定对抗样本的中间表示作为方向引导，为生成可迁移扰动提供合理代理。[13] 启发 [21] 进一步利用基线阶段产生的辅助样本的线性组合，作为后一阶段的方向引导。然而，这些方向引导在基线阶段完成后即被固定，只能为增强阶段的初始步骤提供充分指引；随着后续优化步骤推进，其正向作用趋于衰减。与此同时，在网络的输入阶段构造多样化输入有利于对抗样本的可迁移性与鲁棒性 [2, 22, 47, 50, 48]。[2] 通过在输入上引入期望变换（Expectation Over Transformation，EOT）生成鲁棒对抗样本。遗憾的是，[2] 只对输入图像施加单形式变换，即一次只施加一种基本变换，无法构造完整的多形式仿射变换来提升对抗样本的可迁移性与鲁棒性。需注意，期望操作往往会带来更大的计算开销。

为解决上述问题，我们从网络层级视角提出可迁移且鲁棒的对抗扰动生成（TRAP）方法。具体而言，在中间阶段提出动态引导机制，随优化进程自适应更新方向引导以提升可迁移性。图 1(a) 给出了本方法可迁移性的一个示例。在输入阶段，我们向对抗样本引入包含多种基本变换的多形式仿射变换，以较低计算开销执行组合增广。图 1(b) 揭示了我们使用多形式变换增广的主要意图：提升扰动对实际变化的鲁棒性。

**图 1.** 对抗样本可迁移性与鲁棒性的演示。所有对抗样本均在 Inception-v3 上以 ε = 16 生成。(a) 对抗样本可迁移性的比较。真实类别标签以粉色高亮。(b) 对抗样本鲁棒性的比较。X^adv 表示原始对抗样本，A*_i(·) 表示不同的多形式变换。注意每张图下方的描述为 Inception-v3 预测的类别及相应置信度。攻击成功时类别标签以绿色高亮，攻击失败时以红色高亮。

![fig1-demonstration.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/fig1-demonstration.png)

本文贡献总结如下：

- 从网络层级视角提出可迁移且鲁棒的对抗扰动生成（TRAP）方法，同时提升对抗样本的可迁移性与鲁棒性。
- 在网络中间阶段提出动态引导机制，在扰动生成过程中自适应修订方向引导。
- 在网络输入阶段提出仿射不变扰动增强机制，通过多形式仿射变换增广输入图像，同时提升对抗扰动的可迁移性与鲁棒性。

### 原文 PDF 第 2 页嵌入位图

以下 27 张位图是 PDF 文本层从图 1 区域拆分出的嵌入图像，与上方 `fig1-demonstration.png` 同源，按原文顺序保留以便逐项核对：

![page-02-image-01.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-01.png)
![page-02-image-02.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-02.png)
![page-02-image-03.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-03.png)
![page-02-image-04.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-04.png)
![page-02-image-05.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-05.png)
![page-02-image-06.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-06.png)
![page-02-image-07.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-07.png)
![page-02-image-08.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-08.png)
![page-02-image-09.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-09.png)
![page-02-image-10.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-10.png)
![page-02-image-11.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-11.png)
![page-02-image-12.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-12.png)
![page-02-image-13.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-13.png)
![page-02-image-14.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-14.png)
![page-02-image-15.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-15.png)
![page-02-image-16.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-16.png)
![page-02-image-17.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-17.png)
![page-02-image-18.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-18.png)
![page-02-image-19.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-19.png)
![page-02-image-20.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-20.png)
![page-02-image-21.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-21.png)
![page-02-image-22.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-22.png)
![page-02-image-23.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-23.png)
![page-02-image-24.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-24.png)
![page-02-image-25.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-25.png)
![page-02-image-26.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-26.png)
![page-02-image-27.png · PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/assets/page-02-image-27.png)
