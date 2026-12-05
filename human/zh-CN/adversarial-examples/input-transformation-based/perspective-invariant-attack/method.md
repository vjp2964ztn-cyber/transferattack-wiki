# 3. 方法

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/paper.pdf#page=3)

## A. 威胁模型与问题形式化

**威胁模型。** 我们采用先前输入变换攻击 [11], [19] 使用的标准数字化、基于迁移的黑盒设定：攻击者仅对代理模型 $F$（一个预训练图像分类器）拥有白盒访问权限，而对目标模型一无所知，包括其架构、参数与训练数据。对抗样本 $x^{\text{adv}}$ 在 $\ell_\infty$ 扰动预算下于 $F$ 上构造，并作用于数字图像域。攻击者的目标是使未知的目标模型对 $x^{\text{adv}}$ 产生误分类。需要强调，视角类比仅作为几何动机，我们的透视变换纯粹是作为数字输入变换施加的。

**问题形式化。** 给定良性图像 $x$、代理模型 $F$ 与真实标签 $y$，非定向设定下在代理模型上的优化目标可写为：

$$
\arg\min_{x^{\text{adv}}} \mathcal{L}(F(x^{\text{adv}}), y), \quad \text{s.t. } \|x - x^{\text{adv}}\|_\infty \le \epsilon,
\tag{1}
$$

其中 $\mathcal{L}$ 为对抗损失（例如负交叉熵损失），$\epsilon$ 为扰动预算。

为求解上述问题，现有方法通常采用迭代梯度法，例如 MI-FGSM [12]：

$$
g_{i+1} = \nabla_x \mathcal{L}(F(x_i^{\text{adv}}), y),
\tag{2}
$$

$$
\tilde{g}_{i+1} = \mu \cdot \tilde{g}_i + \frac{g_{i+1}}{\|g_{i+1}\|_1},
\tag{3}
$$

$$
x_{i+1}^{\text{adv}} = x_i^{\text{adv}} - \eta \cdot \text{sign}(\tilde{g}_{i+1}),
\tag{4}
$$

$$
x_{i+1}^{\text{adv}} = \text{Clip}_{x,\epsilon}(x_{i+1}^{\text{adv}}),
\tag{5}
$$

其中 $g_i$ 是第 $i$ 次迭代中损失函数对输入图像 $x$ 的梯度，$\mu$ 为动量衰减因子，$\eta$ 为步长。$x_{i+1}^{\text{adv}}$ 被裁剪在 $\epsilon$ 界内。初始化时令 $x_0^{\text{adv}} = x$、$\tilde{g}_0 = 0$。

## B. 动机

基于输入变换的攻击通过让输入图像更加多样来提升对抗迁移性。然而，现有方法主要使用自由度（DOF）有限的固定几何操作。例如，缩放、平移或分块重排等方法只探索了非常小的变换空间。它们无法捕捉由视角变化引起的全局透视变换。其结果是，生成的对抗样本常常过拟合到这个狭窄的空间，限制了它们向黑盒模型迁移的能力。

相机位置或物体角度的变化会产生一种自然的几何变换层级，从简单的 2 自由度平移一直到复杂的 8 自由度射影变换。需要注意的是，像平移与仿射这样的低自由度操作，在数学上是更广义的透视变换族的特例。与人工设计的图像形变不同，这些透视变换在保持直线与物体几何结构的同时，大幅增加了图像多样性。这一观察促使我们充分利用高自由度的透视变换族来生成对抗样本。通过探索完整的透视变化层级——从简单的低自由度情形到完整的 8 自由度射影映射——我们能够突破先前攻击的几何局限。如图 3 所示，随着自由度增加（例如从 2 到 8），变换后的图像变得越来越多样，从而带来更强的对抗迁移性。

![图 3 · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-04-image-01.png)

**图 3**：（a）顶点采样，其中 $\delta_{\max}$ 为形变预算。每个角点在其原始顶点周围的采样框内采样，可能落在图像之外；越界区域随后被裁剪回原始尺寸。（b）不同自由度下的攻击成功率（%），分别以 ResNet-50 与 ConViT 作为代理与目标模型。随着几何自由度从 2 增至 8，对抗迁移性持续提升。

一个自然的问题是：是否应该使用自由度更高的变换，例如薄板样条（TPS）或弹性形变等非刚性操作？我们推测，全局参数化变换通过保持几何结构提供了稳定的梯度方向，而非刚性操作引入的无约束形变可能破坏这些方向，导致迁移性次优。为验证这一点，我们在第 V-D 节进行了系统比较。如下表 I 所示，实验结果表明，将几何灵活性提升到射影变换之上并不必然改善攻击性能，凸显了 8 自由度透视变换作为一个良好平衡点的有效性。

