# 附录

[中文目录](index.md) · [原始 PDF 第 12 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/paper.pdf#page=12)

## A 第 3 节细节

下面给出框架的数学定义。

**定义 7**（[8]）。$\mathbb{F}^n$ 中 $N$ 个向量的集合 $(\psi_i)_{i=1}^{N}$（$N \ge n$）是 $\mathbb{F}^n$ 的框架，当且仅当它是 $\mathbb{F}^n$ 的生成集。等价地，若存在 $0 < A \le B < \infty$（框架界），使得对任意 $x \in \mathbb{F}^n$ 都有

$$
A\|x\|_2^2 \le \sum_{i=1}^{N} |\langle x,\psi_i\rangle|^2 \le B\|x\|_2^2, \tag{15}
$$

则 $(\psi_i)_{i\in\mathbb{N}}$ 是 $\mathbb{F}^n$ 的框架。

尽管框架通常在 1D 情形下研究（例如 $x \in \mathbb{R}^n$），但借助框架的张量代数，它们可自然推广到 2D 数据，因为两个框架的张量积本身也是框架 [31]。因此，对 $x \in \mathbb{R}^{n\times n}$ 以及如定义 3 中具有分析算子 $\Psi \in \mathbb{C}^{N\times n}$ 的 DGF，有

$$
(\Psi \otimes \Psi)\mathrm{vec}(x) = \Psi x \Psi^T = w \in \mathbb{C}^{N\times N}, \tag{16}
$$

其中 $\Psi \otimes \Psi$ 是 $\mathbb{C}^{N\times n}\otimes \mathbb{C}^{N\times n} \cong \mathbb{C}^{N^2\times n^2}$ 中 DGF 对应的分析算子。此时称 $\Psi$ 为二维可分 DGF 分析算子。与注 2 类似，2D 框架也允许无损展开 [31]：

$$
x = \Psi^+ w (\Psi^+)^T, \tag{17}
$$

其中 $\Psi^+ \in \mathbb{C}^{n\times N}$ 是 $\Psi \in \mathbb{C}^{N\times n}$ 的伪逆。

![图 4](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/assets/fig4-examples.png)

**图 4.** 图像及其对抗样本示例，附 SSIM 质量与 ASR 攻击效率数值。评估模型为 ImageNet 上的预训练 RegNet（上）与 CIFAR100 上的预训练 ResNet（下）；基线分别为 ε = 8/255 与 ε = 16/255，我们的攻击分别为 ε_DGF = η·8/255 与 ε_DGF = η·16/255。粗体字母表示在两项评估指标上综合表现最好的方法。

![图 4 的位图层](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/assets/page-13-image-01.png)

![图 4 的位图层](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/assets/page-13-image-02.png)

基于上述框架，我们可以轻松把第 4 节提出的方法论推广到 $x \in \mathbb{R}^{n\times n}$ 的图像，对应对抗攻击 $\delta \in \mathbb{R}^{n\times n}$，于是由引理 5，$w = \Psi\delta\Psi^T \in \mathbb{C}^{N\times n}$ 是可容许框架攻击；更多细节见附录 B.4。

## B 第 4 节的证明

### B.1 引理 5 的证明

**证明。** 对第一条，设 $\delta$ 是 $\mathbb{F}^n$ 中水平 $\varepsilon$ 的空间攻击，即 $\|\delta\|_{\mathbb{F}^n} \le \varepsilon$。则对 $w = \Psi\delta$，有

$$
\|w\|_{\mathbb{F}^N} = \|\Psi\delta\|_{\mathbb{F}^N} \le \|\Psi\|_{\mathrm{op}}\varepsilon.
$$

由 $\Psi$ 的定义，$w$ 是水平 $\|\Psi\|_{\mathrm{op}}\varepsilon$ 的可容许框架攻击。

对第二条，设 $w = \Psi\delta$ 是水平 $\varepsilon$ 的可容许框架攻击，即 $\|w\|_{\mathbb{F}^N} \le \varepsilon$。由框架提供的无损展开，有

$$
\|\delta\|_{\mathbb{F}^n} = \|\Psi^+ w\|_{\mathbb{F}^n} \le \|\Psi^+\|_{\mathrm{op}}\varepsilon.
$$

证毕。

### B.2 式 (12) 的推导

**证明。** 我们通过投影梯度上升的变体求解 (10)。为此，寻求在扰动集 (11) 所诱导几何下的最速上升方向。在第 $k$ 次迭代，令 $\tilde{g}_k = \nabla_\delta L(x+\delta_k, y)$，求解

$$
u^\star = \arg\max_{u\in\mathbb{R}^n} (\tilde{g}_k)^T u \quad \text{s.t.}\quad u^T M_D u \le 1. \tag{18}
$$

由 (8) 的定义以及 $\Psi$ 的单射性，$M_D$ 是 Hermitian 且正定的，因而可逆。此外，对任意 $u \in \mathbb{R}^n$，有 $u^T M_D u = u^T \Re(M_D) u$。

写出 (18) 的拉格朗日函数：

$$
\mathcal{L}(u;\lambda) = (\tilde{g}_k)^T u - \lambda\big(u^T\Re(M_D)u - 1\big),\qquad \lambda \ge 0. \tag{19}
$$

由 KKT 条件，有

$$
\nabla_u \mathcal{L}(u;\lambda) = 0 \implies \tilde{g}_k = 2\lambda\Re(M_D)u \implies u = \frac{(\Re(M_D))^{-1}\tilde{g}_k}{2\lambda}. \tag{20}
$$

施加积极约束 $u^T\Re(M_D)u = 1$，得到

$$
\frac{(\tilde{g}_k)^T(\Re(M_D))^{-1}\tilde{g}_k}{(2\lambda)^2} = 1 \implies 2\lambda = \sqrt{(\tilde{g}_k)^T(\Re(M_D))^{-1}\tilde{g}_k}. \tag{21}
$$

因此，最速上升方向为

$$
u^\star = \frac{(\Re(M_D))^{-1}\tilde{g}_k}{\sqrt{(\tilde{g}_k)^T(\Re(M_D))^{-1}\tilde{g}_k}}. \tag{22}
$$

于是，沿 (22) 方向实施投影梯度上升即得 (12)，证明完成。

### B.3 命题 6 的证明

**证明。** 利用标准优化理论 [7]，构造拉格朗日函数

$$
\begin{aligned}
\mathcal{L}(\delta';\lambda) &= \frac{1}{2}\|\delta'-\delta\|_2^2 + \lambda\big((\delta')^T M_D \delta' - \varepsilon^2\big)\\
&= \frac{1}{2}\|\delta'-\delta\|_2^2 + \lambda\big((\delta')^T \Re(M_D)\delta' - \varepsilon^2\big), \tag{23}
\end{aligned}
$$

其中 $\lambda \ge 0$。由 KKT 条件，得到

$$
\nabla_{\delta'}\mathcal{L} = 0 \implies (\delta'-\delta) + 2\lambda\Re(M_D)\delta' = 0 \implies \delta' = (I + 2\lambda\Re(M_D))^{-1}\delta, \tag{24}
$$

其中 $(\delta')^T\Re(M_D)\delta' \le \varepsilon^2$，且 $\lambda\big((\delta')^T\Re(M_D)\delta' - \varepsilon^2\big) = 0$。由于 $\Re(M_D)$ 可逆，对任意 $\lambda \ge 0$，$I + 2\lambda\Re(M_D)$ 也可逆。

若 $\delta \in C_{M_D}$，则它满足约束且 $\lambda = 0$，得到 $\delta' = \delta$。若 $\delta \notin C_{M_D}$，则约束积极，$\lambda > 0$，且 $\delta' = (I+2\lambda\Re(M_D))^{-1}\delta$，其中 $\lambda$ 的选取使 $(\delta')^T\Re(M_D)\delta' = \varepsilon^2$。综上，

$$
\Pi_{C_{M_D}}(\delta) =
\begin{cases}
\delta, & \delta^T M_D \delta \le \varepsilon^2,\\
(I+2\lambda\Re(M_D))^{-1}\delta, & \delta^T M_D \delta > \varepsilon^2,
\end{cases} \tag{25}
$$

这完成了证明的第一部分。

由于 $M_D$（以及 $\Re(M_D)$）的正定性，集合 $C_{M_D}$ 非退化，且对任意 $\delta$ 投影唯一。为计算 $\lambda$，对 $\Re(M_D)$ 作对角化，使 $\Re(M_D) = U\Lambda U^T$，其中 $\Lambda$ 为对角矩阵、对角元 $\mu_i > 0$（$i=1,\ldots,n$），并令 $\zeta = U^T\delta$。定义

$$
\phi(\lambda) := \sum_{i=1}^{n}\frac{\mu_i \zeta_i^2}{(1+2\lambda\mu_i)^2} - \varepsilon^2; \tag{26}
$$

可以证明 $\phi$ 是严格递减的连续函数。并且 $\phi(0) > 0$，且

$$
\phi(\lambda) \xrightarrow{\lambda\to\infty} -\varepsilon^2 < 0. \tag{27}
$$

由介值定理与严格单调性，存在唯一的 $\lambda^* > 0$ 满足 $\phi(\lambda^*) = 0$；我们用二分法求解 $\phi(\lambda) = 0$ 得到 $\lambda^*$。

![图 5](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/assets/fig5-heatmaps.png)

**图 5.** ImageNet 上的 ASR（%），ε = 8/255、ε_DGF = η·8/255，模型为不同预训练（上）与 RobustBench（下）模型；从左到右：所提攻击、AutoAttack、F-PGD。颜色深浅表示更高的迁移性。我们观察到，当把攻击水平加倍时（参见图 3(a)），所提攻击在多种模型上都持续比基线更具迁移性。这些结果符合我们从基于结构化变换的有原则方法论推导攻击的动机。

![图 5 的位图层](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/assets/page-15-image-01.png)

### B.4 向二维情形的扩展

在第 4 节中，所提方法论考虑 1D 数据；要扩展到 ImageNet 与 CIFAR100 彩色图像这样的 2D 数据，我们需要按批与逐通道处理。为此，我们遵循附录 A 描述的 2D 扩展：把向量大写转为矩阵记号，使用二维可分 DGF 分析算子，并使用 $D$ (8) 执行可分的（即按行与按列的）加权。把 (7) 中的 ℓ2 范数换成 Frobenius 范数 $\|\cdot\|_F$，得到 2D 情形的

$$
\|\Psi\Delta\Psi^T\|_D^2 = \|W\|_D^2 = \mathrm{tr}(W^T D W D),
$$

或等价地

$$
\|W\|_D = \sqrt{\mathrm{vec}(W)^T(D\otimes D)\mathrm{vec}(W)} = \sqrt{\mathrm{vec}(\Delta)^T(M_D\otimes M_D)\mathrm{vec}(\Delta)},
$$

其中 $\mathrm{tr}(\cdot)$ 表示矩阵的迹，$M_D$ 如 (9)。于是，稍微滥用记号、把 1D 与 2D 情形的扰动集都记作 $C_{M_D}$，由 (11) 与 (12) 得到

$$
C_{M_D} = \{\Delta \in \mathbb{R}^{n\times n}: \mathrm{tr}(\Delta^T M_D \Delta M_D) \le \varepsilon^2\}, \tag{28}
$$

$$
\Delta_{k+1} = \Pi_{C_{M_D}}\!\left(\Delta_k + \gamma\,\frac{(\Re(M_D))^{-1}\tilde{G}_k(\Re(M_D))^{-1}}{\sqrt{(\tilde{G}_k)^T(\Re(M_D))^{-1}\tilde{G}_k(\Re(M_D))^{-1}}}\right), \tag{29}
$$

其中 $\tilde{G}_k = \nabla_\Delta L(X+\Delta_k, Y)$，且 (29) 中使用了恒等式 $(\Re(M_D)\otimes\Re(M_D))^{-1} = (\Re(M_D))^{-1}\otimes(\Re(M_D))^{-1}$。于是，命题 6 对应的投影为

$$
\Pi_{C_{M_D}}(\Delta) = \arg\min_{\Delta'\in C_{M_D}}\|\Delta'-\Delta\|_F =
\begin{cases}
\Delta, & \Delta \in C_{M_D},\\
(I+2\lambda\Re(M_D))^{-1}\Delta(I+2\lambda\Re(M_D))^{-1}, & \Delta \notin C_{M_D},
\end{cases} \tag{30}
$$

它可由附录 B.3 的证明借助所有相关矩阵的 2D 可分性直接类推得到。

![图 6](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/assets/fig6-heatmaps.png)

**图 6.** CIFAR100 上的 ASR（%），基线 ε = 16/255、所提攻击 ε_DGF = ηε，模型为不同预训练（上）与 RobustBench（下）模型。颜色深浅表示更高的迁移性。我们注意到，我们的攻击（左）具有很高的迁移性，甚至高于 ImageNet 上的情形（参见图 5），在预训练与鲁棒模型上都优于基线（中与右）。

![图 6 的位图层](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/assets/page-16-image-01.png)

## C 额外实验细节与结果

为构造 DGF，我们需要使用合适的所谓窗向量 $g$（参见定义 3），并在其上执行 SF 平移。我们选择 Hann 窗向量 $g \in \mathbb{R}^n$，定义为

$$
g_j = 0.5\left(1 - \cos\left(\frac{2j\pi}{n-1}\right)\right), \tag{31}
$$

$j = 0,\ldots,n-1$，这是图像处理应用中常用的选择。DGF 参数决定表示的 SF 分辨率与框架过完备性，并确保 $\alpha\beta < n$。选取 $\alpha = 1$ 可实现最大空间采样，使表示能够捕获精细的局部结构；$\beta = 16$（CIFAR100）与 $\beta = 112$（ImageNet）提供均衡的频率分辨率，保留相关频谱信息。这一配置产生稳定、过完备的表示，能够捕获结构化的 SF 模式，是扰动集设计的核心。我们还设定 $\tau = 10^{-6}$，作为保证 (8) 中重加权矩阵 $D$ 正定性的常数。缩放因子 $\eta$ 也按数据集分别计算，因为由于 $M_D$ 的出现，它依赖于维数。

所有实验均在 PyTorch [21] 中实现，ImageNet 的批大小为 8、CIFAR100 为 32，并在两个高性能计算集群上进行，使用 NVIDIA A100（40GB 显存）与 H100（80GB 显存）GPU。在这些配置下，平均执行时间持续低于 20 分钟。一个例外是 AutoAttack 的迁移性分析，它需要多得多的计算时间，这在 AutoAttack 方案的定义下是自然的。AutoAttack 为其包含的每种攻击都有预定义的迭代数（例如可能为 $K = 100$），而我们把所提攻击与 F-PGD 的迭代数都设为 $K = 20$，以便公平比较。相对于 F-PGD，所提攻击的额外开销来自 $\Re(M_D)$ 的实现，它在每次迭代中需要对损失的梯度施加其逆并投影到扰动集上。所有计算都利用变换的可分结构，通过前向与伴随操作实现。投影步骤化为从左侧与右侧施加 $(I+2\lambda\Re(M_D))^{-1}$，通过结构化线性求解完成。标量参数 $\lambda$ 通过二分过程计算，具有对数代价，与变换操作的代价相比只带来可忽略的额外开销。相比之下，AutoAttack 组合了多种迭代攻击，需要多得多的梯度评估，导致显著更高的运行时间。实践中，由于额外的结构化求解，所提攻击相对 F-PGD 会产生一定开销，但仍比 AutoAttack 高效得多。总体而言，它在计算成本与攻击性能之间提供了有利的权衡。论文录用后，我们的代码将在相应的 GitHub 仓库公开，以支持开放科学实践。为实验完整性，下面给出与第 5.2 节互补的实验。

**表 2.** 跨源-目标模型对的平均 ASR（%），由 Fig. 5 与 Fig. 6 热图的非对角项计算。粗体字母表示更好的跨模型迁移性。

| 攻击 | ImageNet 预训练 | ImageNet RobustBench | CIFAR100 预训练 | CIFAR100 RobustBench |
| --- | --- | --- | --- | --- |
| 所提攻击（空间-频率） | 75.4 | 63.5 | 96.9 | 83.8 |
| AutoAttack（空间） | 44.0 | 41.6 | 89.6 | 64.9 |
| F-PGD（频率） | 42.7 | 39.7 | 77.6 | 58.5 |

与图 3(a)、图 3(b) 类似，我们给出迁移性热图，作为所提攻击与基线在预训练与 RobustBench 模型上的比较。图 5 展示 ImageNet 上的结果（基线 ε = 8/255，我们的攻击 ε_DGF = ηε），图 6 展示 CIFAR100 上的结果（基线 ε = 16/255，我们的攻击 ε_DGF = ηε）。为更好地反映迁移性，表 2 还给出按图 5 与图 6 各热图计算的平均跨模型 ASR。我们观察到，对两个数据集上的预训练模型，我们的攻击在自模型 ASR 上与 AutoAttack 几乎同样有效，这表明从适当优化问题、在特定扰动集上推导的攻击，可以优于只遵循 (3)、(4) 形式、没有扎实最大化问题支撑的基于频率的攻击。有趣的是，当转移到比图 3(a) 与图 3(b) 更嘈杂的预算情形时，两个基线的有效性与迁移性都会上升，而我们的攻击在两个数据集上仍持续优于两者。这进一步印证了我们设计优化问题的动机：其扰动约束集带有 DGF，能更好地与自然图像中固有的 SF 模式对齐，因此所提攻击比纯空间/频率攻击更容易捕获一系列预训练与受防御模型共享的频谱敏感性。

最后，我们在图 4 的上部与下部分别展示来自 ImageNet 与 CIFAR100 的原图与对抗样本示例，针对预训练模型上的所提攻击、AutoAttack 与 F-PGD，以检验所提方法论是否具有图 1 与图 2（基于 RobustBench 模型评估）所展示的同样效果。对这些图像样本，我们在图 7 中分别给出三种攻击在空间域与频率域的表示，以说明三种攻击方法的表示能力。首先，我们观察到所提攻击在两个数据集上都以略高的 SSIM 值优于基线，同时与 AutoAttack 一样取得尽可能高的 ASR。此外，尽管所有图像都保留合理的视觉质量，它们在空间与频率表示上表现出结构差异，说明攻击有效性并非仅由在频率域操作决定，而更取决于优化过程中扰动如何被组织与约束。图 7 进一步支持这一现象：与基线相比，所提攻击的 SF 局部化更明显，在变换域中有策略地分散。这与我们使用 Gabor 框架的直觉一致——它诱导的范数比标准 ℓp 球更好地契合自然图像模式，从而得到一种更灵活处理图像几何、且在不牺牲图像质量的前提下高度有效的攻击。

![图 7](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/assets/fig7-spectral.png)

**图 7.** 所提攻击与两个基线对应于图 4 对抗样本的空间（上）与频率（下）表示示例；图 7(a) ImageNet，图 7(b) CIFAR100。与图 1(b)、图 2(b) 类似，我们观察到两种数据集上我们的攻击在变换空间中都提供了均衡的表示，而基线主要依赖空间与频率坐标，因而错失了 DGF 提供的灵活性。

![图 7 的位图层](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/assets/page-18-image-01.png)

![图 7 的位图层](../../../../../wiki/adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/assets/page-18-image-02.png)

## D 影响声明

本文通过引入一种生成基于频率攻击的有原则框架，增进了对深度学习模型中对抗脆弱性的理解，首要目标是改进鲁棒性评估并构建更好的防御。具体而言，我们的框架帮助研究者与实践者更好地理解神经网络的基本弱点，特别是跨不同架构持续存在的弱点。通过表明在结构化变换域中约束的攻击可以高度有效——即使针对经对抗训练的模型——我们强调了需要更全面的防御机制来应对高度结构化的基于频率攻击。这有望在安全关键应用中带来更鲁棒的模型。

与其他对抗攻击研究一样，这项工作可能被滥用来破坏视觉系统。不过，我们相信公开研究这些脆弱性的收益大于风险，因为理解攻击机制对于开发有效防御至关重要。我们的工作并未引入根本性的新攻击能力，而是对现有基于频率攻击提供了更有原则的理解。通过将对抗行为置于数学上严谨的框架中，本研究为从频谱角度解释模型脆弱性提供了工具。我们期待这些洞见能够促进鲁棒性基准与训练方案的发展，使其更好地考虑真实世界数据表示中的结构。

## NeurIPS 论文检查表（摘要）

原文第 19–25 页为 NeurIPS 检查表，共 16 个问题，逐项回答与理由如下（各项后的通用填写指南从略）。

| 项 | 主题 | 回答 | 理由（译） |
| --- | --- | --- | --- |
| 1 | 主张 | 是 | 摘要与引言中的所有主张均由第 4 节主要结果与第 5 节实验结果支持；理论证明见附录 B，扩展实验见附录 C。 |
| 2 | 局限性 | 是 | 全文说明了工作的局限，其中包括未来需要对所提方法论进行更彻底的实证评估（参见第 5 节）。 |
| 3 | 理论假设与证明 | 是 | 对第 4 节的理论结果说明了最小且合理的假设，以澄清问题的每项依赖；所有证明完整给出于附录 B。 |
| 4 | 实验结果可复现性 | 是 | 第 5.1 节给出实验设置细节；附录 C 进一步说明更多实验细节，包括超参数选择。 |
| 5 | 数据与代码开放获取 | 是 | 录用后将提供公开 GitHub 仓库链接，其中包含 PyTorch 代码与复现全部实验结果所需的文档。 |
| 6 | 实验设置/细节 | 是 | 第 5.1 节简要描述主要实验设置，附录 C 进一步详述全部细节。 |
| 7 | 实验统计显著性 | 是 | 所有实验用不同随机种子至少重复 10 次，报告多次运行的平均值；作者称运行间标准差持续较小（绝对准确率通常低于 0.05），因而为可读性省略了误差条。 |
| 8 | 计算资源 | 是 | 附录 C 详细描述了计算资源。 |
| 9 | 伦理准则 | 是 | 投稿保持匿名，符合 NeurIPS 伦理准则。 |
| 10 | 更广泛影响 | 是 | 在附录 D 讨论潜在社会影响。 |
| 11 | 防范措施 | 不适用 | 本文不构成此类风险。 |
| 12 | 现有资产许可 | 是 | 所有资产的原始所有者均已适当署名，例如引用了所比较的基线攻击的原始论文。 |
| 13 | 新资产 | 不适用 | 不发布新资产。 |
| 14 | 众包与人类被试研究 | 不适用 | 本文实验不涉及众包或人类被试研究。 |
| 15 | 伦理审查（IRB）批准 | 不适用 | 本文实验不涉及 IRB、众包或人类被试研究。 |
| 16 | 大语言模型使用声明 | 不适用 | 本研究的核心方法不涉及将 LLM 作为重要、原创或非标准组件。 |
