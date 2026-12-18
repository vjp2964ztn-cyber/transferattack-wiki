# 3 方法

[中文目录](index.md) · [原始 PDF 第 4 页](../../../../../wiki/adversarial-examples/gradient-based/papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=4)

给定原始图像 $x_{clean}$ 与对应标签 $y$，攻击者需要找到扰动 $\delta$ 生成对抗样本 $x_{adv}$ 以欺骗模型。为保证攻击不可察觉，我们约束 $\|x_{clean} - x_{adv}\|_\infty \le \epsilon$。设 $f(x_{adv})$ 表示以 $x$ 为输入的模型输出，攻击目标是最大化损失 $J(f(x_{adv}), y)$（例如交叉熵损失或 Carlini & Wagner 的 margin loss），于是攻击目标可写成：

$$\arg\max_{x_{adv}} \big(J(f(x_{adv}), y)\big), \quad \text{s.t. } \|x_{clean} - x_{adv}\|_\infty \le \epsilon$$

## 3.1 梯度消除

在现有梯度优化方法中，MI-FGSM 被视为重要基线。该方法引入动量来累积梯度，使攻击方向更一致，从而提升攻击性能。尽管动量有助于攻击跳出局部最优，但一个问题随之而来：既然动量累积是时间序列过程，那么**前几次梯度攻击是否会因动量尚未累积充分而表现欠佳？** 由于多数基于优化的方法都建立在 MI-FGSM 的动量之上，我们的分析围绕 MI-FGSM 展开，并可推广到 NI-FGSM 等其他优化方法。

为深入研究该问题，我们利用**梯度一致性**——即攻击过程中梯度相似的程度——来考察攻击梯度与攻击优化目标之间的关系。我们先给出不同梯度之间数值与理论关系的一个推论。

假设第一轮攻击得到的梯度知识为 $g_1$，则第一轮攻击方向为 $\mathrm{sign}(g_1)$，由此带来的损失变化为：

$$\Delta J_1 = J\big(f(x + \alpha \cdot \mathrm{sign}(g_1)), y\big) - J(f(x), y). \tag{3}$$

由于步长 $\alpha$ 相对于 $x$ 非常小，可把 $\alpha \cdot \mathrm{sign}(g_1)$ 视为极小量，即 $\alpha \cdot \mathrm{sign}(g_1) \to 0$。由泰勒展开可知：

$$f\big(x + \alpha \cdot \mathrm{sign}(g_1)\big) = f(x) + \alpha \cdot \mathrm{sign}(g_1) \cdot \frac{\partial f}{\partial x} + O(\alpha^2). \tag{4}$$

为简便起见，把 $\alpha \cdot \mathrm{sign}(g_1) \cdot \frac{\partial f}{\partial x} + O(\alpha^2)$ 记作 $P(x)$。把式 (4) 代入式 (3) 并再次使用泰勒展开，可得：

$$J(f(x), y) = J\big(f(x + \alpha \cdot \mathrm{sign}(g_1)) - P(x), y\big) = J\big(f(x + \alpha \cdot \mathrm{sign}(g_1)), y\big) - P(x) \cdot \frac{\partial J}{\partial f} + O(P^2(x)). \tag{5}$$

联立式 (4) 与式 (5)，由于 $g_1 \neq 0$，可得：

$$\Delta J_1 = P(x) \cdot \frac{\partial J}{\partial f} = \left(\alpha \cdot \mathrm{sign}(g_1) \cdot \frac{\partial f}{\partial x} + O(\alpha^2)\right) \cdot \frac{\partial J}{\partial f} = \alpha \cdot \mathrm{sign}(g_1) \cdot g_1 \approx \mathrm{sign}(g_1) \cdot \mathrm{sign}(g_1) > 0 \quad (g_1 \neq 0). \tag{6}$$

式 (6) 表明：当第一轮梯度作用在输入 $x$ 上时，损失变化 $\Delta J_1 > 0$，与攻击过程中损失上升的事实一致。类似地，$\Delta J_n$ 表示把第 $n$ 次迭代的梯度施加到输入 $x$ 时的损失变化，有 $\Delta J_n \approx \mathrm{sign}(g_1) \cdot \mathrm{sign}(g_n)$。这里的输入 $x$ 可以是任意一次迭代得到的对抗样本，因此我们可以检验任意两轮梯度之间的一致性，以预测损失的变化。结合优化目标，更有效的攻击应当能从其他轮次的梯度中获得更大的损失增长。因此，为提升攻击性能，应保证较高的梯度一致性。（译注：式 (6) 从 $\alpha\cdot\mathrm{sign}(g_1)\cdot g_1$ 跳到 $\mathrm{sign}(g_1)\cdot\mathrm{sign}(g_1)$ 时丢掉了 $\alpha$ 并把 $g_1$ 换成了符号向量；下文图 4 用的却是余弦相似度，二者不是同一个量。此处按原文照译，不做替作者补全的推导。）

![图 4：梯度一致性分析](../../../../../wiki/adversarial-examples/gradient-based/papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/assets/fig4-gradient-consistency.png)

**图 4.** 迭代攻击之间梯度一致性（余弦相似度）的分析。(a) 动量累积前的梯度一致性；(b) 动量累积后不同迭代之间的梯度一致性；(c) 第 1 次、第 10 次迭代与其他迭代之间的梯度相似度分析。例如当收敛距离为 2 时，第 1 轮与第 3 轮之间的一致性比第 10 轮与第 8 轮之间低近 0.3；而采用我们的方法后，这一差值小于 0.1。差值减小意味着第 1 轮梯度与其他轮次梯度之间的一致性程度，与第 10 轮的情形非常接近，说明收敛更充分。（译注：这三格纵轴都是 Gradient Cosine Similarity，但 (a) 量程约 −0.05~0.15、(b) 约 0~1.0，不能跨图直接比较；文中「近 0.3」「小于 0.1」是作者据图读数，PDF 文本层无逐点数值。）

