# 1 引言

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/paper.pdf#page=1)

近年来，深度神经网络（DNN）在计算机视觉领域取得了相当大的成功，例如图像分类 [15,16,55]、人脸识别 [40,43] 与自动驾驶 [2,34]。然而，关于神经网络的稳定性仍有许多担忧。如先前工作 [39,12] 所示，仅在干净图像上添加人类不可察觉的扰动所得的对抗样本，就能轻易骗过最先进的 DNN。因此，为帮助提升 DNN 的鲁棒性，构造能覆盖 DNN 尽可能多盲点的对抗样本是必要的。

一般而言，对抗攻击的设定可分为白盒与黑盒两类。对前者 [3,28,59,26] 而言，攻击者可以访问模型，例如已知模型结构与参数。因此，对抗样本可以直接由受害模型关于输入的梯度构造，从而取得很高的成功率。然而白盒攻击在现实应用中通常不可行，因为攻击者不可能获取受害模型的全部信息。为克服这一限制，黑盒攻击 [4,53,10] 的常见做法是转而研究对抗样本固有的跨模型迁移性。典型地，攻击者通过替代模型（又称白盒模型）构造对抗样本，再将其迁移到受害模型（又称黑盒模型）上实施攻击。

然而，替代模型与受害模型之间的差距通常很大，表现为对抗样本迁移性偏低。尽管同时攻击多个不同模型可以提升迁移性，但收集大量多样的模型很困难，从头训练一个模型也很耗时。为解决这一问题，模型增广 [22] 被提出。具体而言，典型的模型增广方法 [53,5,22] 通过对输入施加保损失的变换来模拟不同的模型。然而，现有工作都在**空域**中考察模型之间的关系，这可能忽略了它们之间的本质差异。

为更好地揭示模型之间的差异，我们从频域的视角引入**谱显著图**（见 3.2 节），因为图像在该域中的表示具有固定的模式 [1,54]，例如图像的低频成分对应其轮廓。具体来说，谱显著图定义为模型损失函数关于输入图像频谱的梯度。如图 1 (d∼g) 所示，不同模型的谱显著图彼此差异显著，这清楚地表明每个模型对同一频率成分的关注点不同。

受此启发，我们考虑通过调节谱显著图来模拟更多样的替代模型，从而生成迁移性更好的对抗样本。为此，我们提出一种基于离散余弦变换（DCT）与逆离散余弦变换（IDCT）[1] 的**谱变换**，用来使输入图像多样化。我们从理论上证明，这种谱变换能产生多样的谱显著图，从而模拟多样的替代模型。如图 1 (a∼c) 所示，在对多样的增广模型的结果取平均之后，只有我们得到的谱显著图能覆盖几乎其他所有模型的谱显著图。这说明所提出的谱变换能有效缩小替代模型与受害模型之间的差距。

综上，我们的主要贡献如下：

1. 我们发现，由空域变换导出的增广模型并不显著多样，这可能限制对抗样本的迁移性。
2. 为克服这一限制，我们引入谱显著图（基于频域视角）来考察模型之间的差异。受此发现启发，我们提出一种新的谱模拟攻击（Spectrum Simulation Attack），以有效缩小替代模型与受害模型之间的差距。
3. 在 ImageNet 数据集上的大量实验凸显了所提方法的有效性。值得注意的是，与最先进的基于迁移的攻击相比，我们的方法在正常训练模型上把攻击成功率提升了 6.3%∼12.2%，在防御模型上提升了 5.6%∼23.1%（译注：这两个区间在正文中对应不同的表与设定，其中防御侧的 5.6%∼23.1% 与 4.3 节表 3 的实算差值并不完全一致，详见速览的「局限」一节）。

**图 1**：谱显著图（所有图像的平均）的可视化，涉及正常训练的模型 Inc-v3 [38]、Inc-v4 [37]、Res-152 [15] 与防御模型 IncRes-v2ens [42]。(a)：我们的变换在频域下所得变换图像（N = 5）的结果。(b∼c)：空域下的尺度不变（m1 = 5）[22] 与 Admix（m1 = 5, m2 = 3）[46] 变换的结果。(d∼g)：四类模型上原始图像的结果。归档把这张图拆成 8 个图像对象，PDF 的对象顺序与图注顺序不一致，逐张无法确定对应哪一格，下面按文件顺序列出：

![图 1 分格 1](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-02-image-01.png)
![图 1 分格 2](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-02-image-02.png)
![图 1 分格 3](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-02-image-03.png)
![图 1 分格 4](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-02-image-04.png)
![图 1 分格 5](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-02-image-05.png)
![图 1 分格 6](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-02-image-06.png)
![图 1 分格 7](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-02-image-07.png)
![图 1 分格 8](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-02-image-08.png)
