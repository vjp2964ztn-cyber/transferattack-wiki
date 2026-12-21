# 3 从计算冗余到强对抗迁移性

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/paper.pdf#page=3)

## 3.1 预备知识

**视觉 Transformer。** 给定输入图像 x ∈ R^{H×W×C}，视觉 Transformer 首先把图像切成 N 个 patch，每个大小为 P×P。随后把这些 patch 展平，用一个可学习的线性投影映射到隐空间，即 zi = E · Flatten(xi), i = 1, …, N，其中 E ∈ R^{(P²·C)×D} 是 patch 嵌入矩阵，D 是隐维度。在序列前加上一个可学习的 class token z[CLS]，再加上位置嵌入 pi，得到 z = [z[CLS], z1 + p1, …, zN + pN]。该 token 序列随后经过 L 个 Transformer 编码器层。每层由一个多头自注意力（MHA）机制与一个前馈网络（FFN）组成，二者都包在残差连接与层归一化中。第 ℓ 层的更新可写作：

zℓ = FFN(LN(MHA(LN(zℓ−1))) + zℓ−1) + MHA(LN(zℓ−1)),  (1)

其中 LN(·) 表示层归一化。MHA 与 FFN 定义为：

MHA(z) = softmax( (zWQ(zWK)⊤) / √dk ) zWV,  FFN(z) = GELU(zW1 + b1)W2 + b2,  (2)

其中 WQ、WK、WV 为 query、key、value 的投影矩阵，W1、W2 为两层前馈网络的权重，b1、b2 为偏置。最后只有 z[CLS] 经由一个线性投影层用于分类。

**对抗攻击。** 对抗样本的迭代生成可写作：

x^{adv}_{i+1} = clip_ε( x^{adv}_i + α · sign(δi) ),  (3)

其中 clip_ε(·) 确保扰动保持在以干净输入 x 为中心、半径为 ε 的 ℓ∞ 范数球内，α 为步长。更新量 δi 随攻击方法而变。

## 3.2 ViT 中计算冗余的分析

视觉 Transformer 中的计算冗余存在于两个主要层面：数据级冗余与模型级冗余。

- **数据级冗余**已被广泛研究，尤其是 token 剪枝。由于视觉表示相互重叠，许多 token 携带相似信息，可以在 ViT 处理流程的不同阶段被选择性剪掉。这使得计算能更聚焦，而不影响任务性能。
- **模型级冗余**源于过参数化与某些训练策略，例如 FFN 模块中的神经元 dropout、跨整个 transformer 块的 layer dropout。此外，研究表明 MHA 模块中并非所有注意力头都对性能有同等贡献。这说明模型的一部分可以被选择性停用或改作他用，同时保持精度。

这些冗余形式提供了一次机会：在不改变总体计算工作量的前提下，把计算精力重新分配到提升对抗迁移性上。我们在附录 A 给出了对这些冗余的验证研究。

![图 2 · 注意力权重丢弃](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/assets/page-04-image-01.png)

**图 2.** 随机丢弃注意力权重有效性的研究。

为理解计算冗余与对抗迁移性的关系，我们做了一系列实验验证假设。从 ImageNet-1K 中随机采样 1,000 张图作为评测集。八个模型同时用作代理与受害模型，包括（1）四个卷积神经网络（CNN）：ResNet-50 [He et al., 2016]、VGG-16 [Simonyan and Zisserman, 2015]、MobileNetV2 [Sandler et al., 2018]、Inception-v3 [Szegedy et al., 2016]；以及（2）四个基于 Transformer 的模型：ViT [Dosovitskiy et al., 2020]、PiT [Heo et al., 2021]、Visformer [Liu et al., 2021] 与 Swin Transformer [Liu et al., 2021]。对抗样本以 ViT 为代理生成，迁移性在其余模型上评测。我们以 MI-FGSM 作为基准，所提策略集成到 MI-FGSM 中。沿用以往工作的标准设置，最大扰动幅度取 ε = 16/255，动量衰减因子取 1，所有方法均用 10 步攻击。

## 3.3 利用冗余提升对抗迁移性的实践

