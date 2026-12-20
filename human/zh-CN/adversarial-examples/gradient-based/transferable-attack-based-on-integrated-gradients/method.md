# 3. 预备知识与 TAIG

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/paper.pdf#page=3)

## 3.1 记号与积分梯度

为便于表述，先给出一组记号。设 $F:\mathbb{R}^N \to \mathbb{R}^K$ 为一个分类网络，把输入 $x$ 映射为一个向量，其第 $k$ 个元素表示 logit 层第 $k$ 个输出节点的值；设 $f_k:\mathbb{R}^N \to \mathbb{R}$ 为把 $x$ 映射到第 $k$ 类输出值的网络映射，即 $F(x) = [f_1(x)\ \cdots\ f_k(x)\ \cdots\ f_K(x)]^T$，其中 $T$ 为转置算子。为简化记号，当 $k$ 表示 $K$ 中的任意类别或类别标签明确时，省略下标 $k$，即记 $f = f_k$。$x$ 与 $\tilde{x}$ 分别表示干净图像与对抗样本，$x_i$ 与 $\tilde{x}_i$ 表示它们的第 $i$ 个像素。$x$ 的类别标签记为 $y$。粗体符号（如 $\mathbf{x}$）表示图像、矩阵与向量，非粗体符号（如 $x_i$）表示标量。

积分梯度（integrated gradients, Sundararajan et al., 2017）是一种把深度网络的预测归因到其输入特征的方法。它计算出的归因值表示每个像素对网络输出的重要性，可视为注意力与显著性值。积分梯度基于两条公理建立——敏感性与实现不变性，并满足另外两条公理——线性与完整性。为讨论所提出的 TAIG，需要用到完整性公理。因此，下面简要介绍积分梯度与完整性公理。

积分梯度是从参考图像 $r$ 到输入图像 $x$ 的梯度的线积分。输入 $x$ 第 $i$ 个像素的积分梯度定义为

$$
\mathrm{IG}_i(f, x, r) = (x_i - r_i) \times \int_{\eta=0}^{1} \frac{\partial f(r + \eta \times (x - r))}{\partial x_i}\, d\eta, \tag{1}
$$

其中 $r_i$ 是 $r$ 的第 $i$ 个像素。本文中，参考 $r$ 选取为黑图。

完整性公理指出，$f(x)$ 与 $f(r)$ 之差等于 $\mathrm{IG}_i(f, x, r)$ 之和，即

$$
f(x) - f(r) = \sum_{i=1}^{N} \mathrm{IG}_i(f, x, r). \tag{2}
$$

为简化记号，当 $f$ 与 $r$ 明确时，$\mathrm{IG}_i(x)$ 与 $\mathrm{IG}_i(f, x)$ 都用来表示 $\mathrm{IG}_i(f, x, r)$，$\mathrm{IG}(x)$ 与 $\mathrm{IG}(f, x)$ 用来表示 $[\mathrm{IG}_1(f, x, r)\ \cdots\ \mathrm{IG}_N(f, x, r)]^T$。其他公理与积分梯度性质的细节见 Sundararajan et al.（2017）。

## 3.2 两个版本——TAIG-S 与 TAIG-R

我们提出两个用于非定向攻击的 TAIG 版本。第一个基于原始积分梯度，在直线路径上做积分。这个版本命名为直线路径积分梯度可迁移攻击（Transferable Attack based on Integrated Gradients on Straight-line Path, TAIG-S），其攻击方程定义为

$$
\tilde{x} = x - \alpha \times \mathrm{sign}(\mathrm{IG}(f_y, x)), \tag{3}
$$

其中积分梯度由 $x$ 的标签 $y$ 计算得到，$\alpha > 0$ 控制步长。

![fig1-ig-attention.png · PDF 第 3 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/fig1-ig-attention.png)

**图 1.** 一张原图及分别来自 ResNet50、InceptionV3 与 DenseNet121 的对应积分梯度（从左至右）。

第二个版本命名为随机分段线性路径积分梯度可迁移攻击（Transferable Attack based on Integrated Gradients on Random Piecewise Linear Path, TAIG-R）。设 $P$ 为一条随机分段线性路径，$x_0, \cdots, x_E$ 为其 $E+1$ 个转折点，包括起点 $x_0$ 与终点 $x_E$。从 $x_e$ 到 $x_{e+1}$ 的线段定义为 $x_e + \eta \times (x_{e+1} - x_e)$，其中 $0 \le \eta \le 1$。计算该线段的积分梯度时，以 $x_e$ 作为参考，相应的积分梯度可由式（1）计算。整条路径的积分梯度定义为

$$
\mathrm{RIG}_i(f, x_E, x_0) = \sum_{e=0}^{E-1} \mathrm{IG}_i(f, x_{e+1}, x_e). \tag{4}
$$

由随机分段线性路径计算得到的积分梯度称为随机路径积分梯度（random path integrated gradients, RIG）。注意 RIG 仍满足完整性公理：

