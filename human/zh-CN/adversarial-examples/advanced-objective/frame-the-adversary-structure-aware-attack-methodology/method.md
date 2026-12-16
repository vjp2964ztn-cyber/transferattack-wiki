# 方法（3 背景与 4 主要结果）

[中文目录](index.md) · [原始 PDF 第 4 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=4)

## 3 背景

**记号。** 用 $\mathbb{F}$ 表示 $\mathbb{R}$ 或 $\mathbb{C}$。用 $\Psi^*$ 表示共轭转置，即 $\Psi^* = \overline{\Psi}^T$；用 $\Psi^+ = (\Psi^*\Psi)^{-1}\Psi^*$ 表示 $\Psi \in \mathbb{C}^{N\times n}$ 的伪逆（Moore–Penrose 逆）；$\Psi$ 的实部记为 $\Re(\Psi)$。

**框架与正交基。** 正交基能提供优雅的数据表示，而称为框架（frame）[8] 的过完备基则带来关键的数据处理优势。框架是一个过完备集合，其向量数多于空间维数，但仍张成整个环境空间（参见附录 A）。这种过完备性可被用来灵活地设计框架，使其与数据几何对齐。例如，SF 框架常被构造来匹配数据几何，从而提升特征提取性能 [27]，因为过完备性使框架能够灵活捕获局部化和有方向的模式 [31]。下面先介绍与框架相关的算子，再进入有代表性的 Gabor 框架类；它们将构成我们对抗框架的基础。

**定义 1**（[8]）。设 $(\psi_i)_{i=1}^{N}$（$N \ge n$）是 $\mathbb{F}^n$ 中的一个框架。对 $x \in \mathbb{F}^n$，该框架对应的分析算子 $\Psi \in \mathbb{F}^{N\times n}$ 定义为 $\Psi x := (\langle x, \psi_i\rangle)_{i=1}^{N}$。该框架对应的 Gram 算子以矩阵形式定义为 $G = \Psi\Psi^* \in \mathbb{F}^{N\times N}$。

**注 2。** 分析算子是单射；当 $N > n$ 时 Gram 算子秩亏，它揭示了框架的一些有趣性质：反映框架元素之间的线性依赖关系，从而提供其代数结构的信息。框架实现无损数据展开：对任意 $x \in \mathbb{F}^n$，有 $x = \Psi^*(\Psi^*)^+ x = \Psi^+\Psi x$，其中 $\Psi^+ = (\Psi^*\Psi)^{-1}\Psi^*$ 是 $\Psi$ 的伪逆；由于 $\Psi$ 的单射性，它充当 $\Psi$ 的左逆。重要的是，框架理论可推广到更高维，例如对数据 $x \in \mathbb{R}^{n\times n}$ 可使用张量代数；更多细节见附录 A。

给定行归一化的 $\Psi \in \mathbb{F}^{N\times n}$，其平均相干性（average coherence）[5] 定义为

$$
\nu(\Psi) = \frac{1}{N-1}\max_i \left|\sum_{j=1,\,j\ne i}^{N} \langle \psi_i, \psi_j\rangle\right|,\qquad i=1,\ldots,N. \tag{5}
$$

平均相干性依赖 Gram 矩阵，并通过度量各行在 $n$ 维单位球内的分散程度来反映框架的几何：相干性越小，行向量越分散。相反，较大的 $\nu(\Psi)$ 表明存在几何退化，例如向量在环境空间中分布不佳，原因是它们之间存在大量线性依赖。

**定义 3**（[31]）。离散 Gabor 框架（discrete Gabor frame, DGF）由非零向量 $g \in \mathbb{F}^n$ 的 SF 平移生成。平移由 Gabor SF 参数 $\alpha, \beta > 0$、$\alpha\beta < n$ 控制，使框架元素为 $\psi_{k,p,j} = \exp(2\pi i \beta p j/n)\,g(j-\alpha k)$，其中 $k = 0,\ldots,(n/\alpha)-1$，$p = 0,\ldots,(n/\beta)-1$，$j = 0,\ldots,n-1$。在 $p, k$ 上建立网格并以单一指标 $i$ 表示，得到 $i = 0,\ldots,N-1$，其中 $N = n^2/\alpha\beta$，于是可等价地写为 $\psi_{k,p,j} = \psi_{i,j}$。相应的分析算子为 $\Psi \in \mathbb{C}^{N\times n}$，其行元素为 $\psi_i^* \in \mathbb{C}^n$，$i = 0,\ldots,N-1$。这里要指出，Gabor 参数 $\alpha,\beta$ 对 $\Psi$ 的表示能力有重要影响 [22]，分别选取它们是一项有挑战性的任务 [34]。此外，由注 2 可得 $x = \Psi^+\Psi x$。