| 方法 | 变换类型 | ASR (%) |
|---|---|---|
| 基线（MI-FGSM） | 无 | 13.7 |
| 仿射 | 全局（6-DOF） | 41.3 |
| 弹性 | 非刚性（高） | 23.0 |
| TPS | 非刚性（高） | 37.5 |
| 透视（ ours ） | 全局（8-DOF） | **49.3（最高）** |

**表 I**：不同变换类型下的攻击成功率（%），以 ResNet-50 与 ConViT 分别作为代理与目标模型。尽管非刚性变换（如弹性与 TPS）引入更高的灵活性，但它们并未比全局参数化变换带来更好的迁移性。我们的 8 自由度透视变换取得了最高成功率。

## C. 提出的方法

本节先介绍透视变换，再给出我们的视角不变攻击（PIA）与 PIA-Mix。图 4 给出了方法的整体概览：上半部分展示整体攻击流程，变换从互补变换池中采样，以生成用于梯度计算的多样输入；下半部分详述我们的核心透视变换，包括多自由度顶点采样策略与求解变换矩阵的过程。与现有基于变换的攻击通常施加单一、自由度有限的几何操作（如缩放或平移）不同，我们的方法引入两项关键设计：（1）**多自由度顶点采样**，系统探索从 2 到 8 自由度的完整透视变换层级，覆盖丰富得多的几何空间；（2）**互补变换池**，将我们的透视变换与辅助方法统一起来，在不增加计算开销的前提下利用二者的互补优势。下面从透视变换本身开始，自底向上地介绍各组件，直至完整的 PIA 与 PIA-Mix 框架。

**1）透视变换**：该变换也称为射影变换，可表示为一个 $3\times 3$ 矩阵 $[h_{ij}]_{3\times 3}$ [49]：

$$
\begin{bmatrix} \hat{u} \\ \hat{v} \\ \hat{w} \end{bmatrix} =
\begin{bmatrix} h_{11} & h_{12} & h_{13} \\ h_{21} & h_{22} & h_{23} \\ h_{31} & h_{32} & 1 \end{bmatrix}
\begin{bmatrix} u \\ v \\ 1 \end{bmatrix},
\tag{6}
$$

$$
u' = \frac{\hat{u}}{\hat{w}} = \frac{h_{11}u + h_{12}v + h_{13}}{h_{31}u + h_{32}v + 1}, \qquad
v' = \frac{\hat{v}}{\hat{w}} = \frac{h_{21}u + h_{22}v + h_{23}}{h_{31}u + h_{32}v + 1}.
\tag{7}
$$

其中 $(u, v)$ 为原始图像的坐标，$(u', v')$ 为变换后图像的坐标，$h_{ij}$ 为变换矩阵的元素。为解决变换后图像中的空洞与像素重叠问题，可采用逆向映射在变换图像与原始图像之间建立对应关系。具体而言，对变换图像中的每个像素坐标 $(u', v')$，通过逆变换矩阵计算其在原始图像中的对应位置 $(u, v)$。由于算出的坐标 $(u, v)$ 可能不是整数，可利用插值技术（例如双线性插值）估计 $(u, v)$ 处的像素值。

常用的变换如缩放、旋转和平移都可表示为射影变换的特例。例如，$\begin{bmatrix} h_{11} & h_{12} \\ h_{21} & h_{22} \end{bmatrix}$ 定义缩放与旋转，而参数 $h_{13}$ 与 $h_{23}$ 表示平移。现有的基于变换的攻击已证明缩放 [11]、平移 [34] 与旋转 [20] 对增强对抗迁移性有效。然而，透视变换在对抗攻击的语境下仍未被充分探索。具体而言，参数 $h_{31}$ 与 $h_{32}$ 控制变换图像的透视效果，而现有的基于输入变换的攻击并未考虑它们。

**2）随机化四角参数化**：由公式 (6) 可知，透视变换的自由度为 8。因此，给定二维图像中四对对应点，即可解出变换矩阵。具体而言，我们在输入图像中随机采样四个位置，将其作为变换后图像的四个角点。四个随机角点位置定义如下：

$$
u'_{i,j} = u_{i,j} + \text{int}\left(\xi^h_{i,j} \cdot \left(\delta_{\max} \cdot \frac{h}{2}\right)\right), \qquad
v'_{i,j} = v_{i,j} + \text{int}\left(\xi^w_{i,j} \cdot \left(\delta_{\max} \cdot \frac{w}{2}\right)\right),
$$
$$
\text{where } i \in \{0, h-1\},\ j \in \{0, w-1\}.
\tag{8}
$$

