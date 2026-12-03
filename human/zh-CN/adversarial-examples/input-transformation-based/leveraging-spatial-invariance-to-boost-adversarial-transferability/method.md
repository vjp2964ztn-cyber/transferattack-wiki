# 3. 方法

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/paper.pdf#page=3)

## 3.1 预备知识

设参数为 $\theta$ 的分类模型 $f$ 作为受害模型，干净输入图像为 $x$、真实标签为 $y$。攻击者的目标是构造对抗样本 $x^{adv}=x+\delta$ 使受害模型判断错误，即 $f(x^{adv};\theta)\neq y$，其中 $\delta$ 表示对抗扰动。为保证攻击的隐蔽性，对抗扰动应满足 $L_p$ 范数约束 $\|\delta\|_p\le\epsilon$。我们沿用此前工作 [33, 36, 40] 的做法，采用 $L_\infty$ 范数作为约束。于是对抗攻击可表述为如下优化问题：

$$
\arg\max_{x^{adv}} J(x^{adv}, y; \theta), \quad \text{s.t. } \|\delta\|_\infty \le \epsilon, \tag{1}
$$

其中 $J(\cdot)$ 表示损失函数。我们采用交叉熵损失，与其它输入变换类方法 [19, 33, 36] 保持一致。对于单步对抗攻击 FGSM，可用下式表示：

$$
x^{adv} = x + \epsilon \cdot \mathrm{sign}(\nabla_x J(x^{adv}, y; \theta)), \tag{2}
$$

其中 $\mathrm{sign}(\cdot)$ 为符号函数，表示作为对抗扰动的梯度方向。进一步，对于 FGSM 的迭代版本 I-FGSM，记步长为 $\alpha$，其中间迭代可表示如下：

$$
x_t^{adv} = \mathrm{clip}_{x,\epsilon}\left(x_{t-1}^{adv} + \alpha \cdot \mathrm{sign}(\nabla_{x_{t-1}^{adv}} J(x_{t-1}^{adv}, y; \theta))\right), \tag{3}
$$

其中 $\mathrm{clip}(\cdot)$ 表示像素裁剪函数，用于约束扰动范围。MI-FGSM 与输入变换类攻击方法结合后，可用下式表示：

$$
g_t = \mu \cdot g_{t-1} + \frac{\nabla_{x_{t-1}^{adv}} J(T(x_{t-1}^{adv}), y; \theta)}{\left\|\nabla_{x_{t-1}^{adv}} J(T(x_{t-1}^{adv}), y; \theta)\right\|_1},
$$
$$
x_t^{adv} = \mathrm{clip}_{x,\epsilon}\left(x_{t-1}^{adv} + \alpha \cdot \mathrm{sign}(g_t)\right), \tag{4}
$$

其中 $g_0=0$，$\mu$ 为衰减因子，$T(\cdot)$ 是来自输入变换类攻击的变换算子。在 MI-FGSM 中，$T(\cdot)$ 为恒等映射。鉴于 MI-FGSM 能有效跳出局部最优 [6]，本文方法将集成到该框架中。

## 3.2 动机

在图像分类任务中，模型表现出空间不变性 [14]：训练良好的模型无论物体处于图像中的哪个位置，都能正确分类。这与人类的感知方式一致。考虑到 DNN 的末端通常由全连接层构成，不同位置输入所提取的特征很可能相似。已有工作 [24, 44] 证明，即使不同模型的结构与参数并不相同，模型提取的特征也常常具有相同的特性。

由此我们断言：在训练良好的模型中，与输入图像类别相关联的权重同样具有空间不变性。这意味着 DNN 在不同位置上存在多样的行为模式。然而现有工作忽略了这一点：多数工作并不改变图像中正确物体所在的位置。因此，在输入空间中，许多位置上的行为模式从未被激活。这意味着所得到的对抗扰动只包含单一位置的行为模式，而忽略了其它位置上的行为模式。

本文的目标是激活单个模型在不同空间位置上的多样行为模式。具体而言，我们通过图像变换来实现这一点：借助特定的图像变换方法，希望对抗扰动能够包含不同空间位置上的多种行为模式，以增强攻击效果。同时，一些对抗攻击工作 [19, 33] 也已表明，从不同模型中提取出的显著共性特征对对抗样本的可迁移性影响更大。基于上述分析，我们在不同位置上激活多样的行为模式，以尽可能多地找到共性特征，从而增强对抗可迁移性。

## 3.3 空间不变性多样性

在设计图像变换方法时，须保证图像的语义信息不发生改变。例如猫的四肢应位于其身体下方，这也与人类的感知一致。因此，在利用模型的空间不变性时，不应改变图像的基本结构。在此基础上，我们选择两种方法来改变图像类别内容所处的位置：一种是随机图像填充，另一种是图像翻转。本文不考虑改变图像尺寸，因为某些模型的输入图像尺寸是固定的。因此，我们先对图像做下采样，再进行随机图像填充。为利用多尺度信息，我们把图像的下采样比例与中间迭代次数关联起来。

假设对图像进行 $N$ 次随机变换，则该次变换的下采样比例可表示为 $(1-\beta\cdot\frac{n}{N})$，其中 $n$ 表示当前迭代次数，$\beta$ 的取值范围限定在 0 与 1 之间。随着迭代次数增加，该比例逐渐减小，意味着图像尺寸也随之减小。在中间迭代过程中，变换后的图像呈现出多尺度特征。这一做法有助于在代理模型的不同尺度、不同位置上激活不同类型的行为模式。