**为什么用 Gabor 框架？** 与 Fourier/离散余弦等全局正交变换不同，DGF 提供灵活的 SF 数据表示 [10]，其过完备性使空间、频率与方向上的同时局部化成为可能，因而很适合作图像中自然出现的边缘与方向模式的候选表示 [16, 27]。这种对结构化、重叠频谱模式的自适应表示，使过完备性在对抗设定中尤为重要：通过在 DGF 域表达攻击，可以按跨不同网络架构共享的频谱敏感性来塑造它们。更进一步，Gabor 表示与视觉处理机制之间的紧密联系 [13, 20] 有助于解释为何 Gabor 框架诱导的范数与人类感知密切相关 [6]，而空间 ℓp 范数则不具备这一性质；这进一步促使我们构建基于 DGF 的攻击方法论，将在第 4 节给出。

**算法 1：DGF-PGD**

- 输入：原始图像 $x$，DGF 分析算子 $\Psi$，攻击水平 $\varepsilon > 0$
- 输出：对抗图像 $x_{\mathrm{adv}}$
1. 计算 $\Re(M_D)$ 与 $(\Re(M_D))^{-1}$；初始化 $\delta_0$
2. **for** $k = 0,\ldots,K-1$ **do**
3. $\quad \tilde{g}_k = \nabla_\delta L(x+\delta_k, y)$
4. $\quad \delta_{k+1} = \Pi_{C_{M_D}}\!\left(\delta_k + \gamma\,\dfrac{(\Re(M_D))^{-1}\tilde{g}_k}{\sqrt{(\tilde{g}_k)^T(\Re(M_D))^{-1}\tilde{g}_k}}\right)$
5. $x_{\mathrm{adv}} = \mathrm{clip}(x+\delta_K, 0, 1)$

## 4 主要结果

**定义 4。** 对 $\varepsilon > 0$，设 $\Psi \in \mathbb{F}^{N\times n}$ 是 DGF 分析算子。若 $\delta \in \mathbb{F}^n$ 满足 $\|\delta\|_{\mathbb{F}^n} \le \varepsilon$（对 $\mathbb{F}^n$ 中某个范数 $\|\cdot\|_{\mathbb{F}^n}$），称 $\delta$ 是水平 $\varepsilon$ 的空间攻击。进而，若 $w \in \mathbb{F}^N$ 满足 $\|w\|_{\mathbb{F}^N} \le \varepsilon$ 且对某个 $\delta \in \mathbb{F}^n$ 有 $w = \Psi\delta$，称 $w$ 是水平 $\varepsilon$ 的可容许框架攻击（admissible frame attack）。

**引理 5**（证明见附录 B.1）。对 $\delta \in \mathbb{F}^n$、$\varepsilon > 0$，令 $w = \Psi\delta \in \mathbb{F}^N$，其中 $\Psi \in \mathbb{F}^{N\times n}$ 是 DGF 分析算子。若 $\delta \in \mathbb{F}^n$ 是水平 $\varepsilon$ 的空间攻击，则 $w = \Psi\delta$ 是水平 $\|\Psi\|_{\mathrm{op}}\varepsilon$ 的可容许框架攻击，其中 $\|\Psi\|_{\mathrm{op}} = \max_{\|\delta\|_{\mathbb{F}^n}\le 1}\|\Psi\delta\|_{\mathbb{F}^N}$。反过来，若 $w \in \mathbb{F}^N$ 是水平 $\varepsilon$ 的可容许框架攻击，则 $\delta = \Psi^+ w$ 是水平 $\|\Psi^+\|_{\mathrm{op}}\varepsilon$ 的空间攻击，其中 $\|\Psi^+\|_{\mathrm{op}} = \max_{\|w\|_{\mathbb{F}^N}\le 1}\|\Psi^+ w\|_{\mathbb{F}^n}$。

引理 5 的目的是表明：框架域中的任何可容许攻击都由空间域中某个适当的攻击诱导，反之亦然。

**威胁模型。** 我们在白盒设定下工作：攻击者可以访问模型、输入数据与梯度以及损失函数。在第 5.2 节，我们还评估基于迁移的黑盒攻击，即在源模型上构造的对抗样本在未见过的模型上评估。这种组合评估攻击的有效性，即使超出源模型，从而回应（†）。最后，我们引入一个结构化的、基于 DGF 的扰动集，其几何促进 SF 局部化的攻击。

**所提出的对抗攻击。** 我们受到 Zhang 等人 [43] 与 Duan 等人 [15] 的启发，他们提出依赖正交变换的基于频率的对抗攻击。类似地，我们也推导基于频率的对抗攻击，但在以下方面有所区别：a) 我们在 DGF（非正交）域中操作，其分析算子本身具有结构，并在数据表示上提供更大灵活性；b) 我们引入一个新的扰动集上的最大化问题，该集合满足加权 DGF 范数约束。我们针对该集合采用一种投影梯度上升变体，并证明相应的投影算子给出最大化问题的解，从而形成一种有原则的攻击方法论。由引理 5，我们在空间域推导的攻击会诱导框架域中的攻击。下面给出完整框架。

