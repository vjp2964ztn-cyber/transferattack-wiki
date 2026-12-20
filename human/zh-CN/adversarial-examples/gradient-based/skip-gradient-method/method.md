# 3. 提出的跳梯度攻击

[中文目录](index.md) · [原始 PDF 第 4 页](../../../../../wiki/adversarial-examples/gradient-based/papers/skip-gradient-method/paper.pdf#page=4)

本节先介绍跳连与残差模块的梯度分解，然后提出跳梯度方法（SGM），最后通过一个案例研究展示跳连的对抗迁移性。

## 3.1 带跳连的梯度分解

在类 ResNet 神经网络中，跳连用恒等映射绕过残差层，让数据能从浅层直接流到后续深层。因此，我们可以把网络分解成若干条不同长度的路径集合（Veit et al., 2016）。我们把一条跳连同其关联的残差模块称为网络的一个构建块（残差块）。考虑残差网络中从输入 z₀ 到输出 z₃ 的三个连续构建块（例如 z_{i+1} = z_i + f_{i+1}(z_i)），输出 z₃ 可展开为：

$$
\begin{aligned}
z_3 &= z_2 + f_3(z_2) = [z_1 + f_2(z_1)] + f_3(z_1 + f_2(z_1)) \\
&= [z_0 + f_1(z_0) + f_2(z_0 + f_1(z_0))] + f_3\big((z_0 + f_1(z_0)) + f_2(z_0 + f_1(z_0))\big).
\end{aligned} \tag{6}
$$

根据微积分链式法则，损失函数 𝓁 对输入 z₀ 的梯度可分解为：

$$
\frac{\partial \mathcal{L}}{\partial z_0} = \frac{\partial \mathcal{L}}{\partial z_3}\frac{\partial z_3}{\partial z_2}\frac{\partial z_2}{\partial z_1}\frac{\partial z_1}{\partial z_0} = \frac{\partial \mathcal{L}}{\partial z_3}\Big(1 + \frac{\partial f_3}{\partial z_2}\Big)\Big(1 + \frac{\partial f_2}{\partial z_1}\Big)\Big(1 + \frac{\partial f_1}{\partial z_0}\Big). \tag{7}
$$

把这个玩具例子推广到有 L 个残差块的网络，梯度可从第 L 个残差块分解到第 (l+1) 个（0 ≤ l < L）：

$$
\frac{\partial \mathcal{L}}{\partial x} = \frac{\partial \mathcal{L}}{\partial z_L} \prod_{i=l}^{L-1}\Big(\frac{\partial f_{i+1}}{\partial z_i} + 1\Big)\frac{\partial z_l}{\partial x}. \tag{8}
$$

图 1 所示的例子，就是上述分解在一个 ResNet-18 最后 3 个构建块（l = L−3）上的情形。

## 3.2 跳梯度方法（SGM）

为了使用更多来自跳连的梯度，我们在分解式中引入一个衰减参数，以减少来自残差模块的梯度。沿式（8）的分解，「跳过」的梯度（skipped gradient）为：

$$
\nabla_x \mathcal{L} = \frac{\partial \mathcal{L}}{\partial z_L} \prod_{i=0}^{L-1}\Big(\gamma\frac{\partial f_{i+1}}{\partial z_i} + 1\Big)\frac{\partial z_0}{\partial x}, \tag{9}
$$

其中 z₀ = x 是网络的输入，γ ∈ (0, 1] 是衰减参数。相应地，给定干净样本 x 和 DNN 模型 f，对抗样本可迭代构造为：

$$
x_{adv}^{t+1} = \Pi_\epsilon\Big(x_{adv}^t + \alpha \cdot \mathrm{sign}\Big(\frac{\partial \mathcal{L}}{\partial z_L} \prod_{i=0}^{L-1}\Big(\gamma\frac{\partial f_{i+1}}{\partial z_i} + 1\Big)\frac{\partial z_0}{\partial x}\Big)\Big). \tag{10}
$$

SGM 是通用技术，可轻松实现在任何具有跳连的神经网络上。在反向传播过程中，SGM 只需在梯度经过残差模块时乘以衰减参数。因此，SGM 不需要任何额外计算开销，即使在 DenseNet 这样稠密连接的网络上也能高效工作。残差梯度的削减沿反向传播路径累积，也就是说，越靠低层的残差梯度被削减的次数越多于高层。这是因为，相比高层特征，低层特征已经被跳连很好地保留下来（见式（6）的特征分解）。

**表 1.** 由 PGD 及其「跳梯度」（SGM）版本在不同源模型上构造、针对 Inception V3 目标模型的黑盒（非定向）攻击成功率（%±5 次随机运行的标准差）。最佳结果加粗。

| 源模型 | RN18 | RN34 | RN50 | RN101 | RN152 | DN121 | DN169 | DN201 |
|---|---|---|---|---|---|---|---|---|
| PGD | 23.23±0.69 | 24.38±0.41 | 22.80±0.55 | 22.98±0.83 | 26.56±0.75 | 30.71±0.60 | 30.90±0.31 | 36.01±0.59 |
| SGM | 28.92±0.45 | 43.43±0.32 | 36.71±0.55 | 38.38±0.53 | 44.84±0.14 | 57.38±0.14 | 60.45±0.42 | 65.48±0.23 |

## 3.3 跳连的对抗迁移性：一个案例研究

为展示跳连的对抗迁移性，我们对 10 步 PGD 及其对应的 SGM 版本做了一项案例研究，考察操纵或不操纵跳连时构造的黑盒攻击的成功率。黑盒攻击在 8 个不同的源（代理）模型上生成——ResNet(RN)-18/34/50/101/152 与 DenseNet(DN)-121/169/201——然后用于攻击 Inception V3 目标模型。所有模型都在 ImageNet 训练集上训练。我们随机选取 5000 张能被所有源模型正确分类的 ImageNet 验证图像，在最大 L∞ 扰动 ε=16 下构造非定向攻击，这是典型的黑盒设定（Dong et al., 2018; Xie et al., 2019; Dong et al., 2019）。PGD 的步长设为 α=2，SGM 的衰减参数设为 γ=0.5。

我们用不同随机种子运行攻击 5 次，并在表 1 中报告不同方法的成功率（迁移性）。可以看到，当用 SGM 操纵跳连时，PGD 的迁移性在所有源模型上都得到大幅提升。除 RN18 外，所有源模型上的提升都超过 13%。不使用 SGM 时，针对 Inception-V3 目标模型的最佳迁移性是 PGD 在 DN201 上取得的 35.48%，而我们的 SGM 将其进一步提升到 65.38%（>29 点增益）。这不仅凸显了跳连在生成高迁移性攻击方面令人惊讶的性质，也表明了该性质的重要性——如此巨大的迁移性提升只需一个衰减因子。

> 译注：原文此处写 35.48%→65.38%，与上表 Table 1 中 DN201 列的 36.01%→65.48% 不一致，疑为正文笔误；译文照录两处，不代为更正。

这 8 个源模型可理解为来自 3 个 ResNet 家族：1）RN18/34 是带普通残差块的 ResNet；2）RN50/101/152 是带「瓶颈」残差块的 ResNet；3）DN121/169/201 是稠密连接的 ResNet。另一个重要观察是：在同一 ResNet 家族内，当网络中跳连更多时（例如 RN34 > RN18、RN152 > RN101 > RN50、DN201 > DN169 > DN121），或从 ResNet 到 DenseNet 时（例如 DN121/169/201 > RN18/34、DN121/169/201 > RN50/101/152），所构造的对抗样本变得更具迁移性，尤其是在用 SGM 操纵跳连时。这对许多最先进 DNN 背后的设计原则——用跳连和 1×1 卷积等技术「加深网络」——提出了质疑。
