# 2 相关工作

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/gradient-based/papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf#page=2)

本节从梯度优化与输入变换两个角度介绍若干主流攻击算法，并简要概览相关的高级防御方法。

## 2.1 梯度优化攻击

**快速梯度符号法（FGSM）**（Goodfellow 等，2015）。FGSM 只做一步，以最大化损失函数为目标生成对抗样本：

$$x_{adv} = x_{clean} + \epsilon \cdot \mathrm{sign}(\nabla_x J(x_{clean}, y))$$

其中 $\mathrm{sign}(\cdot)$ 为符号函数。

**迭代快速梯度符号法（I-FGSM）**（Kurakin 等，2018）。与 FGSM 相比，I-FGSM 把一次迭代拆成多个小步：

$$x_{adv}^{t+1} = x_{adv}^{t} + \alpha \cdot \mathrm{sign}(\nabla_x J(x_{adv}^{t}, y))$$

其中 $\alpha = \epsilon / T$ 是每步攻击的步长，$T$ 是攻击步数。

**动量迭代快速梯度符号法（MI-FGSM）**（Dong 等，2017）。与白盒攻击相比，MI-FGSM 把动量知识整合进攻击，帮助攻击方向跳出局部最优：

$$g_{t+1} = \mu \cdot g_t + \frac{\nabla_x J(x_{adv}^{t}, y)}{\|\nabla_x J(x_{adv}^{t}, y)\|_1}, \qquad x_{adv}^{t+1} = x_{adv}^{t} + \alpha \cdot \mathrm{sign}(g_{t+1}) \tag{1}$$

其中 $\mu$ 是衰减因子，$g_0 = 0$。

![图 2：步长对照与对抗样本](../../../../../wiki/adversarial-examples/gradient-based/papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/assets/fig2-step-size.png)

**图 2.** (a) 不同步长下迁移攻击的效果；`scale_2` 与 `scale_10` 分别表示把步长放大 2 倍与 10 倍后的攻击结果。(b) 不同攻击方法生成的对抗样本，全部针对 Inc-v3 生成。（译注：v3 图 2 在第 3 页，裁切图同时含 (a) 曲线与 (b) 鸟图；图中「Ours」曲线的实验设置原文未交代。）

![图 3：攻击过程示意](../../../../../wiki/adversarial-examples/gradient-based/papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/assets/fig3-attack-visualization.png)

**图 3.** 攻击过程可视化。CT（Lin 等，2020）表示三种变换方法的组合：DIM（Xie 等，2019）、TIM（Dong 等，2019）与 SIM（Lin 等，2020）。$x$ 是原始数据点，$x_{CT}$ 是原始 CT-FGSM 得到的对抗样本，$x_{pre}$ 与 $x_{GI-CT}$ 表示预攻击与正式攻击的整体过程。（译注：这是原理图，无坐标轴与数值。v3 另归档了该图的底图与各鸟图组件位图。）

![图 2a 曲线组件](../../../../../wiki/adversarial-examples/gradient-based/papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/assets/page-03-image-01.png)

![图 2b 鸟图样本 1](../../../../../wiki/adversarial-examples/gradient-based/papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/assets/page-03-image-02.png)

![图 2b 鸟图样本 2](../../../../../wiki/adversarial-examples/gradient-based/papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/assets/page-03-image-03.png)

![图 2b 鸟图样本 3](../../../../../wiki/adversarial-examples/gradient-based/papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/assets/page-03-image-04.png)

![图 2b 鸟图样本 4](../../../../../wiki/adversarial-examples/gradient-based/papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/assets/page-03-image-05.png)

![图 2b 鸟图样本 5](../../../../../wiki/adversarial-examples/gradient-based/papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/assets/page-03-image-06.png)

![图 3 损失地形底图](../../../../../wiki/adversarial-examples/gradient-based/papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/assets/page-03-image-07.png)

**Nesterov 迭代快速梯度符号法（NI-FGSM）**（Lin 等，2020）。NI-FGSM 用 Nesterov 加速梯度（Nesterov，1983）的前瞻点 $x_{adv}^{t} + \alpha\mu g_t$ 替换式 (1) 中的 $x_{adv}^{t}$：

$$g_{t+1} = \mu \cdot g_t + \frac{\nabla_x J(x_{adv}^{t} + \alpha\mu g_t, y)}{\|\nabla_x J(x_{adv}^{t} + \alpha\mu g_t, y)\|_1}, \qquad x_{adv}^{t+1} = x_{adv}^{t} + \alpha \cdot \mathrm{sign}(g_{t+1}) \tag{2}$$

这一前瞻过程让攻击能进一步远离局部最优，从而获得更好的攻击性能。

**方差调整方法（VT）**（Wang 与 He，2021）。VT 在每次迭代中于数据点域内做梯度采样，借助方差知识调整梯度方向，形成更准确、更有效的攻击方向。（译注：原文 §2.1 小标题把 Varience 拼错，此处按正文统一译为 Variance Tuning。）

以往的优化方法主要关注如何找到更优的攻击方向，而我们是首次从梯度一致性视角做理论与实验分析，并识别出梯度消除问题。为解决该问题，我们提出全局动量初始化来寻找更有效的攻击方向。我们希望所提方法能弥补多数现有基于梯度的攻击方法的不足，为迁移攻击提供新的优化视角。

## 2.2 输入变换攻击

**多样性输入法（DIM）**（Xie 等，2019）。DIM 以一定概率用随机缩放与填充做数据增广，以缓解对抗攻击中的过拟合，为提升迁移性提供了有价值的思路。

**平移不变方法（TIM）**（Dong 等，2019）。TIM 对梯度知识施加高斯核 $W$ 的卷积变换，显著提升攻击性能，尤其针对对抗训练模型：

$$x_{adv}^{t+1} = x_{adv}^{t} + \alpha \cdot \mathrm{sign}\left(W \cdot \nabla_x J(D(x_{adv}^{t}), y)\right)$$

**尺度不变方法（SIM）**（Lin 等，2020）。SIM 利用图像的尺度不变性融合缩放图像的梯度知识以提升迁移性。缩放后的新优化目标为：

$$\arg\max_{x_{adv}} \frac{1}{n}\sum_{i=0}^{n} J(S_i(x_{adv}), y)$$

其中缩放因子 $S_i(x) = x / 2^i$，$n$ 是尺度数量。（译注：PDF 文本层把分数线丢失，抽作 `$x\,2^i$`；此处按 SIM 的标准定义补回分数线。）

Lin 等人（2020）提出把 DIM、TIM、SIM 组合起来的复合变换（Composite Transformation，CT），它是最强的输入变换方法之一。我们提出的全局动量初始化可以很容易地与所有输入变换方法结合。

## 2.3 高级对抗防御

为抑制对抗样本对神经网络的攻击性，已有大量防御方法被提出。对抗防御的主流分为**对抗训练**与**对抗样本预处理**两类。对抗训练方法（Goodfellow 等，2015；Kurakin、Goodfellow 与 Bengio，2017；Madry 等，2018）用对抗样本增强训练数据，从而细化模型决策边界、提升对抗鲁棒性。对抗样本预处理方法则侧重通过某些数据增广手段尽可能净化对抗样本中的扰动（Cohen、Rosenfeld 与 Kolter，2019；Guo、Rana、Cissé 与 van der Maaten，2018），例如压缩或平滑。
