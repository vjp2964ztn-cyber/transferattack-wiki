# 3. 方法

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=3)

本节我们先介绍预备知识与动机，然后详细描述我们的 BSR，并总结 RLFAT [32] 与 BSR 的区别。

## 3.1. 预备知识

给定参数为 $\theta$ 的受害模型 $f$，以及带真实标签 $y$ 的干净图像 $x$，攻击者的目标是生成一个与原始图像 $x$ 无法区分的对抗样本 $x^{adv}$（即 $\|x^{adv}-x\|_p \le \epsilon$），但能欺骗受害模型，即 $f(x^{adv};\theta) \ne f(x;\theta)=y$。这里 $\epsilon$ 是扰动预算，$\|\cdot\|_p$ 是 $\ell_p$ 范数距离。本文采用 $\ell_\infty$ 距离，以与现有工作保持一致。为生成这样的对抗样本，攻击者通常最大化目标函数，这可形式化为：

$$
x^{adv} = \arg\max_{\|x^{adv}-x\|_p \le \epsilon} J(x^{adv}, y; \theta),
\tag{1}
$$

其中 $J(\cdot)$ 是对应的损失函数（例如交叉熵损失）。例如，FGSM [8] 通过在梯度符号方向上加入一个小扰动来更新良性样本：

$$
x^{adv} = x + \epsilon \cdot \mathrm{sign}(\nabla_x J(x, y; \theta)).
\tag{2}
$$

FGSM 能高效地构造对抗样本，但攻击性能较差。因此，I-FGSM [14] 把 FGSM 扩展为迭代版本，它以步长 $\alpha$ 反复加入小扰动来迭代更新对抗样本：

$$
x_t^{adv} = x_{t-1}^{adv} + \alpha \cdot \mathrm{sign}(\nabla_{x_{t-1}^{adv}} J(x_{t-1}^{adv}, y; \theta)),
\tag{3}
$$

其中 $x_0^{adv}=x$。考虑到 I-FGSM 的迁移性较差，MI-FGSM [3] 把动量整合进梯度，以获得迁移性更强的对抗样本：

$$
g_t = \mu \cdot g_{t-1} + \frac{\nabla_{x_{t-1}^{adv}} J(x_{t-1}^{adv}, y; \theta)}{\|\nabla_{x_{t-1}^{adv}} J(x_{t-1}^{adv}, y; \theta)\|_1},
$$
$$
x_t^{adv} = x_{t-1}^{adv} + \alpha \cdot \mathrm{sign}(g_t), \quad g_0 = 0,
\tag{4}
$$

其中 $\mu$ 是衰减因子。设 $T$ 是一个变换算子，现有的基于输入变换的攻击往往被整合进 MI-FGSM 以提升对抗迁移性，即在式 (4) 中采用 $\nabla_{x_{t-1}^{adv}} J(T(x_{t-1}^{adv}), y; \theta)$。

## 3.2. 动机

尽管不同模型可能具有不同的参数与架构，它们在图像识别任务上学到的特征常常存在共性 [31, 56]。在本工作中，我们假设：针对这些显著特征的对抗扰动对对抗迁移性有更大的影响。Wu 等人 [49] 发现扰乱注意力热图可以增强迁移性，这也支持了我们的假设。直观上，当对抗样本的注意力热图在多个模型上表现出一致性时，预期会获得更好的对抗迁移性。为探索这一想法，我们首先评估若干基于输入变换的攻击由 Grad-CAM [28] 生成的注意力热图的一致性。遗憾的是，如图 2 所示，对抗样本在白盒模型上的注意力热图与在目标黑盒模型上的注意力热图不同，导致对抗迁移性受限。这一发现促使我们研究一个新问题：

**我们怎样才能生成在不同模型上具有一致注意力热图的对抗样本？**