$$
\sum_{i=1}^{N} \sum_{e=0}^{E-1} \mathrm{IG}_i(f, x_{e+1}, x_e) = \sum_{e=0}^{E-1} (f(x_{e+1}) - f(x_e)) = f(x_E) - f(x_0). \tag{5}
$$

需要强调的是，由其他路径计算得到的积分梯度也满足完整性公理（Sundararajan et al., 2017）。本文中，随机路径上的转折点 $x_e$ 由下式生成：

$$
x_e = x_0 + \tfrac{e}{E}(x_E - x_0) + v, \tag{6}
$$

其中 $e \in (0, 1, \cdots, E)$，$v$ 是服从支撑集为 $(-\tau, \tau)$ 的均匀分布的随机向量。TAIG-R 的攻击方程为

$$
\tilde{x} = x - \alpha \times \mathrm{sign}(\mathrm{RIG}(f_y, x)), \tag{7}
$$

它与 TAIG-S 相同，只是把 TAIG-S 中的 $\mathrm{IG}(f_y, x)$ 替换为 $\mathrm{RIG}(f_y, x)$。与 PGD 和 BIM 一样，TAIG 可以迭代使用。TAIG 中使用符号函数，是因为本研究用 $l_\infty$ 范数来衡量 $\tilde{x}$ 与 $x$ 之间的距离。

## 3.3 从三个视角看 TAIG

在 TAIG 的攻击方程（即式 3 与式 7）中，优化、注意力与平滑三类方法的整合并不明显。本节先从优化视角解释 TAIG，再依次从注意力与平滑视角解释。下面的讨论以 TAIG-S 为例，因为 TAIG-R 的讨论与之类似。

利用完整性公理，$f$ 的最小化可写成

$$
\min_x f(x) = \min_x \sum_{i=1}^{N} \big(\mathrm{IG}_i(x)\big) + f(r). \tag{8}
$$

由于 $f(r)$ 与 $x$ 无关，可以忽略。对式（8）两边取梯度，得到 $\nabla \mathrm{IG}_i(x)$ 之和等于 $\nabla f(x)$，这与 PGD 和 FGSM 用于白盒攻击的梯度相同。对 ReLU 网络可以证明

$$
\nabla f(x) = \sum_{i=1}^{N} \nabla\big(\mathrm{IG}_i(x)\big), \tag{9}
$$

其中 $\nabla(\mathrm{IG}_i(x))$ 的第 $j$ 个元素为

$$
\frac{\partial \mathrm{IG}_i(x)}{\partial x_j} =
\begin{cases}
\dfrac{\partial \mathrm{IG}_i(x)}{\partial x_j}, & \text{若 } i = j,\\
0, & \text{否则}.
\end{cases} \tag{10}
$$

证明见附录 A.1。计算 $\mathrm{IG}_i(x)$ 对 $x_i$ 的导数，并使用导数的定义，

$$
\frac{\partial \mathrm{IG}_i(x)}{\partial x_i} = \lim_{h \to 0} \frac{\mathrm{IG}_i(x + h\Delta x) - \mathrm{IG}_i(x)}{h}, \tag{11}
$$

其中 $\Delta x$ 的所有元素为零，只有第 $i$ 个元素为 1。使用后向差分，可近似为

$$
\frac{\partial \mathrm{IG}_i(x)}{\partial x_i} \approx \frac{\mathrm{IG}_i(x) - \mathrm{IG}_i(x - h\Delta x)}{h}, \tag{12}
$$

其中 $h > 0$。根据完整性公理，若一个对抗样本 $\tilde{x}^{\mathrm{tar}}$ 满足 $\mathrm{IG}_i(\tilde{x}^{\mathrm{tar}}) = 0,\ \forall i$，则 $f(\tilde{x}^{\mathrm{tar}}) - f(r) = 0$，其中 $r$ 在本文为黑图。换言之，对抗样本与黑图的网络输出相同，这意味着该对抗样本有很大概率被误分类。在式（12）中，$(\mathrm{IG}_i(x) - \mathrm{IG}_i(x - h\Delta x))/h$ 表示 $\mathrm{IG}_i(x)$ 与 $\mathrm{IG}_i(x - h\Delta x)$ 之间的斜率。$\mathrm{IG}_i(x)$ 与 $\mathrm{IG}_i(x - h\Delta x)$ 可分别看作当前 $x$ 与目标对抗样本的第 $i$ 个元素的积分梯度。为最小化式（8），我们寻找一个积分梯度为零的对抗样本。于是把目标积分梯度（即 $\mathrm{IG}_i(x - h\Delta x)$）设为零，使其不对网络输出产生贡献。令 $\mathrm{IG}_i(x - h\Delta x)$ 为零，得到

$$
\frac{\partial \mathrm{IG}_i(x)}{\partial x_i} \approx \frac{\mathrm{IG}_i(x)}{h}. \tag{13}
$$

