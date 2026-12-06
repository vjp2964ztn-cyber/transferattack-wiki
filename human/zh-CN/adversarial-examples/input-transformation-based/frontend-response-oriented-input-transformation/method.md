# 3. 方法

[中文目录](index.md) · [原始 PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=4)

## 3.1 预备研究：变换诱导的前端响应

基于输入变换的攻击已被广泛用于提升对抗可迁移性。现有的解释涉及注意力响应多样性、语义保持、假设空间增广、变换分布探索以及跨模型特征一致性 [56, 8, 52, 48, 23, 12, 15, 24, 3]。这些研究表明，输入变换的作用无法仅凭输入外观来完整刻画。受此启发，我们考察变换后的视图是如何被异质前端编码的。

具体而言，对每张干净图像 x，我们生成变换视图 $\{T_i(x)\}_{i=1}^N$，并将干净图像与变换视图一并输入一个 CNN 模型和一个 ViT 模型。随后我们提取二者早期的前端特征，并将其转换为响应图。对于形状为 $[C, H, W]$ 的 CNN 特征，我们对逐通道的激活幅值取平均，得到空间响应图。对于形状为 $[P, C]$ 的 ViT 特征，其中 P 表示 patch token 的数量，我们移除类别 token，将 patch token 重塑为空间网格，并对逐嵌入的激活幅值取平均。所得响应图经过上采样后叠加到相应输入上，以进行定性比较。

如图 1 所示，CNN 与 ViT 前端常常强调部分重叠的、与物体相关的区域，例如显著的物体部件、边界、高对比度纹理和局部结构。更重要的是，这种部分对应关系在变换视图下依然可见。不同的变换视图会在 CNN 前端诱导不同的响应区域，其中一些变化也会在 ViT 前端围绕相似的物体部件或结构线索体现出来。

这些观察表明，变换诱导的源前端响应差异可能包含空间或结构因素，而这些因素同样会被异质的目标前端所反映。因此，我们进一步考察变换视图之间诱导出的响应关系是否在源前端与目标前端之间保持一致。

[图 1，PDF 第 5 页]

![page-05-image-01.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-01.png)
![page-05-image-02.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-02.png)
![page-05-image-03.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-03.png)
![page-05-image-04.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-04.png)
![page-05-image-05.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-05.png)
![page-05-image-06.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-06.png)
![page-05-image-07.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-07.png)
![page-05-image-08.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-08.png)
![page-05-image-09.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-09.png)
![page-05-image-10.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-10.png)
![page-05-image-11.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-11.png)
![page-05-image-12.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-12.png)
![page-05-image-13.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-13.png)
![page-05-image-14.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-14.png)
![page-05-image-15.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-15.png)
![page-05-image-16.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-16.png)
![page-05-image-17.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-17.png)
![page-05-image-18.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-18.png)
![page-05-image-19.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-19.png)
![page-05-image-20.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-20.png)
![page-05-image-21.png · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-05-image-21.png)

**图 1.** 变换诱导的前端响应的预备研究。对于同一张干净图像和变换视图，CNN 与 ViT 前端常常强调部分重叠的、与物体相关的区域。变换诱导的 CNN 响应变化，也能在 ViT 前端围绕相似的物体部件、边界或局部结构得到部分反映。

[原始 PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=5)

## 3.2 动机

上述预备研究表明，变换视图可能诱导源前端响应差异，而这些差异与异质目标前端并非完全隔绝。接下来我们解释为何这一观察与对抗可迁移性相关。

我们的动机始于迁移攻击的集成视角。基于集成的攻击通过聚合来自多个成员的梯度来提升可迁移性，其中成员多样性提供互补的优化方向，而聚合倾向于保留跨成员稳定的、与攻击相关的成分，同时抑制成员特有的成分 [27, 7]。因此，可迁移性并非仅由多样性决定，而是取决于优化后的扰动是否保留了在某一特定源成员之外仍然有效的成分。

基于输入变换的攻击可以被理解为一种函数层面的隐式集成。给定一个源模型 $f_s$ 和变换 $\{T_i\}_{i=1}^N$，攻击优化