为保持注意力热图在多个模型上的一致性，一种直接的做法是利用从不同模型获得的关于输入图像的梯度来优化对抗扰动，即所谓的集成攻击 [19]。通过纳入来自多个模型的梯度——每个梯度都对应其对同一输入图像的注意力热图——集成攻击有助于消除注意力热图之间的方差，从而提升迁移性。然而在实践中，访问多个模型往往既困难又昂贵，使用单个代理模型更为可行。在本工作中，我们探索如何在单个模型上借助输入变换获得具有不同注意力热图的梯度。借助这样的变换，我们可以优化扰动以消除各种变换图像的注意力热图之间的方差，从而增强注意力热图的一致性与对抗迁移性。

[原始 PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=4)

[图 2，PDF 第 4 页]

![page-04-image-01.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-04-image-01.png)
![page-04-image-02.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-04-image-02.png)
![page-04-image-03.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-04-image-03.png)
![page-04-image-04.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-04-image-04.png)
![page-04-image-05.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-04-image-05.png)
![page-04-image-06.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-04-image-06.png)
![page-04-image-07.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-04-image-07.png)
![page-04-image-08.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-04-image-08.png)
![page-04-image-09.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-04-image-09.png)
![page-04-image-10.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-04-image-10.png)
![page-04-image-11.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-04-image-11.png)
![page-04-image-12.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-04-image-12.png)
![page-04-image-13.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-04-image-13.png)
![page-04-image-14.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/assets/page-04-image-14.png)

**图 2.** 由各种输入变换生成的对抗样本的注意力热图，使用 Grad-CAM 生成。

## 3.3. 块打乱与旋转

只有单个源模型时，我们必须在计算梯度时变换输入图像，以获得多样的注意力热图。因此，我们应当解决这个问题：

**如何变换图像，以扰乱单个源模型上的注意力热图？**

注意力热图突出了有助于深度模型做出准确预测的显著特征。就人类感知而言，我们能够依据部分视觉线索识别物体，即使它们被其它物体部分遮挡。例如，只观察猫身体的一部分（例如头部）我们就能认出这是一只猫。这一观察促使我们采用把注意力引向主体特定区域的图像变换，从而在单个模型上改变注意力热图。直观上，随机部分遮挡物体可以迫使深度模型关注剩余的物体，从而产生各种注意力热图。然而，遮挡物体会导致图像中的信息损失，使被遮挡块的梯度失去意义。因此，这会降低攻击的效率与有效性。

另一方面，当物体被其它元素部分遮挡时，人类不仅能够识别物体可见的部分，还能在脑中重建被遮挡的部分，这是一种非凡的能力。这一认知过程归因于我们对物体内部固有内在关系的感知，例如理解马的腿位于其身体下方。认识到内在关系对人类感知的重要性，我们尝试破坏这些关系以影响注意力热图。具体而言，我们把图像切分为若干块并打乱这些块，以构造在外观上与原图明显不同的新图像。正如预期，如图 1 所示，即使在把注意力热图恢复到与原图对应之后，变换图像上的注意力热图同样被扰乱。因此，我们可以破坏内在关系以获得更多样的注意力热图，从而提升对抗迁移性。

**算法 1 块打乱与旋转**

**输入**：参数为 $\theta$ 的分类器 $f$、损失函数 $J$；带真实标签 $y$ 的原始样本 $x$；扰动幅度 $\epsilon$；迭代次数 $T$；衰减因子 $\mu$；变换图像数 $N$；块数 $n$；旋转的最大角度 $\tau$。

**输出**：一个对抗样本 $x^{adv}$。

1: $\alpha = \epsilon / T$，$g_0 = 0$
2: **for** $t = 1 \to T$ **do**
3: 　　生成若干张变换图像：$T(x^{adv}, n, \tau)$
4: 　　按式 (6) 计算平均梯度 $\bar{g}_t$：
5: 　　按如下方式更新动量 $g_t$：

