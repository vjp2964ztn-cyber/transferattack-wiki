# 3 方法

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/gradient-based/papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=3)

给定分类器 f(x): x ∈ X → y ∈ Y，它为输入 x 输出预测标签 y。我们的目标是构造一个与 x 视觉上难以区分、却会被分类器误判的对抗样本 x*，即 f(x*) ≠ y。该目标可写成优化问题：

$$\arg\max_{x^{*}} \; \ell\,(x^{*}, y), \quad \text{s.t.} \;\; \lVert x^{*} - x \rVert_{p} \le \epsilon \tag{1}$$

其中损失函数 ℓ(·, ·) 通常是交叉熵损失，ℓ_p 范数度量 x 与 x* 的差异。本文与文献惯例一致，取 p = ∞。I-FGSM 是求解式 (1) 的常用方法，它沿梯度方向以小步长 α 迭代地加入扰动：

$$x^{*}_{t+1} = x^{*}_{t} + \alpha \cdot \mathrm{sign}\left(\nabla_{x^{*}_{t}} \ell\,(x^{*}_{t}, y; \theta)\right) \tag{2}$$

然而在黑盒设定下，无法获得损失函数对输入 x 的梯度。因此常见做法是借助一个白盒代理模型来生成能够有效迁移的对抗样本，即尽可能成功地攻击尽可能多的未见目标模型。

## 3.1 特征置换攻击（FPA）

我们假设 CNN 在捕捉长程依赖方面的固有局限是异质对抗迁移性的主要障碍，据此提出的特征置换攻击（Feature Permutation Attack，FPA）通过一个零 FLOP、零参数的虚拟层引入长程特征依赖。这个虚拟层可以插在任意代理 CNN 的任意卷积层之前或之后。为形式化地定义特征置换（feature permutation，FP）操作，我们先把卷积操作写成：

$$Y(m, n, t) = \sum_{k}\sum_{i}\sum_{j} X(m+i,\, n+j,\, k) \cdot F(i, j, k, t) \tag{3}$$

其中 X(m, n, k) 是输入特征图在空间位置 (m, n)、输入通道 k 上的取值，Y(m, n, t) 是输出特征图在空间位置 (m, n)、输出通道 t 上的取值，F(·) 是滤波器。对 FPA 而言，我们在代理模型的第 l 层之前插入一个 FP 层，它以概率 p 与通道比例 γ 重新组织特征图中的像素位置。FP 操作 P(·) 可表示为：

$$Y(m, n, t) = \sum_{k}\sum_{i}\sum_{j} P\big(X(m+i,\, n+j,\, k)\big) \cdot F(i, j, k, t) \tag{4}$$

其中

$$P\big(X(m+i,\, n+j,\, k)\big) = \begin{cases} \pi X(m+i,\, n+j,\, k), & \text{若 } k \le \gamma C \\ X(m+i,\, n+j,\, k), & \text{否则} \end{cases} \tag{5}$$

这里 π 是由置换策略决定的置换矩阵（策略稍后讨论），C 是通道总数，γ ∈ [0, 1] 是控制待置换通道比例的超参数。值得注意的是，该置换操作只依赖内存操作，无需参数或浮点运算（FLOP），因此能高效地完成数据重排，而不像传统技术那样带来计算开销。此外，我们的 FP 层是可微的，这使它能够顺畅地接入 PyTorch 的自动微分框架以计算梯度。因此 FPA 可以作为任意基于 CNN 的代理模型的灵活即插即用组件。

置换策略 π 是本方法的关键。本文提出两种置换策略：FPA-R 与 FPA-N，描述如下。

![图 2(a)：随机置换](../../../../../wiki/adversarial-examples/gradient-based/papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/assets/page-05-image-01.png)

![图 2(b)：邻域置换](../../../../../wiki/adversarial-examples/gradient-based/papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/assets/page-05-image-02.png)

**图 2.** 两种 FP 策略的示意：(a) FPA-R 在更大范围内促成特征交互，(b) FPA-N 通过局部交换保持空间连贯性。

- **(a) 随机置换**：特征图内的像素被随机重排，从而促成全局特征交互并增强长程依赖。
- **(b) 邻域置换**：每个像素与其四个邻居像素之一交换，保留局部空间关系与上下文完整性。

**随机置换。** FPA-R 采用随机置换，即每次迭代时把每张特征图内的像素位置随机洗牌。这种做法把每个像素独立看待，为置换过程引入高度的随机性与不可预测性。

**邻域置换。** FPA-N 采用邻域置换，即每个像素与随机选定的四个邻居像素之一交换取值。该策略考虑了局部像素的空间关系，与 FPA-R 相比变化更小，同时保留特征图的全局上下文。

![图 3 第一行 Original](../../../../../wiki/adversarial-examples/gradient-based/papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/assets/page-05-image-03.png)

