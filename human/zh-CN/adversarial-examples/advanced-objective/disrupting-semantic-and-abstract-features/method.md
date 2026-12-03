# 3. 方法

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/paper.pdf#page=3)

## 3.1 预备知识

给定参数为 $\theta$ 的分类器 $f(x;\theta)$，其中 $x$ 是真实标签为 $y$ 的干净图像。对抗攻击的目标是给干净图像加上不可察觉的扰动，构造出满足 $\|x^{adv}-x\|_p\le\epsilon$ 且能误导分类器的对抗样本 $x^{adv}$，即 $f(x^{adv};\theta)\neq y$。对抗样本的生成可写为如下优化问题：

$$
x^{adv}=\arg\max_{x'} J(x',y;\theta),\quad \text{s.t. } \|x'-x\|_p\le\epsilon, \tag{1}
$$

其中 $J(\cdot)$ 表示目标损失函数（例如交叉熵损失），$\epsilon$ 表示施加于图像的扰动上界。为与先前工作 [5, 22] 保持一致，本文关注无目标攻击，并取 $p=\infty$。

## 3.2 动机

由于 DNN 往往共享相似的特征 [54]，基于特征的攻击 [17, 64] 旨在破坏中间层特征以提升对抗迁移性。现有特征级攻击 [49, 63] 主要用一个权重矩阵来扰动特征，该矩阵在若干变换图像上计算，用以识别重要特征。我们观察到，这类攻击主要操纵**语义信息**来确定重要特征。从频域角度看，自然图像中大部分语义信息位于频谱的低频成分 [12, 40]。然而许多研究 [41, 50] 表明，CNN 倾向于依赖高频成分进行预测，而高频成分与图像中的抽象信息（如纹理、边缘）相关。基于上述分析，我们注意到当前特征级攻击主要从语义信息推导权重矩阵，这可能限制了对抗迁移性。这促使我们探索：联合扰动图像的语义（低频）信息与抽象（高频）信息来生成权重矩阵，能否提升对抗迁移性。

为验证高频成分在识别关键特征（决定对抗迁移性）中的作用，我们按照 FIA [49] 的方法，在高频成分上加入随机噪声来计算权重矩阵。具体而言，我们从频谱右下角向左上角逐步扩展一个方形扰动区域，从而覆盖更宽的高频带。对尺寸为 $299\times 299\times 3$ 的输入图像，我们把高频区域定义为频谱图右下角一个 $\tau\times\tau$ 的方形区域，其中 $\tau\in\{40,140,240\}$。我们以 MIM 作为主干攻击，在 Inc-v3 上生成对抗样本，并在 4.1 节所述的其它七个模型上评测。

图 2(a) 给出实验结果。可以看到，相比基线，扰动高频区域在攻击七个模型时取得了更高的成功率；并且随着扰动区域扩大，攻击性能有明显提升。这些结果印证了我们的假设：破坏承载抽象信息的高频成分，对于有效定位能提升可迁移性的关键特征起着关键作用；扩大频率成分的扰动范围，也有助于生成更可迁移的对抗样本。

![page-04-image-01.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-04-image-01.png)
![page-04-image-02.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-04-image-02.png)
![page-04-image-03.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-04-image-03.png)
![page-04-image-04.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/assets/page-04-image-04.png)

*图 2：扰动不同大小的高频成分时的攻击性能，以及对应恢复图像的可视化。（PDF 第 4 页的四个位图碎片，原文为 (a)(b) 两个面板；碎片未标注子图号，需回看原页。）*

## 3.3 频域扰动

基于上述分析，破坏高频成分有利于生成对抗样本。高频成分一般对应纹理、边缘等抽象特征，低频成分则对应语义特征。因此，扰动整个频谱可以同时干扰语义特征与抽象特征。需要注意的是，低频成分——尤其是频谱左上角的元素——对语义特征至关重要，即便很小的扰动也会显著改变语义特征，使恢复出的图像与原图相差甚远。受 Admix 技术 [45] 启发，我们提出一种在频域操作的新方法 Self-Mix，它能在有效破坏判别性特征的同时保留图像的语义内容。具体而言，记 $\mathcal{D}$ 与 $\mathcal{D}^{-1}$ 分别为离散余弦变换（DCT）及其逆变换（IDCT）。给定输入图像 $x$，先计算其频率表示 $\mathcal{D}(x)$，再在频谱域按角度 $\beta$ 做随机旋转；随后将旋转后的频谱与原频谱组合成新的表示，用 $\mathcal{D}^{-1}$ 变换回空间域。该过程可写为：

$$
\mathrm{Self\text{-}Mix}(x,\mu,\beta)=\mathcal{D}^{-1}\left[\mathcal{D}(x)+\mu\cdot\mathcal{R}\big(\mathcal{D}(x),\beta\big)\right], \tag{2}
$$

其中 $\mu\in[0,1]$ 为混合强度，$\mathcal{R}(\cdot)$ 表示旋转操作。由于加入的频谱来自原频谱，且原频谱占主导地位，这一做法可保证经 IDCT 恢复的图像不会丢失大量内容。

