# 3. 方法

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/paper.pdf#page=3)

## A. 预备知识

给定一个由 θ 参数化的分类网络 f<sub>θ</sub>，令 x、y 分别表示良性图像及其对应的真实标签。对抗攻击的目标是找到一个位于 x 附近、但被网络误分类的样本 x<sup>adv</sup>。在大多数情况下，我们用 L<sub>p</sub> 范数将对抗扰动限制在阈值 ϵ 以下，其中 p 可为 0、2、∞。这可表示为：

$$
f_\theta(x^{\mathrm{adv}}) \neq y, \quad \mathrm{s.t.}\ \|x^{\mathrm{adv}} - x\|_p \le \epsilon. \tag{1}
$$

FGSM 的迭代版本（I-FGSM）[11] 以小步长 α 多次迭代应用快速梯度符号法，可表示为：

$$
x^{\mathrm{adv}}_{t+1} = x^{\mathrm{adv}}_t + \alpha \cdot \mathrm{sign}\big(\nabla_{x^{\mathrm{adv}}_t} J(x^{\mathrm{adv}}_t, y)\big), \tag{2}
$$

其中 x<sup>adv</sup><sub>0</sub> = x。∇<sub>x<sup>adv</sup><sub>t</sub></sub>J 是损失函数 J(·) 关于 x<sup>adv</sup><sub>t</sub> 的梯度，通常使用交叉熵损失。sign(·) 是符号函数，用于将扰动限制在 L<sub>∞</sub> 范数界内。

## B. 基于可学习补丁级掩码的攻击

现有基于迁移的攻击生成的对抗样本因对源模型过拟合而迁移性差。如前所述，我们认为不同 DNN 模型的模型特定判别区域是导致这种过拟合的关键因素（见图 1）。为提升迁移性，我们提出一种掩码，在生成对抗扰动的过程中丢弃与这些区域相关的图像补丁。为实现这一思路，我们采用一种可学习策略来预测补丁级掩码（LPM），以定位图像中的相应补丁。为便于描述，我们以 LPM 结合 I-FGSM 为例介绍我们的方法。LPM-I-FGSM 中扰动的更新形式化为：

$$
x^{\mathrm{adv}}_{t+1} = x^{\mathrm{adv}}_t + \alpha \cdot \mathrm{sign}\big(\nabla_{x^{\mathrm{adv}}_t} J(x^{\mathrm{adv}}_t \odot M, y)\big), \tag{3}
$$

其中 M ∈ {0, 1}<sup>m×n</sup> 是学到的补丁级二值矩阵，图像上取值为 0 的补丁将被丢弃。m × n 是补丁的总数，通常按预定义的补丁大小 ps 划分得到。

我们模拟目标模型 t(·) 来计算反馈以调整掩码，称之为模拟模型 s(·)，它可以是一个或多个 DNN 模型。若在模拟模型上性能强，表明对抗样本具有良好的泛化性，那么它在目标模型上也会表现良好。我们可以根据先验知识选择一个与目标模型紧密相关的模拟模型。若没有关于目标模型的先验知识，则使用有代表性的 DNN 模型。本文选取 ResNet-50 [6]、VGG-16 [20] 和 DenseNet-161 [8]，并使用其集成版本作为模拟模型。模拟模型的影响将在消融研究中探讨。

我们采用差分进化（DE）算法来优化补丁级掩码。输入包括随机初始化的掩码 M<sup>(0)</sup> 以及在模拟模型上的反馈 ϕ。这可表示为：

$$
M^* = D(M^{(0)}, \phi), \tag{4}
$$

其中 D(·) 是 DE 算法。反馈对于调整掩码至关重要。带真实标签的交叉熵损失能够反映分类结果，损失值越大表示越倾向于误分类。此外，由于使用多个模拟模型来指导掩码优化，我们同时使用交叉熵损失的均值和方差作为反馈，以避免陷入某个模拟模型的局部最优解，形式化为：

$$
\phi = -\sum_{i=0}^{n_s} \mathrm{CE}(p_i, y) + \sum_{i=0}^{n_s}\Big(\mathrm{CE}(p_i, y) - \frac{1}{n_s}\sum_{j=0}^{n_s}\mathrm{CE}(p_j, y)\Big)^2, \tag{5}
$$

