# 1. 引言

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/paper.pdf#page=1)

随着深度神经网络（DNN）[25, 20, 23, 50, 12] 取得前所未有的进展，它们已被部署到许多安全敏感的应用中，例如人脸识别 [41, 51, 43, 44]、自动驾驶 [14, 31] 等。另一方面，近期工作发现 DNN 对对抗样本 [47, 15] 是脆弱的——对抗样本用不可察觉的扰动误导深度模型。这给现实应用带来了巨大威胁 [42, 13, 45, 57, 71, 78]，也使得在我们加固深度模型或将其部署到商业应用时，必须有一种有效的攻击来揭示 DNN 的缺陷。

现有的对抗攻击通常分为两类：白盒攻击 [15, 38, 37, 26, 54] 可以获取目标模型的任意信息，包括（超）参数、梯度、结构；而黑盒攻击 [24, 7, 4, 27, 33, 77] 只被允许有限地访问目标模型。对抗样本的一个重要性质是迁移性 [64, 10, 53, 76]：在一个模型上生成的对抗样本仍然能误导其他模型，这使得在黑盒设定下攻击现实应用成为可能。然而，现有的对抗攻击 [26, 37] 往往白盒性能优越、迁移性却很差。

为了构造迁移性更好的对抗样本，已有各种技术被提出，例如基于动量的方法 [10, 32, 53, 56]、输入变换 [64, 11, 32, 68, 72]、集成攻击 [33, 66, 36]、更优的目标函数 [61, 80] 以及模型特定的方法 [28, 60]。其中，输入变换（例如随机缩放与填充 [64]、平移 [11]、缩放 [32]、掺混 [55] 等）在计算梯度之前对图像做变换，已经取得了优越的迁移性，并吸引了广泛关注。然而我们发现，现有的基于输入变换的攻击——即便是最先进的 Admix [55] 与 SSA [36]——都是对图像做全局变换，不改变输入图像中物体之间的局部关系。我们认为，这类变换后图像的多样性仍然不够，导致迁移性受限。

在本工作中，我们提出并经验性地验证了：变换后的图像越多样，迁移性越好。基于这一观察，我们不再对输入图像施加单一变换，而是对图像的不同部分局部地施加不同变换，以增强变换后图像的多样性。如图 1 所示，与原始图像相比，这种变换能给生成的图像带来大得多的差异，同时仍然保持物体的全局结构。基于这种变换，我们提出一种新的基于输入变换的攻击，称为结构不变攻击（structure invariant attack，SIA），它利用这些变换后图像的梯度来更新对抗样本，以获得更好的迁移性。

我们的贡献总结如下：

- 我们经验性地验证了变换后图像的高多样性有利于提升迁移性，这为如何设计新的输入变换以构造迁移性更好的对抗样本提供了新的思路。
- 我们设计了一种新的图像变换方法，它对图像的不同部分局部地施加不同变换，从而生成更多样的图像，同时保持其全局结构。
- 基于所提出的图像变换，我们设计了一种新的基于输入变换的攻击，称为结构不变攻击（SIA），用以生成迁移性更好的对抗样本。
- 在 ImageNet 数据集上的大量实验表明，SIA 在基于 CNN 以及基于 Transformer 的模型上都以明显幅度优于基线，体现了其优越性与普适性。

**图 1**：原始图像及经 DIM（缩放因子 0.8）[64]、TIM（平移 15 像素）[11]、SIM（缩放因子 0.5）、Admix（掺混强度 0.2、缩放因子 0.5）[55]、SSA（turning factor 0.5）[36] 与我们提出的 SIA（3 × 3 块）变换后的图像。归档把这张图拆成了 7 个图像对象，PDF 里的对象顺序与图注顺序不一致，逐张文件无法确定对应哪个方法，下面按文件顺序列出：

![图 1 分格 1](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-01-image-01.png)
![图 1 分格 2](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-01-image-02.png)
![图 1 分格 3](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-01-image-03.png)
![图 1 分格 4](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-01-image-04.png)
![图 1 分格 5](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-01-image-05.png)
![图 1 分格 6](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-01-image-06.png)
![图 1 分格 7](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-01-image-07.png)
