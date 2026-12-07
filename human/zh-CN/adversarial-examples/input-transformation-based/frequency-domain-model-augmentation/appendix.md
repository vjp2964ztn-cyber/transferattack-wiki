# 附录

[中文目录](index.md) · [原始 PDF 第 18 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/paper.pdf#page=18)

## A 证明

> **命题 1** 我们提出的谱变换能生成多样的谱显著图，从而模拟多样的替代模型。

**证明**。根据拉格朗日中值定理：

$$\frac{\partial J(x_1, y; \phi)}{\partial x_1} = \frac{\partial J(x_2, y; \phi)}{\partial x_2} + K \tag{8}$$

其中 $K = \frac{\partial^2 J(\zeta, y; \phi)}{\partial \zeta^2}(x_1 - x_2)$，$\zeta \in [x_2, x_1]$。

不施加谱变换函数 $T(\cdot)$ 时，谱显著图为：

$$S_\phi = \frac{\partial J(D_I(D(x)), y; \phi)}{\partial D(x)} \tag{9}$$

施加所提出的谱变换函数 $T(\cdot)$ 之后，所得谱显著图为：

$$S'_\phi = \frac{\partial J(T(x), y; \phi)}{\partial D(x)} \tag{10}$$

其中 $T(x) = D_I\left((D(x) + D(\xi)) \odot M\right)$。

令 $D_1$ 表示 $\frac{\partial J(D_I(D(x)), y; \phi)}{\partial D_I(D(x))}$，$D_2$ 表示 $\frac{\partial D_I(D(x))}{\partial D(x)}$，则由链式法则 $S_\phi = D_1 D_2$。对 $x$ 施加 $T(\cdot)$ 后，所得谱显著图 $S'_\phi$ 可表示为：

$$S'_\phi = D'_1 D'_2 \odot M \tag{11}$$

其中

$$D'_1 = \frac{\partial J(D_I((D(x+\xi)) \odot M), y; \phi)}{\partial D_I((D(x+\xi)) \odot M)} \tag{12}$$
$$D'_2 = \frac{\partial D_I((D(x+\xi)) \odot M)}{\partial ((D(x+\xi)) \odot M)} \tag{13}$$

基于式 (8)，我们可以把 $S'_\phi$ 形式化地写成：

$$S'_\phi = (D_1 + K_1)(D_2 + K_2) \odot M = (S_\phi + K') \odot M \tag{14}$$

其中 $K_1$ 与 $K_2$ 是两个特定的矩阵，$K' = D_1 K_2 + D_2 K_1 + K_1 K_2$。式 (14) 清楚地表明，我们提出的变换 $T(\cdot)$ 能够模拟出一个不同的谱显著图。

（译注：式 (14) 只说明 $S'_\phi$ 与 $S_\phi$ 形式不同，没有给出「$S'_\phi$ 更接近受害模型的谱显著图」这一结论；而后者才是迁移性提升所依赖的。）

## B 关于超参数设置

我们首先研究所提出的谱模拟攻击方法中各超参数（即噪声 $\xi$ 的标准差 σ、矩阵 $M$ 的调节因子 ρ、谱变换次数 $N$）的影响。

### B.1 关于噪声 $\xi$ 的标准差 σ

在图 6 中，我们报告 S2I-FGSM 在不同标准差 σ 下的攻击成功率。对抗样本通过 Inc-v3 构造，$N = 20$、$\rho = 0.5$。特别地，$\sigma = 0$ 表示不向输入添加噪声。一眼可见，对正常训练模型而言，攻击成功率随 σ 增大而逐步上升，当 σ 超过 16 后趋于下降。同时，当 $\sigma = 16$ 时，防御模型也能取得相对较高的攻击成功率。因此我们在论文中取 $\sigma = 16$。

**图 6**：S2I-FGSM 关于 $\xi$ 的标准差 σ 的攻击成功率（%），涉及正常训练模型与防御模型。对抗样本通过 Inc-v3 生成。左：欺骗正常训练模型的结果。右：欺骗防御模型的结果。（译注：本图为矢量绘图，未归档为图片。）

### B.2 关于矩阵 $M$ 的调节因子 ρ