基于上述理论分析，我们从实验角度进一步考察动量下的梯度一致性。如图 4(a) 所示，动量收敛前的梯度间余弦相似度接近零，意味着攻击方向存在很大随机性。我们认为这种低相似度与高随机性是 I-FGSM（Kurakin 等，2018）过拟合的关键因素。另一方面，图 4(b) 展示了攻击过程中动量累积后不同轮次的梯度一致性，可以看到经过几轮前向梯度收敛后，梯度一致性迅速提升并趋于稳定。这说明动量确实帮助攻击梯度趋向更一致的方向，从而提升攻击性能。同时，结合现有的数据增广方法 CT（Lin 等，2020）后，攻击能以更高的一致性探索更好的攻击方向，攻击性能也更好。

然而当前方法仍存在固有缺陷。一方面，动量收敛的时间序列性质意味着不同时刻的动量所携带信息的准确度不同；另一方面，在非常小的数据分布内累积动量不利于找到更好的全局动量，更容易过拟合。如图 4(b) 所示，尽管动量能加速梯度达到一致，但仍存在收敛过程，这在一定程度上抑制了攻击性能的提升。我们把这种「梯度未充分收敛、导致攻击方向一致性较低」的现象定义为**梯度消除**。

为充分探究该现象，除考察相邻梯度关系外，我们进一步研究收敛距离相同的梯度一致性关系。如图 4(c) 所示，在收敛距离相同的前提下，前向未收敛的梯度（如第 1 轮）与其他轮次的一致性显著低于后向已收敛的梯度（如第 10 轮）。这说明不同轮次的梯度知识有效性不同，且该有效性受动量收敛影响，再次印证了梯度消除现象。

**算法 1：GI-MI-FGSM 框架**

- **输入**：参数为固定 $\theta$ 的分类器 $f$ 与损失函数 $J$，迭代次数 $T$，最大扰动 $\epsilon$，输入图像 $x$，预收敛迭代次数 $P$，全局搜索因子 $S$
- **输出**：对抗样本 $x_{adv}$
- $g_0 = 0$；$x_{adv}^{0} = x$；$\alpha = \epsilon / T$
- **for** $t = 0 \to P-1$ **do**
- 　　$g_{t+1} = \mu \cdot g_t + \dfrac{\nabla_x J(x_{adv}^{t}, y)}{\| \nabla_x J(x_{adv}^{t}, y) \|_1}$
- 　　$x_{adv}^{t+1} = \mathrm{Clip}\big(x_{adv}^{t} + S \cdot \alpha \cdot \mathrm{sign}(g_{t+1})\big)$
- **end for**
- 设全局动量初始化 $g_0 = g_P$
- **for** $t = 0 \to T-1$ **do**
- 　　$g_{t+1} = \mu \cdot g_t + \dfrac{\nabla_x J(x_{adv}^{t}, y)}{\| \nabla_x J(x_{adv}^{t}, y) \|_1}$
- 　　$x_{adv}^{t+1} = \mathrm{Clip}\big(x_{adv}^{t} + \alpha \cdot \mathrm{sign}(g_{t+1})\big)$
- **end for**
- $x_{adv} = x_{adv}^{T}$
- **return** $x_{adv}$

## 3.2 全局动量初始化

为解决梯度消除问题，我们引入**预收敛攻击策略**以促进更快收敛，从而提升攻击效果。此外，我们在预收敛阶段加入**全局搜索机制**，以克服传统迭代方法只能在受限数据分布内生成梯度的局限。

具体而言，我们的策略是在正式迭代攻击之前先让动量预收敛，且这一过程不对图像产生实质性影响。我们启动 $P$ 轮动量探索，把得到的动量知识作为初始动量。通过这种预收敛，我们能够显著抑制梯度消除现象。如图 4(b) 与 4(c) 所示，预收敛后前向梯度的一致性大幅提升，前向未收敛梯度、后向收敛梯度与其他轮次梯度之间的一致性差异显著减小。

此外，传统迭代攻击使用小步长，导致每轮生成的图像处于相似的数据分布中，限制了攻击在更大范围内探索决策边界，更容易陷入局部最优解。Gao 等人（2020）提出放大步长，但这一做法会直接影响图像、容易让攻击过拟合。为解决这一问题，我们在预收敛过程中加入**全局搜索因子**：放大预收敛阶段的探索步长，帮助形成方向更全局的初始动量。即，梯度预收敛按下式进行：

$$g_{t+1} = \mu \cdot g_t + \frac{\nabla_x J(x_{adv}^{t}, y)}{\| \nabla_x J(x_{adv}^{t}, y) \|_1}, \qquad x_{adv}^{t+1} = \mathrm{Clip}\big(x_{adv}^{t} + S \cdot \alpha \cdot \mathrm{sign}(g_{t+1})\big)$$

其中 $S$ 是全局搜索因子，$\mathrm{Clip}(\cdot)$ 操作保证 $\ell_\infty$ 约束。基于全局动量初始化的攻击过程总结见算法 1。

为进一步说明全局动量初始化在缓解梯度消除上的有效性，我们在图 3 中可视化不同方法的攻击过程。由于在优化过程中攻击方向逐渐靠近决策边界，传统迭代方法在前向未收敛的攻击中很容易遭遇梯度消除——即只能以很小的距离靠近决策边界。正因为如此，借助预攻击的探索与全局动量初始化，攻击策略能提前搜索更好的攻击方向，并保证攻击过程的一致性，从而成功跨越决策边界。