其中 $\xi^h_{i,j}$ 与 $\xi^w_{i,j}$ 从均匀分布 $U(-1, 1)$ 中随机采样；$h$ 与 $w$ 分别为输入图像的高与宽；$\delta_{\max}$ 为最大形变预算；$\delta_{\max}\cdot h/2$ 与 $\delta_{\max}\cdot w/2$ 为角点位置的最大位移；$(u_{i,j}, v_{i,j})$ 表示输入图像的角点位置；$u'_{i,j}$ 与 $v'_{i,j}$ 为变换后角点的坐标。注意，变换后的角点坐标 $(u'_{i,j}, v'_{i,j})$ 允许落在原图像边界之外。由此得到的变换图像随后被简单裁剪，以保持原始的空间尺寸。

**3）多自由度顶点采样**：在上述形式化中，公式 (8) 独立地采样四个角点位置。然而，这种纯四点采样强烈偏向一般射影空间，使得低自由度变换（例如仿射或纯平移）严重欠表达。事实上，四个独立采样的角点构成平行四边形（即产生 $h_{31}=h_{32}=0$ 的仿射映射）的概率微乎其微：

**引理 1**：设四点被独立采样，第 $k$ 个点从以某平行四边形第 $k$ 个顶点为中心的 $N_x \times N_y$ 整数位置网格中均匀抽取。则四点构成平行四边形的概率为

$$
P_{\text{aff}}(N_x, N_y) = \frac{2N_x^2 + 1}{3N_x^3} \cdot \frac{2N_y^2 + 1}{3N_y^3}.
\tag{9}
$$

**证明**：将角点循环标记，使 $\{P_1, P_3\}$ 与 $\{P_2, P_4\}$ 为两对对顶点；一个四边形为平行四边形当且仅当其两条对角线共享中点，即 $P_1 + P_3 = P_2 + P_4$。由于各框中心已构成平行四边形，这归结为 $x$ 方向偏移 $a_k$ 满足 $a_1 + a_3 = a_2 + a_4$（$y$ 方向偏移独立同理）。在单一坐标轴上，$a_1 + a_3$ 与 $a_2 + a_4$ 是两个均匀偏移的独立同分布和，故服从三角概率质量函数 $p_k = (N - |k|)/N^2$，因此二者相等的概率为 $\sum_k p_k^2 = \frac{1}{N^4}\sum_{|k|<N}(N - |k|)^2 = \frac{2N^2 + 1}{3N^3}$。将独立的 $x$ 轴与 $y$ 轴相乘即得公式 (9)。$\square$

**推论 1**：在公式 (8) 中给定预算 $\delta_{\max}$ 时，每个角点从约 $N_x \approx \delta_{\max} w$ 乘 $N_y \approx \delta_{\max} h$ 个整数位置的框中采样，故 $P_{\text{aff}} \approx 4/(9wh\delta_{\max}^2)$。在我们的设定中（$\delta_{\max}=0.6$，$w=h=299$），$P_{\text{aff}} \approx 1.4\times 10^{-5}$。

因此，纯四点采样几乎必然产生真正的 8 自由度变换，而很少覆盖低自由度情形。为提升对透视变换层级的覆盖，我们引入多自由度顶点采样策略。具体而言，我们定义四种变换模式，其中模式 $k$（$k \in \{4,3,2,1\}$）随机采样 $k$ 个独立顶点，并确定性地推断其余 $4-k$ 个角点，以强制执行相应的几何约束。我们先从类别分布 $\pi = (\pi_4, \pi_3, \pi_2, \pi_1)$ 中抽取一个模式，其中 $\pi_k$ 表示选择模式 $k$ 的概率。具体地：模式 4（8-DOF）独立采样四个角点，产生一般的 8 自由度射影变换；模式 3（6-DOF）独立采样三个角点，第四个角点被计算为补全平行四边形的顶点；模式 2（4-DOF）采样两个对角顶点，并构造另外两个以形成矩形；模式 1（2-DOF）采样单个位移向量并统一施加到四个角点，退化为 2 自由度平移。

无论采样到哪种模式，该过程最终都产生四个角点端点，据此可将统一的透视变换函数 $\Phi(\cdot)$ 写为：

$$
\Phi(x; [h_{ij}]) = \Phi(x; \delta_{\max}, \pi),
\tag{10}
$$

