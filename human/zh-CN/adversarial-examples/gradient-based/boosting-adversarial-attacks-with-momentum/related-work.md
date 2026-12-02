# 2. 背景与相关工作

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum/paper.pdf#page=2)

本节介绍对抗攻击与防御的相关概念和已有研究。设分类器 $f$ 将输入 $x\in\mathcal X$ 映射到预测标签 $y\in\mathcal Y$。对抗攻击要在 $x$ 附近找到一个会被分类器误判的样本 $x^*$。对抗样本分为无目标和有目标两类。对于真实标签为 $y$ 且满足 $f(x)=y$ 的输入 $x$，无目标攻击向 $x$ 加入少量噪声，样本的真实标签保持不变，分类器则给出 $f(x^*)\ne y$。有目标攻击要求分类器输出指定类别，即 $f(x^*)=y^*$，其中 $y^*$ 由攻击者选定，且 $y^*\ne y$。通常要求对抗噪声的 $L_p$ 范数满足 $\lVert x^*-x\rVert_p\le\epsilon$，其中 $p$ 可以取 $0,1,2,\infty$。

## 2.1 攻击方法

现有对抗样本生成方法可以归为三类。下面介绍无目标版本，相应的有目标版本可以由此推导。

**单步梯度方法。** 快速梯度符号法（FGSM）[5] 通过最大化损失 $J(x^*,y)$ 寻找对抗样本，$J$ 通常是交叉熵。FGSM 在 $L_\infty$ 范数约束 $\lVert x^*-x\rVert_\infty\le\epsilon$ 下生成样本。

$$
x^*=x+\epsilon\cdot\operatorname{sign}(\nabla_x J(x,y)). \tag{1}
$$

其中 $\nabla_x J(x,y)$ 是损失相对于输入的梯度。快速梯度法（FGM）将 FGSM 推广到 $L_2$ 约束 $\lVert x^*-x\rVert_2\le\epsilon$。

$$
x^*=x+\epsilon\cdot\frac{\nabla_x J(x,y)}{\lVert\nabla_x J(x,y)\rVert_2}. \tag{2}
$$

**迭代方法。** 迭代方法 [9] 用小步长 $\alpha$ 多次应用快速梯度更新。FGSM 的迭代版本（I-FGSM）可表示为下式。

$$
x_0^*=x,\qquad x_{t+1}^*=x_t^*+\alpha\cdot\operatorname{sign}(\nabla_x J(x_t^*,y)). \tag{3}
$$

为了让生成的样本满足 $L_\infty$ 或 $L_2$ 约束，可以把 $x_t^*$ 裁剪到 $x$ 的 $\epsilon$ 邻域内，也可将 $\alpha$ 设为 $\epsilon/T$，其中 $T$ 是迭代次数。已有研究表明，相比单步方法，迭代方法有更强的白盒攻击能力，但迁移性较差 [10, 24]。

**基于优化的方法。** 此类方法 [23] 在对抗样本被错误分类的约束下，直接优化真实样本与对抗样本之间的距离，可使用带盒约束的 L-BFGS 求解。另一种更细致的处理 [1] 求解以下目标。

$$
\mathop{\arg\min}_{x^*}\ \lambda\cdot\lVert x^*-x\rVert_p-J(x^*,y). \tag{4}
$$

这类方法直接优化对抗样本与真实样本的距离，无法保证 $L_\infty$ 或 $L_2$ 距离低于指定上限。和迭代方法一样，基于优化的方法在黑盒攻击中效果有限。

## 2.2 防御方法

在已有的多种防御尝试 [13, 3, 15, 10, 24, 17, 11] 中，对抗训练是研究最广泛的深度神经网络鲁棒性增强方法 [5, 10, 24]。在训练过程中加入对抗样本，使模型学会抵御沿损失梯度方向的扰动。但由于对抗样本的生成与正在训练的参数相耦合，这种训练不能赋予模型黑盒鲁棒性。集成对抗训练 [24] 用两类对抗样本扩充训练数据，一类由正在训练的模型生成，另一类由其他留出模型生成。由此获得的模型对单步攻击和黑盒攻击具有鲁棒性。
