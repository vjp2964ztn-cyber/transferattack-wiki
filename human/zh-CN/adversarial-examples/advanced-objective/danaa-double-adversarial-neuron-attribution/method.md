# 3 方法

[中文目录](index.md) · [原始 PDF 第 5 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/danaa-double-adversarial-neuron-attribution/paper.pdf#page=5)

## 3.1 预备知识

当给定用本地 DNN 模型训练出的对抗样本，能够成功对目标模型发起对抗攻击时，我们认为这两个模型之间存在很强的可迁移性关系。形式化地，给定一个深度学习网络 $N:\mathbb{R}^n\to\mathbb{R}^c$ 和原始图像样本 $x_0\in\mathbb{R}^n$（其真实标签为 $t$），如果对原始样本 $x_0$ 施加不可察觉的扰动 $\sum_{k=0}^{t-1}\triangle x_k$，我们就可能用被操纵的输入 $x_t = x_0 + \sum_{k=0}^{t-1}\triangle x_k$（也可记为 $x^{\mathrm{adv}}$）将网络 $N$ 误导至标签 $m$。假设样本 $x$ 的输出为 $N(x)$，则优化目标为：

$$
\big\|x_t - x_0\big\|_n < \epsilon \quad \text{subject to} \quad N(x_t) \neq N(x_0) \tag{1}
$$

其中 $\|\cdot\|_n$ 表示 $n$ 范数距离。考虑网络 $N$ 中间层的激活值，我们将第 $y$ 层的激活值记为 $y$，将第 $j$ 个神经元的激活值记为 $y_j$。

## 3.2 基于非线性路径的归因

受 [25] 和 [36] 的启发，我们将输入图像 $x_t$（具有 $n\times n$ 个像素）的归因结果定义为

$$
A := \sum_{i=1}^{n^2} \int_{\triangle x_t^i} \frac{\partial N(x_t)}{\partial x_t^i}\, dt \tag{2}
$$

如图 1 所示，与 NAA 算法 [36] 不同，本文提出了一种新的归因思想：使用非线性的梯度更新路径代替原有的线性路径，使模型能够找到针对攻击自身的最优路径。在式 2 中，$N$ 的梯度沿非线性路径 $x_t = x_0 + \sum_{k=0}^{t-1}\triangle x_k$ 迭代，其中 $\frac{\partial N}{\partial x_t^i}(\cdot)$ 是 $N$ 对第 $i$ 个像素的偏导数。

![图 1，PDF 第 6 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/danaa-double-adversarial-neuron-attribution/assets/page-06-image-01.png)

**图 1.** 非线性梯度更新路径示意图（Non-linear gradient update path diagram）

[原始 PDF 第 6 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/danaa-double-adversarial-neuron-attribution/paper.pdf#page=6)

对于每次迭代，$\triangle x_t = \mathrm{lr}\cdot\mathrm{sign}\big(\frac{\partial N(x_t)}{\partial x_t^i}\big) + \mathcal{N}(0,\sigma)$。我们进一步应用学习率和高斯噪声来更新扰动。

随后，基于基础高等数学，我们可以将 $A$ 近似为 $N(x)$，并将归因结果扩展到每一层。于是归因公式可表示为：

$$
A_{y_j} := \sum_{i=1}^{n^2} \int_{\triangle x_t^i} \frac{\partial N(x_t)}{\partial y_j(x_t)} \frac{\partial y_j(x_t)}{\partial x_t^i}\, dt \tag{3}
$$

其中 $A_{y_j}$ 表示第 $y$ 层中第 $j$ 个神经元的归因，$\sum A_{y_j} = A$。我们将在下一节给出基于非线性路径的归因的相关证明。

## 3.3 基于非线性路径归因的证明

既然现在有了式 3 中的 $A_{y_j}$，**假设深度神经网络中间层上的神经元彼此独立**，$A_{y_j}$ 可以表示为

$$
A_{y_j} := \int \frac{\partial N(x_t)}{\partial y_j(x_t)} \sum_{i=1}^{n^2} \triangle x_t^i \frac{\partial y_j(x_t)}{\partial x_t^i}\, dt \tag{4}
$$

其中 $\frac{\partial N(x_t)}{\partial y_j(x_t)}$ 是 $N(x_t)$ 对第 $j$ 个神经元的梯度，$\sum_{i=1}^{n^2} \triangle x_t^i \frac{\partial y_j(x_t)}{\partial x_t^i}$ 是 $y_j$ 对 $x_t$（$x_t\in\mathbb{R}^n$）上每个像素的梯度之和。由于这两个梯度序列的协方差为零，我们将式 4 转化为：

$$
A_{y_j} := \int \frac{\partial N(x_t)}{\partial y_j(x_t)}\, dt \cdot \int \sum_{i=1}^{n^2} \triangle x_t^i \frac{\partial y_j(x_t)}{\partial x_t^i}\, dt \tag{5}
$$

结合微积分原理，我们可以证明

$$
\int \sum_{i=1}^{n^2} \triangle x_t^i \frac{\partial y_j(x_t)}{\partial x_t^i}\, dt = y_j^t - y_j^0 \tag{6}
$$

于是我们将 $y_j^t - y_j^0$ 记为 $\triangle y_j^t$，式 5 可转化为

$$
A_{y_j} := \triangle y_j^t \int \frac{\partial N(x_t)}{\partial y_j(x_t)}\, dt \tag{7}
$$

[原始 PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/danaa-double-adversarial-neuron-attribution/paper.pdf#page=7)

将 $\int \frac{\partial N(x_t)}{\partial y_j(x_t)}\, dt$ 记作 $\gamma(y_j)$，它表示网络 $N$ 沿我们的非线性路径、关注第 $j$ 个神经元时的梯度。之后我们可以得到 $A_{y_j} = \triangle y_j^t\cdot\gamma(y_j)$。由于神经元 $y_j$ 位于中间层 $y$ 上，最终层 $y$ 的归因结果可表示为

$$
A_y = \sum_{y_j\in y} A_{y_j} = \sum_{y_j\in y} \triangle y_j^t\cdot\gamma(y_j) = \triangle y^t\cdot\gamma(y) \tag{8}
$$

**算法 1** 双重对抗神经元归因攻击（Double Adversarial Neuron Attribution Attack）

**输入：** 深度网络 $N$，目标层 $y$  
**输入：** 被操纵的输入 $x_t$，其标签为 $m$  
**输入：** 扰动预算 $\epsilon$ 和迭代次数 $T$  
**输入：** 原始输入 $x_0$ 和积分步数（integrated step）$\tau$  

1: $\alpha = \frac{\epsilon}{T}$，$\gamma(y_j) = 0$，$g_0 = 0$，$\mu = 1$，$x_0^{\mathrm{adv}} = x_t$  
2: for $t = 0 \leftarrow \tau$ do  
3: $x_{t+1} = \mathrm{clip}_\epsilon^x\{x_t + \mathrm{lr}\cdot\mathrm{sign}\big(\frac{\partial N(x_t)}{\partial x_t}\big) + \mathcal{N}(0,\sigma)\}$  
4: $\gamma(y_j) = \gamma(y_j) + \bigtriangledown_{y(x_t)} N(x_t)$  
5: end for  
6: for $s = 0 \leftarrow T - 1$ do  
7: $A_y = \triangle y^t\cdot\gamma(y)$  
8: $g_{s+1} = \mu\cdot g_s + \dfrac{\bigtriangledown_{x_t} A_y}{\|\bigtriangledown_{x_t} A_y\|_1}$  
9: $x_{s+1}^{\mathrm{adv}} = \mathrm{Clip}_\epsilon^{x_t}\{x_{s+1}^{\mathrm{adv}} + \alpha\cdot\mathrm{sign}(g_{s+1})\}$  
10: end for

算法 1 给出了我们带有基于非线性路径归因的 DANAA 算法的具体伪代码结构。
