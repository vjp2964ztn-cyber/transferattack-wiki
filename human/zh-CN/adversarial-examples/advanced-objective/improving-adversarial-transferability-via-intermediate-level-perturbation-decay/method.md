# 3. 特征空间中的扰动衰减

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/paper.pdf#page=2)

我们在第 3.1 节回顾一些作用于中间层表示的现有攻击，并指出其可能的局限；在第 3.2 节提出一种改进的新方法。

## 3.1 回顾中间层攻击

作为基于迁移的攻击，中间层攻击至少需要一个替代模型。给定模型输入 $x$，一个 $\alpha$ 层替代模型的输出可简写为 $f(x) = W_\alpha^T \phi_{\alpha-1}(W_{\alpha-1}^T \dots \phi_1(W_1^T x))$，其中 $i \in \{1,\dots,\alpha\}$，$\phi_i$ 是激活函数，$W_i \in \mathbb{R}^{n_{i-1}\times n_i}$ 参数化模型中的一层。假设输入为 $n$ 维、共有 $c$ 个预测类别，则 $n_0=n$、$n_\alpha=c$。现有中间层攻击将模型分解为一个 $\beta$ 层特征提取器 $h$ 与一个 $(\alpha-\beta)$ 层分类器 $g$，即对任意 $x$ 有 $f(x)=g(h(x))$。中间层攻击的一个动机是：不同模型可能共享 $h$ 中相同的底层表示，因此只需在 $h$ 的输出层上操作 [20, 26]。

中间层攻击的典型工作是 ILA [20]。它试图约束中间层扰动（即对抗样本与良性样本的中间层表示之差）具有较大范数并接近一个方向引导。ILA 中的方向引导取为：在给定扰动预算下，$h$ 的输出空间中能够达到的、导致 $f$ 预测损失最大的良性表示之差。由于所有白盒攻击都致力于达到最大预测损失，ILA 可以简单地用一个 $u$ 步基线攻击（例如 I-FGSM）来执行，并利用该基线攻击得到的中间层扰动作为方向引导。

设 $x+\Delta x^j$ 是基线攻击在第 $j$ 步得到的对抗输入，记 $z_h^{(j)}:=h(x+\Delta x^j)$ 为 $x+\Delta x^j$ 的中间层表示；再记 $v$ 为方向引导，则可写成 $v=(z_h^{(u)}-z_h^{(0)})$。ILA 最大化标量投影：

$$
\max_{\|\Delta x\|_p \le \epsilon} v^T\left(h(x+\Delta x)-h(x)\right), \tag{2}
$$

其中省略 $1/\|v\|_2$，因为这不影响最优解。在该学习目标下，若 $v$ 与 $h(x+\Delta x)-h(x)$ 成锐角，则向量投影的范数被最大化。由于中间层扰动的方向未被约束为与方向引导完全一致，实际得到的中间层扰动常常偏离方向引导。然而对抗扰动通常不够稳健 [1]，即使中间层扰动量值很大，这种方向偏差通常也会导致替代模型预测损失下降。

![图 1(a) 替代模型](../../../../../wiki/adversarial-examples/advanced-objective/papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/assets/page-03-image-01.png)

![图 1(b) 受害模型](../../../../../wiki/adversarial-examples/advanced-objective/papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/assets/page-03-image-02.png)

**图 1.** （a）替代模型与（b）受害模型的预测损失如何随在 $v$ 上的标量投影以及相对 $v$ 的方向偏差（即 $v$ 与 $h(x+\Delta x)-h(x)$ 的余弦相似度）变化。紫色框代表 ILA 取得的结果。

