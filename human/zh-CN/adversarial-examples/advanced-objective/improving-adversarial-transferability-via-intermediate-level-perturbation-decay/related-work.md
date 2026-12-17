# 2. 背景与相关工作

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=2)

对抗样本可以在白盒和黑盒设定下生成。

**白盒攻击。** 在白盒设定中，受害模型的架构与参数对攻击者已知，因此可以直接利用受害模型的梯度生成对抗样本。给定一个训练用于分类的受害模型 $f: \mathbb{R}^n \to \mathbb{R}^c$，生成对抗样本的典型方式是在约束扰动 $\Delta x$ 的 $\ell_p$ 范数不超过 $\epsilon$ 的同时，最大化 $f$ 在 $x+\Delta x$ 上的预测损失 $L(f(x+\Delta x), y)$，即 $\max_{\|\Delta x\|_p \le \epsilon} L(f(x+\Delta x), y)$，其中 $\epsilon$ 是扰动预算，$y$ 是真实标签。FGSM [14] 通过单步梯度得到扰动 $\Delta x = \epsilon \cdot \mathrm{sign}(\nabla_x L(f(x), y))$（$\ell_\infty$ 设定）。如无特别说明，为简洁起见将 $L(f(\cdot), \cdot)$ 记为 $L_f(\cdot,\cdot)$。为实施更强的攻击，还提出了迭代方法，例如 I-FGSM [25] 与 PGD [32]，在第 $j$ 次迭代更新扰动：

$$
\Delta x_j = \mathrm{Clip}_\epsilon^{\Delta x}\left(\Delta x_{j-1} + \eta \cdot \mathrm{sign}(\nabla_x L_f(x+\Delta x_{j-1}, y))\right), \tag{1}
$$

其中 $\eta$ 是更新步长，$\mathrm{Clip}_\epsilon^{\Delta x}$ 操作保证扰动范数不超过 $\epsilon$。

**黑盒攻击。** 由于缺乏受害模型的信息，黑盒设定下的攻击比白盒设定困难得多。一般而言，在黑盒设定中既无法访问受害模型的架构，也无法访问其参数，攻击者只能获得预测置信度，甚至只有预测标签。在此情形下，为生成对抗样本发展出了两条路线，即基于查询的方法与基于迁移的方法。基于查询的方法主张沿有希望的方向搜索 [4, 5, 49, 48]，或通过零阶优化估计受害模型的梯度 [6, 22, 23, 41]；基于迁移的方法则训练替代模型来生成对抗样本，并且可以无需查询。

**对抗迁移性。** 作为基于迁移攻击的核心，对抗样本从替代模型迁移到未知受害模型的能力近年来得到广泛研究，并提出了多种增强迁移性的方法。与我们工作相关的是，一些先前工作也通过修改替代模型上的梯度计算来提升迁移性。例如，Guo 等人 [15] 主张在反向传播时去掉非线性激活，尤其是深度网络的后层；Wu 等人 [45] 建议尽可能沿跳跃连接取梯度。特别地，中间层表示在一些先前工作 [20, 26, 16, 43, 52] 中得到了特别关注。