$$
g_t = \mu \cdot g_{t-1} + \frac{\bar{g}_t}{\|\bar{g}_t\|_1}
$$

6: 　　按如下方式更新对抗样本：

$$
x_t^{adv} = x_{t-1}^{adv} + \alpha \cdot \mathrm{sign}(g_t)
\tag{5}
$$

7: **end for**
8: **return** $x_T^{adv}$

为实现这一目标，我们提出一种新的输入变换 $T(x,n,\tau)$，它把图像随机切分为 $n \times n$ 个块，随后随机打乱这些块。为进一步破坏内在关系，每个块被独立旋转一个位于 $-\tau \le \beta \le \tau$ 度范围内的角度。在每个块的旋转过程中，超出图像边界的部分被去除，由此产生的空缺以零填充。

借助变换 $T(x,n,\tau)$，与从各种模型获得的注意力热图相比，我们可以获得更多样的注意力热图。因此，强化热图的一致性（较难）有助于得到跨模型一致的注意力（较易）。这促使我们采用变换 $T(x,n,\tau)$ 进行梯度计算，以获得更一致的热图。请注意，变换 $T(x,n,\tau)$ 无法保证所有变换图像都被正确分类（在 Inc-v3 上约为 86.8%）。为消除内在关系破坏所引入的方差，我们按如下方式计算 $N$ 张变换图像上的平均梯度：

$$
\bar{g} = \frac{1}{N} \sum_{i=0}^{N} \nabla_{x^{adv}} J(T(x^{adv},n,\tau), y; \theta).
\tag{6}
$$

[原始 PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=5)

输入变换 $T(x,n,\tau)$ 对任何现有攻击都是通用的。这里我们把它整合进 MI-FGSM，记为块打乱与旋转（Block Shuffle and Rotation，BSR），并在算法 1 中总结该算法。

> **译注**：
> 1. 式 (6) 在 PDF 文本层中 $\theta$ 之后多出一个右括号（`θ)). (6)`），此处按公式结构写作一个右括号；求和上下限 $i=0$ 至 $N$ 与系数 $1/N$ 照原文保留。
> 2. 跨页：§3.2 末段（"在本工作中，我们探索如何在单个模型上……"）起于 PDF 第 3 页右栏、结束于第 4 页左栏，分页点在 "using input transformation" 与 "With such transformation" 之间；为不拆分原段落，第 4 页的页码链接与图 2 置于该段之后（图 2 本身浮于第 4 页顶部）。
> 3. 算法 1 在原 PDF 第 4 页右栏是浮动框，排版上插在"另一方面……"这段的第二行与第三行之间。为不拆散原段落，译文把该框整块放在该段之后。
> 4. 跨页：§3.3 自 PDF 第 4 页右栏起、跨至第 5 页左栏。上一段（"借助变换 $T(x,n,\tau)$……"）起于第 4 页并跨页结束于第 5 页，含 86.8% 的那句位于第 5 页；为不拆分该段，第 5 页的页码链接置于下一起始于第 5 页的段落之前。

## 3.4. BSR 与 RLFAT 的比较

Song 等人 [32] 提出面向对抗训练的鲁棒局部特征（Robust Local Features for Adversarial Training，RLFAT），通过最小化原始图像与块打乱图像的高层特征之间的距离来获得更好的泛化性。由于 RLFAT 同样打乱图像块，我们如下强调 BSR 与 RLFAT 的区别：

- **目标。** BSR 旨在生成迁移性更强的对抗样本，而 RLFAT 提升对抗训练的泛化性。
- **策略。** BSR 打乱并旋转图像块，而 RLFAT 只打乱块。
- **用法。** BSR 直接采用变换图像进行梯度计算以构造对抗样本，而 RLFAT 把它当作原始图像的正则项。

凭借不同的目标、策略与用法，BSR 无疑应当是一种新的、新颖的基于输入变换的攻击，能有效提升对抗迁移性。