$$
\max_{\delta} \frac{1}{N} \sum_{i=1}^{N} L\left(f_s(T_i(x+\delta)), y\right),
\tag{1}
$$

它对应一组变换后的源成员：

$$
E_s = \{f_s \circ T_i\}_{i=1}^N.
\tag{2}
$$

这里，输入变换并不创建独立训练的模型。每个隐式成员都是复合函数 $f_s \circ T_i$。

为了分析变换诱导的差异如何被源模型感知，我们将源模型分解为

$$
f_s = g_s \circ h_s,
\tag{3}
$$

其中 $h_s$ 是源模型的前端特征提取器，$g_s$ 是剩余的分类器。每个变换后的成员变为

$$
f_s \circ T_i = g_s \circ h_s \circ T_i.
\tag{4}
$$

因此，$T_i$ 引入输入变化，而 $h_s \circ T_i$ 描述了这一变化如何被编码进源前端响应之中。

受上述集成视角启发，我们进一步澄清在基于输入变换的攻击中，成员差异来自何处。在传统集成攻击中，不同成员通常对应不同的模型参数或架构。它们的多样性提供互补的梯度方向，而梯度聚合可以降低对单一源成员的过拟合，从而提升对抗可迁移性。相比之下，基于输入变换的攻击对所有变换视图使用同一个源模型 $f_s$。因此，隐式成员 $\{f_s \circ T_i\}_{i=1}^N$ 在独立学习得到的模型参数上并无差异。

在将 $f_s = g_s \circ h_s$ 分解之后，每个隐式成员都可以写成 $g_s \circ h_s \circ T_i$。由于 $g_s$ 在所有隐式成员间共享，有效的成员差异主要来自变换 $T_i$，以及共享的源前端 $h_s$ 如何编码变换后的输入。从这个意义上说，隐式集成的多样性并非模型参数的多样性，而是变换诱导的前端响应多样性。

基于这一视角，我们并不主张前端响应本身就是可迁移性的直接来源。相反，我们主张（we argue）变换诱导的前端响应差异构成了隐式集成成员之间的有效差异。当这些差异提供非冗余的梯度方向、且并非纯粹源模型特有（not purely source-specific）时，它们的聚合更有可能产生在架构间依然有效的扰动成分。我们将与这种跨架构相关性相关联的响应因素称为目标相关响应因素（target-relevant response factors）。

在接下来的分析中，我们在 CNN 到 ViT 的迁移设定中实例化这一表述，其中 $f_s = f_{\mathrm{CNN}}$，$f_t = f_{\mathrm{ViT}}$。目标 ViT 仅用于诊断分析，从不参与扰动优化。由于 CNN 与 ViT 激活的形式和维度不同，我们不直接对齐原始特征。相反，我们比较在每个前端内部、由同一组变换视图所诱导出的响应关系。如果由

$$
\{h_{\mathrm{CNN}}(T_i(x))\}_{i=1}^N
\tag{5}
$$

形成的关系，与由

$$
\{h_{\mathrm{ViT}}(T_i(x))\}_{i=1}^N
\tag{6}
$$

形成的关系之间的差距更小，那么变换诱导的源前端差异就更有可能包含跨前端保持的响应因素。

值得注意的是，跨前端响应保持并不是可迁移性的充分条件。只有当变换视图同时诱导非平凡的源侧响应多样性时，较小的响应几何差距才有意义。因此，上述动机并不直接规定某个具体的变换算子。相反，它指向一条设计原则：输入变换应当扰动那些很可能对源架构和目标架构都有意义的前端响应因素。在下一小节中，我们识别这类共享的前端因素，并解释它们如何启发 FRO 的设计。

[原始 PDF 第 6 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=6)

## 3.3 面向跨架构一致性的共享前端因素

为了使上述动机可操作，我们识别出两个同时涉及 CNN 与 ViT 特征编码的前端因素：局部内容采样与空间组织。这些因素并非意在声称 CNN 与 ViT 以相同方式处理图像。相反，它们描述的是两个共同的切入点，输入变换可以通过这些切入点影响两种架构的早期编码行为。这一观点与表征研究一致：这些研究表明，ViT 在内部表征结构上不同于 CNN，但仍保留空间信息 [36]。