其中 n<sub>s</sub> 是模拟模型的数量，y 表示 one-hot 标签。p<sub>i</sub> 是第 i 个模拟模型 s<sub>i</sub>(·) 的预测概率，CE 表示交叉熵损失。

所提方法的整体框架如图 2 所示。我们初始化一个补丁级掩码，并通过逐元素乘积将其与输入图像结合。对抗扰动由源模型 f(·) 上的 I-FGSM 攻击针对修改后的输入图像计算得到。随后，将生成的对抗图像输入模拟模型 s(·) 以计算反馈 ϕ。差分进化算法根据反馈调整补丁级掩码，直到获得最优掩码。最后，我们在目标模型 t(·) 上测试对抗样本的迁移性。细节见算法 1。

**算法 1 基于可学习补丁级掩码的攻击**

**输入**：源模型 f(·)、模拟模型 s(·)、干净图像 x 及真实标签 y。种群规模 P、DE 迭代次数 T<sub>DE</sub>、补丁大小 ps、超参数 r 与 ρ、用于搜索种群的攻击迭代次数 T<sub>m</sub>、最终攻击迭代次数 T。
**输出**：生成的对抗图像 X<sup>adv</sup>。

1. 以丢弃率 r、补丁大小 ps 随机初始化补丁级掩码 M<sup>(0)</sup>，并通过计算式 (5) 中 M<sup>(0)</sup> 的反馈得到最优个体 M\*<sup>(0)</sup>。
2. 对 k = 1 到 T<sub>DE</sub> 循环：
3. &nbsp;&nbsp;生成候选下一代解 M′<sup>(k+1)</sup>：
    &nbsp;&nbsp;由式 (7) 得 M′<sub>i</sub><sup>(k+1)</sup>，i ∈ (0, ρ·P]；// 交叉
    &nbsp;&nbsp;由式 (8) 得 M′<sub>i</sub><sup>(k+1)</sup>，i ∈ (ρ·P, P]；// 变异
4. &nbsp;&nbsp;对 i = 1 到 P 循环：
5. &nbsp;&nbsp;&nbsp;&nbsp;依据掩码 M′<sub>i</sub><sup>(k+1)</sup> 丢弃图像 x 的补丁；
6. &nbsp;&nbsp;&nbsp;&nbsp;按式 (3) 用 T<sub>m</sub> 步 I-FGSM 生成 x<sup>adv</sup><sub>i</sub>；
7. &nbsp;&nbsp;&nbsp;&nbsp;按式 (5) 计算 x<sup>adv</sup><sub>i</sub> 在模拟模型 s(·) 上的反馈 ϕ<sub>i</sub>；
8. &nbsp;&nbsp;结束循环
9. &nbsp;&nbsp;得到下一代解 M<sup>(k+1)</sup>：
    &nbsp;&nbsp;由式 (9) 得 M<sub>i</sub><sup>(k+1)</sup>，i ∈ (0, P]；// 选择
10. 结束循环
11. 用 M<sup>(k+1)</sup> 中的 M\* 修改 x，在源模型 f(·) 上以 T 步 I-FGSM 得到最终对抗图像 X<sup>adv</sup>；
12. 返回 X<sup>adv</sup>。

&nbsp;&nbsp;// 注：I-FGSM 可替换为其他攻击方法，例如 DI-FGSM、MI-FGSM、TI-FGSM 等。

在我们的方法中，补丁大小是一个超参数，我们在实验部分探讨其影响。此外，为消除预测掩码解的随机性，我们对一幅图像预测多个掩码，并在最终攻击的每一步采用多个学到的掩码的**交集**。我们发现这一做法能进一步提升基于迁移的攻击成功率。

## C. 用差分进化学习掩码

DE 算法利用交叉策略、变异策略和选择策略，在反馈引导下启发式地搜索最优解。具体而言，在我们的进化算法中，一个种群代表一组解掩码。给定种群规模 P，第 k 代的解 M<sup>(k)</sup> 表示为：

