# 3. 所提方法

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=3)

给定干净图像 X、其真实标签 y_true 以及参数为 θ 的替代网络，我们的目标是为 X 生成兼具高可迁移性与鲁棒性的对抗扰动。考虑到不同阶段之间相对正交，自然可以为每个阶段设计不同机制并组合起来，构成一种新的对抗扰动生成方法，即可迁移且鲁棒的对抗扰动生成（TRAP）。TRAP 的完整流程见算法 1，包含两种机制：动态引导机制（DGM）与仿射不变扰动增强机制（AIM）。注意，本方法中的基线攻击模型可以是任意基于迁移的黑盒攻击方法，并搭配任意基于梯度的迭代优化器。为方便起见，本文直接采用 MI-FGSM [6] 作为基线模型、Momentum-SGD [28] 作为优化器。

## 3.1 动态引导机制（DGM）

对于网络中间阶段，[21] 已通过实验证明，中间特征上的扰动越大，可迁移性越高。于是一个直接的思路是在特征空间中显式最大化干净图像与其对应对抗样本之间的距离 [49, 45, 15]。然而，这样直接生成的样本可迁移性往往并不理想，原因是随着攻击迭代次数增加会对源模型过拟合。相反，[13, 21] 采用两个阶段——基线阶段与增强阶段，相对于基线阶段获得的方向引导，隐式扩大干净图像与扰动图像之间的中间特征间隔。遗憾的是，[13, 21] 只使用固定方向引导，该引导由基线阶段生成，只能为增强阶段的初始步骤提供充分指引，无法为后续优化过程提供准确的参考信息。因此，我们提出动态引导机制来缓解这一问题。

**算法 1** 可迁移且鲁棒的对抗扰动生成（TRAP）

> 输入：带真实标签 y_true 的干净样本 X；源模型参数 θ；扰动预算 ε；最大迭代次数 T；基线攻击阶段迭代次数 t₁；动量因子 µ；变换概率 p
> 输出：最终对抗样本 X^adv_T
>
> 1: α = ε/t₁；X^adv_0 = X
> 2: g_m = 0；h*_0 = 0
> 3: **for** t = 0 **to** T − 1 **do**
> 4: 　**if** t == t₁ **then**
> 5: 　　X^adv_t = X；g_m = 0
> 6: 　**if** t < t₁ **then**
> 7: 　　g = ∇_X L₁(A₁ ◦ A₂ ◦ A₃ ◦ A₄(X^adv_t; p), y_true; θ)
> 8: 　**else**
> 9: 　　g = ∇_X L₂(A₁ ◦ A₂ ◦ A₃ ◦ A₄(X^adv_t; p), h*_t; θ)
> 10: 　更新 g_{t+1} = µ·g_m + g/‖g‖₁；g_m = g_{t+1}
> 11: 　**if** t ≥ t₁ **then**
> 12: 　　α = ε/(T − t₁)
> 13: 　更新 X^adv_{t+1} = Clip^X_ε{X^adv_t + α·sign(g_{t+1})}
> 14: 　**if** t ≥ t₁ **then**
> 15: 　　按式 (3) 更新 h*_{t+1}
> 16: 　**else**
> 17: 　　h*_{t+1} = flatten(F_l(X^adv_{t+1}; θ))
> 18: **return** X^adv_T

具体而言，首先执行 t₁ 步基线攻击阶段，采用交叉熵损失初始化攻击模型：

$$L_1(X^{adv}, y_{true}; \theta) = -\mathbf{1}_{y_{true}} \log(\mathrm{softmax}(c(X^{adv}; \theta))), \tag{1}$$

其中 $\mathbf{1}_{y_{true}}$ 表示真实标签的独热编码，$c(X; \theta)$ 表示 logits 输出，θ 为网络参数。由此得到初始对抗样本 $X^{adv}_{t_1}$。在增强阶段，我们随增强过程推进逐步更新方向引导。实践中，用隐藏输出 $h^{adv}_{t_1}$ 初始化方向引导 $h^*_{t_1}$：

$$h^{adv}_{t_1} = \mathrm{flatten}(F_l(X^{adv}_{t_1}; \theta)), \tag{2}$$

其中 $F_l(\cdot; \theta)$ 表示源模型第 l 层的输出函数。随后按如下方式渐进更新：

$$h^*_t = (1-\beta) h^{adv}_{t-1} + \beta h^*_{t-1}, \quad t \ge t_1, \tag{3}$$

