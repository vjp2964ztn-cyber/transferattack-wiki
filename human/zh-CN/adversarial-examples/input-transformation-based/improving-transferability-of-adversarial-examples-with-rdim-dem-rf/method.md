# 3. 方法

[中文目录](index.md) · [原始 PDF 第 5 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=5)

给定一个输入样本 X（我们称之为干净样本），它能被深度模型 f(·) 正确分类到真实标签 y<sub>true</sub>，即 f(X) = y<sub>true</sub>。通过在干净样本 X 上添加不同的对抗扰动，可以构造两类对抗样本来攻击模型 f(·)。在非目标攻击中，生成的对抗样本 X<sup>adv</sup> 保持真实标签 y<sub>true</sub> 却使模型判错，即 f(X<sup>adv</sup>) ≠ y<sub>true</sub>。在目标攻击中，对抗样本 X<sup>adv</sup> 被分类到指定的目标类别 y<sub>target</sub>，即 f(X<sup>adv</sup>) = y<sub>target</sub>，其中 y<sub>target</sub> ≠ y<sub>true</sub>。标准情况下，为使对抗样本 X<sup>adv</sup> 与原图难以区分，用对抗噪声的 L<sub>p</sub> 范数衡量 X<sup>adv</sup> 与干净样本 X 之间的失真：

$$
\|X^{\mathrm{adv}} - X\|_p \le \varepsilon,
$$

其中 p 可取 0、1、2、∞，ε 是对抗扰动的大小。

## 3.1 基于梯度的攻击方法

本小节简要介绍基于梯度的攻击方法族。

**快速梯度符号法（FGSM）** [11] 通过最大化预训练 DNN 的损失函数 J(X<sup>adv</sup>, y<sub>true</sub>) 来生成对抗样本 X<sup>adv</sup>。FGSM 可高效地构造对抗样本：

$$
X^{\mathrm{adv}} = X + \varepsilon \cdot \mathrm{sign}\big(\nabla_X J(X, y_{\mathrm{true}})\big), \tag{1}
$$

其中 ∇<sub>X</sub>J(·,·) 计算损失函数关于 X 的梯度，sign(·) 是符号函数，ε 是限定扰动 L<sub>∞</sub> 范数的所需标量值。

**迭代快速梯度符号法（I-FGSM）** [14] 以小的步长 α 多次应用 FGSM，而 FGSM 只沿梯度方向走一大步。基本迭代方法（BIM）[14] 从 X<sup>adv</sup><sub>0</sub> = X 开始，迭代计算：

$$
X^{\mathrm{adv}}_{t+1} = X^{\mathrm{adv}}_t + \alpha \cdot \mathrm{sign}\Big(\nabla_{X^{\mathrm{adv}}_t} J\big(X^{\mathrm{adv}}_t, y_{\mathrm{true}}\big)\Big), \tag{2}
$$

其中 X<sup>adv</sup><sub>t</sub> 表示第 t 次迭代生成的对抗样本，X<sup>adv</sup><sub>0</sub> = X。

**动量迭代快速梯度符号法（MI-FGSM）** [8] 提升对抗样本的黑盒迁移性，同时保持白盒攻击的成功率。其更新过程为：

$$
g_{t+1} = \mu \cdot g_t + \frac{\nabla_{X^{\mathrm{adv}}_t} J\big(X^{\mathrm{adv}}_t, y_{\mathrm{true}}\big)}{\big\|\nabla_{X^{\mathrm{adv}}_t} J\big(X^{\mathrm{adv}}_t, y_{\mathrm{true}}\big)\big\|_1}, \tag{3}
$$

$$
X^{\mathrm{adv}}_{t+1} = X^{\mathrm{adv}}_t + \alpha \cdot \mathrm{sign}(g_{t+1}), \tag{4}
$$

其中 g<sub>t</sub> 表示第 t 次迭代累积的梯度，µ 是 g<sub>t</sub> 的衰减因子。

**Nesterov 迭代快速梯度符号法（NI-FGSM）** [17] 把 Nesterov 加速梯度集成到基于梯度的攻击方法中，以避免「错过」全局最大值：

$$
X^{\mathrm{nes}}_t = X^{\mathrm{adv}}_t + \alpha \cdot \mu \cdot g_t, \tag{5}
$$

$$
g_{t+1} = \mu \cdot g_t + \frac{\nabla_{X^{\mathrm{adv}}_t} J\big(X^{\mathrm{nes}}_t, y_{\mathrm{true}}\big)}{\big\|\nabla_{X^{\mathrm{adv}}_t} J\big(X^{\mathrm{nes}}_t, y_{\mathrm{true}}\big)\big\|_1}, \tag{6}
$$