第一个因素是局部内容采样。CNN 前端通过卷积感受野聚合局部模式，因此其在每个空间位置的响应会受到局部尺度、纹理密度、边界位置以及邻近结构排列的影响。ViT 前端遵循不同的机制，但它同样从局部 patch token 出发：将图像切分为 patch 并嵌入为 token 序列 [10]。因此，每个 patch 区域内包含的内容，以及局部结构在相邻 patch 之间的分布，也会影响早期的 ViT 响应。尽管 CNN 与 ViT 组织特征的方式不同，两种前端都对局部内容如何被采样和呈现敏感。

第二个因素是空间组织。CNN 通过特征图保留空间结构，其中相邻的激活对应相邻的图像区域。ViT 通过 patch 顺序和位置编码保留空间信息，而自注意力进一步建模 patch token 之间的关系。基于窗口和层级的视觉 Transformer 还强调局部窗口、移位窗口交互以及多尺度空间组织 [28, 6]。因此，全局几何、物体形状、部件排列和低频布局都可能影响两种架构的前端响应。以全局连贯的方式改变空间组织的变换，可能诱导出与某一特定架构关联较弱的响应变化。

基于这些考虑，FRO 从上述共享前端因素出发设计了两个互补的算子。局部缩放算子（Local Scaling Operator）通过拉伸和收缩局部图像区域来针对局部内容采样，从而改变局部尺度、纹理密度、边界位置以及感受野或 patch 级内容，同时保持整体图像尺寸。投影算子（Projection Operator）通过施加全局连贯的透视形变来针对空间组织，从而改变全局几何、物体形状和空间布局。这两个算子并非用于在扰动生成过程中直接优化目标模型或最小化跨前端差距。相反，它们旨在诱导非冗余的源前端响应变化，使其更有可能包含跨前端一致的响应因素。

[原始 PDF 第 7 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=7)

## 3.4 面向前端响应的变换算子

基于上文讨论的共享前端因素，我们用两个互补的算子构造变换视图：局部缩放算子（Local Scaling Operator）和投影算子（Projection Operator）。局部缩放算子通过改变局部尺度、纹理密度、边界位置以及感受野或 patch 级内容来针对局部内容采样。投影算子通过引入全局连贯的几何形变来针对空间组织。二者共同被期望能诱导出用于梯度聚合的非冗余前端响应变化。

### 3.4.1 局部缩放算子

为了诱导局部前端响应变化，我们引入一种局部缩放算子，它沿空间维度拉伸和收缩图像区域。该算子并非对整幅图像施加全局变换，而是先将输入划分为若干局部块，然后在保持整体图像尺寸的前提下随机调整它们的空间长度。通过这种方式，局部尺度、纹理密度、边界位置以及感受野或 patch 级内容都会改变，而不会破坏全局图像布局。

给定一个对抗输入 $x + \delta \in \mathbb{R}^{C \times H \times W}$，我们首先采样 M 个分割点，并施加两项约束：每个点应与图像边界保持至少 $d_b$ 的边界距离，任意两个分割点之间至少相隔 $d_p$。对于长度为 L 的空间维度，排序后的分割点记为

$$
0 = p^{\mathrm{sort}}_0 < p^{\mathrm{sort}}_1 < \cdots < p^{\mathrm{sort}}_M < p^{\mathrm{sort}}_{M+1} = L.
\tag{7}
$$

这些点将输入划分为 $M+1$ 个块：

$$
B_i = \mathrm{slice}\left(x+\delta,\ p^{\mathrm{sort}}_{i-1} : p^{\mathrm{sort}}_i\right),\quad i = 1, \ldots, M+1,
\tag{8}
$$

其原始块长度为

$$
l_i = p^{\mathrm{sort}}_i - p^{\mathrm{sort}}_{i-1}.
\tag{9}
$$

这里，M 是分割点的数量，$d_b$ 是边界距离，$d_p$ 是分割点之间的最小间隔，L 表示当前空间维度的长度。

