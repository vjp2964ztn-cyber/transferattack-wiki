# 3. 方法

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=2)

## 可迁移攻击中的积分梯度

给定一张干净图像 $x$，其通道数为 $C$、高为 $H$、宽为 $W$，真实标签为 $y$，可迁移攻击在代理模型 $f$ 上优化受 $\epsilon$ 约束的对抗扰动 $\delta'$：

$$
\delta' = \arg\max_{\delta}\; L(f(x+\delta), y), \quad \text{s.t. } \|\delta\|_\infty \le \epsilon, \tag{1}
$$

其中 $f(x)$ 是 softmax 输出，$L$ 是损失函数，通常为交叉熵损失。$\epsilon$ 常用 $L_p$ 范数衡量，也有工作探索其他感知度量（Zhao, Liu, and Larson 2020, 2023；Chen et al. 2024）。积分梯度是与输入图像同维的张量。给定代理模型 $f$，在生成对抗扰动时 IG 的第 $i$ 个分量为：

$$
\mathrm{IG}(x_t)_i = \big((x_t)_i - b_i\big) \cdot \int_0^1 \frac{\partial f\big(b + \alpha \cdot (x_t - b)\big)}{\partial (x_t)_i}\,\mathrm{d}\alpha, \tag{2}
$$

其中 $x_t = x + \delta_t$ 是第 $t$ 次迭代的输入图像，基线 $b$ 通常是黑色图像，$((x_t)-b)$ 是一条直的积分路径。式 (2) 可近似为：

$$
\mathrm{IG}(x_t)_i \approx \frac{((x_t)_i - b_i)}{N_I} \sum_{k=0}^{N_I-1} \frac{\partial f\Big(b + \frac{k+\lambda}{N_I} \cdot (x_t - b)\Big)}{\partial (x_t)_i}, \tag{3}
$$

其中 $N_I$ 是插值点数量，位置因子 $\lambda \in [0,1]$ 用来控制每个分段中插值点的位置。下面逐一介绍如何通过逐步实现多条、单调、多样的积分路径来细化现有基于 IG 的方法，整体思路如图 2 所示。

![图 2：积分路径逐步细化过程。(a) MIG 采用以黑图为基线的单一路径；(b) MuIG 采用任意基线的多条路径；(c) MuMoIG 进一步强制单调性；(d) MuMoDIGall 对路径做多样化但不强制单调；(e) MuMoDIG 去掉非单调的多样化路径](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/assets/fig2-integration-paths.png)

## 用多条单调积分路径攻击

模型可解释性领域的工作表明，只有一条积分路径的 IG 会因输出流形的高曲率位置而累积不稳定的梯度（Kapishnikov et al. 2021），如图 3 所示。我们推断这个问题同样会限制 IG 在可迁移攻击中的直接使用。因此，我们提出多重积分梯度（Multiple Integrated Gradients, MuIG）：假设基线 $b$ 服从某个分布，而不再是此前（Huang and Kong 2022；Ma et al. 2023）固定的黑图。于是 MuIG 的第 $i$ 个分量变为：

$$
\mathrm{MuIG}(x_t)_i = \mathbb{E}_b\big(\mathrm{IG}(x_t)_i\big), \tag{4}
$$

即在式 (2) 上加了期望算子 $\mathbb{E}_b$。

![图 3：输出流形的高曲率位置对单一积分路径的影响](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/assets/fig3-high-curvature.png)

![图 3 的 3D 曲面原始位图（PDF 第 3 页）](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/assets/page-03-image-01.png)

用多条积分路径解释 DNN 时，基线有多种选择（Sturmfels, Lundberg, and Lee 2020），例如纯色图、带噪图与模糊图（Xu, Venugopalan, and Sundararajan 2020）。然而我们的探索性实验表明，使用任意基线会严重损害迁移性，且基线越多越差。原因是此时积分路径 $(x_t-b)$ 的符号不一定与梯度 $\frac{\partial f(x_t+\alpha\cdot(x_t-b))}{\partial x_t}$ 的符号一致。当两者对应元素的符号完全相反时，梯度方向受到的破坏最严重，会导致相反的更新方向并恶化迁移性。

为避免积分路径与梯度之间的这种符号冲突，我们定义**单调积分路径**，并给出如下命题（证明见附录）：

> **定义 1（单调积分路径）** 考虑一条由插值点序列 $(x_0,\ldots,x_{N_I-1})$ 构成的积分路径。若对任意插值点 $x_k$ 满足：1) 对所有 $s < k$，$(x_s)_i \le (x_k)_i$；2) 对所有 $m > k$，$(x_m)_i \ge (x_k)_i$，其中 $0 \le s < k < m \le N_I-1$ 且 $0 \le i \le C\cdot H\cdot W$，则称该路径为单调积分路径。
>
> **命题 1** 在用积分梯度为可迁移攻击生成对抗样本时，积分路径应当是单调积分路径。

定义 1 保证序列中较早插值点的元素总是不大于较晚插值点的对应元素。命题 1 保证在生成对抗样本的过程中，梯度元素的符号不会被积分路径改变，因为 $(x_t-b)$ 的所有元素都为正。定义 1 也解释了现有方法 MIG（Ma et al. 2023）用黑图基线为何能提升迁移性：它天然构成一条单调积分路径。相反，用任意基线（如带噪图）构造的积分路径不满足该定义。

