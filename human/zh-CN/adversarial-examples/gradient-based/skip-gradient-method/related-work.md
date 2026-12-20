# 2. 相关工作

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/gradient-based/papers/skip-gradient-method/paper.pdf#page=3)

现有对抗攻击可分为两类：1）白盒攻击，2）黑盒攻击。在白盒设定下，攻击者完全访问目标模型的参数；而在黑盒设定下，目标模型对攻击者保密。

## 2.1 白盒攻击

给定一个干净样本 x、类别标签 y 和目标 DNN 模型 f，攻击者的目标是找到一个对抗样本 x_adv，诱使网络做出错误预测（例如 f(x_adv) ≠ y），同时仍保持在以 x 为中心的 ε 球内（例如 ‖x_adv − x‖∞ ≤ ε）。

**快速梯度符号法（FGSM）**（Goodfellow et al., 2014）。FGSM 沿梯度方向对干净样本 x 扰动一步，幅度为 ε：

$$x_{adv} = x + \epsilon \cdot \mathrm{sign}(\nabla_x \mathcal{L}(f(x), y)). \tag{1}$$

**基本迭代法（BIM）**（Kurakin et al., 2016）是 FGSM 的迭代版本，以步长 ε/T 扰动 T 步。

**投影梯度下降（PGD）**（Madry et al., 2018）。PGD 以较小的步长对正常样本 x 扰动 T 步。每步扰动后，若对抗样本超出 ε 球，PGD 会把它投影回 x 的 ε 球：

$$x_{adv}^{t+1} = \Pi_\epsilon\big(x_{adv}^t + \alpha \cdot \mathrm{sign}(\nabla_x \mathcal{L}(f(x_{adv}^t), y))\big), \tag{2}$$

其中 Π_ε(·) 是投影操作。与 BIM 不同，PGD 允许步长 α > ε/T。

还有其他类型的白盒攻击，包括基于稀疏性的方法，如基于雅可比矩阵的显著性图攻击（JSMA）（Papernot et al., 2016）、稀疏攻击（Modas et al., 2019）、单像素攻击（Su et al., 2019），以及基于优化的方法，如 Carlini 和 Wagner（CW）（Carlini & Wagner, 2017）与弹性网（EAD）（Chen et al., 2018）。

## 2.2 黑盒攻击

黑盒攻击可以通过攻击代理模型来生成，也可以结合对目标模型的查询使用梯度估计方法。梯度估计方法用黑盒优化方法估计目标模型的梯度，例如有限差分（FD）（Chen et al., 2017; Bhagoji et al., 2018）或自然进化策略（NES）（Ilyas et al., 2018; Jiang et al., 2019）。这些方法都需要对目标模型进行大量查询，不仅降低效率，还可能暴露攻击。另一种做法是先在代理模型上构造黑盒对抗样本，再用它攻击目标模型。虽然白盒方法可以直接用在代理模型上，但它们在黑盒设定下效果远为逊色（Dong et al., 2018; Xie et al., 2019）。已有若干迁移技术被提出来提升黑盒攻击的迁移性。

**动量迭代增强（MI）**（Dong et al., 2018）。MI 在梯度中引入动量项以提升迁移性：

$$x_{adv}^{t+1} = \Pi_\epsilon\big(x_{adv}^t + \alpha \cdot \mathrm{sign}(g_{t+1})\big), \quad g_{t+1} = \mu \cdot g_t + \frac{\nabla_x \mathcal{L}(f(x_{adv}^t), y)}{\|\nabla_x \mathcal{L}(f(x_{adv}^t), y)\|_1}, \tag{3}$$

其中 g_t 是第 t 步的对抗梯度，α = ε/T 是总共 T 步的步长，μ 是衰减因子，‖·‖₁ 是 L1 范数。

**多样输入（DI）**（Xie et al., 2019）。DI 提出用对随机变换后输入样本求得的梯度来构造对抗样本：

$$x_{adv}^{t+1} = \Pi_\epsilon\big(x_{adv}^t + \alpha \cdot \mathrm{sign}(\nabla_x \mathcal{L}(f(H(x_{adv}^t; p)), y))\big), \tag{4}$$

其中 H(x_adv^t; p) 是在给定概率 p 下对 x_adv^t 的随机变换函数。

**平移不变（TI）**（Dong et al., 2019）。TI 旨在通过对对抗样本的处理，使其对代理模型的判别区域不那么敏感，从而规避经鲁棒训练 DNN。更具体地说，TI 对原始输入的一组平移版本计算梯度：

$$x_{adv}^{t+1} = \Pi_\epsilon\big(x_{adv}^t + \alpha \cdot \mathrm{sign}(W \ast \nabla_x \mathcal{L}(f(x_{adv}^t), y))\big), \tag{5}$$

其中 W 是预定义的核（例如均匀、线性或高斯）矩阵，尺寸为 (2k+1)×(2k+1)（k 为最大平移像素数）。该核卷积等价于对 (2k+1)² 个平移输入样本的梯度做加权求和。

此外，还有其他研究关注中间特征表示。例如，激活攻击（Activation Attack）（Inkawhich et al., 2019）把给定图像在指定层的激活推向目标图像的该层激活，以产生高迁移性的定向样本。中间层攻击（Intermediate Level Attack）（Huang et al., 2019）试图通过增大对抗样本在源模型某一预设层上的扰动，来微调既有对抗样本以获得更大的黑盒迁移性。

尽管上述迁移技术有效，它们（包括白盒方法）要么 1）把网络（无论代理模型还是目标模型）当作单一组件，要么 2）只使用网络的中间层输出。换句话说，它们都没有直接考虑不同 DNN 架构特征的影响。下文我们将探讨跳连这一架构性质与对抗样本迁移性的关系。
