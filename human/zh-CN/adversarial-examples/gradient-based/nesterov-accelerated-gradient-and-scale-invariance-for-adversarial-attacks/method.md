# 3. 方法

[中文目录](index.md) · [原始 PDF 第 4 页](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=4)

## 3.1 动机

与训练神经网络类似，生成对抗样本也可视为一个优化问题。在优化阶段，用于优化对抗样本的白盒模型相当于训练数据，而对抗样本相当于待训练的模型参数。在测试阶段，用于评估对抗样本的黑盒模型相当于测试数据。

从优化的角度看，对抗样本的迁移性类似于已训练模型的泛化能力（Dong et al., 2018）。因此，可以将提升模型泛化能力的方法应用于对抗样本的生成，以提高迁移性。

提高深度学习模型泛化能力的方法可以分为两类。一类改进优化算法，例如 Adam 优化器（Kingma & Ba, 2014）。另一类采用数据增强（Simonyan & Zisserman, 2014）。相应地，提升对抗样本迁移性也有两条路径。一条改进优化算法，例如引入动量的 MI-FGSM。另一条采用模型增强，即对多个模型进行集成攻击，例如 Dong et al.（2018）同时攻击多个模型。基于这一分析，本文利用 Nesterov 加速梯度改进优化，并通过一组尺度变换后的图像实现模型增强。

## 3.2 Nesterov 迭代快速梯度符号法

Nesterov 加速梯度（NAG）（Nesterov, 1983）是常规梯度下降的一种变体，可以加快训练过程，并显著改善收敛表现。NAG 可视为一种改进的动量方法，其表达式如下。

$$
\begin{aligned}
v_{t+1}&=\mu\cdot v_t+\nabla_{\theta_t}J(\theta_t-\alpha\cdot\mu\cdot v_t),\\
\theta_{t+1}&=\theta_t-\alpha\cdot v_{t+1}.
\end{aligned}
\tag{5}
$$

典型的迭代梯度攻击（例如 I-FGSM）在每次迭代中沿梯度符号方向贪心地扰动图像，容易陷入较差的局部极大值，迁移性弱于 FGSM 等单步攻击。Dong et al.（2018）表明，引入动量（Polyak, 1964）可以稳定更新方向，有助于跳出较差的局部极大值并提高迁移性。NAG 同样可以稳定更新方向，同时利用前瞻更新修正此前的累计梯度。这种前瞻机制有助于更容易、更快地跳出较差的局部极大值，从而提高迁移性。

我们将 NAG 引入迭代梯度攻击，利用其前瞻机制构造鲁棒的对抗攻击，称为 Nesterov 迭代快速梯度符号法（NI-FGSM）。具体而言，每次迭代先沿此前累计梯度的方向前移一步，再计算梯度。令 $g_0=0$，NI-FGSM 的更新过程如下。

$$
x_t^{\mathrm{nes}}=x_t^{\mathrm{adv}}+\alpha\cdot\mu\cdot g_t.
\tag{6}
$$

$$
g_{t+1}=\mu\cdot g_t+
\frac{\nabla_x J(x_t^{\mathrm{nes}},y^{\mathrm{true}})}
{\lVert\nabla_x J(x_t^{\mathrm{nes}},y^{\mathrm{true}})\rVert_1}.
\tag{7}
$$

$$
x_{t+1}^{\mathrm{adv}}=\operatorname{Clip}_x^\epsilon
\{x_t^{\mathrm{adv}}+\alpha\cdot\operatorname{sign}(g_{t+1})\}.
\tag{8}
$$

其中 $g_t$ 表示第 $t$ 次迭代的累计梯度，$\mu$ 表示 $g_t$ 的衰减因子。

## 3.3 尺度不变攻击方法

除了改进对抗样本生成的优化算法，还可通过模型增强来提升迁移性。下面给出保损变换和模型增强的形式化定义。

**定义 1（保损变换）。** 给定输入 $x$ 及其真实标签 $y^{\mathrm{true}}$，采用交叉熵损失 $J(x,y)$ 的分类器 $f(x)\colon x\in\mathcal{X}\to y\in\mathcal{Y}$。如果存在输入变换 $\mathcal{T}(\cdot)$，对任意 $x\in\mathcal{X}$ 都满足 $J(\mathcal{T}(x),y^{\mathrm{true}})\approx J(x,y^{\mathrm{true}})$，则称 $\mathcal{T}(\cdot)$ 为保损变换。

**定义 2（模型增强）。** 给定输入 $x$ 及其真实标签 $y^{\mathrm{true}}$，采用交叉熵损失 $J(x,y)$ 的模型 $f(x)\colon x\in\mathcal{X}\to y\in\mathcal{Y}$。如果存在保损变换 $\mathcal{T}(\cdot)$，就可以从原模型 $f$ 派生出新模型 $f'(x)=f(\mathcal{T}(x))$。我们将这种派生模型的方式称为模型增强。

直观来看，增加训练数据能提高模型的泛化能力，同时攻击更多模型也能提高对抗样本的迁移性。Dong et al.（2018）通过攻击一组集成模型增强了梯度攻击。他们的方法需要训练一组不同的模型，计算开销较大。本文通过模型增强从原模型派生出一个模型集成，用保损变换即可得到多个模型。

在寻找保损变换时，我们发现深度神经网络除了具有平移不变性，还可能具有尺度不变性。具体而言，在同一个模型上，原始图像与尺度变换后的图像具有相近的损失值。第 4.2 节对此进行了实证验证。因此，尺度变换可用于模型增强。基于这一分析，我们提出尺度不变攻击方法（SIM），在输入图像的尺度副本上优化对抗扰动。

$$
\begin{aligned}
\underset{x^{\mathrm{adv}}}{\arg\max}\quad&
\frac{1}{m}\sum_{i=0}^{m}J(S_i(x^{\mathrm{adv}}),y^{\mathrm{true}}),\\
\text{s.t.}\quad&\lVert x^{\mathrm{adv}}-x\rVert_\infty\leq\epsilon.
\end{aligned}
\tag{9}
$$

其中 $S_i(x)=x/2^i$ 表示输入图像 $x$ 按比例因子 $1/2^i$ 进行像素值缩放后得到的副本，$m$ 表示尺度副本的数量。SIM 通过模型增强便可实现针对多个模型的集成攻击，省去了训练一组模型的开销。更重要的是，这有助于减少对被攻击白盒模型的“过拟合”，生成迁移性更强的对抗样本。

> 译注：式（9）把求和上界写成 $m$，算法 1 和算法 2 的循环上界均写作 $m-1$。各处保留原文记法。[PDF 第 5 页](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=5) · [PDF 第 6 页](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=6) · [PDF 第 12 页](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=12)

## 3.4 攻击算法

在生成对抗样本的梯度处理中，NI-FGSM 采用改进的优化算法，在每次迭代中稳定并修正更新方向。在集成攻击中，SIM 利用模型增强从单个模型派生出多个被攻击模型。因此，NI-FGSM 和 SIM 可以结合成一种更强的攻击，称为尺度不变 Nesterov 迭代快速梯度符号法（SI-NI-FGSM）。[算法 1](experiment.md#算法-1-si-ni-fgsm) 概述了 SI-NI-FGSM 的过程。

SI-NI-FGSM 还可分别与 DIM（输入多样化方法）、TIM（平移不变方法）和 TI-DIM（平移不变的输入多样化方法）结合，形成 SI-NI-DIM、SI-NI-TIM 和 SI-NI-TI-DIM，进一步提高对抗样本的迁移性。详细算法见 [附录 A](appendix.md#a-算法细节)。