设分类损失为 $L(\cdot,\cdot)$，并选择一个基于 DGF 的分析算子。然后，把任意干净图像 $x \in \mathbb{R}^n$ 变换到 DGF 域：$z = \Psi x \in \mathbb{C}^N$。对 $\varepsilon > 0$，我们提出求解

$$
\max_{w}\ L\big(\Psi^+(z+w), y\big),\quad \text{s.t.}\quad w = \Psi\delta,\ \|w\|_D \le \varepsilon, \tag{6}
$$

其中 $w \in \mathbb{C}^N$ 是关于 $\|\cdot\|_D$ 的水平 $\varepsilon$ 可容许框架攻击（参见定义 4），这里 $\|\cdot\|_D$ 定义为加权 Gabor 范数：

$$
\|w\|_D = \sqrt{w^* D w}. \tag{7}
$$

$D \in \mathbb{R}^{N\times N}$ 是对角加权矩阵，它构成平均相干性 (5) 的函数：

$$
d_i = \left(\tau + (N-1)^{-1}\left|\sum_{j=1}^{N}\langle \psi_i, \psi_j\rangle\right|\right)^{-1},\qquad i=1,\ldots,N,\ \tau > 0. \tag{8}
$$

现在，把 (7) 改写为 $\|w\|_D = \|\Psi\delta\|_D = \sqrt{\delta^T M_D \delta}$，其中

$$
M_D = \Psi^* D \Psi \in \mathbb{C}^{n\times n}. \tag{9}
$$

**为什么 (8) 重要？** $D$ 应以类似于 Gram 算子的方式反映框架几何（参见定义 1）。通过把 $D$ 定义为平均相干性的正则化逆代理，我们以正定且稳定的方式（由于 $\tau > 0$ 足够小）进行降权，防止冗余框架元素主导攻击水平，从而施加一种更好地反映内在信号空间复杂度的扰动范数。

由注 2，$\Psi$ 允许无损展开，因此得到 $\delta = \Psi^+ w$。由于 $w$ 是可容许框架攻击，由引理 5，$\delta$ 是空间攻击，于是可以方便地把优化问题移到空间域；因此 (6) 等价地写为

$$
\max_{\delta}\ L(x+\delta, y)\quad \text{s.t.}\quad \delta^T M_D \delta \le \varepsilon^2. \tag{10}
$$

对 (9) 中的 $M_D$，我们引入扰动集

$$
C_{M_D} := \{\delta \in \mathbb{R}^n \mid \delta^T M_D \delta \le \varepsilon^2\}. \tag{11}
$$

为求解 (10)，我们依赖投影梯度上升，其方向由 $C_{M_D}$ 决定。于是得到（证明见附录 B.2）

$$
\delta_{k+1} = \Pi_{C_{M_D}}\!\left(\delta_k + \gamma\,\frac{(\Re(M_D))^{-1}\tilde{g}_k}{\sqrt{(\tilde{g}_k)^T(\Re(M_D))^{-1}\tilde{g}_k}}\right), \tag{12}
$$

其中 $\tilde{g}_k = \nabla_\delta L(x+\delta_k)$，而 $\Pi_{C_{M_D}}(\cdot)$ 是关于 ℓ2 范数的 $C_{M_D}$ 上的投影算子，如下给出。

**命题 6**（证明见附录 B.3）。设 $\Psi \in \mathbb{F}^{N\times n}$ 是 DGF 对应的分析算子，$M_D = \Psi^* D \Psi$，则对任意 $\delta \in \mathbb{R}^n$，(11) 中定义的集合 $C_{M_D}$ 上关于 ℓ2 范数的投影算子为

$$
\Pi_{C_{M_D}}(\delta) = \arg\min_{\delta' \in C_{M_D}} \|\delta' - \delta\|_2 =
\begin{cases}
\delta, & \delta^T M_D \delta \le \varepsilon^2,\\
(I + 2\lambda \Re(M_D))^{-1}\delta, & \delta^T M_D \delta > \varepsilon^2,
\end{cases} \tag{13}
$$

其中 $\lambda = \lambda(\varepsilon) > 0$ 唯一确定。

![图 2](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/assets/fig2-evaluation.png)

**图 2.** 在示例 RobustBench 模型 [9] 上对基线（ε = 16/255）与我们的攻击（ε_DGF = ηε）的评估。

![图 2(a) 的示例图像](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/assets/page-06-image-01.png)

![图 2(a) 的示例图像](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/assets/page-06-image-02.png)

图 2(a)：示例 CIFAR100 对抗图像，附 SSIM 质量与 ASR 攻击效率数值。粗体字母表示在两项评估指标上综合表现最好的方法。图 2(b)：所提攻击与两个基线对应于图 2(a) 对抗样本的空间（上）与频率（下）表示。我们的攻击适应图像中出现的 SF 模式，利用跨不同环境维度持续存在的频谱偏置（参见图 1(b)），从而优于不具备类似双重局部化的基线。
