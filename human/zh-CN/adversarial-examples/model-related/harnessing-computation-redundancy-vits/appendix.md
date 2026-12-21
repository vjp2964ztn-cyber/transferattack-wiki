# 附录 A ViT 中的计算冗余

[中文目录](index.md) · [原始 PDF 第 15 页](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/paper.pdf#page=15)

我们从两个互补的视角研究视觉 Transformer（ViT）中的计算冗余：数据级冗余与模型级冗余。

**数据级冗余。** 我们首先评估 ViT 在输入被部分观测时的稳健性。具体做两类扰动：（1）在进入 transformer 之前随机丢弃一定比例的 patch token；（2）在自注意力计算过程中随机把注意力权重矩阵中的元素置零。两种情况下都保留 [CLS] token。如图 7，即使去掉多达 50% 的 token 或注意力权重，ImageNet 上的 top-1 精度仍保持稳定。这说明 ViT 对不完整或有噪声的视觉证据具有很强的韧性，很可能源于稠密 token 嵌入与全局注意力中高度冗余的表示。

**模型级冗余。** 我们进一步通过在推理时消融架构的关键组件，研究 ViT 的内部冗余。考虑：（1）随机禁用每层中一部分注意力头；（2）随机丢弃前馈网络（FFN）中间层里一定比例的隐藏单元。如图 7，两类扰动都带来平缓的性能下降。即使移除 30–50% 的头或 FFN 神经元，模型仍保持高精度。这强化了「ViT 显著过参数化」的观察——许多内部计算可以在不影响最终输出的情况下被抑制。

![图 7 · 各类 token 与结构丢弃下的 top-1 精度](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/assets/page-15-image-01.png)

**图 7.** 各类 token 与结构丢弃扰动下 ViT 的 top-1 精度。ViT 对输入层面与架构层面的退化都表现出强稳健性，说明数据表示与模型计算两方面都存在显著冗余。

**关于研究 transformer 与 ViT 计算冗余的相关工作。** 已有大量工作系统地研究与利用 ViT 架构内部的冗余。例如，Bolya 等人 [2022]、Yin 等人 [2022]、Shang 等人 [2024]、Arif 等人 [2025] 发现，丢弃不重要的视觉 token 或合并相似 token 可以在不损害模型性能的前提下加速 ViT 推理。Jin 等人 [2024]、Fu 等人 [2024]、He 等人 [2024] 发现不同注意力头之间存在某种程度的相似性。一些工作利用计算冗余来提升模型性能，例如 MoE 的使用 [Lin et al., 2024, Chen et al., 2024a]。

**译注**：本附录是「冗余存在性」的验证（干净模型在丢弃下的分类精度），不是攻击结果；top-1 精度曲线不能当作攻击成功率证据。图 7 的四子图数值只在图里，正文只给「50% token」「30–50% 头或神经元」这类方向性描述，译本不目测精确数字。