对每个块，我们从一个由范围—中心比 r 控制的均匀分布中采样一个随机缩放分数 $s_i$：

$$
s_i \sim U\left(\frac{1-r/2}{2},\ \frac{1+r/2}{2}\right),\quad i = 1, \ldots, M+1.
\tag{10}
$$

将这些分数归一化，得到目标长度占比：

$$
w_i = \frac{s_i}{\sum_{j=1}^{M+1} s_j}.
\tag{11}
$$

随后每个块的目标长度计算为

$$
\hat{l}_i = \mathrm{round}(L \cdot w_i).
\tag{12}
$$

一个调整操作 $\mathrm{Adj}(\cdot)$ 确保所有目标长度均为正整数且总和等于 L：

$$
(l'_1, \ldots, l'_{M+1}) = \mathrm{Adj}(\hat{l}_1, \ldots, \hat{l}_{M+1}),\quad \sum_{i=1}^{M+1} l'_i = L.
\tag{13}
$$

这里，r 控制缩放分数的采样范围，$w_i$ 是归一化后的目标长度占比，$\hat{l}_i$ 是取整后的目标长度，$l'_i$ 是调整后的目标长度。

每个块通过双线性插值被缩放到其调整后的目标长度：

$$
B'_i = \mathrm{Interp}(B_i, l'_i),
\tag{14}
$$

沿该维度的变换输出通过拼接所有缩放后的块得到：

$$
\tilde{x} = \mathrm{Concat}(B'_1, B'_2, \ldots, B'_{M+1}).
\tag{15}
$$

同样的操作可同时沿高度和宽度维度应用，以生成最终的局部缩放变换图像。

该算子在引入局部拉伸—收缩变化的同时保持整体图像尺寸。因此，它所提供的变换视图能够诱导与局部尺度、纹理密度以及感受野或 patch 级结构相关的前端响应变化。

[原始 PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=8)

[图 2，PDF 第 8 页]

![page-08-image-01.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-08-image-01.png)
![page-08-image-02.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-08-image-02.png)
![page-08-image-03.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-08-image-03.png)
![page-08-image-04.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-08-image-04.png)
![page-08-image-05.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-08-image-05.png)
![page-08-image-06.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-08-image-06.png)
![page-08-image-07.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-08-image-07.png)
![page-08-image-08.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-08-image-08.png)
![page-08-image-09.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-08-image-09.png)
![page-08-image-10.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-08-image-10.png)
![page-08-image-11.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-08-image-11.png)
![page-08-image-12.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-08-image-12.png)
![page-08-image-13.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-08-image-13.png)
![page-08-image-14.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-08-image-14.png)

**图 2.** 面向前端响应的变换视图生成框架概览。给定干净图像 x 与对抗扰动 $\delta$，扰动后的输入 $x+\delta$ 由互补的变换算子处理，包括局部块拉伸—收缩和全局连贯的投影形变。所得变换视图被输入源模型以获得梯度分量，这些分量被聚合以更新对抗扰动。

### 3.4.2 投影算子

为了诱导全局前端响应变化，我们引入一种投影算子，它对整幅图像施加连贯的透视形变。给定一个对抗输入 $x + \delta \in \mathbb{R}^{C \times H \times W}$，我们用四个归一化角点表示图像平面：

$$
P = \{(-1,-1),\ (1,-1),\ (1,1),\ (-1,1)\}.
\tag{16}
$$

一个投影实例由倾斜角 $\alpha$、投影轴角 $\theta$ 和虚拟焦距 $f_p$ 控制，其中

$$
\alpha \sim U(-\alpha_{\max},\ \alpha_{\max}),\quad \theta \sim U(0, 2\pi),\quad \alpha_{\max} = \frac{\pi}{180}A_{\max}.
\tag{17}
$$

这里，$A_{\max}$ 控制最大倾斜角，$f_p$ 控制透视效果的强度。这些参数定义了一个透视投影函数 $\Pi_{\alpha,\theta,f_p}(\cdot)$，它将源角点集合 P 映射到目标角点集合

$$
P' = \{p'_i\}_{i=1}^4,\quad p'_i = \Pi_{\alpha,\theta,f_p}(p_i),\quad p_i \in P.
\tag{18}
$$

