# 2 相关工作

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/gradient-based/papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/paper.pdf#page=3)

## 2.1 面向 CNN 的基于迁移的攻击

对抗样本及其迁移性最早是在 CNN 上被识别的 [24]。此后出现了多种策略来提升其迁移性，可归为以下几类。

（i）**基于优化的方法**关注找出能优化迁移性的梯度方向。例如动量迭代方法（Momentum Iterative Method，MIM）[4] 引入动量项以稳定更新，而 [20,33] 则瞄准损失一致偏低的区域来生成对抗样本。

（ii）**基于注意力的方法**修改注意力图中的关键特征，利用不同网络之间的相似性。注意力引导迁移攻击（Attention-guided Transfer Attack，ATA）[35] 从目标函数的梯度中导出注意力图，寻求使其注意力图与良性样本的注意力图差异最大的对抗样本。相关工作包括注意力攻击（Attack on Attention，AoA）[3] 与激活攻击（Activation Attack，AA）[12]。

（iii）**输入变换方法**通过对邻近多个数据点的梯度取平均来平滑梯度。代表性工作是输入多样性方法（Diverse Inputs Method，DIM）[36] 与平移不变攻击（Translation-invariant Attack，TIM）[6]。

（iv）**集成方法**使用多个代理模型的集成，其假设是：如果一个对抗样本能攻击多个模型，它很可能也能迁移到其他模型。[8,34] 等方法通过微调预训练的代理模型来提升迁移性。

## 2.2 面向 ViT 的基于迁移的攻击

与 CNN 相比，在视觉 Transformer（ViT）之间迁移对抗样本的探索更少。近期工作 [19] 把一个 ViT 拆解成网络集成，以找出多条判别通路，并在每个 block 上利用类别相关信息。[30] 提出一个为 ViT 量身定制的双重攻击框架 PNA 与 PatchOut，显著提升了迁移性。[39] 提出自注意力图块重构（Self-Attention Patches Restructure，SAPR），它重构嵌入的图块以建立多样连接并保留感兴趣区域。[38] 提出的 token 梯度正则化（Token Gradient Regularization，TGR）方法降低了 ViT 内部 block 的梯度方差。[29] 引入面向架构的可迁移攻击（Architecture-oriented Transferable Attacking，ATA）框架，通过激活不确定的注意力并扰动敏感的嵌入来生成可迁移的对抗样本。此外，动量积分梯度（Momentum Integrated Gradients，MIG）攻击 [18] 展示了跨不同架构的迁移性提升，超过了已有方法。

**译注**：本节两处缩写重名：§2.1 的 ATA 指 Attention-guided Transfer Attack [35]，§2.2 的 ATA 指 Architecture-oriented Transferable Attacking [29]，是两个不同方法，原文未作区分。另外 §2.1 把 MIM [4] 与 §2.2 的 [5] 分列，而参考文献 4 与 5 是同一篇 Boosting Adversarial Attacks with Momentum 的重复条目。