$$
X^{\mathrm{adv}}_{t+1} = X^{\mathrm{adv}}_t + \alpha \cdot \mathrm{sign}(g_{t+1}). \tag{7}
$$

**多样性输入方法（DIM）** [32] 在每个迭代中对输入样本施加随机变换来生成对抗样本，变换函数 T(X<sup>adv</sup><sub>t</sub>, p) 为

$$
T(X^{\mathrm{adv}}_t, p) = \begin{cases} T(X^{\mathrm{adv}}_t) & \text{以概率 } p,\\ X^{\mathrm{adv}}_t & \text{以概率 } 1-p. \end{cases} \tag{8}
$$

**平移不变方法（TIM）** [9] 使用一组平移图像来形成对抗样本：

$$
X^{\mathrm{adv}}_{t+1} = \sum_{i,j} T_{ij}(X^{\mathrm{adv}}_t), \quad \text{s.t. } \|X^{\mathrm{adv}}_t - X^{\mathrm{real}}\|_{\infty} \le \epsilon, \tag{9}
$$

其中 T<sub>ij</sub>(X<sup>adv</sup><sub>t</sub>) 表示把输入 X<sup>adv</sup><sub>t</sub> 沿两个维度分别平移 i 和 j 个像素的平移函数。

**算法 1　RDIM**

> **输入：** 一个样本 X；原始尺寸 S；多样性尺度 S<sub>1</sub>。
> **输出：** 一个多样性样本 X<sub>d</sub>。
> 1: 采样 a ~ Unif(S, S<sub>1</sub>)；　// 得到随机尺寸 a
> 2: X<sub>r</sub> = resize(X, (a, a))；　// 把输入图像缩放到随机尺寸 a
> 3: H = S<sub>1</sub> − a；　// 得到填充尺寸 H
> 4: top, left ~ Unif(0, H)；　// 得到随机的上、左填充尺寸
> 5: bottom = H − top，right = H − left；　// 得到下、右填充尺寸
> 6: X<sub>p</sub> = padding(X<sub>r</sub>, (top, bottom, left, right))；　// 得到填充后的图像 X<sub>p</sub>
> 7: 返回 X<sub>d</sub> = resize(X<sub>p</sub>, (S, S))；　// 把填充图像缩放回原始尺寸

## 3.2 观察分析

我们在图 2 和图 3 中给出简单观察。TIM 无法模糊带有竖直和水平条纹的图像，而多样性输入的梯度带有大量竖直和水平条纹。直观上，DIM 可以缓解高斯模糊造成的梯度信息损失，从而生成更可迁移的对抗样本。分析如下：

1. 与正常尺寸（299 × 299 × 3）相比，DIM 的输入是更大的图像（S<sub>1</sub> × S<sub>1</sub> × 3，其中 S<sub>1</sub> > 299），这会导致模型输出偏移。DIM 在变换后不会把多样性输入缩回原始尺寸。因此，DIM 的多样性尺度被限制在 330，以避免原始输入与多样性输入之间过大的尺寸差异。此外，DIM 的概率 p 也限制了多样性。
2. TIM 可以视为高斯模糊过程，并造成梯度信息损失。Lin 等 [17] 表明，在多模型攻击中核更小的 TIM 效果更好。本文找到另一种缓解梯度信息损失的方式：高斯模糊无法模糊带竖直和水平条纹的图像，而 RDIM 补上了这一缺口。
3. 具有不同多样性尺度的多组梯度，可满足 TIM 模糊不同类型条纹图像的需要。
4. DIM 把梯度信息分成许多区域，大核高斯滤波可能模糊图像边缘。这两个方法的两个特性表明：在对抗样本生成中，区域拟合比值拟合的作用更重要。

## 3.3 重缩放多样性输入方法

基于上述分析，我们提出**重缩放多样性输入方法**（RDIM），它更适合刻画与 TIM [9] 之间的内部关系。与 DIM 相比，RDIM 去掉了变换概率 p、设定了大得多的多样性尺寸，并在每次迭代最后把多样性输入重缩放回原始尺寸。RDIM 的这三处改进对应 3.2 节的前两条分析。RDIM 的算法见算法 1。

![图 4：分别用值拟合（第一行）与区域拟合（第二行）在十次迭代中生成扰动的可视化。值拟合在前四次迭代中无法构造出带有细腻纹理的扰动。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/assets/page-08-image-01.png)

