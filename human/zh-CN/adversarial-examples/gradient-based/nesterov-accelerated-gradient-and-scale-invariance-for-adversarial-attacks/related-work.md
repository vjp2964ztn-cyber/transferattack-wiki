# 2. 预备知识

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=2)

## 2.1 记号

令 $x$ 为正常图像，$y^{\mathrm{true}}$ 为对应的真实标签，$J(x,y^{\mathrm{true}})$ 为分类器的损失函数，例如交叉熵损失。令 $x^{\mathrm{adv}}$ 表示图像 $x$ 的对抗样本。无目标攻击的目标是在扰动的 $\ell_p$ 范数受限的条件下，寻找使损失 $J(x^{\mathrm{adv}},y^{\mathrm{true}})$ 最大的对抗样本 $x^{\mathrm{adv}}$。与以往工作一致，本文取 $p=\infty$ 来衡量 $x^{\mathrm{adv}}$ 与 $x$ 之间的差异，即 $\lVert x^{\mathrm{adv}}-x\rVert_\infty\leq\epsilon$，其中 $\epsilon$ 为对抗扰动的幅度。

## 2.2 攻击方法

已有多种生成对抗样本的方法，下面简要介绍。

**快速梯度符号法（FGSM）。** FGSM（Goodfellow et al., 2014）使用单步更新最大化损失 $J(x^{\mathrm{adv}},y^{\mathrm{true}})$，从而生成对抗样本 $x^{\mathrm{adv}}$。

$$
x^{\mathrm{adv}}=x+\epsilon\cdot\operatorname{sign}(\nabla_x J(x,y^{\mathrm{true}})).
\tag{1}
$$

符号函数 $\operatorname{sign}(\cdot)$ 将扰动限制在 $L_\infty$ 范数界内。

**迭代快速梯度符号法（I-FGSM）。** Kurakin et al.（2016）使用较小的步长 $\alpha$ 反复应用 FGSM，将其扩展为迭代版本。

$$
x_0=x,\qquad
x_{t+1}^{\mathrm{adv}}=\operatorname{Clip}_x^\epsilon
\{x_t^{\mathrm{adv}}+\alpha\cdot\operatorname{sign}(\nabla_x J(x_t^{\mathrm{adv}},y^{\mathrm{true}}))\}.
\tag{2}
$$

$\operatorname{Clip}_x^\epsilon(\cdot)$ 将生成的对抗样本限制在以 $x$ 为中心、半径为 $\epsilon$ 的范数球内。

**投影梯度下降（PGD）。** PGD 攻击（Madry et al., 2018）是 FGSM 的一种较强迭代变体。它在允许的范数球内随机初始化，再运行若干次 I-FGSM 迭代生成对抗样本。

**动量迭代快速梯度符号法（MI-FGSM）。** Dong et al.（2018）将动量融入迭代攻击，提高了对抗样本的迁移性。更新过程如下。

$$
\begin{aligned}
g_{t+1}&=\mu\cdot g_t+
\frac{\nabla_x J(x_t^{\mathrm{adv}},y^{\mathrm{true}})}
{\lVert\nabla_x J(x_t^{\mathrm{adv}},y^{\mathrm{true}})\rVert_1},\\
x_{t+1}^{\mathrm{adv}}&=\operatorname{Clip}_x^\epsilon
\{x_t^{\mathrm{adv}}+\alpha\cdot\operatorname{sign}(g_{t+1})\}.
\end{aligned}
\tag{3}
$$

其中 $g_t$ 是第 $t$ 次迭代的累计梯度，$\mu$ 是 $g_t$ 的衰减因子。

**输入多样化方法（DIM）。** Xie et al.（2019）在每次迭代中基于输入图像的多种变换优化对抗扰动，包括随机调整尺寸和随机填充。DIM 可以与其他梯度攻击结合，以进一步提升对抗样本的迁移性。

**平移不变方法（TIM）。** Dong et al.（2019）使用一组经平移的图像优化对抗扰动，并提出一种高效的梯度计算方法，用一个核矩阵对未平移图像的梯度进行卷积。TIM 也能与其他梯度攻击结合。TIM 与 DIM 结合所得的 TI-DIM 是当时最强的黑盒攻击方法。

**Carlini 与 Wagner 攻击（C&W）。** C&W 攻击（Carlini & Wagner, 2017）通过求解以下优化问题，直接优化正常样本与对抗样本间的距离。

$$
\underset{x^{\mathrm{adv}}}{\arg\min}\,
\lVert x^{\mathrm{adv}}-x\rVert_p-c\cdot J(x^{\mathrm{adv}},y^{\mathrm{true}}).
\tag{4}
$$

C&W 能在白盒设定下找到扰动很小的对抗样本，在黑盒设定下迁移性较弱。

## 2.3 防御方法

针对对抗样本的防御方法可分为以下两类。

**对抗训练。** 对抗训练（Goodfellow et al., 2014；Szegedy et al., 2014；Zhai et al., 2019；Song et al., 2020）是一种常用且有前景的防御方法，通过在训练过程中加入对抗样本来扩充训练数据。Madry et al.（2018）利用 PGD 攻击生成对抗样本，提出了一种有效的对抗训练方法。这一方法难以扩展至大规模数据集（Kurakin et al., 2017）。Tramr et al.（2018）提出集成对抗训练，将来自多个模型的迁移扰动加入训练数据，进一步提高抵御黑盒攻击的鲁棒性。对抗训练仍是当时抵御对抗攻击最有效的方法之一。

**输入修改。** 这类防御通过修改输入数据来减轻对抗扰动的影响。Guo et al.（2018）发现，多种图像变换有可能在保留图像视觉信息的同时去除对抗扰动。Xie et al.（2018）通过随机变换减轻对抗扰动的影响。Liao et al.（2018）提出高层表征引导的去噪器以净化对抗样本。Liu et al.（2019）提出基于 JPEG 的防御性压缩框架，在保持正常数据分类准确率的同时修正对抗样本。Jia et al.（2019）使用端到端图像压缩模型防御对抗样本。这些方法在实践中有良好的表现，模型是否真正对对抗扰动具有鲁棒性仍无法由此判定。Cohen et al.（2019）使用随机平滑，得到一个具有可认证对抗鲁棒性的 ImageNet 分类器。