## 3.4 平衡语义与抽象特征的破坏

尽管 Self-Mix 能同时扰动抽象特征与语义特征，但它对两者的扰动强度并不相等。如图 2(b) 所示，破坏高频成分对图像语义内容影响很小。在频域中，低频信息的占比远小于高频信息；而且 Self-Mix 在频谱上的操作对语义特征只造成轻微扰动。因此，若在整个频域上直接施加同等强度的扰动，抽象特征与语义特征的被扰动程度就会失衡：抽象特征被过度关注，而语义特征在识别关键特征时获得的关注不足。换言之，攻击者破坏了更多抽象特征，留下较大比例的语义特征未被改变。这可能使精心设计的对抗样本可迁移性下降。因此，在这两类特征的扰动之间取得平衡至关重要。

为此，我们在施加 Self-Mix 之前，先对干净图像做额外变换以破坏其语义信息。具体而言，我们把原图任意划分为 $n_b\times n_b$ 个块，随机用其它类别图像的块替换。该操作称为 BlockMix，定义如下：

$$
\mathrm{BlockMix}(x,\tilde{x})_{i,j}=
\begin{cases}
\tilde{x}_{i,j}, & \text{以概率 } 1-p,\\
x_{i,j}, & \text{以概率 } p,
\end{cases} \tag{3}
$$

其中 $\mathrm{BlockMix}(x,\tilde{x})_{i,j}$ 表示位置 $(i,j)$ 处的结果块，$x_{i,j}$ 是原图 $x$ 中的块，$\tilde{x}_{i,j}$ 是取自另一类别图像 $\tilde{x}$ 的块。

注意，BlockMix 主要通过改变图像内容来破坏语义信息；随后的 Self-Mix 同时扰动高、低频成分，在扭曲抽象特征的同时也扭曲部分语义细节。两者结合，就在破坏抽象特征与语义特征之间取得平衡，使识别关键特征时两者都获得适当关注。

**算法 1　语义与抽象特征破坏（SAFER）**

输入：干净图像 $x$ 及其真实标签 $y$，分类模型 $f$。
参数：目标层 $k$、保留概率 $p$、混合强度 $\mu$、旋转角度 $\beta$、集成次数 $N$、最大扰动 $\epsilon$、迭代次数 $T$。
输出：对抗样本 $x^{adv}_T$。

1. 令 $\Delta=0$，$g_0=0$，$\mu=1$，$\alpha=\epsilon/T$
2. **for** $n=0$ **to** $N-1$ **do**　⊳ 计算权重矩阵
3. 　从其它类别随机采样一张图像 $\tilde{x}$
4. 　$x_B=\mathrm{BlockMix}(x,\tilde{x})$
5. 　$x_{SM}=\mathrm{Self\text{-}Mix}(x_B,\mu,\beta)$
6. 　$\Delta\leftarrow\Delta+\dfrac{\partial J(x_{SM},y;\theta)}{\partial f_k(x)}$
7. **end for**
8. $\Delta\leftarrow\Delta/\|\Delta\|_2$
9. 构造目标：$L(x^{adv})=\sum\left(\Delta\odot f_k(x^{adv})\right)$
10. $x^{adv}_0=x$　⊳ 用 MIM 更新 $x^{adv}$
11. **for** $t=0$ **to** $T-1$ **do**
12. 　$g_{t+1}=\mu\cdot g_t+\dfrac{\nabla_x L(x^{adv}_t)}{\|\nabla_x L(x^{adv}_t)\|_1}$
13. 　$x^{adv}_{t+1}=\mathrm{Clip}_{x,\epsilon}\left(x^{adv}_t-\alpha\cdot\mathrm{sign}(g_{t+1})\right)$
14. **end for**
15. **return** $x^{adv}_T$

*译注：算法第 1 行的 $\mu=1$ 指 MIM 的衰减因子，第 5 行 Self-Mix 的 $\mu$ 指混合强度（4.1 节取 0.4）。原文两处使用同一符号，伪码未作区分。*

## 3.5 攻击算法

基于上述对语义特征与抽象特征的扰动过程，我们把提出的攻击称为语义与抽象特征破坏（SAFER）。具体而言，我们通过先 BlockMix、再 Self-Mix 得到多张变换输入图像。之后沿用 FIA 的策略，把变换图像中间层特征的梯度平均作为权重矩阵，用以衡量特征重要性，从而突出对分类持续关键的那些语义特征与抽象特征。然后，我们以权重矩阵与特征谱的逐元素乘积之和作为新的目标函数，并采用 MIM 作为主干攻击来引导对抗样本 $x^{adv}$ 的生成。该目标函数可概括为：

$$
L(x^{adv})=\sum\left(\Delta\odot f_k(x^{adv})\right), \tag{4}
$$

其中 $\Delta$ 是权重矩阵，$f_k(x^{adv})$ 是第 $k$ 层特征。通过显式鼓励同时破坏抽象特征与语义特征的扰动，SAFER 显著提升了对抗迁移性。整体流程见算法 1。