对于图像翻转，视图像内容的不同存在两种情形。一种情形是图像内容不位于中心位置，此时翻转操作会改变图像内容的位置，这与我们的出发点一致。另一种情形是内容恰好位于图像中心，此时翻转虽未改变内容位置，但仍能激活模型的不同行为模式。根据实验我们发现，竖直翻转对对抗样本可迁移性的提升不如水平翻转，工作 [36] 中的实验也证明了这一点。因此，实现时我们选择水平翻转。如图 2 所示，我们对图像与图像块做随机翻转，以获取更多行为模式。

![图 2(a) 原始图像](../../../../../wiki/adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/assets/page-04-image-01.png)
![图 2(b) 线性融合图像](../../../../../wiki/adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/assets/page-04-image-02.png)
![图 2(c) 频域融合图像](../../../../../wiki/adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/assets/page-04-image-03.png)
![图 2(d) 变换后的图像](../../../../../wiki/adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/assets/page-04-image-04.png)

**图 2.** 使用所提出的输入变换方法 SID 得到的原始图像与变换后图像。

## 3.4 局部图像融合

我们发现，此前工作得到的对抗扰动通常只包含模型的单一行为模式，因为图像中只含有一个正确类别的物体。我们认为这种做法效率不高。为进一步利用空间不变性以获得更有效的对抗扰动，我们提出局部图像融合，使扰动包含更多行为模式。如图 2b 与图 2c 所示，我们通过所设计的方法，把图像自身融合到原图的随机位置上。这一做法有两个好处。第一，单张图像在多个位置上包含了正确类别的内容，因此通过增强该图像得到的对抗扰动包含多种行为模式。第二，局部图像融合不破坏图像的原始结构，保证语义信息不变，从而保证扰动的可用性。具体而言，我们设计了两种局部图像融合方式：线性融合与频域融合。

为保证在单张图像中同时使用两种融合方式，我们采用图像分块策略。具体而言，把图像划分为 $k\times k$ 个块。对每个块，以概率 $1-p$ 保持原状，以概率 $p$ 随机选择两种融合方式之一加以施加。对于线性融合，我们先把输入图像下采样到与局部图像块相同的尺寸，再对局部图像块与缩放后的图像做线性组合：

$$
x_{linear} = \omega \cdot x_{rescale} + (1-\omega)\cdot x_{block}, \quad \text{s.t. } 0\le\omega\le 1, \tag{5}
$$

其中 $\omega$ 为线性融合的权重，$x_{rescale}$ 为缩放后的输入图像，$x_{block}$ 为局部图像块，$x_{linear}$ 为线性融合图像块。线性融合图像如图 2b 所示。对于频域融合，我们同样把输入图像缩放到与图像块相同的尺寸，然后把图像块的低频内容与缩放图像的高频内容相结合：

$$
x_{frequency} = \mathrm{IDCT}\left(\mathrm{HP}(\mathrm{DCT}(x_{rescale})) + \mathrm{LP}(\mathrm{DCT}(x_{block}))\right), \tag{6}
$$

其中 $\mathrm{DCT}(\cdot)$ 为离散余弦变换，$\mathrm{IDCT}(\cdot)$ 为逆离散余弦变换，$\mathrm{HP}(\cdot)$ 为高通滤波器，$\mathrm{LP}(\cdot)$ 为低通滤波器，$x_{frequency}$ 为频域融合图像块。频域融合图像如图 2c 所示。

通过把全局信息与局部图像块融合，增强后的图像尽可能多地激活了代理模型中与输入图像相关的行为模式。此外，无论采用哪种融合方式，我们都力求在嵌入信息的同时保持全局图像的一致性，确保其语义内容不变。为简化表述，我们用如下记号表示第 3.3 节与第 3.4 节所介绍的变换方法：

$$
x_{aug} = T(x, \beta, n, k, p, \omega), \tag{7}
$$

其中 $x_{aug}$ 为变换后的图像，$T(\cdot)$ 为最终的变换方法。变换后的图像如图 2d 所示。我们把式 (7) 集成到 MI-FGSM 中，算法总结见算法 1。

**算法 1：空间不变性多样性（Spatial Invariance Diversity）**

**输入：** 参数为 $\theta$ 的分类器 $f$；干净输入图像 $x$ 及其真实标签 $y$；迭代次数 $T$；扰动最大范围 $\epsilon$；图像变换次数 $N$；衰减因子 $\mu$；下采样因子权重 $\beta$；图像块数量 $k$；图像块融合概率 $p$；线性融合权重 $\omega$。

**输出：** 对抗样本 $x^{adv}$。

1. $\alpha = \epsilon/T$，$g_0 = 0$，$x_0^{adv} = x$；
2. **for** $t = 1 \to T$ **do**
3. 　**for** $n = 1 \to N$ **do**
4. 　　取得变换输出：$x'_i = T(x_t^{adv}, \beta, n, k, p, \omega)$
5. 　　计算梯度：$g'_i = \nabla_{x_t^{adv}} J(x'_i, y; \theta)$
6. 　**end for**
7. 　计算平均梯度：$g' = \frac{1}{N}\sum_{i=1}^{N} g'_i$
8. 　更新动量：$g_t = \mu\cdot g_{t-1} + \frac{g'}{\|g'\|_1}$
9. 　更新对抗样本：$x_t^{adv} = \mathrm{clip}_{x,\epsilon}\left(x_{t-1}^{adv} + \alpha\cdot\mathrm{sign}(g_t)\right)$
10. **end for**
11. **return** $x_T^{adv}$。