**注意力稀疏性对对抗迁移性的作用。** 以往研究表明，即使丢弃各层的部分 token，视觉 Transformer 仍能保持性能。这隐含地改变了注意力模式，说明注意力机制内部存在冗余，可被挪作其他目标。这些观察自然引出一个问题：能否通过主动操纵注意力稀疏性来提升对抗迁移性？

为此，不同于 Ren 等人 [2025a] 通过丢弃注意力块来研究迁移性，我们提出直接在 softmax 运算前，按预定义比率 r 随机丢弃注意力权重，使注意力图多样化。具体地，我们把一个二元掩码 M 施加到式 (2) 的注意力 logits 上：

MHA(z) = softmax( ((zWQ(zWK)⊤)/√dk) ⊙ M ) zWV,  (4)

其中 M ∈ {0,1}^{N×N} 是以丢弃比率 r 随机采样的二元掩码，⊙ 表示逐元素相乘。

**结果。** 如图 2，我们把采样比率 r 从 0.1 变化到 0.9，研究以 ViT 为代理生成的对抗样本在各类目标模型上的迁移性。当采样比率升到 0.4 之前，白盒攻击成功率始终很高，说明 ViT 具有相当程度的冗余；超过该点后，白盒攻击成功率开始下降。相比之下，黑盒攻击成功率呈先升后降的形态，峰值迁移率因目标模型而异，出现在不同的采样比率处。这些结果表明，适度稀疏化能让攻击利用 ViT 的注意力冗余，通过聚焦更少但更具迁移性的特征来增强扰动迁移性。然而，过度稀疏化会同时损害白盒与黑盒性能，揭示出「利用冗余」与「保持表示能力」之间的权衡。这些发现与 Ren 等人 [2025a] 一致，他们丢弃注意力块研究类似效应，而我们的方法直接在逐元素层面控制稀疏性。

**置换注意力头以捕获更通用的特征。** 多头注意力机制通过让每个注意力头聚焦于输入的不同子空间来增强模型容量。然而在实践中，许多头表现出相似的注意力模式，往往关注重叠的区域。这种冗余提示存在不变特征，可能有利于对抗迁移性。

为更好地利用这种不变性，我们提出在注意力机制中引入随机性：在每次攻击迭代中对注意力头（即 QK 层组）施加随机置换。这鼓励注意力头探索多样的关注模式，同时保持 value 投影不变。把式 (2) 的多头注意力改写并纳入置换操作，得到：

MHA(z) = Concat( softmax( π( Q1K1⊤/√dk, Q2K2⊤/√dk, …, QH KH⊤/√dk ) ) [V1, V2, …, VH]⊤ ),  (5)

其中 Qh = zW^Q_h、Kh = zW^K_h、Vh = zW^V_h 分别表示第 h 个头的 query、key、value 投影；π(·) 表示对各个头的注意力权重施加的随机置换，每次迭代重新采样以促进注意力模式的多样性。

**结果。** 在验证实验中，我们研究两个因素：层间随机性与层内随机性。每层以概率 p 被选中做注意力头置换，被选中的层内有比例 r 的头被随机置换。结果见图 3。一方面，p 与 r 越大通常带来越强的对抗迁移性；但过度混乱（如 p = 0.5、r = 1.0）会导致性能下降。该实验也验证了我们的假设：不同的注意力头学习到相似的、视觉上稳健的兴趣区域，这有利于制作高迁移性的对抗样本。这说明对抗扰动并不依赖特定的头，而是利用冗余注意力头之间的共享信息来实现可迁移攻击。

![图 3 · 注意力头置换](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/assets/page-05-image-03.png)

**图 3.** 注意力头打乱有效性的研究。

**引入干净 token 来正则化对抗表示。** 回忆只有 z[CLS] token 被用于分类，其余 patch token 通常在最后一层 transformer 之后被丢弃。以往针对 CNN 的工作 [Wang et al., 2023b] 表明，在前向过程中混入干净特征可以充当强正则信号，显著提升对抗迁移性。受此启发，我们提出面向 ViT 的策略：在每个 transformer block 处，在对抗 token 旁拼接少量来自干净样本的 token。这些干净 token 充当稳定锚点，帮助正则化网络中不断演化的对抗表示，促使模型保留更多可迁移的模式。

