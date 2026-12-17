# 3. 方法

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/fmaa-feature-momentum-adversarial-attack/paper.pdf#page=2)

本节详细介绍所提出的特征动量对抗攻击（FMAA）。我们的方法基于以下动机：类别相关特征在不同模型之间更具泛化性，并且考虑跨迭代的知识能够更好地指导类别相关特征的扰动。

## 3.1 问题定义

记 $F: x \to y$ 为分类器 $F$ 的映射函数，其中 $x$ 表示干净输入图像，$y$ 表示其对应真实标签，$\theta$ 为分类器参数。我们的目标是寻找对抗图像 $x^{adv}$，它与干净图像 $x$ 相比失真很小，却能令预测出错，即 $F(x^{adv};\theta)\neq y$。记 $L$ 为分类器训练时使用的原始目标函数（例如交叉熵）。于是，生成对抗图像 $x^{adv}$ 的问题可写为

$$
\arg\max_{x^{adv}} L(x^{adv}, y; \theta),\quad \text{s.t. } \|x^{adv}-x\|_\infty \le \epsilon, \tag{1}
$$

其中 $\epsilon$ 是对抗扰动的预算。注意在黑盒设定下，参数 $\theta$ 对攻击者未知，这妨碍了上式的优化。可迁移对抗攻击通过扰动源模型（攻击者可以访问其参数）来规避该问题，然后提升对抗扰动攻击目标模型 $F$ 的迁移性。通常，可迁移对抗扰动的生成采用迭代步骤来优化上式（例如 MIM [Dong et al., 2018]、FIA [Wang et al., 2021] 等）。

## 3.2 特征动量对抗攻击

我们的方法专注于生成动态导引图，以引导对类别相关特征的破坏。直观上，我们可以利用关于特征的梯度作为导引图来指示类别相关特征。假设我们攻击分类器 $F$ 的第 $i$ 层，记第 $i$ 层的特征为 $F_i(x;\theta)$，则该特征上的梯度可记为 $\nabla_{F_i(x;\theta)}L(x,y;\theta)$。与现有方法类似，我们的方法也遵循迭代方式来生成对抗扰动。在这种情况下，固定的导引图无法充分表示类别相关特征，因为每次迭代后图像都会改变。因此，我们提出特征动量，在每次迭代生成更精确的导引图。

**定义 1（特征动量）**。给定输入图像 $x$、参数为 $\theta$ 的分类器 $F$ 与目标函数 $L$，第 $i$ 层在第 $t$ 次迭代的特征动量定义为

$$
\beta_{t+1} = \lambda \cdot \beta_t + \frac{\nabla_{F_i(x_t;\theta)}L(x_t,y;\theta)}{\|\nabla_{F_i(x_t;\theta)}L(x_t,y;\theta)\|_1}. \tag{2}
$$

这样，导引图会根据此前迭代的知识进行部分更新，从而随着迭代进行一致地表示类别相关特征。由于在单个模型上计算的梯度会包含该模型自身的特有痕迹，我们采用 [Wang et al., 2021] 的聚合策略来减少这些痕迹。具体而言，我们对输入图像施加随机变换（例如掩码）生成若干个副本，然后对这些副本的梯度取平均作为最终梯度。因此，第 $i$ 层的梯度可重写为 $\frac{1}{n}\sum\nabla_{F_i(T(x);\theta)}L(T(x),y;\theta)$，其中 $T(\cdot)$ 表示施加在图像上的随机变换。

给定导引图，我们可以设计目标函数来更有效地破坏特征。导引图中的数值越高，表示特征中的该位置越关键。因此，在这些位置投入更多扰动可以极大地影响特征。于是，目标函数可定义为

$$
J(x^{adv}; x, \theta, \beta) = \sum \beta \odot F_i(x^{adv}; \theta), \tag{3}
$$

其中 $\odot$ 表示逐元素乘法。我们采用 MIM [Dong et al., 2018] 优化该目标。算法流程见算法 1。我们的方法与现有方法的对比见图 2。

**算法 1：特征动量对抗攻击**

输入：参数为 $\theta$ 的分类器 $F$；输入图像 $x$；扰动预算 $\epsilon$；最大迭代次数 $T$；特征动量权重 $\lambda$。

输出：对抗图像 $x^{adv}$。

初始化：$t=0$，$\beta_0=0$，$g_0=0$，$x_0^{adv}=x$。

当 $t<T$ 时重复：

- // 更新用于特征扰动的特征动量
  $\beta_{t+1} = \lambda\cdot\beta_t + \dfrac{\nabla_{F_i(x_t^{adv};\theta)}L(x_t^{adv},y;\theta)}{\|\nabla_{F_i(x_t^{adv};\theta)}L(x_t^{adv},y;\theta)\|_1}$
- // 更新用于目标优化的梯度动量
  $g_{t+1} = \mu\cdot g_t + \dfrac{\nabla_{x_t^{adv}}J(x_t^{adv};x,\theta,\beta_{t+1})}{\|\nabla_{x_t^{adv}}J(x_t^{adv};x,\theta,\beta_{t+1})\|_1}$
- $x_{t+1}^{adv} = \mathrm{Clip}_{\epsilon}\{x_t^{adv}-\alpha\cdot\mathrm{sign}(g_{t+1})\}$
- $t = t+1$

结束循环

> 〔译注〕式 (2) 的字符写作 $x_t$，算法 1 第 2 行写作 $x_t^{adv}$；原文两处符号不一致，译本照录，引用时以算法 1 的 $x_t^{adv}$ 为准并注明该差异。

![图 2](../../../../../wiki/adversarial-examples/advanced-objective/papers/fmaa-feature-momentum-adversarial-attack/assets/fig2-guidance-map-comparison.png)

**图 2.** （a）现有方法与（b）我们的方法的对比。$\beta$ 表示导引图。我们的方法利用特征动量动态更新导引图。
