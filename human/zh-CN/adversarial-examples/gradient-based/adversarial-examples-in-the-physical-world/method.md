# 2 方法：对抗图像的生成

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/gradient-based/papers/adversarial-examples-in-the-physical-world/paper.pdf#page=3)

本节描述我们在实验中使用的各种对抗样本生成方法。需要强调的是，所述方法没有一个能保证生成的图像会被误分类。尽管如此，我们把所有生成的图像都称为"对抗图像"。

本文余下部分使用如下记号：

- $X$ —— 一张图像，通常是三维张量（宽 × 高 × 通道）。本文假设像素取值为 $[0,255]$ 区间内的整数。
- $y_{true}$ —— 图像 $X$ 的真实类别。
- $J(X,y)$ —— 神经网络在给定图像 $X$ 与类别 $y$ 时的交叉熵代价函数。我们有意省略代价函数中的网络权重（及其他参数）$\theta$，因为在本文语境中假设它们已固定（为训练机器学习模型所得的值）。对带 softmax 输出层的神经网络，施加于整数类别标签的交叉熵代价函数等于给定图像时真实类别的负对数概率：$J(X,y)=-\log p(y|X)$，下文会用到这一关系。
- $\operatorname{Clip}_{X,\epsilon}\{X'\}$ —— 对图像 $X'$ 做逐像素裁剪、使结果落在源图像 $X$ 的 $L_\infty$ $\epsilon$-邻域内的函数。精确的裁剪公式如下：

$$
\operatorname{Clip}_{X,\epsilon}\{X'\}(x,y,z) = \min\left\{255, X(x,y,z)+\epsilon, \max\left\{0, X(x,y,z)-\epsilon, X'(x,y,z)\right\}\right\}
$$

其中 $X(x,y,z)$ 是图像 $X$ 在坐标 $(x,y)$ 处第 $z$ 个通道的取值。

## 2.1 快速方法

Goodfellow et al.（2014）描述的最简单的对抗图像生成方法之一，其动机是线性化代价函数，并在 $L_\infty$ 约束下求解使代价最大的扰动。这可以用闭式完成，代价是一次反向传播：

$$
X^{adv} = X + \epsilon\operatorname{sign}\left(\nabla_X J(X,y_{true})\right)
$$

其中 $\epsilon$ 是待选超参数。

本文称该方法为"快速"方法，因为它不需要迭代过程来生成对抗样本，因而比其他所考虑的方法快得多。

## 2.2 基础迭代方法

我们引入一种扩展"快速"方法的直接做法——以小步长多次施加它，并在每一步后裁剪中间结果的像素值，以确保它们位于原图像的 $\epsilon$-邻域内：

$$
X^{adv}_0 = X, \quad X^{adv}_{N+1} = \operatorname{Clip}_{X,\epsilon}\left\{X^{adv}_N + \alpha\operatorname{sign}\left(\nabla_X J(X^{adv}_N, y_{true})\right)\right\}
$$

在我们的实验中取 $\alpha=1$，即每一步对每个像素的值只改 1。我们把迭代次数选为 $\min(\epsilon+4, 1.25\epsilon)$。这个迭代次数是启发式选取的；它足以让对抗样本到达 $\epsilon$ 最大范数球的边界，同时又足够受限，使实验的计算开销可控。

下文称该方法为"基础迭代"方法。

## 2.3 迭代最小置信类方法

到目前为止描述的两种方法都只是试图提高正确类别的代价，而没有指定模型应当选哪个错误类别。对 MNIST 与 CIFAR-10 这类类别数少、各类之间高度可分的数集，这样的方法已经够用。在 ImageNet 上，类别数多得多，且类间差异的重要程度参差不齐，这些方法可能产生无趣的误分类，例如把一种雪橇犬误认成另一种雪橇犬。为制造更有趣的错误，我们引入**迭代最小置信类方法**。

这种迭代方法试图生成一张会被分类为某个指定目标类别的对抗图像。作为目标类别，我们选择训练好的网络在图像 $X$ 上预测的最小置信类：