**结果。** 我们把采样比率 r 从 0.1 扩展到 0.8，结果见图 4。可以看到，加入干净 token 在多数目标模型上带来攻击成功率的一致提升，尤其在中等采样比率（如 r = 0.3 至 0.5）处。这证实干净 token 注入作为一种正则化形式，能够增强对抗迁移性。不过我们也注意到，过多地加入干净 token（如 r > 0.4）会导致收益递减或性能轻微下降。这提示在正则化与对抗信号失真之间存在权衡。总体而言，结果表明少量干净上下文就足以引导对抗优化走向可迁移的扰动。

![图 4 · 干净 token 正则化](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/assets/page-06-image-03.png)

**图 4.** 干净 token 正则化有效性的研究。

**通过 ghost MoE 使 FFN 多样化。** 由于训练时使用了 dropout，FFN 中的神经元具备一定程度的功能冗余与稳健性，使得在不显著性能下降的情况下可以走替代的推理路径。为引入更多可被利用的计算冗余来提升对抗迁移性，我们提出一种 ghost 混合专家（Mixture-of-Experts, MoE）设计。在该框架中，每个专家通过对原 FFN 施加不同的 dropout mask 实例化，实际上创建了多个共享参数、但激活不同神经元子集的稀疏子网络。ghost MoE 设计下的推理过程定义为：

MoE(z) = (1/q) Σ_{e=1}^{q} FFN_{θe}(z),  q ~ U(1, E)  (6)

其中 E 为专家数上限，θe 表示由随机采样的 dropout mask 引起的原 FFN 权重的第 e 个随机扰动配置。所有专家共享同一套底层参数，仅因随机掩码而激活的神经元不同。

**结果。** 我们把专家数上限 E 从 1 扩展到 5，并把神经元丢弃率从 0.1 变化到 0.5。图 5 的结果显示，增大 E 一致地提升性能，所有 E 配置下最佳结果都出现在丢弃率 0.3 处。更高的丢弃率需要更多专家来抵消表示坍塌造成的性能损失。这凸显了适度稀疏化与专家多样性对增强对抗迁移性的好处。然而，过度 dropout（如 0.5）会导致退化，说明多样性与特征保持之间同样存在权衡。

![图 5 · FFN 多样化](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/assets/page-06-image-04.png)

**图 5.** FFN 多样化有效性的研究。

**攻击前先鲁棒化 ViT 以获得更好迁移性。** 如 Bose 等人 [2020] 所观察到的，给定输入 x 及其标签 y，通过攻击一个鲁棒模型 f ∈ F 可以提升对抗样本的迁移性。这可表述为如下对抗博弈：

min_{f∈F} max_δ L(f(x + δ), y),  (7)

其中 δ 表示对抗扰动，L 为分类损失。受此启发，一个自然的想法是对代理 ViT 做对抗训练以提升其鲁棒性（最小化内层损失），然后用它生成能高效迁移到其他模型的扰动（最大化外层损失）。然而，对完整 ViT 做对抗训练因参数量巨大而代价高昂。

为解决这一挑战，我们提出一种测试时对抗训练策略：引入少量可优化 token 来鲁棒化 ViT，从而以显著降低的成本提升其可迁移攻击的效果。

具体地，在获得输入 x 的 patch 嵌入后，我们追加 Nr 个随机初始化的鲁棒化 token，得到嵌入序列 z = [z[CLS], z1 + p1, …, zN + pN, z^r_1, …, z^r_{Nr}]，其中 z^r = {z^r_i}^{Nr}_{i=1} 为可训练的鲁棒化 token。在每次迭代中，我们先为 x 生成对抗样本，并通过对抗训练更新 z^r。训练完成后，用 z^r 增强 ViT 的鲁棒性，再施以标准攻击生成可迁移的对抗扰动。总体目标为：

min_{z^r} max_δ L(f(x + δ; z^r), y).  (8)