受随机量化方法（Wu et al. 2023）启发，我们提出下界量化（Lower Bound Quantization, LBQ）来生成符合命题 1 的基线，即基线 $\mathrm{LBQ}(x_t)$ 的所有元素都不超过 $x_t$。具体做法如下：

1. 把 $x_t$ 的每个通道转成一维向量，并按元素值升序排列。
2. 随机选取 $N_R-1$ 个（$2 \le N_R$）分点，把每个向量切成 $N_R$ 个区域，并把每个区域内的所有元素替换成该区域的最小值。
3. 把上述处理后的各通道向量转回原通道维度。

![图 4：(a) 下界量化（LBQ）把每个区域的元素量化为该区域最小值；(b) 由此得到强制单调路径的基线图像](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/assets/fig4-lbq-baselines.png)

![图 4 的输入图像与三张基线样例（PDF 第 4 页）](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/assets/page-04-image-01.png)
![图 4 的基线样例 2（PDF 第 4 页）](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/assets/page-04-image-02.png)
![图 4 的基线样例 3（PDF 第 4 页）](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/assets/page-04-image-03.png)
![图 4 的基线样例 4（PDF 第 4 页）](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/assets/page-04-image-04.png)

图 4 展示了 LBQ 并可视化了若干生成的基线图像。我们把使用上述单调路径的 MuIG 称为多重单调积分梯度（Multiple Monotonic Integrated Gradients, MuMoIG）。

## 用多样化积分路径攻击

在确保多条路径单调之后，我们进一步考察路径上插值点的性质。具体地，我们计算插值点之间的余弦相似度。图 5 表明，在一串插值点上算出的梯度缺乏多样性：相邻位置梯度的余弦相似度非常高。用式 (3) 累积这类相似梯度，不能有效减少对代理模型 $f$ 的过拟合，因为这些梯度在高维空间中提供的信息有限。

![图 5：沿一条直线路径的 10 个插值点之间算出的梯度余弦相似度](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/assets/fig5-gradient-cosine.png)

![图 5 的余弦相似度热力图原始位图（PDF 第 4 页）](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/assets/page-04-image-05.png)

为解决这一限制，我们沿用既有工作（Zhang et al. 2024）的做法，用输入变换降低梯度的余弦相似度：

$$
\mathrm{MuMoDIG}_{\text{all}}(x_t)_i = \mathbb{E}_T\Big(\mathbb{E}_{b|T}\big(\mathrm{IG}_{\text{all}}(x_t)_i\big)\Big), \tag{5}
$$

其中 $T$ 表示输入变换，且所有多样化路径都被保留，不管是否满足单调性。这构成 Multiple Monotonic Diversified Integrated Gradients_all（MuMoDIGall）。为保证梯度多样性足够，变换通常包含复合操作，每次从中随机选择一种。这里沿用常见做法，使用两个简单变换：缩放与填充（resizing and padding, RP）（Xie et al. 2019）与仿射变换（affine transformation, AF），等概率选择。

此外容易看出，从变换后输入到输入的积分路径无法保证单调，违反命题 1。因此我们丢弃这类非单调路径，式 (5) 变为：

$$
\mathrm{MuMoDIG}(x_t)_i = \mathbb{E}_T\Big(\mathbb{E}_{b|T}\big(\mathrm{IG}_{\text{mo}}(x_t)_i\big)\Big), \tag{6}
$$

它可用蒙特卡洛采样近似为：

$$
\mathrm{MuMoDIG}(x_t)_i \approx I \cdot \sum_{p=0}^{N_T} \sum_{q=0}^{N_B-1} \big(\mathrm{IG}_{\text{mo}}(x_t)_{p,q}\big)_i, \tag{7}
$$

其中 $I = 1\big/((N_T+1)\cdot N_B)$，$N_T$ 是采样变换的数量，$N_B$ 是采样基线的数量。除了 $N_T$ 个额外变换，还对输入图像施加一个固定的恒等变换。完成上述所有步骤后，即得到最终方法：多重单调多样积分梯度（MuMoDIG）。

与 MIG（Ma et al. 2023）类似，MuMoDIG 也叠加动量项（Dong et al. 2018）以进一步提升迁移性。此时上式中的 $I$ 可省略，因为它在梯度归一化中会抵消。我们还发现，用 $-\log f(x)$ 代替 $-f(x)$ 作为损失函数，对我们的方法和现有基于 IG 的攻击都带来略好的表现。

## IG 用于可解释性与用于可迁移性的区别

这里进一步阐明 IG 用于模型可解释性与用于可迁移攻击的根本差异。一般而言，可解释性中的 IG 关注给出更好的视觉解释，因而优先看重梯度与积分路径乘积的整体幅度；而可迁移攻击旨在扰乱预测，梯度方向的符号比乘积的幅度更关键。

直接把高级 IG 技术（如 BlurIG、GIG 与 IDGI）用于可迁移攻击，其具体弱点包括：1) BlurIG 用一列模糊图像作基线，会遇到与 MuIG 相同的问题——它们无法形成单调积分路径；2) GIG 与 IDGI 虽以黑图为基线，却面临与 MuMoDIGall 相同的问题：连接起点与终点的直线是单调积分路径，但中间实际的积分路径无法保证单调。
