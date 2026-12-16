# 2 相关工作

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=3)

**基于空间的攻击。** 对于损失函数 $L(\cdot,\cdot)$ 与输入-输出数据对 $(x, y)$，在像素空间中构造对抗攻击的标准范式是求解

$$
\max_{\delta \in \mathbb{R}^n} L(x+\delta, y)\quad \text{s.t.}\quad \|\delta\|_p \le \varepsilon. \tag{1}
$$

流行的方法 PGD [29] 依赖向 ℓp 球的投影，在 $k = 0,\ldots,K-1$ 次迭代后给出 (1) 的解，即

$$
\delta_{k+1} = \Pi_{\|\cdot\|_p}\!\left(\delta_k + \gamma\cdot \mathrm{norm}\big(\nabla_\delta L(x+\delta_k, y)\big)\right). \tag{2}
$$

这里，$\Pi_{\|\cdot\|_p}(\cdot)$ 是向 ℓp 球的投影算子，$\gamma > 0$ 是步长，$\mathrm{norm}(\cdot)$ 表示对梯度的某种归一化，以确保每次更新在允许的 ℓp 球内最优地移动。例如，若 $p=2$，则 $\mathrm{norm}(\nabla_\delta L(x+\delta_k,y)) = \nabla_\delta L(x+\delta_k,y)/\|\nabla_\delta L(x+\delta_k,y)\|_2$；而若 $p=\infty$，则 $\mathrm{norm}(\nabla_\delta L(x+\delta_k,y)) = \mathrm{sign}(\nabla_\delta L(x+\delta_k,y))$。这意味着梯度是用 $\|\cdot\|_p$ 的对偶范数归一化的。最后，对抗图像为 $x_{\mathrm{adv}} = x + \delta_K$，并裁剪到 $[0,1]$ 内以落入有效图像范围。

**基于频率的攻击。** PGD 框架可以扩展到依赖 $x$ 的频率表示的攻击。SotA 基于频率的攻击考虑模型对高频/低频的敏感性，构造 PGD 型攻击，依赖某个正交频率变换 $D \in \mathbb{R}^{n\times n}$，例如小波 [18, 26]、离散余弦 [36, 40, 44] 或 Fourier [24, 32, 43]。于是，(2) 的频率版本通常写为

$$
\delta_{k+1} = \Pi_{\|\cdot\|_p}\!\left(\delta_k + \gamma\cdot \mathrm{norm}(g_k)\right), \tag{3}
$$

其中

$$
g_k = \nabla_\delta L\big(D^{-1}\mathrm{mask}(D(x+\delta_k)), y\big), \tag{4}
$$

所得对抗图像同样为 $x_{\mathrm{adv}} = x + \delta_K$，并裁剪到 $[0,1]$，与空间攻击类似。在 (4) 中，$\mathrm{mask}(\cdot)$ 表示一种选择特定频率范围的机制，模型对这些频率范围敏感，从而提高攻击的有效性，或使其容易迁移到目标模型。该设计的动机来自以下观察：神经网络表现出频谱偏置 [17, 33]，因而对某些频率范围内的扰动更脆弱。例如，$\mathrm{mask}(\cdot)$ 可以是随机乘性掩码或二值掩码 [40, 43]，也可以是选择输入图像高频/低频成分的某种非线性变换 [15, 36]。

尽管在经验上取得成功，(4) 形式的基于频率的攻击并没有为其设计提供理论依据，因为数据关于 $D$ 的表示被直接接入损失的梯度。因此，所得扰动不能保证是某个显式包含变换域结构的最大化问题的解。此外，标准 ℓp 约束并不反映变换所诱导的几何，导致约束集合与攻击构造之间不匹配。

近期工作已朝着解决这些局限迈出一步，通过特定任务的掩码策略在频域中纳入结构，从而形式化优化问题。尽管在面部伪造 [19] 或目标检测 [45] 等具体应用中有效，这些方法缺少通用框架，也没有清楚刻画 PGD 所投影到的约束集合。结果，把基于频率的攻击推导为满足结构化扰动约束的适当优化问题的解，仍然很大程度上未被探索。