与独立扰动四个角点不同，该投影由共享的几何参数化生成，因此所得形变保持全局连贯。

给定角点对应关系 $P \to P'$，我们通过直接线性变换（Direct Linear Transform）估计一个单应矩阵 $H \in \mathbb{R}^{3 \times 3}$。该单应满足

$$
\lambda_i \begin{bmatrix} p'_i \\ 1 \end{bmatrix} = H \begin{bmatrix} p_i \\ 1 \end{bmatrix},\quad i = 1, \ldots, 4,
\tag{19}
$$

其中 $\lambda_i$ 是一个非零尺度因子。

随后通过反向 warp 生成变换图像。对每个输出坐标 $q' = (u', v', 1)^\top$，对应的源坐标计算为

$$
q = H^{-1} q',\quad (u, v) = \left(\frac{q_x}{q_z},\ \frac{q_y}{q_z}\right).
\tag{20}
$$

输出像素通过对 $x+\delta$ 进行双线性采样获得。在反向 warp 过程中，某些源坐标可能落在有效图像域之外。我们在双线性采样之前用反射填充处理这些位置：

$$
(u_r, v_r) = \mathrm{Reflect}(u, v),\quad \tilde{x}(u', v') = \mathrm{Bilinear}\left(x+\delta,\ (u_r, v_r)\right).
\tag{21}
$$

对于有效域内的坐标，$(u_r, v_r) = (u, v)$。这种边界处理避免了零填充造成的黑色伪影，并保持图像边界在视觉上的连续性。

由于同一单应矩阵作用于所有像素，所生成的视图改变了输入的全局几何、空间布局、物体形状和低频结构。因此，它所提供的变换视图能够诱导与全局几何和空间布局相关的前端响应变化，与局部缩放算子引入的局部响应变化形成互补。

[原始 PDF 第 9 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=9)

### 3.4.3 变换视图生成

在第 t 次迭代，我们将局部缩放算子和投影算子作用于当前扰动图像 $x+\delta_t$。在对这两个算子采样 N 次之后，我们得到变换视图集合：

$$
T_N(x+\delta_t) = \left\{\tilde{x}^{(k)}_t\right\}_{k=1}^N.
\tag{22}
$$

每个变换样本通过依次应用局部缩放算子和投影算子而生成：

$$
\tilde{x}^{(k)}_t = T^{(k)}_{\mathrm{Proj}}\left(T^{(k)}_{\mathrm{LS}}(x+\delta_t)\right),\quad k = 1, \ldots, N.
\tag{23}
$$

这里，$T^{(k)}_{\mathrm{LS}}$ 表示第 k 次采样得到的局部缩放算子，$T^{(k)}_{\mathrm{Proj}}$ 表示第 k 次采样得到的投影算子。所得集合 $T_N(x+\delta_t)$ 用于当前迭代中的梯度聚合。

## 3.5 扰动生成

给定变换视图集合 $T_N(x+\delta_t) = \{\tilde{x}^{(k)}_t\}_{k=1}^N$，我们计算所有变换样本上的平均损失：

$$
J_t = \frac{1}{N} \sum_{k=1}^N J\left(f_s(\tilde{x}^{(k)}_t), y\right).
\tag{24}
$$

对应的平均梯度为

$$
\bar{\nabla}_t = \nabla_\delta J_t = \frac{1}{N} \sum_{k=1}^N \nabla_\delta J\left(f_s(\tilde{x}^{(k)}_t), y\right),
\tag{25}
$$

其中 $f_s$ 是源模型，$J(\cdot, \cdot)$ 是攻击损失，y 是真实标签，N 是用于梯度聚合的变换视图数量。

我们使用 MI-FGSM 更新扰动。扰动与累积动量初始化为 $\delta_0 = 0$ 和 $g_0 = 0$。在第 t 次迭代，动量更新为

$$
g_t = \mu g_{t-1} + \frac{\bar{\nabla}_t}{\|\bar{\nabla}_t\|_1},
\tag{26}
$$

其中 $\mu$ 是动量衰减因子。扰动随后更新为

