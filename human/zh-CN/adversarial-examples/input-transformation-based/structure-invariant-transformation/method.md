# 3. 方法

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/paper.pdf#page=3)

本节介绍我们的动机，详细描述所提出的 SIA，并强调 SIA 与 AutoAugment 的差别。

## 3.1 动机

自从 Xie 等 [64] 发现「在计算梯度前对图像做随机缩放与填充」可以生成迁移性更好的对抗样本以来，各种基于输入变换的攻击被提出以进一步提升迁移性。如图 1 所示，迁移性更好的输入变换（例如 DIM [64] 对 Admix [55]）往往给输入图像带来更明显的视觉变化。这启发了我们的一个新假设：

> **假设 1** 在不损害语义信息的前提下，变换后的图像越多样，对抗样本的迁移性越好。

为了验证这一假设，我们用学习到的感知图像块相似度（learned perceptual image patch similarity，LPIPS）[79] 来评估良性样本与变换后图像之间的语义相似度：

$$\mathrm{LPIPS}(x, \hat{x}) = \frac{1}{H \times W} \sum_l \sum_{h,w} \left\| z^l_{h,w} - \hat{z}^l_{h,w} \right\|_2 \tag{1}$$

其中 $z^l$ 与 $\hat{z}^l$ 分别是以 $x$ 与 $\hat{x}$ 为输入时从 SqueezeNet [22] 第 $l$ 层提取的特征。LPIPS 值越小，表示两幅图像越相似。DIM、TIM、SIM 与 Admix 的原始图像与变换后图像之间的语义相似度汇总于表 1。

**表 1**：TIM、DIM、SIM、Admix、SSA 的迁移性，以及 1000 幅图像与其变换后图像之间由 LPIPS 评估的相似度。迁移性由在 ResNet-18 上生成的对抗样本对 Inception-v3 的攻击成功率评估。

| | TIM | DIM | SIM | SSA | Admix |
| --- | --- | --- | --- | --- | --- |
| 迁移性 | 57.4 | 77.6 | 79.3 | 80.6 | 83.6 |
| LPIPS | 0.25 | 0.43 | 0.48 | 0.54 | 0.73 |

可以看到，当攻击的迁移性上升时相似度下降，因为变换后的图像更加多样。此外，如图 1 所示，这类多样的图像与原始图像差异显著，在计算梯度时会引入不稳定性。因此，更强大的基于输入变换的攻击需要在多张变换后的图像上计算梯度以消除这种不稳定性。例如，DIM 只用单张图像，SIM 用 5 张，而最先进的 Admix / SSA 用 15 / 20 张。变换图像的多样性与迁移性之间的这种关系，启发我们生成更多样的图像用于梯度计算，从而构造迁移性更好的对抗样本。在本工作中，我们对单幅输入图像的不同块施加各种输入变换，详见 3.2 节。

## 3.2 结构不变攻击

考虑到现有图像变换的数量有限，我们首先研究：如何用单一变换生成更多样的图像？不失一般性，我们以缩放为例，它是 SIM [32] 的基础操作（也是 Admix [55] 的一个特例）。如图 2 所示，缩放图像会在所有像素上均匀地改变其强度，得到的多样图像有限，这一点也在表 1 中得到验证。为了提升缩放图像的多样性，我们对不同部分用不同因子缩放。具体来说，我们把图像随机切成若干图像块，并对每个图像块独立地用不同的缩放因子缩放。如图 2 所示，对图像块缩放能带来多样得多的变换图像，而人类仍能从中获取视觉信息。为了解释为什么这样的图像不会让人困惑，我们如下定义图像的结构：

> **定义 1（图像结构）** 给定一幅图像 $x$，将其随机切成 $s \times s$ 个块，各锚点之间的相对关系即为图像的结构，其中锚点是图像块的中心。

我们认为，图像的结构刻画了人类识别所需的重要语义信息。例如，狗的身体应当位于头与尾之间，而它的腿应当位于身体下方。用不同因子缩放图像块不会改变图像的结构，因此生成的图像既能被人类正确识别，也能被深度模型正确识别。