![图 3 第一行 FP-R](../../../../../wiki/adversarial-examples/gradient-based/papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/assets/page-05-image-04.png)

![图 3 第一行 FP-N](../../../../../wiki/adversarial-examples/gradient-based/papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/assets/page-05-image-05.png)

![图 3 第二行 Original](../../../../../wiki/adversarial-examples/gradient-based/papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/assets/page-05-image-06.png)

![图 3 第二行 FP-R](../../../../../wiki/adversarial-examples/gradient-based/papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/assets/page-05-image-07.png)

![图 3 第二行 FP-N](../../../../../wiki/adversarial-examples/gradient-based/papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/assets/page-05-image-08.png)

**图 3.** 以概率 p 应用两种 FP 策略后的特征图。

图 2 描绘了 FPA-R 与 FPA-N 如何作用于特征图，图 3 展示了这两种策略在 ResNet-50 第二个卷积层之前应用后所产生的不同视觉模式。另一方面，需要注意 FPA-R 与 FPA-N 都有助于建立长程特征连接，使 CNN 代理模型的行为更接近 ViT 与 MLP。这种对齐增强了对抗迁移性，缓解了架构差异带来的挑战。

## 3.2 为什么 FPA 有效

虽然我们的研究主要使用基于 CNN 的代理模型，但 FPA 与架构无关，同样可以无缝地应用于其他架构。本节分析并解释 FPA 为何会具备以下期望性质，这些性质随后将在实验中验证。

**1）为什么对其他基于 CNN 的目标模型迁移性更好？**

我们把 FPA 在跨不同 CNN 模型迁移对抗样本上的效果提升归因于三点：

**(a) 扩大的感受野。** FPA 使早期层的神经元能够访问其原始感受野之外的信息，从而让经 FPA 生成的对抗样本可以利用全局特征。不同 CNN 模型提取的局部特征可能略有差异（例如纹理、颜色），但它们往往依赖相似的全局特征（例如形状）来完成分类等任务。因此 FPA 增强了对抗扰动的迁移性。

**(b) 特征空间中的变换。** 与以往关注输入变换（例如缩放、调整尺寸）的方法 [36,6] 不同，FPA 直接在特征空间中做变换，这与 [13,2] 类似。这一范式转变带来若干优势。作为对照，SIM [14] 通过在输入的 m 个缩放副本上对梯度取平均来提升迁移性：

$$\bar{g}_{t+1} = \frac{1}{m}\sum_{i=0}^{m-1} \nabla_{x^{*}_{t}}\Big(\ell\big(x^{*}_{t}/2^{i},\, y;\, \theta\big)\Big)$$

这种输入变换使计算量增加 m 倍。相比之下，FPA 作用在已压缩或下采样的特征图上，能够在不增加计算开销的前提下实现更复杂的变换。

**(c) 隐式集成效应。** FPA 通过特征置换在每次迭代时动态改变（实例化的）卷积核，从而模仿了模型集成的原理。这把代理模型变成一个多面的对抗样本生成器，使对抗样本暴露在更广泛的模型谱系中。因此它减轻了对代理模型特定模式的过拟合，促进了跨多样目标模型的迁移性。

**2）为什么对基于 ViT 与 MLP 的目标模型迁移性更好？**

FPA 通过引入长程特征依赖——这正是这些架构的核心特性——提升了对基于 ViT 与 MLP 模型的对抗迁移性。通过特征置换，FPA 改变了基于 CNN 的代理模型的内部特征表示，使其更贴近基于 ViT 与 MLP 模型的全局上下文与交互模式。

更具体地说，长程连接的建立使跨不同层的特征能够更有效地交互，从而促成代理模型与目标模型之间更深层的对齐。这种对齐弥合了架构鸿沟，使得在 CNN 上构造的对抗样本能更成功地迁移到本质上依赖全局依赖进行分类的 ViT 与 MLP 上。

**译注**：式 (5) 里的 `γC` 是「通道数」而非「比例」：C 为通道总数，γ 才是比例，因此被置换通道的占比是 γ。实验章进一步给出平均置换通道比例 γ·p（FPA-R 为 6%，FPA-N 为 30%），说明 p 与 γ 都在选通道，这两个量容易被混读成同一个。

`p` 在原文里有两处读法不一致：本节写「以概率 p 与通道比例 γ 重新组织特征图中的像素位置」，像是逐像素的置换概率；而 §4.3 明写「p 控制一张特征图在每次迭代中是否经历 FP 操作的概率」，是逐特征图的伯努利门。按 §4.1 的「6% of channels permuted on average」= γ·p 来看，§4.3 的读法才对，本节的说法应理解为「一张特征图被选中后，其像素位置按 π 整体重排」。图 2 与图 3 画的都是这种整幅重排，与 p 的取值无关。

§3.2(b) 的「FPA adopts transformations directly in the feature space」是本文对自己归属的划界，也是把它与 DIM 一类输入变换方法区分开的依据。