为了考察这种方向偏差的影响，我们做了一个快速实验。实验在 CIFAR-10 [24] 上进行，使用 VGG-19 [36] 作为替代模型，使用另一个具有与受害模型相同 $h$ 的 VGG-19 作为受害模型，以简化分析。ILA 的方向引导 $v$ 按先前工作 [26, 16, 27] 用 10 步 I-FGSM 获得。我们评估了具有各种中间层扰动的模型的交叉熵预测损失，以展示攻击性能如何受标量投影（到 $v$）和方向偏差（偏离 $v$）的影响。不出所料，如图 1 所示，当固定中间层扰动方向时，幅值更大的扰动在替代模型和受害模型上都会带来更显著的攻击性能。更引人注意的是，在中间层扰动的标量投影相近时，偏离方向引导越大，受害模型的预测损失越低，从而黑盒攻击性能越差。如图所示，ILA 扰动的方向仅略微偏离 $v$（余弦相似度约 0.90），但其攻击性能已经不如沿 $v$ 方向、幅值更小的中间层扰动。对 ILA 的后续工作（例如 [26, 16]）多致力于构造更强的方向引导，但偏差依然存在，同样的问题也持续存在。

## 3.2 我们的解决方案

由图 1，一个直接的改进思路是仅沿 $v$ 的方向最大化（中间层）扰动的幅值。然而，大多数现有中间层攻击由两个分离阶段组成：先寻找 $v$，再最大化扰动幅值；它们没有考虑在 $f$ 的输入空间扰动预算下，沿 $v$ 方向是否存在更大的中间层扰动。

为此，我们希望开发一种新方法，使中间层扰动同时处于对抗方向并具有较方向引导更大的范数（或幅值）。与先前方法一样，我们把一个方向视为对抗性的，是指沿该方向的引导本身喂给替代分类器 $g$ 时能产生较大的预测损失。幅值相对更大的中间层扰动可以简单地在中间层把方向引导放大 $\gamma$ 倍得到。然而，这样的中间层扰动在输入空间扰动预算 $\|\Delta x\|_p \le \epsilon$ 下未必可达。

鉴于上述考虑，我们转向该问题的「对偶」优化问题，选择最大化分类器 $g$ 在 $\gamma$ 倍「衰减」的中间层扰动（即 $(h(x+\Delta x)-h(x))/\gamma$，将其视为方向引导 $v$）上的预测损失。即：

$$
\max_{\|\Delta x\|_p \le \epsilon} L\left(g\left(h(x)+\frac{1}{\gamma}(h(x+\Delta x)-h(x))\right), y\right)
= \max_{\|\Delta x\|_p \le \epsilon} L\left(g\left(\frac{1}{\gamma}h(x+\Delta x)+\left(1-\frac{1}{\gamma}\right)h(x)\right), y\right). \tag{3}
$$

由于该方法看起来是从良性特征中衰减中间层扰动，我们称其为中间层扰动衰减（intermediate-level perturbation decay，ILPD）。显然，设置 $\gamma=1$ 意味着不修改扰动，此时方法等价于基线多步攻击；而 $\gamma>1$ 会得到所期望的衰减扰动。操作 $h(x+\Delta x)/\gamma + (\gamma-1)h(x)/\gamma$ 类似 mixup 增广 [51]，不同之处在于 $\gamma$ 没有随机性，且建议取相对较大的 $\gamma$，以鼓励更大的扰动幅值与更大的损失。

![图 2](../../../../../wiki/adversarial-examples/advanced-objective/papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/assets/page-04-image-01.png)

**图 2.** 对比 ILA 与我们的 ILPD 所达到的攻击性能与中间层扰动幅值。实心圆点的颜色越深表示 $\gamma$ 越大。

图 2 展示了 ILPD 与 ILA 的性能。实心圆点 ● 代表 ILPD 在 $1/\gamma \in \{1.0, 0.9, \dots, 0.1\}$ 下的可达性能，蓝色叉号 ✖ 代表 ILA 的性能。从纵轴可以看到，与 ILA 样本相比，ILPD 对抗样本能够使受害模型产生显著更大的预测损失（4.08 → 4.54），尽管其在特征空间中的扰动幅值更低。在考察的 $\gamma$ 范围内，ILPD 得到的扰动方向在对抗意义上是有效的。阴影区域展示了攻击性能如何随这些方向上的中间层扰动幅值变化。