鉴于式（13）中的 $h$ 为正，且 TAIG-S 使用 IG 的符号，可以得出以下结论：1）$\mathrm{sign}(\mathrm{IG}(x))$ 可用来近似 ReLU 网络的 $\mathrm{sign}(\nabla f)$；2）这一近似的质量取决于式（12），意味着 $\mathrm{sign}(\mathrm{IG}(x))$ 与 $\mathrm{sign}(\nabla f)$ 不一定非常接近。为在最小化时保持 $\nabla f$ 的符号，我们在式（12）中选择后向差分而非前向差分。若在式（12）中使用前向差分，式（3）中的项 $-\alpha \times \mathrm{sign}(\mathrm{IG}(f_y, x))$ 会变成 $+\alpha \times \mathrm{sign}(\mathrm{IG}(f_y, x))$，TAIG-S 将变为最大化 $f$。更详细的解释见附录 A.2。

![fig2-sign-approximation.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/fig2-sign-approximation.png)

**图 2.** 归一化的 $\|\mathrm{sign}(\mathrm{IG}(f, x)) - \mathrm{sign}(\nabla f)\|$ 与 $\|\mathrm{sign}(\mathrm{RIG}(f, x)) - \mathrm{sign}(\nabla f)\|$ 的相对频率分布。归一化方式为除以像素总数的 2 倍。用 ResNet50 计算 $\mathrm{IG}(f, x)$、$\mathrm{RIG}(f, x)$ 与 $\nabla f$。

![page-05-image-01.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/page-05-image-01.png)

图 2 展示了归一化 $\|\mathrm{sign}(\mathrm{IG}(f, x)) - \mathrm{sign}(\nabla f)\|_1$ 的分布，其中 $\|\cdot\|_1$ 为 $l_1$ 范数。平均而言，$\mathrm{sign}(\mathrm{IG}(f, x))$ 与 $\mathrm{sign}(\nabla f)$ 有 68% 的元素相同，表明 $\mathrm{sign}(\mathrm{IG}(f, x))$ 弱近似 $\mathrm{sign}(\nabla f)$。² 上述讨论也适用于 RIG，因为它同样满足完整性公理。图 2 也展示了归一化 $\|\mathrm{sign}(\mathrm{RIG}(f, x)) - \mathrm{sign}(\nabla f)\|_1$ 的分布，平均而言，$\mathrm{sign}(\mathrm{RIG}(f, x))$ 与 $\mathrm{sign}(\nabla f)$ 有 58% 的元素相同。由于 $\mathrm{sign}(\mathrm{IG}(f, x))$ 能弱近似 $\mathrm{sign}(\nabla f)$，TAIG-S 可用于执行白盒攻击。至于它如何提升黑盒攻击中的迁移性，我们相信从注意力与平滑的视角能获得更多洞见。

> 译注²：原文脚注为「需要强调的是，更好的近似并非我们的目标。当 $\mathrm{sign}(\mathrm{IG}(f, x))$ 接近 $\mathrm{sign}(\nabla f)$ 时，只意味着它在白盒攻击上更强。」

从注意力视角看，积分梯度能识别深度网络在预测时使用的关键特征，并给它们分配更高的积分梯度值。如果网络被训练来执行同一分类任务，它们很可能使用相似的关键特征。在式（12）中，后向差分里的目标积分梯度被设为零。通过用积分梯度修改输入图像，关键特征被改变，迁移性得以提升。为佐证这些论点，图 1 展示了不同网络对一张原图的积分梯度，图 3 展示了 TAIG-S 与 TAIG-R 攻击前后的积分梯度。这些图表明：1）不同模型对同一图像有相似的积分梯度；2）TAIG-S 与 TAIG-R 显著改变了积分梯度。

![fig3-ig-before-after.png · PDF 第 6 页](../../../../../wiki/adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/assets/fig3-ig-before-after.png)

**图 3.** 第一行是原图及攻击前后的 IG；第二行是原图及攻击前后的 RIG。图像从左至右依次为：原图、该图原始的 IG（RIG）、经 TAIG-S 攻击后的 IG（RIG）、经 TAIG-R 攻击后的 IG（RIG）。结果由 ResNet50 得到。

为避免对代理模型决策面的过拟合，基于增广的平滑方法被广泛使用。式（1）表明，当参考 $r$ 为黑图时，TAIG-S 采用了强度增广。由于 $r_i = 0$、$x_i \ge 0$ 且 TAIG-S 只使用符号函数，式（1）中的项 $(x_i - r_i)$ 可以忽略。因此，式（3）中的 $\mathrm{sign}(\mathrm{IG}(f_y, x))$ 只取决于 $\int_{\eta=0}^{1} \frac{\partial f(\eta x)}{\partial x_i}\, d\eta$，其离散形式为 $\frac{1}{S}\sum_{s=0}^{S} \frac{\partial f(s \times x / S)}{\partial x_i}$。这一离散形式表明，TAIG-S 使用来自强度增广图像的梯度之和来实施攻击。类似地，从式（1）、式（4）与式（6）可以看出，TAIG-R 同时施加噪声增广与强度增广来实施攻击。