$$
\delta_{t+1} = \mathrm{clip}_{[-\epsilon,\epsilon]}\left(\delta_t + \eta \cdot \mathrm{sign}(g_t)\right),
\tag{27}
$$

其中 $\epsilon$ 是扰动预算，$\eta = \epsilon/T$ 是步长。经过 T 次迭代后，最终的对抗样本为

$$
x_{\mathrm{adv}} = \mathrm{clip}_{[0,1]}(x + \delta_T).
\tag{28}
$$

[原始 PDF 第 10 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=10)

## 3.6 变换诱导的前端响应关系差距

基于输入变换的攻击通常会生成多个变换视图以提升可迁移性。然而，这些变换视图的作用与其同不同架构前端表征的交互方式密切相关。在本文中，我们关注基于 CNN 的前端与基于 ViT 的前端之间的响应差异。由于这两类架构以不同形式组织视觉信息，直接比较它们的原始特征激活并不合适。基于 CNN 的前端通常产生带有局部空间聚合的卷积特征图，而基于 ViT 的前端则通过 patch token 和 Transformer 块来表示图像。因此，它们的特征维度、空间组织和响应尺度并非天然对齐。

为了以统一方式比较异质前端，我们引入一种基于表征相似性分析的关系层比较。我们不直接对齐原始前端特征，而是比较由同一组变换视图所诱导出的响应关系结构。令 x 表示原始图像，$\{T_i(x)\}_{i=1}^N$ 表示由 x 生成的一组变换视图。我们用 $h_{\mathrm{CNN}}$ 和 $h_{\mathrm{ViT}}$ 分别表示具有代表性的基于 CNN 和基于 ViT 的前端算子。在我们的实现中，它们分别由 ResNet-18 的前端层和 ViT-B/16 的早期块实例化。

对每个变换视图 $T_i(x)$，我们首先计算其相对于原始图像的前端响应位移：

$$
\Delta^{h}_i = h(T_i(x)) - h(x),
\tag{29}
$$

其中 $h \in \{h_{\mathrm{CNN}}, h_{\mathrm{ViT}}\}$。位移 $\Delta^{h}_i$ 描述了在给定架构下，第 i 个输入变换如何改变原始图像的前端响应。

基于这些响应位移，我们构造一个变换诱导的前端响应相异度矩阵，记为 T-FRDM。对给定前端 h，该矩阵的每个元素定义为

$$
R^{h}[i, j] = d(\Delta^{h}_i, \Delta^{h}_j),
\tag{30}
$$

其中 $d(\cdot, \cdot)$ 衡量第 i 个与第 j 个变换视图之间的响应关系距离。

考虑到基于 CNN 的前端与基于 ViT 的前端可能具有不同的响应尺度，我们采用一种归一化的耦合响应距离：

$$
d(\Delta^{h}_i, \Delta^{h}_j) = \mathrm{mean}_{s,c}\ \frac{\left(\Delta^{h}_i(s,c) - \Delta^{h}_j(s,c)\right)^2}{\tau_h + \epsilon_{\mathrm{num}}},
\tag{31}
$$

其中 s 表示卷积特征图的空间位置或 ViT 特征的 patch-token 索引，c 表示通道或嵌入维度，$\epsilon_{\mathrm{num}}$ 是用于数值稳定性的小常数。归一化因子 $\tau_h$ 计算为

$$
\tau_h = \mathrm{mean}_{i,s,c}\ \left(\Delta^{h}_i(s,c)\right)^2.
\tag{32}
$$

这种归一化降低了架构相关的响应尺度差异的影响。由于距离项同时反映响应幅值和响应方向，耦合响应距离提供了对输入变换所诱导的前端响应关系的综合描述。

对同一组变换视图，我们得到两个 T-FRDM：

$$
R_{\mathrm{CNN}} = R^{h_{\mathrm{CNN}}},\quad R_{\mathrm{ViT}} = R^{h_{\mathrm{ViT}}}.
\tag{33}
$$

