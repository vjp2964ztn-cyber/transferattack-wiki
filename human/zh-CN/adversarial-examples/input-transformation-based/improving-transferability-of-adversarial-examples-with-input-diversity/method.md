# 3. 方法

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-input-diversity/paper.pdf#page=2)

记 *X* 为一张图像，*y*<sub>true</sub> 为其对应真值标签，*θ* 为网络参数，*L*(*X*, *y*<sub>true</sub>; *θ*) 为损失。生成对抗样本的目标是最大化图像 *X* 上的损失 *L*(*X* + *r*, *y*<sub>true</sub>; *θ*)，约束是生成的对抗样本 *X*<sub>adv</sub> = *X* + *r* 在视觉上与原图 *X* 相似，且对应预测标签 *y*<sub>adv</sub> ≠ *y*<sub>true</sub>。本文用 ℓ<sub>∞</sub> 范数衡量对抗扰动的可感知程度，即 ‖*r*‖<sub>∞</sub> ≤ ϵ。损失函数定义为

$$
L(X, y_{\text{true}}; \theta) = -\mathbf{1}_{y_{\text{true}}} \cdot \log\big(\mathrm{softmax}(l(X;\theta))\big), \tag{1}
$$

其中 **1**<sub>y_true</sub> 是真值 *y*<sub>true</sub> 的 one-hot 编码，*l*(*X*; *θ*) 是 logits 输出。需要注意，所有基线攻击都已在 cleverhans 库 [26] 中实现，可直接用于我们的实验。

## 3.1. 快速梯度符号法族

本节概述快速梯度符号法这一族攻击。

**快速梯度符号法（FGSM）**。FGSM [11] 是该族中的第一个成员，它沿损失梯度 ∇<sub>X</sub>*L*(*X*, *y*<sub>true</sub>; *θ*) 的方向寻找对抗扰动。更新式为

$$
X_{\text{adv}} = X + \epsilon \cdot \mathrm{sign}\big(\nabla_X L(X, y_{\text{true}}; \theta)\big). \tag{2}
$$

**迭代快速梯度符号法（I-FGSM）**。Kurakin 等人 [17] 把 FGSM 扩展为迭代版本，可写为

$$
X_{\text{adv}}^{0} = X, \qquad
X_{\text{adv}}^{n+1} = \mathrm{Clip}_{X}^{\epsilon}\Big\{ X_{\text{adv}}^{n} + \alpha \cdot \mathrm{sign}\big(\nabla_X L(X_{\text{adv}}^{n}, y_{\text{true}}; \theta)\big) \Big\}, \tag{3}
$$

其中 Clip<sup>ϵ</sup><sub>X</sub> 表示把结果图像裁剪到原图 *X* 的 ϵ-球内，*n* 为迭代序号，*α* 为步长。

**动量迭代快速梯度符号法（MI-FGSM）**。MI-FGSM [9] 提出把动量项引入攻击过程，以稳定更新方向、跳出较差的局部极大值。其更新流程与 I-FGSM 类似，只是把式 (3) 替换为

$$
g_{n+1} = \mu \cdot g_{n} + \frac{\nabla_X L(X_{\text{adv}}^{n}, y_{\text{true}}; \theta)}{\big\| \nabla_X L(X_{\text{adv}}^{n}, y_{\text{true}}; \theta) \big\|_{1}}, \qquad
X_{\text{adv}}^{n+1} = \mathrm{Clip}_{X}^{\epsilon}\Big\{ X_{\text{adv}}^{n} + \alpha \cdot \mathrm{sign}(g_{n+1}) \Big\}, \tag{4}
$$

其中 *μ* 为动量项的衰减因子，*g*<sub>n</sub> 为第 *n* 次迭代累积的梯度。

## 3.2. 动机

记 *θ̂* 为未知的网络参数。一般而言，一个强的对抗样本应当在白盒模型与黑盒模型上都具有高成功率，即 *L*(*X*<sub>adv</sub>, *y*<sub>true</sub>; *θ*) > *L*(*X*, *y*<sub>true</sub>; *θ*)，且 *L*(*X*<sub>adv</sub>, *y*<sub>true</sub>; *θ̂*) > *L*(*X*, *y*<sub>true</sub>; *θ̂*)。一方面，传统的单步攻击（如 FGSM）由于对损失 *L*(*X*, *y*<sub>true</sub>; *θ*) 做了不精确的线性近似，往往对特定网络参数 *θ* 欠拟合，因而在白盒模型上达不到高成功率。另一方面，传统的迭代攻击（如 I-FGSM）在每次迭代时贪婪地沿损失梯度 ∇<sub>X</sub>*L*(*X*, *y*<sub>true</sub>; *θ*) 的符号方向扰动图像，因而容易落入较差的局部极大值、对特定网络参数 *θ* 过拟合。这些过拟合的对抗样本很少能迁移到黑盒模型。