其中 t 表示增强阶段的优化步，$h^{adv}_t$ 表示 $X^{adv}_t$ 的隐藏输出，β 用于平衡历史引导与当前引导的权衡。借助上述动态更新的方向引导即可求取梯度优化方向。与 [13] 类似，我们既期望优化后的方向 $h^{adv}_t$ 与动态方向引导 $h^*_t$ 一致，也期望在该方向上的扰动幅度更大。该优化可通过下式实现：

$$L_2(X^{adv}_t, h^*_t; \theta) = \frac{\langle h^*_t - h_x,\; h^{adv}_t - h_x\rangle}{\|h^*_t - h_x\|_2\,\|h^{adv}_t - h_x\|_2} + \gamma \frac{\|h^{adv}_t - h_x\|_2}{\|h^*_t - h_x\|_2}, \quad t \ge t_1, \tag{4}$$

其中 $h_x$ 与 $h^{adv}_t$ 分别表示原始图像 X 与 $X^{adv}_t$ 的隐藏输出，γ 为权衡参数。

## 3.2 仿射不变扰动增强机制（AIM）

对于网络输入阶段，我们引入一种新的增广范式：在生成对抗样本时，同时对输入施加多种基本仿射变换的实例，以丰富输入模式的多样性。具体而言，采用四类基本变换：平移、旋转、缩放与剪切。这些可微基本变换可统一用数学表达式写出，计算可借助 GPU 加速。此外，对这些变换的不变性对于提升对抗样本的鲁棒性具有重要意义 [2]。

记 $A_1(\cdot), A_2(\cdot), A_3(\cdot), A_4(\cdot)$ 分别表示平移、旋转、缩放与剪切操作。本文以坐标变换的形式给出定义。平移 $A_1(\cdot)$ 定义为：

$$
\begin{bmatrix} x' \\ y' \\ 1 \end{bmatrix}
=
\begin{bmatrix} 1 & 0 & t_x \\ 0 & 1 & t_y \\ 0 & 0 & 1 \end{bmatrix}
\begin{bmatrix} x \\ y \\ 1 \end{bmatrix}, \tag{5}
$$

其中 $(x, y)$ 为原图像素坐标，$(x', y')$ 为变换后的图像素坐标，$t_x$ 与 $t_y$ 分别为水平与垂直方向的平移偏移量。类似地，旋转 $A_2(\cdot)$ 定义为：

$$
\begin{bmatrix} x' \\ y' \\ 1 \end{bmatrix}
=
\begin{bmatrix} \cos(\theta) & -\sin(\theta) & 0 \\ \sin(\theta) & \cos(\theta) & 0 \\ 0 & 0 & 1 \end{bmatrix}
\begin{bmatrix} x \\ y \\ 1 \end{bmatrix}, \tag{6}
$$

其中 θ 表示旋转角度。缩放 $A_3(\cdot)$ 定义为：

$$
\begin{bmatrix} x' \\ y' \\ 1 \end{bmatrix}
=
\begin{bmatrix} s_x & 0 & 0 \\ 0 & s_y & 0 \\ 0 & 0 & 1 \end{bmatrix}
\begin{bmatrix} x \\ y \\ 1 \end{bmatrix}, \tag{7}
$$

其中 $s_x$ 与 $s_y$ 分别表示水平与垂直方向的缩放因子。剪切 $A_4(\cdot)$ 定义为：

$$
\begin{bmatrix} x' \\ y' \\ 1 \end{bmatrix}
=
\begin{bmatrix} 1 & d_x & 0 \\ d_y & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}
\begin{bmatrix} x \\ y \\ 1 \end{bmatrix}, \tag{8}
$$

其中 $d_x$ 与 $d_y$ 为两个剪切因子。

利用式 (5) 至 (8) 定义的基本变换，只需将这些变换矩阵相乘即可得到多形式仿射变换。实践中，我们在每一步生成的对抗样本上施加多形式变换。所提 AIM 的迭代更新规则为：

$$X^{adv}_{t+1} = \mathrm{Clip}^X_\varepsilon\Big(X^{adv}_t + \alpha\cdot\mathrm{sign}\big(\nabla_X L(A_1 \circ A_2 \circ A_3 \circ A_4(X^{adv}_t; p), y_{true}; \theta)\big)\Big), \tag{9}$$

其中 $\mathrm{Clip}^X_\varepsilon(\cdot)$ 表示裁剪操作，确保生成扰动图像落在干净图像 X 的 ε 球内。$\nabla_X L(X, y_{true}; \theta)$ 表示最终损失对 X 的梯度。$A_1 \circ A_2 \circ A_3 \circ A_4$ 为我们的多形式仿射变换操作，固定某些变换因子或偏移量即可退化为单形式变换。与 [47] 类似，p 控制每次迭代执行仿射变换的概率；t 与 α 分别表示迭代次数与步长。
