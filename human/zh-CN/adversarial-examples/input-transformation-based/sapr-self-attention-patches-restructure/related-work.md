# 2 相关工作

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/sapr-self-attention-patches-restructure/paper.pdf#page=2)

**视觉 Transformer。** 视觉 Transformer（ViT）最早由 [Dosovitskiy et al., 2021] 提出。ViT 以图像补丁为输入，用海量数据集做预训练。为克服 ViT 依赖模型预训练的问题，基于大规模数据集的 DeiT [Touvron et al., 2021] 引入了一种 Transformer 特有的师生策略，使用新的蒸馏令牌（distillation token）从 CNN 学习知识。T2T-vit [Yuan et al., 2021] 引入 T2T 模块来建模图像的局部结构，并采用深窄结构作为 Transformer 主干。Swin [Liu et al., 2021] 通过引入滑动窗口机制让模型学习跨窗口的信息。

**黑盒攻击。** CNN 上的迁移性攻击已被充分研究，并取得了令人满意的攻击成功率。动量迭代（momentum iteration，MI）攻击 [Dong et al., 2018] 通过整合动量项来稳定更新方向、避免局部最优。多样性输入（diversity input，DI）攻击 [Xie et al., 2019] 在每次迭代以固定概率随机缩放并填充输入。尺度不变方法（scale-invariant method，SIM）[Lin et al., 2020] 在每次迭代优化对缩放图像集成的利用。

相比 CNN 上的迁移攻击，关于白盒 ViT 与结构不同黑盒模型之间对抗样本迁移性的研究要少得多。一项相关工作 [Naseer et al., 2021] 提出自集成（self-Ensemble，SE）方法，用每一层的类别标注与一个共享分类头构造模型集成。通过在模型集成上优化扰动，对抗样本的迁移性得到提升。此外，[Naseer et al., 2021] 引入令牌精修（token refine，TR）模块来微调类别令牌以增强迁移性。尽管该方法能提升 ViT 上生成对抗样本的迁移性，但提升并不显著；它没有考虑黑盒模型的不同结构以及 ViT 独有的自注意力机制。此外，TR 在微调期间需要访问 ImageNet 训练集，代价高且耗时。相比之下，我们的方法无需任何外部辅助条件即可泛化到不同 ViT 模型，且实现简单。