不过，这种逐样本（instance-specific）的在线测试时训练仍然计算昂贵。为进一步降低开销，我们提出一种离线策略：在一个小型校准数据集 D 上学到一组通用的鲁棒化 token z^r。这组离线学到的 z^r 随后可拼接到任意输入的 token 序列上，提供通用的鲁棒性增强，而无需逐样本优化。通过预先计算这些 token，我们在保持强攻击性能的同时，显著降低了生成可迁移对抗样本的成本。

**结果。** 如表 1，我们评估鲁棒 token 数量对对抗迁移性的影响。动态与全局鲁棒 token 都能把攻击成功率最多提升 14%。具体地，仅用 10 个动态鲁棒 token 就已带来超过 4% 的成功率提升；随着 token 数增加，提升持续增长，最高达 14.24%。相比之下，离线学到的全局鲁棒 token 直到 200 个才开始起效，但最终表现更好，在 400 个时比动态方法高 1.43%。这说明攻击效率（包括计算开销、内存占用）与对抗迁移性之间存在权衡，实际应用中应仔细考虑。

**表 1.** 鲁棒 token 数量的研究。表中数值为各模型的平均攻击成功率。

| # Tokens | 1 | 10 | 20 | 50 | 100 | 200 | 400 |
|---|---|---|---|---|---|---|---|
| MI-FGSM | 54.09 | | | | | | |
| + Dynamic Robust Tokens | 52.89 | 58.45 | 60.09 | 62.68 | 63.29 | 66.68 | 68.33 |
| + Global Robust Tokens | 28.45 | 21.88 | 22.09 | 27.03 | 50.58 | 66.40 | 69.76 |

## 4 学习冗余化以提升对抗迁移性

如上所述，注意力与 FFN 模块中的计算冗余可以通过不同操作被放大，以提升对抗迁移性。为充分利用这些操作，我们提出在细粒度 transformer 块层面「学习冗余化 ViT」。具体地，我们训练一个随机变换策略，动态选择操作来使中间表示多样化，从而提升迁移性。

我们随机初始化一个采样矩阵 M ∈ R^{L×O}，其中 L 为 transformer 块数，O 为可能的操作 ϕ_o(·) 数。每个元素 M_{l,o} 表示在第 l 层选择操作 ϕ_o 的概率。在每次攻击迭代中，我们按 M 为每层采样 s < O 个操作，并把选中的操作集 {ϕ^l_1(·), …, ϕ^l_s(·)} 施加到代理 ViT 上。

为优化分布 M，我们把它视为一个类别策略，用 REINFORCE 估计器更新。目标是最大化期望对抗损失：

max_M E_{ϕ∼M}[ L(f(x + δ(ϕ)), y) ],  (9)

每个元素 M_{l,o} 的梯度为：

∇_{M_{l,o}} L = −E_{ϕ∼M}[ L(f(x + δ(ϕ)), y) · ∇_{M_{l,o}} log P(ϕ_l = ϕ_o | M_l) ].  (10)

由于 ϕ_l 从类别分布中采样，有 ∇_{M_{l,o}} log P(ϕ_l = ϕ_o) = (1/M_{l,o}) · 1[ϕ_l = ϕ_o]。通过这种基于梯度的更新，模型学会在线地、逐块地强调那些最能提升对抗迁移性的变换。

**译注**：式 (1) 中两个 MHA 项来自原文的残差写法，译本照抄未改。式 (4) 的 M 是注意力掩码，式 (9)–(10) 的 M 是逐层操作采样矩阵，两个 M 同形不同义，引用时须带上下文。表 1 的 MI-FGSM 基线 54.09 只有一列，译本按原文保留空白格；正文把「14%」「over 4%」与表内百分点混用，表 1 实际是绝对百分点（400 个动态 token 为 +14.24 点），详见速览。

<!-- 归档图片索引 -->

<details>
<summary>本章归档图片（6 张，均为论文排版装饰图标，非数据证据）</summary>

1. ![弓箭图标](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/assets/page-04-image-02.png)

2. ![弓箭图标](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/assets/page-05-image-01.png)

3. ![天平图标](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/assets/page-05-image-02.png)

4. ![弓箭图标](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/assets/page-06-image-01.png)

5. ![天平图标](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/assets/page-06-image-02.png)

6. ![天平图标](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/assets/page-07-image-01.png)

</details>