**图 4.** 分别用值拟合（第一行）与区域拟合（第二行）在十次迭代中生成扰动的可视化。值拟合在前四次迭代中无法构造出带有细腻纹理的扰动。

## 3.4 多样性集成方法

对于多尺度设定，我们同样提出**多样性集成方法**（DEM），即 RDIM 的多尺度版本，以提升对抗样本的迁移性。受 3.2 节第三条分析启发，我们提出 DEM，为 TIM 生成具有不同竖直和水平条纹数量的多尺度梯度。DEM 可满足 TIM 模糊不同类型条纹图像的需要。与对数集成方法 [8] 类似，我们融合 K 个多样性尺度的 logits：

$$
l(X) = \sum_{k=1}^{K} \omega_k l\big(T(X, S_k)\big), \tag{10}
$$

其中 l(T(X, S<sub>k</sub>)) 表示第 k 个尺度下重缩放多样性输入的 logits，ω<sub>k</sub> 表示满足 ω<sub>k</sub> ≥ 0 且 Σ<sup>K</sup><sub>k=1</sub> ω<sub>k</sub> = 1 的集成权重。

## 3.5 区域拟合

TIM 可以视为对梯度做大核（15 × 15）高斯模糊过程，而 DIM 把梯度分成许多区域。这两种处理梯度的思路主要处理像素区域，而普通迭代方法逐像素迭代地拟合像素值。因此，我们在迭代过程中把值拟合转变为区域拟合。与更新过程式 (7) 相比，区域拟合可表示为：

$$
X^{\mathrm{adv}}_{t+1} = \mathrm{Clip}_{\varepsilon}\Big\{ X^{\mathrm{adv}}_t + \varepsilon \cdot \mathrm{sign}(g_{t+1}) \Big\}. \tag{11}
$$

式 (7) 与式 (11) 在迭代过程中的差别在于，我们把 α 换成了 ε。式 (7) 以步长 α 逐步增大扰动尺寸，最终使扰动尺寸达到 ε；式 (11) 在每次迭代就让扰动尺寸达到 ε，并通过裁剪函数生成满足 L<sub>∞</sub> 范数界的对抗样本。Dong 等 [9] 表明，分类器依赖不同的判别区域进行预测。如图 4 所示，区域拟合可以加速搜索判别区域的过程。

我们总结 RF-DE-TIM（TIM、RDIM、DEM、区域拟合与 MI-FGSM 的组合）为算法 2。

**算法 2　RF-DE-TIM**

> **输入：** 干净样本 X 与真实标签 y<sub>true</sub>；K 个多样性尺度的 logits l(T(X, S<sub>1</sub>)), l(T(X, S<sub>2</sub>)), …, l(T(X, S<sub>K</sub>))；集成权重 ω<sub>1</sub>, ω<sub>2</sub>, …, ω<sub>k</sub>；
> **输入：** 扰动大小 ε；迭代次数 T 与衰减因子 µ。
> **输出：** 对抗样本 X<sup>adv</sup>。
> 1: α = ε / T；
> 2: g<sub>0</sub> = 0；X<sup>adv</sup><sub>0</sub> = X；
> 3: **for** t = 0 **to** T − 1 **do**
> 4: 　输入 X<sup>adv</sup><sub>t</sub>；
> 5: 　按式 (10) 得到 logits l(X<sup>adv</sup><sub>t</sub>)；　// 融合 K 个多样性尺度的 logits
> 6: 　得到梯度 ∇<sub>X</sub>J(X<sup>adv</sup><sub>t</sub>, y<sub>true</sub>)；
> 7: 　用 W ∗ ∇<sub>X</sub>J(X<sup>adv</sup><sub>t</sub>, y<sub>true</sub>) 处理梯度；　// 对梯度做高斯模糊
> 8: 　按式 (6) 更新 g<sub>t+1</sub>；　// 累积梯度
> 9: 　按式 (11) 更新 X<sup>adv</sup><sub>t+1</sub>；　// 应用区域拟合
> 10: 返回 X<sup>adv</sup> = X<sup>adv</sup><sub>t</sub>。

> 译注：算法 2 第 8 行写「按式 (6) 更新」，而式 (6) 是 NI-FGSM 的 Nesterov 形式（含 X<sup>nes</sup><sub>t</sub>），正文与表 1 却称 RF-DE-TIM 使用 MI-FGSM，算法 2 中也没有 Nesterov 步骤。按 MI-FGSM 的式 (3) 理解更自洽；原文此处不一致，保留原文写法并加此注。
