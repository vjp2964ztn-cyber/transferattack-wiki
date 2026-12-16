# 3. 提出的攻击：BayAtk

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/transferable-adversarial-examples-with-bayesian-approach/paper.pdf#page=3)

在本节中，我们提出 BayAtk，其概述见算法 1 与图 1。

![图 1：所提攻击 BayAtk 的概览。在每次迭代中，BayAtk 从迁移性促进先验中采样若干实例，送入代理模型以获得模型的预测概率；随后用自适应动态加权策略对这些概率加权；最后用反向传播算法更新。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/transferable-adversarial-examples-with-bayesian-approach/assets/page-04-image-01.png)

## 3.1 动机

对抗样本的生成可被表述为一个与 DNN 训练过程相似优化任务。训练 DNN 的本质在于找到一组合适的参数，使模型在已见与未见数据上都有良好表现。基于迁移的攻击的首要目标，是生成能跨多种黑盒模型迁移的对抗样本。因此，对抗样本的迁移性天然类似于 DNN 的泛化能力。认识到这种关系后，探索促进模型泛化的技术来滋养对抗样本的迁移性，就是顺理成章的。

为此，我们考察典型的模型泛化促进技术 [1, 31]，总结如下：

- **更多数据**。收集更多数据始终是提升模型泛化能力的简单而有效的策略。在对抗样本的语境下，这一策略相当于训练更多不同架构的模型作为代理模型，即集成攻击 [20]。然而，尽管这一策略简单，模型训练本身是资源密集型的，更不用说训练多个模型所涉及的计算成本，尤其是在 ImageNet 这样的大规模数据集上。

![图 2：我们把左图划分为不同区域，并展示 (b) ResNet50 与 (c) DenseNet121 的敏感度热图。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/transferable-adversarial-examples-with-bayesian-approach/assets/page-04-image-02.png)

![图 2（续）：ResNet50 的敏感度热图。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/transferable-adversarial-examples-with-bayesian-approach/assets/page-04-image-03.png)

![图 2（续）：DenseNet121 的敏感度热图。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/transferable-adversarial-examples-with-bayesian-approach/assets/page-04-image-04.png)

- **鲁棒优化算法**。鲁棒优化算法（如动量优化）具有防止收敛到次优局部极小值的能力。这些算法已在已有文献中得到广泛研究 [6, 18]。
- **模型正则化**。该策略通过约束模型的表达能力（对其参数施加限制或惩罚，如 L1 或 L2 正则化），鼓励模型集中识别最具判别性的特征，从而缓解过拟合风险。此外，这些正则化体现了贝叶斯方法——每个模型参数被赋予一个特定的先验分布，反映先验知识。例如，采用高斯先验或拉普拉斯先验分别导出 L1 或 L2 正则化。

基于以上分析，贝叶斯方法能够显著缓解过拟合问题，因而具有促进对抗样本跨模型迁移性的潜力。据我们所知，目前尚无专门利用贝叶斯方法分析和提升对抗样本迁移性的研究，存在可观的研究空白。为填补这一空白，我们寻求利用贝叶斯方法研究对抗样本的迁移性。

## 3.2 基于贝叶斯方法的可迁移对抗样本

对抗样本可写为 x<sup>adv</sup> = x + δ，其中 δ 是 x 的对抗扰动。我们为生成对抗扰动 δ 表述如下优化任务：

$$
\delta^* = \arg\min_\delta\ p(x+\delta, y \mid M), \quad \text{s.t. } \|\delta\|_\infty \le \epsilon \tag{3}
$$

其中 p(x+δ, y | M) 表示在给定代理模型 M 下 x+δ 与 y 的联合概率，ε 是控制 δ 最大幅度的常数，即攻击强度。直观上，给定 x 与 y，式 (3) 旨在找到使 x+δ 与 y 的关联最小的最有效 δ。上述优化任务可改写为：

