# 附录

[中文目录](index.md) · [原始 PDF 第 10 页](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=10)

## 命题 1 的证明

本节将证明非单调路径会降低攻击性能。为更直观，我们使用 BIM 作为攻击，并考虑迭代过程中过拟合发生之前的场景。

**证明。** 考虑代理模型 $f$、插值系数 $\alpha$、第 $t$ 次迭代的对抗样本 $x_t$ 以及基线 $b$。根据定义 1，非单调路径的特征是

$$
\operatorname{sign}\!\left(\frac{\partial f(x_t+\alpha\cdot(x_t-b))}{\partial x_t}\right) \ne
\operatorname{sign}\!\left((x_t-b)\cdot\frac{\partial f(x_t+\alpha\cdot(x_t-b))}{\partial x_t}\right), \tag{8}
$$

即梯度与「梯度同路径逐元素相乘」的结果在元素符号上不一致。

考虑只有单个像素的图像这一特例：第 $t$ 次迭代的更新方向为 $\operatorname{sign}((x_t-b)\cdot\frac{\partial f(x_t+\alpha\cdot(x_t-b))}{\partial x_t})$。由于梯度符号 $\operatorname{sign}(\frac{\partial f(x_t+\alpha\cdot(x_t-b))}{\partial x_t})$ 代表损失增大的方向，符号完全相反的更新方向 $\operatorname{sign}((x_t-b)\cdot\frac{\partial f(x_t+\alpha\cdot(x_t-b))}{\partial x_t})$ 将导致损失下降，进而降低攻击性能。在一般情形下，虽然并非所有元素的符号都相反，这些相反的部分也会阻碍损失上升，其程度取决于符号相反的元素数量。

## 与 PAM 和 NAA 的比较

需要先说明：PAM（Zhang et al. 2023）并不是基于 IG 的攻击，因为它的「路径」取值并不参与迭代过程中梯度的数值计算。NAA（Zhang et al. 2022）的主要差别则在于 IG 的用法：NAA 用 IG 计算特征权重，而我们的方法把 IG 直接嵌入迭代过程。此外，NAA 需要选择特定特征层，其原始实现只关注 Inception 与 ResNet 架构；相比之下，我们的方法与模型无关，可应用于各种 CNN 与 ViT。

我们给出本方法与 PAM、NAA 等相关概念方法的详细比较。结果（表 7）显示，本方法在不同模型架构与防御机制上均更优。例如，MuMoDIG 在 CNN 上比 PAM 高 16.0 个百分点，在 ViT 上高 25.5 个百分点；面对对抗训练（AT）与神经表示净化器（NRP），也比 PAM 分别高 5.2 与 4.1 个百分点。这些发现凸显了 MuMoDIG 的鲁棒性与有效性，使其成为在多种场景下生成可迁移对抗样本的更优选择。

**表 7：与 PAM、NAA 的比较。所有实验均以 RN-18 为代理模型，以保证方法间公平比较。**

| Attack | CNNs | ViTs | AT | NRP |
|---|---|---|---|---|
| PAM | 76.5 | 36.8 | 46.7 | 56.6 |
| NAA | 73.2 | 39.5 | 46.1 | 41.4 |
| MuMoDIG | 92.5 | 62.3 | 51.9 | 60.7 |