为了生成迁移性强的对抗样本，我们需要找到更好的方式来优化损失 *L*(*X*, *y*<sub>true</sub>; *θ*)，以缓解这种过拟合现象。数据增强 [15, 32, 13] 已被证明是防止网络在训练过程中过拟合的有效手段。同时，[38, 12] 表明，只要施加简单的图像变换，对抗样本就不再有害——这说明这些被变换过的对抗图像可以作为更好的优化样本。这些事实启发我们：为了提升对抗样本的迁移性，可以对输入施加随机且可微的变换。

## 3.3. 多样化输入模式

基于上述分析，我们的目标是通过多样化输入模式生成迁移性更强的对抗样本。

**DI2-FGSM**。我们首先提出多样化输入迭代快速梯度符号法（Diverse Inputs Iterative Fast Gradient Sign Method, DI2-FGSM）：在 I-FGSM [17] 的每次迭代中，以概率 *p* 对输入施加图像变换 *T*(·)，以缓解过拟合现象。

本文考虑两种变换作为 *T*(·) 的实例：随机缩放（random resizing），把输入图像缩放到一个随机尺寸；随机填充（random padding），以随机方式在输入图像四周补零 [38]（原文脚注：我们也试过用其他图像变换，如旋转、翻转，来构造多样化输入模式，发现随机缩放＋填充生成的对抗样本迁移性最好）。变换概率 *p* 控制着白盒成功率与黑盒成功率之间的权衡，这一点可从图 4 观察到。若 *p* = 0，DI2-FGSM 退化为 I-FGSM 并导致过拟合；若 *p* = 1，即只用变换后的输入发起攻击，由于攻击者看不到原始输入，生成的对抗样本往往在黑盒模型上成功率高得多，但在白盒模型上成功率较低。

一般而言，DI2-FGSM 的更新流程与 I-FGSM 类似，只是把式 (3) 替换为

$$
X_{\text{adv}}^{n+1} = \mathrm{Clip}_{X}^{\epsilon}\Big\{ X_{\text{adv}}^{n} + \alpha \cdot \mathrm{sign}\big(\nabla_X L(T(X_{\text{adv}}^{n}; p), y_{\text{true}}; \theta)\big) \Big\}, \tag{5}
$$

其中随机变换函数 *T*(*X*<sup>adv</sup><sub>n</sub>; *p*) 为

$$
T(X_{\text{adv}}^{n}; p) =
\begin{cases}
T(X_{\text{adv}}^{n}) & \text{以概率 } p \\
X_{\text{adv}}^{n} & \text{以概率 } 1-p
\end{cases} \tag{6}
$$

> 图 2（第 4 页）：不同攻击之间的关系。通过设定变换概率 *p*、衰减因子 *μ* 与总迭代次数 *N*，可以把快速梯度符号法族中的这些攻击相互联系起来。

**M-DI2-FGSM**。直观上，动量与多样化输入是两种完全不同的缓解过拟合的手段，我们可以自然地把它们组合起来，形成一个强得多的攻击，即动量多样化输入迭代快速梯度符号法（Momentum Diverse Inputs Iterative Fast Gradient Sign Method, M-DI2-FGSM）。M-DI2-FGSM 的整体更新流程与 MI-FGSM 类似，唯一的改动是把式 (4) 替换为

$$
g_{n+1} = \mu \cdot g_{n} + \frac{\nabla_X L(T(X_{\text{adv}}^{n}; p), y_{\text{true}}; \theta)}{\big\| \nabla_X L(T(X_{\text{adv}}^{n}; p), y_{\text{true}}; \theta) \big\|_{1}}. \tag{7}
$$

## 3.4. 不同攻击之间的关系

上述攻击都属于快速梯度符号法族，它们可以通过不同的参数设定相互联系起来，如图 2 所示。概括而言：

- 若变换概率 *p* = 0，M-DI2-FGSM 退化为 MI-FGSM，DI2-FGSM 退化为 I-FGSM。
- 若衰减因子 *μ* = 0，M-DI2-FGSM 退化为 DI2-FGSM，MI-FGSM 退化为 I-FGSM。
- 若总迭代次数 *N* = 1，I-FGSM 退化为 FGSM。

## 3.5. 攻击网络集成

Liu 等人 [21] 提出，同时攻击多个网络的集成可以生成强得多的对抗样本。其动机是：如果一张对抗图像对多个网络都仍是对抗的，那么它更有可能也迁移到其他网络上。因此可以用这一策略进一步提升迁移性。

我们沿用 [9] 提出的集成策略，即把各网络的 logit 激活融合在一起来同时攻击多个网络。具体地，攻击 *K* 个模型的集成时，logits 按如下方式融合：

$$
l(X; \theta_{1}, \dots, \theta_{K}) = \sum_{k=1}^{K} w_{k} \, l_{k}(X; \theta_{k}), \tag{8}
$$

其中 *l*<sub>k</sub>(*X*; *θ*<sub>k</sub>) 是第 *k* 个模型（参数为 *θ*<sub>k</sub>）的 logits 输出，*w*<sub>k</sub> 为集成权重，满足 *w*<sub>k</sub> ≥ 0 且 Σ<sub>k=1</sub><sup>K</sup> *w*<sub>k</sub> = 1。