尽管基于 CNN 的前端与基于 ViT 的前端原始特征空间是异质的，但 $R_{\mathrm{CNN}}$ 和 $R_{\mathrm{ViT}}$ 具有相同的大小 $N \times N$，因为二者描述的都是同一组变换视图之间的两两关系。因此，比较是在关系空间而非原始特征空间中进行的。

[原始 PDF 第 11 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=11)

[图 3，PDF 第 11 页]

![page-11-image-01.png · PDF 第 11 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-11-image-01.png)
![page-11-image-02.png · PDF 第 11 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-11-image-02.png)
![page-11-image-03.png · PDF 第 11 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-11-image-03.png)
![page-11-image-04.png · PDF 第 11 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-11-image-04.png)
![page-11-image-05.png · PDF 第 11 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-11-image-05.png)
![page-11-image-06.png · PDF 第 11 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-11-image-06.png)
![page-11-image-07.png · PDF 第 11 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-11-image-07.png)
![page-11-image-08.png · PDF 第 11 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-11-image-08.png)
![page-11-image-09.png · PDF 第 11 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/assets/page-11-image-09.png)

**图 3.** 基于 RSA 的 CNN–ViT 前端响应关系差距示意图。相同的变换视图被输入具有代表性的基于 CNN 和基于 ViT 的前端。我们不比较原始的异质特征，而是构造变换诱导的前端响应相异度矩阵，并用耦合差距与相关性比较它们的关系结构。

随后我们将耦合的前端响应关系差距定义为

$$
\mathrm{Gap} = \mathrm{mean}_{i \neq j}\ \left|R_{\mathrm{CNN}}[i, j] - R_{\mathrm{ViT}}[i, j]\right|.
\tag{34}
$$

更小的 Gap 表明，在基于 CNN 的前端中诱导出的响应关系，在基于 ViT 的前端中得到更一致的保持。

此外，我们计算响应关系相关性：

$$
\mathrm{Corr} = \mathrm{corr}\left(\{R_{\mathrm{CNN}}[i,j]\}_{i\neq j},\ \{R_{\mathrm{ViT}}[i,j]\}_{i\neq j}\right).
\tag{35}
$$

更高的 Corr 表明两个前端在变换视图之间保持了更相似的关系结构。

图 3 展示了所提出的基于 RSA 的前端响应关系差距。给定相同的变换视图，我们计算它们在基于 CNN 和基于 ViT 的前端中的响应位移，构造相应的 T-FRDM，然后衡量两个关系矩阵之间的差异和相关性。这一设计避免直接比较异质的原始特征，而是比较变换诱导的响应关系结构。由于耦合响应距离同时捕捉响应方向与响应幅值，它提供了对跨架构前端响应一致性的综合度量。

## 3.7 在统一隐式集成规模下评估基于输入变换的方法

遵循第 3.2 节的前端响应集成表述，我们将隐式集成规模 N 定义为在每次优化步骤中用于梯度聚合的变换视图数量。给定当前扰动输入 $x+\delta_t$，一次攻击构造

$$
T_N(x+\delta_t) = \{T_i(x+\delta_t)\}_{i=1}^N,
\tag{36}
$$

它诱导出前端响应集合

$$
H_N(x+\delta_t) = \{h(T_i(x+\delta_t))\}_{i=1}^N.
\tag{37}
$$

平均梯度计算为

$$
\bar{g}_t = \frac{1}{N} \sum_{i=1}^N \nabla_\delta L\left(g(h(T_i(x+\delta_t))), y\right).
\tag{38}
$$

因此，N 同时控制每次更新所涉及的变换视图数量和前端响应数量。

使用统一的 N 对于公平比较是必要的。否则，性能差异可能来自集成规模而非变换设计。更大的 N 会引入更多的变换视图、前端响应和模型评估，使人难以将收益归因于变换策略本身。

N 的取值还反映了一个变换家族如何扩展。互补的视图可能提升梯度稳定性，冗余的视图可能导致饱和，而过度扭曲或弱相关的视图可能削弱平均梯度。因此，除非另有说明，所有基于输入变换的方法都在相同的隐式集成规模 N 下评估，运行时间与内存开销单独报告。

[原始 PDF 第 12 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/paper.pdf#page=12)