值得注意的是，通常建议取较大的 $\gamma$，满足 $\gamma \ge 2$（即 $1/\gamma \le 0.5$）。ILPD 的构造使得到的中间层扰动总比被当作方向引导的 $(h(x+\Delta x)-h(x))/\gamma$ 大 $\gamma$ 倍。然而，由于 $g$ 在实践中是非线性的，$\gamma$ 倍放大的中间层扰动并不会真正带来 $\gamma$ 倍的 $g$ 预测损失。尤其当 $\gamma$ 极大时（例如 $\gamma \gg 10$，或等价地 $1/\gamma \ll 0.1$），所得损失更难保证。因此，第 5 节的主实验只采用 $0.1 \le 1/\gamma \le 0.5$。全面的消融研究见第 5.4 节。

# 4. 从梯度对齐视角分析

跨模型的输入梯度多样性是阻碍对抗迁移性的主要障碍，因此本节从替代模型与受害模型之间梯度对齐的视角分析 ILPD，以期更深入地理解其有效性。

## 4.1 影响梯度对齐的因素

我们的目标是攻击未知的受害模型 $f_t$。基线迁移攻击（例如 I-FGSM）在白盒替代模型 $f$ 上生成对抗样本。事实上，若 $\nabla_x L_f(x+\Delta x^j, y) \approx \nabla_x L_{f_t}(x+\Delta x^j, y)$，则得到的对抗样本在受害模型上也会同样强大。然而输入梯度往往不能很好对齐，如图 3(a) 所示，经过若干初始迭代后，随着 $j$ 增大，$L_f$ 与 $L_{f_t}$ 的输入梯度可能越来越不同，这可能是多步攻击对抗迁移性的主要障碍。

为简化记号，将激活函数 $\phi_i$ 限制为 ReLU。则输入梯度可按链式法则写成三项乘积：

$$
\nabla_x L_f(x+\Delta x^j, y) = \nabla_x h(x+\Delta x^j)\nabla_{z_h^{(j)}} L(g(z_h^{(j)}), y)
= \nabla_x h(x+\Delta x^j)\left(W_{\beta+1}\prod_{i=\beta+1}^{\alpha-1}D_i(z_h^{(j)})W_{i+1}\right)\nabla_{z_g^{(j)}} L(z_g^{(j)}, y), \tag{4}
$$

其中 $D_i(z_h^{(j)})$ 给出一个二值矩阵，其对角元素在对应第 $i$ 层激活非零时置 1，否则置 0。若存在最大池化层，也可类似建模，且通过这些层的梯度也可写为 $\{D_i\}$ 中的二值矩阵。

受害模型 $f_t$ 的输入梯度 $\nabla_x L_{f_t}(x+\Delta x^j, y)$ 可类似地按式 (4) 表示。$\nabla_x L_f(x+\Delta x^j, y)$ 与 $\nabla_x L_{f_t}(x+\Delta x^j, y)$ 的多样性可能来自 $\{D_i\}$ 中激活掩码的差异，和/或 $L$ 关于 logits 的梯度（即 $\nabla_{z_g}L(z_g, y)$，此处省略 $j$）的差异。注意 $h$ 的梯度不在考虑之列，因为先前工作假设不同模型可能共享相似的 $h$。

通过把 1) $\{D_i\}$ 中的激活掩码，和/或 2) $L$ 关于 logits 的梯度（即 $\nabla_{z_g}L(z_g, y)$）替换为在受害模型上得到的对应量，我们能够分析它们各自的实际影响。据此，我们用十对 VGG-19 架构的替代与受害模型开展实验（图 3）。结果显示，替换其中任意一项都能显著提升迁移性。替换 $\nabla_{z_g}L(z_g, y)$ 在初始迭代似乎更有效，而替换激活掩码在后期带来略多提升。由于交叉熵损失评估预测概率与 one-hot 真实标签向量 $y$ 的差异，有 $\nabla_{z_g}L(z_g, y)=p-y$，其中 $p=s(z_g)$ 是包含所有预测概率的向量，$s$ 为 softmax 函数。这意味着，在初始迭代，模型之间 $p$ 的差异是更有影响的因素；而在后期迭代，$\{D_i\}$ 的差异成为主导。