$$
\begin{aligned}
\delta^* &= \arg\min_\delta\ p(x+\delta, y \mid M) = \arg\min_\delta\ \frac{p(x+\delta, y, M)}{p(M)} \\
&= \arg\min_\delta\ \frac{p(x+\delta, y, M)}{p(x+\delta, M)} \cdot \frac{p(x+\delta, M)}{p(M)} \\
&= \arg\min_\delta\ p(y \mid x+\delta, M)\, p(x+\delta \mid M), \quad \text{s.t. } \|\delta\|_\infty \le \epsilon
\end{aligned} \tag{4}
$$

其中 p(y | x+δ, M) 表示代理模型 M 把 x+δ 分类为类别 y 的概率，p(x+δ | M) 表示在模型 M 下 x+δ 出现的似然。在常见的基于迁移的攻击 [6, 15] 中，p(x+δ | M) 常被设为 1，因而主要集中于最小化 p(y | x+δ, M)，即模型把 x+δ 分类为 y 的概率。遗憾的是，这常常使所得的对抗扰动 δ* 虽然对代理模型 M 是最优的，却对目标模型无效。这种有效性下降通常归因于 δ* 对代理模型 M 的过拟合。

相比之下，贝叶斯方法主张基于先验知识为 p(x+δ | M) 赋予一个特定的分布，而不是把 p(x+δ | M) 当作常数。然而，据我们所知，对于什么样的先验才适合可迁移对抗样本，仍存在研究空白。我们先解决这一空白，再设计我们的攻击。

**什么样的先验是合适的？** 人们普遍认为，DNN 通过提取和分析图像中的特征来对图像分类。相应地，对抗样本的有效性取决于其所携带的对抗噪声破坏这些特征的能力。为清晰起见，我们把这些特征分为跨模型特征（cross-model features）与模型特有特征（model-specific features）。跨模型特征是各种 DNN 都会学到的通用特征，而模型特有特征为各模型独有。这一区分表明，对抗样本迁移性有限，主要归因于它们过分强调破坏模型特有特征，而忽视了跨模型特征。换言之，模型特有特征为欺骗代理模型提供了一条捷径，而只专注于优化概率 p(y | x+δ, M) 可能会过度利用这条捷径，其后果是对攻击跨模型特征的重视不足，导致所构造的对抗样本迁移性较差。

让我们更深入地分析。我们可以把代理模型 M 把 x 识别为 y 的概率描述为：

$$
p(y \mid x+\delta, M) = M(x)[y] = \sum_{h_i \in H} f_i(h_i^T x), \quad H = \{h_i\} \tag{5}
$$

其中 H 表示代理模型在训练过程中学到的特征 h<sub>i</sub> 的集合。项 h<sub>i</sub><sup>T</sup>x 量化每个特征 h<sub>i</sub> 与输入图像 x 的相关性。为适应 DNN 固有的非线性，我们引入非线性变换 f<sub>i</sub>(·)。此外，f<sub>i</sub> 是单调的，因为特征 h<sub>i</sub> 在 x 中越强，通常越会放大 h<sub>i</sub> 对模型决策的影响。若 h<sub>i</sub> 与类别 y 正相关，f<sub>i</sub>(h<sub>i</sub><sup>T</sup>x) 随 h<sub>i</sub><sup>T</sup>x 增大而增大；反之则减小。无论哪种情况，f<sub>i</sub> 与 h<sub>i</sub> 的关系都是单调的。类似地，我们把目标模型 G 表示为 p(y | x+δ, G) = G(x)[y] = Σ<sub>h_i∈H</sub> t<sub>i</sub>(h<sub>i</sub><sup>T</sup>x)。不失一般性，令 h₁ 为代理模型学到的模型特有特征，其余为跨模型特征。此外，为便于讨论，我们假设不同特征正交且范数相等<sup>1</sup>。由于 h₁ 是代理模型特有的，h₁ 能显著影响代理模型的决策，但对目标模型的预测影响很小。因此，输入数据是否包含 h₁ 不应显著影响目标模型的预测，这表明 t₁ 的变化很小，t₁ 的导数也相应很小。图 2 给出了一个具体例子，说明 h₁ 对目标模型的预测影响不大。