$$
M^{(k)} = \{M_i^{(k)} \mid M_i^{(k)} \in \{0, 1\}^{m\times n},\ i = 1, \ldots, P\}, \tag{6}
$$

其中 M<sub>i</sub><sup>(k)</sup> 表示第 k 代中第 i 个个体掩码解。

**交叉策略**。交叉策略基于第 k 代中的优个体生成候选下一代个体。为确定第 k 代中的优个体 M\*<sup>(k)</sup>，我们计算每个 M<sub>i</sub><sup>(k)</sup> 的反馈 ϕ<sub>i</sub>，取反馈最好的 ρ·P 个作为优个体。然后在优个体之间进行交叉，生成第 k+1 代的一部分候选解。交叉操作形式化为：

$$
M_i^{\prime(k+1)} = I\big[M_{\pi_1}^{*(k)} + M_{\pi_2}^{*(k)}\big],\quad i = 1, \ldots, \rho\cdot P, \tag{7}
$$

其中 M′<sub>i</sub><sup>(k+1)</sup> 是第 k+1 代中第 i 个候选个体掩码解。M\*<sub>π1</sub><sup>(k)</sup> 与 M\*<sub>π2</sub><sup>(k)</sup> 从优个体中随机选取，π<sub>1</sub>, π<sub>2</sub> ∈ (0, ρ·P]。ρ 是交叉个体占总个体的比例。I(·) 是指示函数：当 x = 2 时 I(x) = 1；当 x = 0 时 I(x) = 0；当 x = 1 时 I(x) = 0 或 1（概率各 0.5）。交叉策略有助于找到各掩码之间的共性位置。

![图 3：良性图像及其对应掩码的演化过程示意图。图片下方的数字表示 DE 迭代次数 T_DE。可以看到，被丢弃的位置随持续演化逐渐聚集到背景，同时保留前景对象。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/assets/page-05-image-01.png)

**变异策略**。变异策略旨在避免次优解，生成另一部分候选个体，可表示为：

$$
M_i^{\prime(k+1)} = E(M_i^{(k)}, p_m),\quad i = \rho\cdot P, \ldots, P, \tag{8}
$$

其中 E(·) 是变异函数，以概率 p<sub>m</sub> 随机改变掩码中每个补丁位置的值。我们将 p<sub>m</sub> 设为 1，这等价于随机生成与之前个体没有直接联系的变异个体。同时，我们在变异策略中保持个体中 0 或 1 的数量不变，以确保丢弃率不改变。

**选择策略**。在交叉与变异操作之后，我们基于第 k 代个体 M<sup>(k)</sup> 的反馈 ϕ 以及第 k+1 代候选个体 M′<sup>(k+1)</sup>，选出最优的 P 个不重复个体作为最终的第 k+1 代解，形式化为：

$$
M^{(k+1)} = \mathrm{Top}\big(M^{(k)}, M^{\prime(k+1)}; P\big), \tag{9}
$$

其中 Top(·; P) 表示选择函数，根据反馈 ϕ 取得最优的 P 个唯一个体。我们重复上述过程 T<sub>DE</sub> 次迭代，然后选择最终个体 M<sup>(T_DE)</sup> 作为最终解 M\*。

![图 4：改变补丁大小（左）和掩码数（右）时对四个模型的攻击成功率。对抗图像由 Inc-v3 上的 LPM-I-FGSM 生成。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/assets/fig-patch-size-mask-number.png)

## D. 对模型特定区域的解释

我们可视化掩码的演化过程并分析所提方法。如图 3 所示，被丢弃的位置随着持续演化趋于稳定。我们发现前景及其相关区域基本被保留。

对此现象，我们给出一个合理解释。由于前景与标签具有最直接的语义信息关联，在训练过程中，模型在标签引导下更倾向于关注前景，从而形成模型通用判别区域；相反，背景作为图像的一部分在训练中被利用，但这类信息缺乏语义引导，因此不同模型可能关注背景信息中的不同部分，从而形成模型特定判别区域。

这表明学到的掩码是有意义的，能够丢弃模型特定区域，从而减少过拟合、增强扰动的迁移性。