其中 $[h_{ij}]$ 为导出的透视变换矩阵。给定图像 $x$，一旦四个角点由形变预算 $\delta_{\max}$ 与模式分布 $\pi$ 确定，即可基于公式 (7) 得到八个方程；求解这些方程便得到最终的变换矩阵 $[h_{ij}]$。

![图 4 · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-01.png)

**图 4**：所提方法概览。**上**：PIA-Mix 的流程。变换从互补变换池 $\mathcal{P}$ 中采样，该池包含我们的 $\Phi(\cdot)$ 与辅助方法。对 $N$ 个变换副本上的梯度取平均，用于基于动量的更新。当 $\mathcal{P}$ 仅含 $\Phi(\cdot)$ 时，即退化为 PIA。**下**：我们的透视变换 $\Phi(\cdot)$。左图展示多自由度顶点采样：从模式 4 到模式 1，独立采样的角点数从 4 减至 1，产生 8 到 2 自由度。右图由采样到的角点推导 $3\times 3$ 变换矩阵 $[h_{ij}]$。

**4）视角不变攻击（PIA）**：在多自由度透视变换函数 $\Phi(\cdot)$ 的基础上，我们提出视角不变攻击（PIA）。核心思想很直接：通过迫使对抗样本在广泛的几何形变下都保持被误分类，我们阻止扰动过拟合到源模型特定的特征对齐，从而显著提升跨模型迁移性。

具体而言，我们将 $\Phi(\cdot)$ 无缝集成到标准的动量迭代框架（MI-FGSM）中。在每次优化步骤中，我们用随机化的 $\Phi(\cdot)$ 为当前对抗图像 $x_i^{\text{adv}}$ 生成 $N$ 个变换副本，然后在这些几何变体上计算梯度并取平均。形式上，公式 (2) 被改写为：

$$
g_{i+1} = \frac{1}{N}\sum_{j=1}^{N} \nabla_x \mathcal{L}\big(F(\Phi(x_i^{\text{adv}}; \delta_{\max}, \pi)_j), y\big),
\tag{11}
$$

其中 $\Phi(\cdot)_j$ 表示第 $j$ 个随机采样的透视变换实例。仅用我们的多自由度 $\Phi(\cdot)$ 替换常规增广技术，PIA 就建立了一个新的迁移性最优水平。

**5）带互补变换池的 PIA（PIA-Mix）**：虽然我们提出的 PIA 独立就能生成迁移性很强的对抗样本，但其核心机制探索的是全局几何空间。这一机制与现有的、聚焦多尺度空间增广配合局部融合（如 SID）或块级空间扰动（如 SIA、BSR）的输入变换在本质上正交。

为了无缝利用不同变换的组合而不引入显著计算开销，我们提出一个通用扩展，称为 PIA-Mix，它维护一个互补变换池 $\mathcal{P}$。我们不是简单地堆叠增广，而是将 $\mathcal{P}$ 视为一个由不同变换构成的可配置分布。在每次攻击迭代的 $N$ 样本梯度平均过程中，我们采样变换，使我们的透视变换 $\Phi(\cdot)$ 作为主要驱动（例如以 50% 的概率被选中），其余位置则由从池中辅助方法里随机采样来填充。通过保持变换总数 $N$ 严格恒定，PIA-Mix 以极小的额外开销进一步提升了对抗迁移性增益。

形式上，我们将这种基于池的策略纳入 MI-FGSM 框架，把公式 (11) 更新为：

$$
g_{i+1} = \frac{1}{N}\sum_{j=1}^{N} \nabla_x \mathcal{L}\big(F(\phi_j(x_i^{\text{adv}})), y\big), \quad \text{where } \phi_j \sim \mathcal{P}.
\tag{12}
$$

**算法 1**：PIA-Mix 算法

