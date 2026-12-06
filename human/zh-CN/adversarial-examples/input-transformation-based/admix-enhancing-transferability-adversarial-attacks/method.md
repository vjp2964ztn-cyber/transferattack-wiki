# 3. 方法

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/admix-enhancing-transferability-adversarial-attacks/paper.pdf#page=3)

本节先介绍与本文方法最相关的若干提升迁移性的对抗攻击细节，然后提出 Admix 攻击方法，并强调 admix 操作与为标准训练设计的现有 mixup [41] 操作之间的区别。

## 3.1. 提升迁移性的攻击

设 $X$ 为给定学习任务下考虑的所有数字图像集合，$Y \in \mathbb{R}$ 为输出标签空间，$B_\epsilon(x) = \{\bar{x} : \|x - \bar{x}\|_p \le \epsilon\}$ 表示以 $x$ 为中心、半径为 $\epsilon$ 的 $\ell_p$ 范数球。给定分类器 $f(x; \theta): x \in X \to y \in Y$，它在模型参数 $\theta$ 下对输入 $x$ 输出标签 $y$。对抗攻击的目标是寻找一个 $x^{\text{adv}} \in B_\epsilon(x)$，使目标分类器误分类，即 $f(x; \theta) \ne f(x^{\text{adv}}; \theta)$。为与既有工作保持一致，本文关注 $\ell_\infty$ 范数。

**快速梯度符号法（FGSM）[7]** 沿损失函数 $J(x, y; \theta)$ 的梯度方向添加扰动来构造对抗样本：

$$
x^{\text{adv}} = x + \epsilon \cdot \text{sign}(\nabla_x J(x, y; \theta)),
$$

其中 $\text{sign}(\cdot)$ 为符号函数，$\nabla_x J(x, y; \theta)$ 为损失关于 $x$ 的梯度。

**迭代快速梯度符号法（I-FGSM）[11]** 是 FGSM 的迭代版本，每次迭代沿梯度方向以步长 $\alpha$ 添加一个小扰动：

$$
x^{\text{adv}}_{t+1} = x^{\text{adv}}_t + \alpha \cdot \text{sign}(\nabla_{x^{\text{adv}}_t} J(x^{\text{adv}}_t, y; \theta)), \quad x^{\text{adv}}_0 = x.
$$

**动量迭代快速梯度符号法（MI-FGSM）[4]** 把动量项融入 I-FGSM，迁移性更好。更新过程为：

$$
g_t = \mu \cdot g_{t-1} + \frac{\nabla_{x^{\text{adv}}_t} J(x^{\text{adv}}_t, y; \theta)}{\|\nabla_{x^{\text{adv}}_t} J(x^{\text{adv}}_t, y; \theta)\|_1},
$$

$$
x^{\text{adv}}_{t+1} = x^{\text{adv}}_t + \alpha \cdot \text{sign}(g_t).
$$

**多样输入法（DIM）[38]** 是首个基于输入变换的攻击：它以给定概率 $p$ 先把输入图像缩放到 $r \times r \times 3$（$r$ 从 $[299, 330)$ 随机采样），再填充到 $330 \times 330 \times 3$，然后把变换后的图像送入 DNN 计算梯度。

**平移不变法（TIM）[5]** 在一组平移图像上计算平均梯度用于更新。为提升效率，它用未平移图像的梯度与预定义核矩阵做卷积来近似，而不是在一组图像上分别计算梯度。

**尺度不变法（SIM）[18]** 发现 DNN 的尺度不变性质，在输入的缩放副本上计算平均梯度用于更新：

$$
\bar{g}_{t+1} = \frac{1}{m} \sum_{i=0}^{m-1} \nabla_{x^{\text{adv}}_t} \big(J(x^{\text{adv}}_t / 2^i, y; \theta)\big),
$$

其中 $m$ 为副本数。

## 3.2. Admix 攻击方法

Lin 等 [18] 把对抗样本生成过程类比为神经模型训练过程，所构造对抗样本的迁移性可等价于训练模型的泛化性。在这一视角下，输入变换可以被视为数据增强。人们已提出多种能提升对抗迁移性的输入变换，然而我们观察到，所有现有变换都施加在单张输入图像上。另一方面，我们注意到在标准训练中，mixup 是一种强大的数据增强策略，它通过插值两个随机采样样本有效提升模型泛化能力 [41, 32, 40]。这引出一个有趣的问题：能否通过在梯度计算中采纳来自其他图像的信息来提升攻击迁移性？

然而，如 Table 1 所示，我们发现直接把 mixup 用于梯度计算，只会轻微提升所构造对抗样本的迁移性，却会显著降低白盒设定下的攻击性能。主要原因可能有两个方面。第一，对 mixup 而言 $x$ 与 $x'$ 之间没有主次之分，这可能为输入 $x$ 的梯度计算纳入过多来自附加图像 $x'$ 的信息，从而给出错误的更新方向。第二，mixup 还会混合标签，当 $x$ 与 $x'$ 不属于同一类别时，会把其他类别的梯度引入更新。