由于对抗样本是在替代模型上优化的，I-FGSM 样本的预测在受害模型上很可能在第一次迭代时就已经不那么错误。模型间 $p$ 的差异导致输入梯度差异，且这种差异可能越来越严重，在某种意义上形成恶性循环。

![图 3(a) 输入梯度相似度](../../../../../wiki/adversarial-examples/advanced-objective/papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/assets/page-05-image-01.png)

![图 3(b) 成功率](../../../../../wiki/adversarial-examples/advanced-objective/papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/assets/page-05-image-02.png)

**图 3.** 使用十对替代与受害模型时，（a）输入梯度的余弦相似度与（b）成功率如何随 I-FGSM 迭代变化。阴影区域表示各模型对的标准差。建议彩色查看。

## 4.2 ILPD 与其他攻击的分析

回忆 ILPD 在第 $j$ 次迭代得到的输入梯度为

$$
\nabla_x h(x+\Delta x^j)\nabla_{\tilde z_h^{(j)}} L(g(\tilde z_h^{(j)}), y), \tag{5}
$$

其中 $\tilde z_h^{(j)} = \frac{1}{\gamma}z_h^{(j)} + (1-\frac{1}{\gamma})z_h^{(0)}$。可以把它视为把式 (4) 中的 $\nabla_{z_h^{(j)}}L(g(z_h^{(j)}), y)$ 替换为 $L$ 关于某个不那么对抗的中间层扰动 $\tilde z_h^{(j)}$ 的梯度。更不具对抗性的中间层扰动会带来更不错误的预测，这可能与受害模型的预测更好地对齐。

图 4 显示，ILPD 使跨模型的输入梯度更加对齐，尤其在 20 次迭代之后。图 4(b) 比较攻击成功率，可以看到得益于改善的梯度对齐，与 I-FGSM 相比，ILPD 能够生成更具迁移性的对抗样本，在第 100 次迭代时绝对提升 +4.00%。更详细的分析表明，ILPD 样本得到的激活掩码与预测概率都与受害模型更对齐。

除 ILPD 之外，其他一些中间层方法也可视为有利于梯度对齐。特别地，对 ILA [20]，有

$$
v = z_h^{(u)}-z_h^{(0)} \approx \frac{\|z_h^{(u)}-z_h^{(0)}\|_2}{L(g(z_h^{(u)}), y)-L(g(z_h^{(0)}), y)}\nabla_{z_h^{(0)}} L(g(z_h^{(0)}), y), \tag{6}
$$

其中采用泰勒展开得到近似。因此，在迭代优化器第 $j$ 步优化式 (2)，可以视为采用关于 $z_h^{(0)}$ 的梯度作为关于 $z_h^{(j)}$ 的梯度的替代。在不于每次迭代注入噪声或增广数据的情况下，ILA++ [26, 16] 与 NAA [52] 也可近似视为把关于 $z_h^{(j)}$ 的梯度替换为关于 $z_h^{(0)}$ 的梯度。

除这些努力之外，Guo 等人提出了 LinBP [15]，在靠后的层中线性反向传播。它可以视为把每个 $D_i$ 替换为单位矩阵来计算输入梯度。尽管有效，它主要处理 $\{D_i\}$，而在一定程度上忽略了 $\nabla_{z_g}L(z_g, y)$ 的跨模型差异。

![图 4(a) 输入梯度相似度](../../../../../wiki/adversarial-examples/advanced-objective/papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/assets/page-06-image-01.png)

![图 4(b) 成功率](../../../../../wiki/adversarial-examples/advanced-objective/papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/assets/page-06-image-02.png)

**图 4.** 使用十对替代与受害模型时，（a）输入梯度的余弦相似度与（b）成功率如何随 I-FGSM 与 ILPD 的迭代变化。阴影区域表示标准差。建议彩色查看。