> **输入**：代理模型 $F$、干净图像 $x$、真实标签 $y$、迭代次数 $T$、扰动预算 $\epsilon$、步长 $\eta$、衰减因子 $\mu$、高 $h$、宽 $w$、变换副本数 $N$
>
> **输入**：最大形变预算 $\delta_{\max}$ 与我们 $\Phi(\cdot)$ 的顶点模式分布 $\pi$
>
> **输入**：变换池 $\mathcal{P}$ 及其采样概率
>
> **输出**：一个对抗样本 $x^{\text{adv}}$
>
> 1: $x_0^{\text{adv}} = x$，$\tilde{g}_0 = 0$。
> 2: **for** $i = 0$ **to** $T-1$ **do**
> 3: $\quad g_{i+1} = 0$ $\triangleright$ $N$ 张变换图像的梯度
> 4: $\quad$ **for** $j = 0$ **to** $N-1$ **do**
> 5: $\quad\quad$ 从 $\mathcal{P}$ 中随机选择一个函数 $\phi_j(\cdot)$
> 6: $\quad\quad$ **if** $\phi_j(\cdot)$ 是我们的 $\Phi(\cdot)$ **then** $\triangleright$ 获得矩阵 $[h_{ij}]$
> 7: $\quad\quad\quad$ 用 $\delta_{\max}$ 与 $\pi$ 采样角点位置
> 8: $\quad\quad\quad$ 对每对角点 $(u, v)$ 与 $(u', v')$，得到：
>    $u' = \dfrac{h_{11}u + h_{12}v + h_{13}}{h_{31}u + h_{32}v + 1}$，
>    $v' = \dfrac{h_{21}u + h_{22}v + h_{23}}{h_{31}u + h_{32}v + 1}$
> 9: $\quad\quad\quad$ 收集八个方程并解出 $[h_{ij}]$
> 10: $\quad\quad$ **end if**
> 11: $\quad\quad g_{i+1} = g_{i+1} + \nabla_x \mathcal{L}(F(\phi_j(x_i^{\text{adv}})), y)$
> 12: $\quad$ **end for**
> 13: $\quad$ 计算 $\tilde{g}_{i+1} = \mu \cdot \tilde{g}_i + g_{i+1}/\|g_{i+1}\|_1$ $\triangleright$ 动量
> 14: $\quad$ 更新样本 $x_{i+1}^{\text{adv}} = x_i^{\text{adv}} - \eta \cdot \text{sign}(\tilde{g}_{i+1})$
> 15: $\quad$ 将 $x_{i+1}^{\text{adv}}$ 裁剪到 $\ell_\infty$ 范数由 $\epsilon$ 界定的范围
> 16: **end for**
> 17: $x^{\text{adv}} = x_T^{\text{adv}}$
> 18: **return** $x^{\text{adv}}$

其中 $\mathcal{P}$ 定义了包含我们的 $\Phi(\cdot)$ 与其它候选方法的采样空间。我们按照预定义的概率分布从 $\mathcal{P}$ 中采样 $\phi_j$。

这种通用形式化不仅验证了 PIA 从根本上将攻击面扩展到了现有技术之外，也为未来的组合提供了一个灵活的框架。我们在消融实验中提供了详细的独立研究与最优组合分析。

**6）PIA 算法**：我们在算法 1 中总结了 PIA-Mix 算法，而当 $\mathcal{P}$ 仅包含我们的透视变换 $\Phi(\cdot)$ 时，PIA 可视为 PIA-Mix 的特例。在 PIA-Mix 的每次迭代中，我们用一组变换函数 $\mathcal{P}$ 随机变换输入，其中包括现有攻击方法忽略的透视变换 $\Phi(\cdot)$。我们将变换后图像的梯度求和得到最终梯度 $g'$。由于 $g'$ 在计算动量 $g_{i+1}$ 时会被归一化，我们可以省略平均操作。最后，我们用动量的符号更新中间对抗样本 $x_i^{\text{adv}}$，并将其裁剪到 $\ell_\infty$ 范数由 $\epsilon$ 界定的范围。

## 原文抽取图表

以下为 PDF 抽取的全部图片，按原文出现顺序排列。小尺寸条带图为公式/符号的位图片段（正文已用 LaTeX 重写，此处保留原图备查）；299×299 图为图 3/图 4 中不同自由度下的变换示例图像，完整多面板原图请对照归档 PDF 第 4–5 页。

![图 3(a) 顶点采样示意图 · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-04-image-01.png)

![图 3(b) 不同 DOF 的 ASR 曲线 · PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-04-image-02.png)

![变换示例：原始图像 · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-01.png)

![公式片段（位图）· PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-02.png)

![公式片段（位图）· PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-03.png)

![公式片段（位图）· PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-04.png)

![公式片段（位图）· PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-05.png)

![公式片段（位图）· PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-06.png)

![公式片段（位图）· PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-07.png)

![变换示例图像 · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-08.png)

![变换示例图像 · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-09.png)

![变换示例图像 · PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-10.png)

![公式片段（位图）· PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-11.png)

![公式片段（位图）· PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-12.png)

![公式片段（位图）· PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-13.png)

![公式片段（位图）· PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-14.png)

![公式片段（位图）· PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/assets/page-05-image-15.png)

*译注：公式 (9) 与推论 1 的分式在 PDF 文本层排版错乱，正文已按其数学含义重写。*