总之，变换图像块不损害识别，却能造出更多样的图像，这对提升迁移性大有益处。为进一步提升变换图像的多样性，我们把各种图像变换施加到不同的图像块上，所采用的变换汇总于表 2。为避免信息损失，我们对某些变换加了约束。例如，旋转只能把图像旋转 180° 以避免丢弃部分像素。我们把这种变换记为结构不变变换（structure invariant transformation，SIT）。

由于 SIT 能在保持关键语义信息的同时生成更多样的图像，我们采用 SIT 作为输入变换来进行对抗攻击，记为结构不变攻击（structure invariant attack，SIA）。SIA 不在输入图像上直接计算梯度，而是在若干张经 SIT 变换后的图像上计算梯度。注意 SIA 普遍适用于任何基于梯度的攻击。受篇幅所限，我们把 SIA 集成到 MI-FGSM [10] 中，并把算法总结为算法 1。

**表 2**：用 SIA 所采用的各种变换得到的原始图像与变换后图像（细节见附录 A）。

**图 2**：随机采样的一幅原始图像及其在整图上缩放、在 3 × 3 块上缩放后的变换图像。

归档把表 2 与图 2 拆成了 13 个图像对象（原图在 PDF 里被两处复用，故只存一份）。PDF 的对象顺序与表头顺序不一致，逐张文件无法确定对应哪种变换，下面按文件顺序列出：

![表 2 / 图 2 图像对象 1](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-04-image-01.png)
![表 2 / 图 2 图像对象 2](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-04-image-02.png)
![表 2 / 图 2 图像对象 3](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-04-image-03.png)
![表 2 / 图 2 图像对象 4](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-04-image-04.png)
![表 2 / 图 2 图像对象 5](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-04-image-05.png)
![表 2 / 图 2 图像对象 6](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-04-image-06.png)
![表 2 / 图 2 图像对象 7](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-04-image-07.png)
![表 2 / 图 2 图像对象 8](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-04-image-08.png)
![表 2 / 图 2 图像对象 9](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-04-image-09.png)
![表 2 / 图 2 图像对象 10](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-04-image-10.png)
![表 2 / 图 2 图像对象 11](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-04-image-11.png)
![表 2 / 图 2 图像对象 12](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-04-image-12.png)
![表 2 / 图 2 图像对象 13](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/assets/page-04-image-13.png)

**算法 1：结构不变攻击**

- **输入**：分类器 $f(\cdot)$ 与损失函数 $J$；良性样本 $x$ 及其真实标签 $y$；最大扰动 $\epsilon$、迭代次数 $T$ 与衰减因子 $\mu$；分块数 $s$；变换图像数 $N$
- **输出**：一个对抗样本
- 1：$\alpha = \epsilon / T$，$g_0 = 0$，$x^{\mathrm{adv}}_0 = x$
- 2：**for** $t = 0 \to T-1$ **do**
- 3：　　用 SIT 构造一个含 $N$ 张变换图像的集合 $\mathcal{X}$
- 4：　　在 $\mathcal{X}$ 上计算平均梯度：$\bar{g}_{t+1} = \frac{1}{N} \sum_{x_i \in \mathcal{X}} \nabla_x J(x_i, y)$　(2)
- 5：　　更新动量：$g_{t+1} = \mu g_t + \frac{\bar{g}_{t+1}}{\|\bar{g}_{t+1}\|_1}$　(3)
- 6：　　更新对抗样本：$x^{\mathrm{adv}}_{t+1} = \mathrm{Clip}\left(x^{\mathrm{adv}}_t + \alpha \cdot \mathrm{sign}(g_{t+1}), 0, 1\right)$　(4)
- 7：**return** $x^{\mathrm{adv}}_T$

## 3.3 SIT 与 AutoAugment 的对比

SIT 与 AutoAugment [9] 都利用若干图像变换来预处理图像。我们把两者的差别总结如下：

- SIT 在攻击模型时提升对抗迁移性，而 AutoAugment 在训练过程中提升模型泛化性。
- SIT 随机采样变换，而 AutoAugment 需要在每个数据集上为每种变换搜索一个良好的策略。
- SIT 对不同的图像块局部地施加各种变换，但保持全局结构；相反，AutoAugment 在图像上顺序施加两种变换。
- SIT 细粒度的变换比 AutoAugment 生成更多样的图像。
