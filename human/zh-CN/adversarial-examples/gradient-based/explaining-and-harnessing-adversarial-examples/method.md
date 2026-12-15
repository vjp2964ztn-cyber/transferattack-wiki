# 3–4 方法：对抗样本的线性解释与非线性模型的线性扰动

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/gradient-based/papers/explaining-and-harnessing-adversarial-examples/paper.pdf#page=2)

## 3 对抗样本的线性解释

我们先解释线性模型上对抗样本的存在。在许多问题中，单个输入特征的精度是有限的。例如数字图像通常每像素只用 8 位，因此丢弃了动态范围中低于 1/255 的全部信息。由于特征精度有限，只要扰动 $\eta$ 的每个元素都小于特征精度，分类器对输入 $x$ 与对抗输入 $\tilde{x}=x+\eta$ 作出不同反应就是不合理的。形式上，对于类别分隔良好的问题，只要 $\lVert\eta\rVert_\infty<\epsilon$，其中 $\epsilon$ 小到会被与问题相关的传感器或数据存储装置丢弃，我们就期望分类器给 $x$ 与 $\tilde{x}$ 分配同一个类。

考虑权重向量 $w$ 与对抗样本 $\tilde{x}$ 之间的点积：

$$
w^\top \tilde{x} = w^\top x + w^\top \eta.
$$

对抗扰动使激活值增加 $w^\top\eta$。在 $\eta$ 的最大范数约束下，取 $\eta=\operatorname{sign}(w)$ 可使这一增量最大。若 $w$ 有 $n$ 维、权重向量元素的平均幅值为 $m$，则激活值将增加 $\epsilon mn$。由于 $\lVert\eta\rVert_\infty$ 不随问题维数增长，而由 $\eta$ 扰动引起的激活变化可以随 $n$ 线性增长，因此对高维问题，我们可以对输入做许多极小的改动，它们累加起来成为输出上的一个巨大变化。可以把这理解为一种"意外隐写"：线性模型被迫只关注与其权重最对齐的那个信号，即便同时存在多个信号、且其他信号的幅值大得多。

这一解释表明，只要输入维数足够高，简单线性模型就可以有对抗样本。此前对对抗样本的解释诉诸神经网络的假设性质，例如其所谓的高度非线性。我们基于线性的假设更简单，并且也能解释为什么 softmax 回归易受对抗样本影响。

## 4 非线性模型的线性扰动

对抗样本的线性视角提示了一种快速生成它们的方法。我们假设神经网络过于线性，因而无法抵抗线性对抗扰动。LSTM（Hochreiter & Schmidhuber, 1997）、ReLU（Jarrett et al., 2009; Glorot et al., 2011）与 maxout 网络（Goodfellow et al., 2013c）都被有意设计成以非常线性的方式运作，以便更容易优化。sigmoid 网络等更非线性的模型也出于同样原因被精心调校，使其大部分时间处于非饱和、更线性的区间。这种线性行为提示：对线性模型做的廉价解析扰动，也应当能损伤神经网络。

![图 1](../../../../../wiki/adversarial-examples/gradient-based/papers/explaining-and-harnessing-adversarial-examples/assets/page-03-image-01.png)
![图 1](../../../../../wiki/adversarial-examples/gradient-based/papers/explaining-and-harnessing-adversarial-examples/assets/page-03-image-02.png)
![图 1](../../../../../wiki/adversarial-examples/gradient-based/papers/explaining-and-harnessing-adversarial-examples/assets/page-03-image-03.png)

**图 1.** 快速对抗样本生成应用于 ImageNet 上的 GoogLeNet（Szegedy et al., 2014a）的演示。通过加上一个元素等于代价函数对输入梯度各元素符号的、小到无法察觉的向量，我们就能改变 GoogLeNet 对该图像的分类。这里我们的 $\epsilon$ 取 .007，对应 8 位图像编码在 GoogLeNet 转换为实数之后的最小比特的幅值。

设 $\theta$ 为模型参数，$x$ 为模型输入，$y$ 为与 $x$ 关联的目标（对有目标的机器学习任务），$J(\theta,x,y)$ 为训练神经网络所用的代价。我们可以在 $\theta$ 的当前值附近对代价函数线性化，得到最大范数约束下的最优扰动

$$
\eta = \epsilon\operatorname{sign}\left(\nabla_x J(\theta,x,y)\right).
$$

我们称之为生成对抗样本的"快速梯度符号法"（fast gradient sign method）。注意所需梯度可以用反向传播高效计算。

我们发现该方法能可靠地让各种模型误分类其输入。在 ImageNet 上的演示见 Fig. 1。我们发现，取 $\epsilon=.25$ 时，浅层 softmax 分类器在 MNIST 测试集上的错误率达到 99.9%，平均置信度 79.3%（脚注 1）。在同样设置下，maxout 网络误分类了我们 89.4% 的对抗样本，平均置信度 97.6%。类似地，取 $\epsilon=.1$ 时，在使用卷积 maxout 网络处理预处理版本的 CIFAR-10 测试集时，我们得到 87.15% 的错误率，且分配给错误标签的平均概率为 96.6%（脚注 2）。还存在其他简单的对抗样本生成方法。例如我们还发现，把 $x$ 沿梯度方向旋转一个小角度，也能可靠地产生对抗样本。

这些简单廉价的算法能够生成被误分类的样本，这一事实支持了我们对对抗样本源于线性的解释。这些算法还可用于加速对抗训练，甚至只是用于分析已训练的网络。

> 脚注 1：这里使用的是取值区间为 [0, 1] 的 MNIST 像素值。MNIST 数据确实包含 0 或 1 之外的值，但图像本质上是二值的。每个像素大致编码"有墨"或"无墨"。这就为期望分类器能处理宽度 0.5 范围内的扰动提供了依据；事实上人类观察者可以毫无困难地阅读这类图像。
>
> 脚注 2：预处理代码见 https://github.com/lisa-lab/pylearn2/tree/master/pylearn2/scripts/papers/maxout ，其输出的标准差约为 0.5。