<sup>1</sup> 当把图像划分为多个区域、把每个区域当作一个独立特征时，这一假设成立。这也是后面采用区域软删除先验的原因之一。

Demontis 等人 [5] 证明，代理模型生成的对抗样本对目标模型的有效性，与 M(x)[y] 和 G(x)[y] 的梯度方向相似度正相关。代理模型与目标模型对输入数据的梯度为：

$$
\nabla_x M(x)[y] = \sum_{h_i \in H} f_i' h_i, \quad \nabla_x G(x)[y] = \sum_{h_i \in H} t_i' h_i \tag{6}
$$

f₁′h₁ 与 ∇<sub>x</sub>G(x)[y] 的余弦相似度为：

$$
\operatorname{sim}(f_1' h_1, \nabla_x G(x)[y]) = \frac{(f_1' h_1) \cdot (\sum_{h_i \in H} t_i' h_i)}{\|f_1' h_1\| \ \|\sum_{h_i \in H} t_i' h_i\|} = \frac{f_1' t_1' \|h_1\|^2}{\|f_1' h_1\| \ \|\sum_{h_i \in H} t_i' h_i\|} \tag{7}
$$

我们再计算 Σ<sub>i≠1</sub> f<sub>i</sub>′h₁ 与 ∇<sub>x</sub>G(x)[y] 的余弦相似度：

$$
\operatorname{sim}\left(\sum_{i\ne 1} f_i' h_i, \nabla_x G(x)[y]\right) = \frac{(\sum_{i\ne 1} f_i' h_i) \cdot (\sum_{h_i \in H} t_i' h_i)}{\|\sum_{i\ne 1} f_i' h_i\| \ \|\sum_{h_i \in H} t_i' h_i\|} = \frac{\sum_{i\ne 1} f_i' t_i' \|h_i\|^2}{\|\sum_{i\ne 1} f_i' h_i\| \ \|\sum_{h_i \in H} t_i' h_i\|} \tag{8}
$$

我们来考虑这两个相似度的相对大小：

$$
\frac{\operatorname{sim}(\sum_{i\ne 1} f_i' h_i, \nabla_x G(x)[y])}{\operatorname{sim}(f_1' h_1, \nabla_x G(x)[y])} = \frac{\sum_{i\ne 1} f_i' t_i' \|h_i\|^2 / \|\sum_{i\ne 1} f_i' h_i\|}{f_1' t_1' \|h_1\|^2 / \|f_1' h_1\|} = \frac{\sum_{i\ne 1} f_i' t_i'}{\sum_{i\ne 1} f_i'} \cdot \frac{\sum f_i}{f_1 t_1} = \frac{\sum_{i\ne 1} f_i t_i}{t_1 \sum_{i\ne 1} f_i} \tag{9}
$$

由于对 i≠1 有 t<sub>i</sub> 显著小于 t₁，因此 sim(Σ<sub>i≠1</sub> f<sub>i</sub>′h<sub>i</sub>, ∇<sub>x</sub>G(x)[y]) 大于 sim(f₁′h₁, ∇<sub>x</sub>G(x)[y]）。换言之，如果一个先验能促进对跨模型特征的破坏，它就可被视为一种迁移性增强先验。据此，我们定义迁移性促进先验如下：

**定义 3.1（迁移性促进先验）**。若一个先验引导对抗样本只破坏跨模型特征，则该先验被视为迁移性增强的。

然而，由于目标模型的黑盒性质与 DNN 的复杂性，识别跨模型特征确实很棘手，这在一定程度上削弱了定义 3.1 的适用性。因此，我们提出定义 3.1 的一个包容版本：

**定义 3.2（迁移性促进先验，宽松版）**。若一个先验鼓励对抗样本以更均衡的方式破坏更大范围的特征，则该先验被视为迁移性增强的。

在定义 3.2 中，关注点从只针对跨模型特征，转向破坏更大范围的特征并使其更均衡。直觉上，这也能缓解对抗样本生成过程中对破坏模型特有特征的过度关注，从而提升所构造对抗样本的迁移性。事实上，破坏更大范围特征的直觉已在以往文献 [14] 中探索过，我们的贡献在于正式验证了这一直觉，并在贝叶斯框架内给出了解释。在本文余下部分，除非另有说明，我们默认采用定义 3.2。

> **译注**：式 (9) 的推导与前文对 t₁ 大小的假设存在张力。前文为说明 h₁ 是模型特有特征，称 t₁ 对目标模型影响很小、t₁′ 很小；而此处要得出跨模型特征相似度更高，又需要 t<sub>i</sub>(i≠1) 显著小于 t₁。两处对 t₁ 相对大小的假定方向相反，原文未澄清。本译本按原文照录，记入速览「待核」。

## 3.3 像素级删除先验

我们在此提出一种迁移性促进先验，称之为像素级删除先验（pixel-level removal prior）。简单说，该先验随机把 x 中的一个像素值置零。设 x 的维度为 K，像素级删除先验形式化表达为 p(x) = x ⊙ m<sub>l</sub>，其中 m<sub>l</sub> 是与 x 同形的二值向量。在 m<sub>l</sub> 中，除第 l 个元素置 0 外，其余元素均为 1。索引 l 从集合 {1,2,…,K} 上的类别分布中采样，每个元素被选中的概率相等，为 1/K。

像素级删除先验背后的直觉很直接：把像素级删除先验作用于式 (4)，直观地使生成的对抗样本不仅威胁代理模型，而且对移除单个像素值及与该像素关联的特征不那么敏感。这样，像素级删除先验有可能解决对抗样本过度依赖利用特定特征的问题。为证实这一原理，我们进行正式考察（定理 3.3）。

**定理 3.3**：像素级删除先验是一种迁移性促进先验。

我们先把 p(x+δ | M) = 1 时式 (4) 的最小化重述为：

$$
\delta^* = \arg\min_\delta\ p(y \mid x+\delta, M) = \arg\min_\delta \sum_{h_i \in H} f_i(h_i^T (x+\delta)), \quad \text{s.t. } \|\delta\|_\infty \le \epsilon \tag{10}
$$

现考察把像素级删除先验用作 p(x) 时，对 p(y | x, M)·p(x) 的优化：

$$
\begin{aligned}
&p(y \mid x+\delta, M)\, p(x+\delta) = \mathbb{E}_{p(x+\delta)}\{p(y \mid x+\delta, M)\} \\
&= \frac{1}{K}\sum_{l=1}^{K} \sum_{h_i \in H} f_i\!\left(h_i^T\big((x+\delta)\odot m_l\big)\right) \\
&= \frac{1}{K}\sum_{l=1}^{K} \sum_{h_i \in H} f_i\!\left(h_i^T(x+\delta) - h_i[l]\cdot(x+\delta)[l]\right) \\
&= \sum_{h_i \in H} f_i(h_i^T(x+\delta)) - \frac{1}{K}\sum_{h_i \in H_1} f_i'(h_i^T(x+\delta)) \sum_{l=1}^{K} \big(h_i[l]\cdot(x+\delta)[l]\big) \\
&= \sum_{h_i \in H} f_i(h_i^T(x+\delta)) - \frac{1}{K} f_i'(h_i^T(x+\delta))\, h_i^T(x+\delta), \quad \text{s.t. } \|\delta\|_\infty \le \epsilon
\end{aligned} \tag{11}
$$

其中算子 (x)[i] 表示取向量 x 的第 i 个元素。对 l 的求和平均了在所有以 l 为索引的位置上移除每个像素的效果。第三行到第四行使用了泰勒展开。

式 (11) 的最后一行表明，与式 (10) 相比，优化的焦点被更均匀地分配到各特征上。更确切地说，在式 (10) 中，若 x+δ 过度集中于破坏特征 h<sub>i</sub>，与之关联的梯度幅值应相当大，从而把优化注意力转向 h<sub>i</sub>。而在式 (11) 中，f<sub>i</sub>(h<sub>i</sub><sup>T</sup>(x+δ)) 与一个反向作用力项 (1/K)·f<sub>i</sub>′(h<sub>i</sub><sup>T</sup>(x+δ))·h<sub>i</sub><sup>T</sup>(x+δ)<sup>2</sup> 耦合<sup>2</sup>。该反向项的大小与 h<sub>i</sub> 关联的梯度幅值成正比，从而确保在式 (10) 中被主导性破坏的特征，在式 (11) 中承受更强的约束。因此，像素级删除先验是一种纠正机制，鼓励各特征被更均衡地破坏，即定理 3.3 成立。

<sup>2</sup> 根据数学原理，只要 f<sub>i</sub> 单调，就可导出后一项始终对前一项起反向作用，无论 f<sub>i</sub> 或 h<sub>i</sub><sup>T</sup>(x+δ) 的符号如何。

> **译注**：式 (11) 中求和下标 H₁ 在原文未定义，末行合并了对 l 与对 i 的求和且丢掉了 f<sub>i</sub>′ 的下标。本译本按原文照录，记入速览「待核」。

## 3.4 区域软删除先验

在式 (11) 中，我们观察到反向作用力项的有效性随 K（x 的像素总数）线性缩放。典型图像中像素数固有地很高，可能导致预期的反向作用减弱。为缓解这一问题，我们引入区域软删除先验（region-based soft removal prior）。其核心思想很直接：如图 1 所示，把多个相邻像素归为一个区域，类似地把一组像素当作与像素级删除先验中单个像素一样的单一实体。这样做能显著减小 K 的值，从而增强反向作用力项的影响。

此外，区域软删除先验并不彻底删除一个区域，而是对区域内所有元素施加逐元素缩放操作。这种软缩放是删除操作的一般化扩展，因而有可能带来额外优势（见 §4.5 的验证）。

在实践中，我们把 x 划分为非重叠区域的网格，即棋盘形状。然后通过随机选择，挑选一个区域施加逐元素缩放操作。形式上，划分后的 x 与 m 记为 x = [B₁,…,B<sub>d</sub>] 与 m = [m₁,…,m<sub>d</sub>]。每个 m<sub>i</sub> 初值为 1，随机挑选的一个 m<sub>i</sub> 被填入一个 0 到 1 之间的随机标量。

注意，上述过程相当于从联合概率密度函数中采样：一个样本来自 [B₁,…,B<sub>d</sub>]，另一个来自 [0,1] 上的均匀分布。这些采样过程相互独立，确保区域软删除先验符合概率原则。

## 3.5 自适应动态加权策略

从 p(x+δ) 中抽取的实例所含特征信息量各不相同。例如，彻底删除一个区域比软删除造成更大量的特征信息损失。攻击一个信息较少的实例会产生效果较差的对抗样本。因此，在优化过程中，信息丰富的实例应获得更多关注。

为此，有必要在优化过程中引入一种加权机制，依据不同采样实例所含特征信息量进行有区别的调整。直觉上，信息丰富的实例通常更容易被模型区分，表现为更高的分类置信度。基于这一认识，我们按模型把它们正确分类为 y 的置信度，成比例地调整采样实例在优化过程中的权重。这样，贡献有价值特征的实例被优先处理，从而有可能产生迁移性更强的对抗样本。形式上，BayAtk 的最终损失函数定义为：

$$
\begin{aligned}
\delta^* = \arg\min_\delta\ p(y \mid x+\delta, M)\, p(y \mid x+\delta, M)\, p(x+\delta \mid M) \\
&= M\big((x+\delta)\odot m_i\big)[y] \cdot M\big((x+\delta)\odot m_i\big)[y], \quad \text{s.t. } \|\delta\|_\infty \le \epsilon
\end{aligned} \tag{12}
$$

在式 (12) 中，第一个 p(y | x+δ, M)（或 M((x+δ)⊙m<sub>i</sub>)[y]）表示权重因子，在反向传播中不参与梯度计算；i 是 1 到 d 之间的随机整数。

## 3.6 BayAtk 的目标攻击版本

算法 1 给出了非目标版本的 BayAtk，其目标是造成误分类，而不把模型引向某个特定的错误预测。相比之下，目标攻击更进一步，其目标不仅是让模型误分类对抗样本，还要迫使模型预测出一个特定的、预先指定的错误类别。目标攻击更难实施，因为它需要精细调整对抗输入，使模型持续输出所选的错误标签。为使 BayAtk 更加通用，我们开发了 BayAtk 的目标攻击版本。

要把 BayAtk 扩展到目标攻击场景，需要对式 (12) 做一些调整。目标攻击的目标是确保模型把 x+δ 分类到期望的目标标签。换言之，我们想最大化模型把目标标签赋给 x+δ 的概率。直觉上，这等价于最小化除目标标签外所有标签的预测概率之和。通过降低对抗样本被分类为除目标外任何标签的可能性，我们可以提高其被赋为目标标签的概率。令目标标签为 y<sub>t</sub>，目标版本 BayAtk 的损失函数可表述为：

$$
\begin{aligned}
\delta^* = \arg\min_\delta\ p(\neg y_t \mid x+\delta, M)\, p(\neg y_t \mid x+\delta, M)\, p(x+\delta \mid M) \\
&= M\big((x+\delta)\odot m_i\big)[\neg y_t] \cdot M\big((x+\delta)\odot m_i\big)[\neg y_t], \quad \text{s.t. } \|\delta\|_\infty \le \epsilon
\end{aligned} \tag{13}
$$

在式 (13) 中，¬y<sub>t</sub> 表示除目标标签外的所有标签集合，即 Y − {y<sub>t</sub>}，其中 Y 是模型的标签空间。算法 2 总结了目标版本的 BayAtk。

## 算法

**算法 1：BayAtk（非目标版本）**

输入：M 为代理模型；x, y 为自然样本及其真实标签；ε 为扰动预算；δ 为对抗扰动；T 为迭代次数；α 为步长；Q 为每次迭代采样的实例数。

1. 在区间 [−ε, ε] 内随机初始化对抗扰动 δ。
2. 对每次迭代 i = 1 到 T：
   1. 从 p(x+δ) 采样 Q 个实例，记为 (x+δ)⊙m₁, …, (x+δ)⊙m<sub>Q</sub>。（使用像素级删除先验或区域软删除先验）
   2. 计算优化目标 L = (1/Q) Σ<sub>i=1</sub><sup>Q</sup> M((x+δ)⊙m<sub>i</sub>)[y] · M((x+δ)⊙m<sub>i</sub>)[y]。（第一个 M((x+δ)⊙m<sub>i</sub>)[y] 作为权重，即我们的自适应动态加权策略）
   3. 计算梯度 g = ∇<sub>δ</sub>L。
   4. 更新对抗扰动 δ = δ − α·sign(g)。
   5. 裁剪对抗扰动 δ = max(min(δ, ε), −ε)。（max 与 min 为逐元素运算）
3. 返回构造出的对抗样本 x+δ。

**算法 2：BayAtk（目标版本）**

输入：M 为代理模型；x, y<sub>t</sub> 为自然样本与目标标签；ε 为扰动预算；δ 为对抗扰动；T 为迭代次数；α 为步长；Q 为每次迭代采样的实例数。

1. 在区间 [−ε, ε] 内随机初始化对抗扰动 δ。
2. 对每次迭代 i = 1 到 T：
   1. 从 p(x+δ) 采样 Q 个实例，记为 (x+δ)⊙m₁, …, (x+δ)⊙m<sub>Q</sub>。
   2. 计算优化目标 L = (1/Q) Σ<sub>i=1</sub><sup>Q</sup> M((x+δ)⊙m<sub>i</sub>)[¬y<sub>t</sub>] · M((x+δ)⊙m<sub>i</sub>)[¬y<sub>t</sub>]。
   3. 计算梯度 g = ∇<sub>δ</sub>L。
   4. 更新对抗扰动 δ = δ − α·sign(g)。
   5. 裁剪对抗扰动 δ = max(min(δ, ε), −ε)。
3. 返回构造出的对抗样本 x+δ。