$$
y_{LL} = \arg\min_y \left\{p(y|X)\right\}.
$$

对训练良好的分类器，最小置信类通常与真实类别高度不同，因此这种攻击方法会产生更有趣的错误，例如把狗误认成飞机。

为生成被分类为 $y_{LL}$ 的对抗图像，我们沿 $\operatorname{sign}\left\{\nabla_X\log p(y_{LL}|X)\right\}$ 的方向做迭代，从而最大化 $\log p(y_{LL}|X)$。对使用交叉熵损失的神经网络，后一表达式等于 $\operatorname{sign}\left\{-\nabla_X J(X,y_{LL})\right\}$。于是得到如下过程：

$$
X^{adv}_0 = X, \quad X^{adv}_{N+1} = \operatorname{Clip}_{X,\epsilon}\left\{X^{adv}_N - \alpha\operatorname{sign}\left(\nabla_X J(X^{adv}_N, y_{LL})\right)\right\}
$$

对这一迭代过程，我们使用与基础迭代方法相同的 $\alpha$ 和相同的迭代次数。

下文称该方法为"最小置信类"方法，简称"l.l. class"。

## 2.4 对抗样本生成方法的比较

![图 2](../../../../../wiki/adversarial-examples/gradient-based/papers/adversarial-examples-in-the-physical-world/assets/page-06-image-01.png)
![图 2](../../../../../wiki/adversarial-examples/gradient-based/papers/adversarial-examples-in-the-physical-world/assets/page-06-image-02.png)

**图 2.** 在不同对抗方法与不同 $\epsilon$ 下，Inception v3 的 top-1 与 top-5 精度，并与"干净图像"（数据集中的未修改图像）对比。精度在 ImageNet 数据集的全部 50,000 张验证图像上计算。这些实验中 $\epsilon$ 从 2 变到 128。

如上所述，对抗图像并不保证真的会被误分类——有时攻击者赢，有时机器学习模型赢。我们对各种对抗方法做了实验比较，以了解生成图像上的实际分类精度，以及各方法所利用的扰动类型。

实验在 ImageNet 数据集（Russakovsky et al., 2014）的全部 50,000 个验证样本上进行，使用预训练的 Inception v3 分类器（Szegedy et al., 2015）。对每张验证图像，我们用不同方法和不同 $\epsilon$ 值生成对抗样本。对每一组方法与 $\epsilon$，我们在全部 50,000 张图像上计算分类精度。我们还计算了全部干净图像上的精度，作为基线。

各种对抗方法在干净图像与对抗图像上的 top-1、top-5 分类精度汇总于图 2。生成的对抗图像示例见附录图 5 与图 4。

如图 2 所示，即使取最小的 $\epsilon$ 值，快速方法也使 top-1 精度下降一半、top-5 精度下降约 40%。随着 $\epsilon$ 增大，快速方法生成的对抗图像上的精度在 $\epsilon=32$ 之前大致保持同一水平，随后随 $\epsilon$ 增大到 128 而缓慢降到接近 0。这可以解释为：快速方法给每张图像加上按 $\epsilon$ 缩放的噪声，因此较大的 $\epsilon$ 实际上破坏了图像内容，使其连人类也无法辨认，见图 5。

另一方面，迭代方法利用精细得多的扰动，即使 $\epsilon$ 较大也不会破坏图像，同时以更高的比率迷惑分类器。在 $\epsilon<48$ 时，基础迭代方法能生成更好的对抗图像；但随着 $\epsilon$ 增大，它无法进一步提升。"最小置信类"方法即使 $\epsilon$ 相对较小，也能破坏大多数图像的正确分类。

我们把后续所有实验限制在 $\epsilon\leq 16$，因为这样的扰动只会被感知为轻微噪声（如果被感知到的话），而对抗方法在干净图像的这个 $\epsilon$-邻域内就能产生相当数量的误分类样本。
