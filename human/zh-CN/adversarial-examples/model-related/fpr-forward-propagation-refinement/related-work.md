# 2 相关工作

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/paper.pdf#page=2)

## 2.1 代理精修类攻击

本节专门梳理属于代理精修的攻击方法，因为这是本文的主题。跳连梯度方法（Skip Gradient Method, SGM）[39] 衰减流经残差模块的梯度，以缓解对代理模型的过拟合。Ghost Networks [15] 在代理模型的每个块中使用 dropout，并扰动跳连以构造纵向集成。反向传播攻击（Backward Propagation Attack, BPA）[35] 指出流经 ReLU 与 max-pooling 层的梯度会携带不准确信息；为此它同时采用非单调函数与带温度的 softmax 来恢复真实梯度，从而提升迁移性。上述方法关注的是 CNN 的反向传播，另有少量方法也会在前向传播中修改卷积层的输出特征。高层特征多样化（Diversifying the High-level Features, DHF）[37] 通过随机变换修改高层特征。干净特征混合（Clean Feature Mixup, CFM）[2] 在特征层面为对抗样本的生成引入竞争，以获得更强的迁移性。还有若干方法重训代理模型来增强迁移性 [14, 50]，但这会显著增加攻击代价。

以上代理精修主要面向 CNN；面向 ViT 的方法也有若干。PNAPO（Pay No Attention and Patch Out）[38] 用三处修改协同缓解对代理模型的过拟合：第一，切断流经所有注意力图的梯度；第二，随机更新特定数量的输入 patch；第三，在交叉熵损失中加一项以增大对抗噪声范数，从而提升迁移性。token 梯度正则化（Token Gradient Regularization, TGR）[45] 认为梯度中的极端值有害，因此去除 QKV 嵌入、注意力图与 MLP 块中的极端梯度以降低梯度方差，缓解对代理模型的过拟合。梯度归一化缩放（Gradient Normalization Scaling, GNS）[51] 对识别出的温和梯度做精确归一化与缩放，改进了 TGR，得到更强的迁移性。尽管上述方法都能制作可迁移的对抗样本，它们忽视了前向传播更广泛的意义，这限制了迁移性的进一步提升。本文从前向传播这一新视角精修 ViT 代理模型，具体探索两个关键部件：注意力图与输出 token 嵌入。

![图 2 · 前向传播精修（FPR）总览](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-03-image-01.png)

**图 2.** 前向传播精修（FPR）总览。注意：注意力图多样化（AMD）按索引集施加到指定的注意力图上，而动量 token 嵌入（MTE）施加到所有 Attention 与 MLP 块上。

## 2.2 其他基于迁移的攻击

本节回顾不需要修改代理模型的迁移攻击 [48]。快速梯度符号法（FGSM）[6] 沿梯度符号方向单步生成对抗样本。基本迭代法（BIM）[12] 把 FGSM 扩展为多步迭代。动量迭代法（MIM）[4] 在每次迭代为梯度引入动量项，以获得更好的收敛。Nesterov 快速梯度符号法（NIM）[17] 在每次迭代开头多走一步，并用更远位置上的样本计算更新梯度。方差调优方法（VTM）[34] 用上一次迭代的方差修正当前梯度。梯度相关性攻击（GRA）[49] 利用邻近样本中提取的相关信息稳定当前更新方向。

也有若干输入变换被用来提升迁移性。多样性输入方法（DIM）[40] 在输入上组合 padding 与 resize 变换以减少过拟合。尺度不变方法（SIM）[17] 用一组缩放副本增强输入。结构不变攻击（SIA）[36] 从变换库中对输入的每个块施加不同变换以促进迁移性。块打乱与旋转（BSR）[32] 把输入图像切成若干块，随机打乱并旋转，生成一组新图像用于梯度计算。

## 2.3 视觉 Transformer

Transformer [31] 广泛用于自然语言处理，此后在计算机视觉中得到越来越多认可。ViT [5] 把图像切分为 patch，并将这些 patch 嵌入为 token，采用带多头自注意力机制的 Transformer 架构有效捕获空间关系。DeiT [28] 通过 teacher-student 蒸馏改进 ViT，用更少数据取得更优性能。Swin [18] 采用带移位窗口的层次结构，高效处理多尺度注意力。PiT [9] 使用池化层来简化计算流程并管理数据流。CaiT [29] 引入 LayerScale 以在模型变深时稳定训练，并用 Class-Attention 层增强分类信息的提取。Visformer [3] 把卷积层与 ViT 结合，有效整合空间特征与注意力机制。CoaT [43] 在层次架构中融合卷积与自注意力，以平衡特征提取与特征交互。

**译注**：图 2 在原 PDF 中是跨栏的矢量方法总览图，归档为一张 11657×5971 的大图；此处按原图链接，图注照原文翻译。本节提到的 SGM、TGR、GNS 等均已在本库其他论文中归档，引用编号沿用本文原文。