为了在利用其他类别图像信息的同时不损害白盒攻击性能，我们提出 admix 操作，以"主—从"方式混合两张图像。具体而言，我们把原始图像 $x$ 作为主图像，掺入一张从其他类别随机选取的从图像 $x'$：

$$
\tilde{x} = \gamma \cdot x + \eta' \cdot x' = \gamma \cdot (x + \eta \cdot x'),
\tag{2}
$$

其中 $\eta = \eta'/\gamma$，$\gamma \in [0, 1]$ 与 $\eta' \in [0, \gamma)$ 分别控制原始图像与随机采样图像在掺混图像中的占比。这样我们可以保证从图像 $x'$ 在 $\tilde{x}$ 中始终占较小部分。注意我们不混合标签，而是对 $\tilde{x}$ 使用 $x$ 的原始标签。

基于上述分析，我们提出 Admix 攻击方法：通过改变式 (2) 中 $\gamma$ 的取值、或从其他类别选取不同的附加图像 $x'$，在一组关于输入 $x$ 的掺混图像 $\{\tilde{x}\}$ 上计算平均梯度：

$$
\bar{g}_{t+1} = \frac{1}{m_1 \cdot m_2} \sum_{x' \in X'} \sum_{i=0}^{m_1-1} \nabla_{x^{\text{adv}}_t} J\big(\gamma_i \cdot (x^{\text{adv}}_t + \eta \cdot x'),\, y;\, \theta\big),
\tag{3}
$$

其中 $m_1$ 是对每个 $x'$ 生成的掺混图像数，$X'$ 表示从其他类别随机采样的 $m_2$ 张图像集合。注意当 $\eta = 0$ 时，Admix 退化为 SIM [18]。所提出的 Admix 可以与任何基于梯度的攻击以及其他输入变换方法结合（SIM 除外）。我们把集成进 MI-FGSM 的 Admix 算法总结在算法 1 中（下文无歧义时简称 Admix）。

**![图 1：mixup 与 admix 在输入空间的机制示意](../../../../../wiki/adversarial-examples/input-transformation-based/papers/admix-enhancing-transferability-adversarial-attacks/assets/fig1-mixup-admix.png)**

**Figure 1.** mixup 与 admix 在输入空间中的机制示意。$x$ 表示输入图像，$x'$ 表示随机采样图像。$x_0$ 表示所有像素值均为 0 的原点，$\tilde{x}$ 是一种可能的变换图像。绿线与绿色三角形分别表示 mixup 与 admix 所有可能的变换图像。

> 译注：图中绿色三角形（admix）覆盖的区域大于绿线（mixup 的线性插值线段），对应 §3.3 第三点"admix 没有线性插值约束、变换图像更多样"。

### 算法 1：Admix 攻击算法

**输入：** 带损失函数 $J$ 的分类器 $f$，以及带真实标签 $y$ 的干净样本 $x$。
**输入：** 最大扰动 $\epsilon$、迭代次数 $T$ 与衰减因子 $\mu$。
**输入：** 掺混副本数 $m_1$、采样图像数 $m_2$，以及采样图像强度 $\eta$。
**输出：** 对抗样本 $x^{\text{adv}} \in B_\epsilon(x)$。

1. $\alpha = \epsilon/T$；$g_0 = 0$；$\bar{g}_0 = 0$；$x^{\text{adv}}_0 = x$
2. **for** $t = 0 \to T-1$ **do:**
3.  &nbsp;&nbsp;从另一类别随机采样一组 $m_2$ 张图像构成集合 $X'$
4.  &nbsp;&nbsp;按式 (3) 计算平均梯度 $\bar{g}_{t+1}$
5.  &nbsp;&nbsp;更新增强动量：$g_{t+1} = \mu \cdot g_t + \dfrac{\bar{g}_{t+1}}{\|\bar{g}_{t+1}\|_1}$
6.  &nbsp;&nbsp;按梯度符号更新：$x^{\text{adv}}_{t+1} = x^{\text{adv}}_t + \alpha \cdot \text{sign}(g_{t+1})$
7. **end for**
8. **return** $x^{\text{adv}} = x^{\text{adv}}_T$

## 3.3. Admix 与 mixup 的区别

对 admix 与 mixup [41] 这两个操作，它们都由一对图像 $x$ 与 $x'$ 生成一张混合图像。此处总结两者区别如下：

- mixup 的目标是提高所训练 DNN 的泛化能力，而 admix 旨在生成迁移性更强的对抗样本。
- mixup 平等对待 $x$ 与 $x'$，并且混合二者的标签；相比之下，admix 把 $x$ 视为主成分，只掺入一小部分 $x'$，同时保持 $x$ 的标签不变。
- 如 Figure 1 所示，mixup 在 $x$ 与 $x'$ 之间做线性插值，而 admix 没有这种约束，从而得到更加多样的变换图像。