本节我们在图 7 中研究 S2I-FGSM 的调节因子 ρ 的作用。对抗样本通过 Inc-v3 构造，$N = 20$、$\sigma = 16$。特别地，$\rho = 0$ 表示不对频谱做调节。类似地，随 ρ 增大，谱变换的程度变强，攻击成功率逐步上升并在 $\rho = 0.5$ 处达到峰值。若继续增大 ρ（即 $\rho > 0.5$），攻击成功率将下降。

**图 7**：S2I-FGSM 关于调节因子 ρ 的攻击成功率（%），涉及正常训练模型与防御模型。对抗样本通过 Inc-v3 生成。左：欺骗正常训练模型的结果。右：欺骗防御模型的结果。（译注：本图为矢量绘图，未归档为图片。）

### B.3 关于谱变换次数 $N$

当 $N = 1$ 时，S2I-FGSM 只做一次谱变换，迁移性最低。随 $N$ 增大，对抗样本的迁移性先显著增强，在 $N$ 超过 20 后转为缓慢提升。这也说明我们的谱变换能有效缩小替代模型与受害模型之间的差距。值得注意的是，更大的 $N$ 意味着昂贵的计算开销，因为每次迭代都需要更多前向与反向传播来计算梯度。为在迁移性与计算开销之间取得平衡，我们在论文中取 $N = 20$。

**图 8**：S2I-FGSM 关于谱变换次数 $N$ 的攻击成功率（%）。（译注：本图为矢量绘图，未归档为图片。）

## C DCT/IDCT 的时间分析

实验中我们直接对整幅图像施加 DCT/IDCT，这是耗时操作。因此本节分析 DCT/IDCT 的时间消耗。表 4 给出 S2I-FGSM 生成一个对抗样本的平均时间，以及其中 DCT/IDCT 的平均时间。例如，以 IncRes-v2 为替代模型时，S2I-FGSM 生成一个对抗样本平均耗时 3.78 秒，其中 DCT/IDCT 占 0.58 秒（仅占全部开销的 15.3%）。实验在 RTX 3090 GPU 上进行。

**表 4**：在 Inc-v3、Inc-v4、IncRes-v2 与 Res-152 上分别生成一个对抗样本的平均时间（秒）。斜杠左侧为 DCT/IDCT 的时间，右侧为 S2I-FGSM 的时间。

| | Inc-v3 | Inc-v4 | IncRes-v2 | Res-152 |
|---|---|---|---|---|
| 时间 | 0.60/1.89 | 0.61/2.85 | 0.58/3.78 | 0.61/3.05 |

## D 补充结果

### D.1 空域变换分析

本节进一步验证我们的观点：空域上的分析无法很好地反映模型之间的差距。为支持这一观点，我们先定义空域显著图 $\hat{S}_\phi$：

$$\hat{S}_\phi = \frac{\partial J(x, y; \phi)}{\partial x} \tag{15}$$

它与式 4 中我们提出的谱显著图 $S_\phi$ 类似。然后我们把图像水平翻转（一种空域变换），分析它们的空域显著图与频域显著图。如图 9 所示，尽管原始图像与翻转图像之间的空域显著图相近，频域显著图却能反映差异，说明空域分析不可靠。

**图 9**：频谱、空域显著图与频域显著图的可视化。上排对应原始图像，下排对应空域变换后的图像。该结果表明空域上的分析不可靠。归档把这张图与图 10 一起拆成 10 个图像对象，PDF 的对象顺序与图注顺序不一致，逐张无法确定对应哪一格，下面按文件顺序列出：

![图 9 / 图 10 图像对象 1](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-22-image-01.png)
![图 9 / 图 10 图像对象 2](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-22-image-02.png)
![图 9 / 图 10 图像对象 3](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-22-image-03.png)
![图 9 / 图 10 图像对象 4](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-22-image-04.png)
![图 9 / 图 10 图像对象 5](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-22-image-05.png)
![图 9 / 图 10 图像对象 6](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-22-image-06.png)
![图 9 / 图 10 图像对象 7](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-22-image-07.png)
![图 9 / 图 10 图像对象 8](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-22-image-08.png)
![图 9 / 图 10 图像对象 9](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-22-image-09.png)
![图 9 / 图 10 图像对象 10](../../../../../wiki/adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/assets/page-22-image-10.png)

### D.2 谱变换的输出

**图 10**：谱变换输出（右列）相对原始输入图像（左列）的可视化。该结果表明谱变换只改变图像的颜色，不改变其语义信息。
