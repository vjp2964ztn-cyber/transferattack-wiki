# 3. Foolmix 的设计

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/foolmix-dual-blending-and-direction-update-strategy/paper.pdf#page=3)

本节先介绍动机，然后分两部分介绍我们提出的 Foolmix。

## A. 动机

我们的方法称为 Foolmix，其动机来自 Admix 的以下缺陷：1. Admix 在混合操作中需要数据集中其他类别的多张图像，这在某些真实场景下可能是致命的，例如当我们没有任何其他类别图像时。2. 语义清晰的其他类别图像方向性过强，导致混合图像每次混合后只会靠近单一其他类别边界，限制了其迁移性。3. 梯度计算只是逃离原始类别区域，并未在潜空间中穿透到多个其他类别的对抗区域，这也限制了其迁移性。

因此，根据上述缺陷以及基于图 1 和表 I 的假设——让生成的对抗样本在潜空间中表达更多其他类别特征能够增强其迁移性——我们提出 Foolmix。该方法：(a) 不需要数据集中任何其他类别图像；(b) 只做一次混合操作就能几乎均匀地靠近所有其他类别边界；(c) 可以在潜空间中穿透到多个其他类别的对抗区域。

首先介绍如何做到 (a) 和 (b)。为实现这两点，我们必须面对一个问题：是否存在一张能够表达多个类别信息的图像？答案是有，例如一张包含多个类别物体的图像。但这并不能解决需要其他类别图像的缺陷，因此我们需要另想办法。如图 2 所示，我们观察到，大小为 $224 \times 224$、在 $[0,1]$ 上均匀分布的随机 RGB 像素块，对每个预训练模型而言其分类都是不确定的。表 II 给出一个随机生成像素块的 top-5 预测标签及其置信度。虽然可以看到其输出类别为「dishwasher」，但最大置信度只有 0.75%，而且 top-5 类别之间毫无相似性，置信度差距极小（它们在 softmax 之前的 logits 输出会更接近）。对机器而言，与其说随机像素块不属于任何一个类别，不如说它属于任何一个类别。因此可以合理假设：按一定比例把随机像素块与原图混合，能使混合图几乎均匀地靠近所有其他类别区域。下面以该假设为跳板，分两部分介绍 Foolmix。

**![图 2：随机像素块在不同模型上的预测](../../../../../wiki/adversarial-examples/input-transformation-based/papers/foolmix-dual-blending-and-direction-update-strategy/assets/fig2-random-pixel-block.png)**

**图 2.** $[0,1]$ 均匀分布随机像素块在不同模型上的预测。

**表 II.** $[0,1]$ 均匀分布随机像素块在 Inc-v3 模型上的 top-5 预测。

| Class | dishwasher | magpie | banana | thimble | boxer |
|---|---|---|---|---|---|
| Label | 534 | 18 | 954 | 855 | 242 |
| Conf (%) | 0.75 | 0.68 | 0.66 | 0.66 | 0.65 |

## B. Part I：双混合策略

如图 3 所示为便于理解，先用二维空间做理想化解释：$x$ 是原始图像，三角形内部是原始类别区域，外部是对抗区域。如图 3a，把随机像素块按一定比例与原图混合生成混合图像 $x'$。由于随机像素块对所有类别的置信度几乎相同，我们可以暂把 $x'$ 看作一个圆上的任意点，它到原点的距离均匀。为了利用随机像素块的信息又不影响白盒攻击性能，Foolmix 采用主从关系进行混合：把原图 $x$ 作为主图像，与随机像素块 $p$ 混合：

$$
x' = \delta \cdot x + \tilde{\delta} \cdot p = \delta \cdot (x + \zeta \cdot p), \tag{3}
$$

其中 $\zeta = \tilde{\delta}/\delta$，$\delta \in (0,1]$ 与 $\tilde{\delta} \in [0,\delta]$ 分别控制原图与随机像素块在混合图中的比例。这样可保证随机像素块 $p$ 始终只占混合图 $x'$ 的较小部分。

经过上述混合，如图 3b 所示，混合图 $x'$ 只需沿远离原始类别区域的方向计算梯度，就更容易越过原始边界进入对抗区域。但这还不够（Admix 的缺陷 3）：要让对抗样本可靠迁移，我们希望它穿透到对抗区域并在潜空间中模拟多个其他类别的特征。利用随机像素块与所有类别的相似性以及梯度的方向，我们可以使生成的对抗样本 $x^{adv}$ 轻松模拟任意其他类别的潜特征。如图 3c，其他类别梯度的负方向按比例与原类别梯度混合，从而让生成的对抗样本在远离原始类别区域的同时穿透到其他类别区域，尽可能模拟更多其他类别潜特征以增强迁移性。该操作分两步：首先构造其他类别随机标签集合 $L\{l: l_{rand} \neq y\}$，再按式 (4) 计算其整合梯度：

$$
g_{lens}(x, p, \delta) = \frac{1}{z} \sum_{l \in L} \nabla_x J\big(\delta \cdot (x + \zeta \cdot p),\, l;\, \theta\big), \tag{4}
$$

其中 $z$ 表示每轮其他类别随机标签 $l \in L$ 的数量。接着，在式 (3) 中通过改变 $\delta$ 的取值或选择不同的附加随机像素块 $p$，对输入 $x$ 的一组混合图 $\{x'\}$ 计算平均混合梯度；在此之前先把原类别梯度与其他类别整合梯度混合：

$$
\bar{g}^{mi}_{x_t} = \frac{1}{n \cdot m} \sum_{p \in P} \sum_{i=0}^{m-1} \Big( \nabla_{x^{adv}_t} J\big(\delta_i \cdot (x^{adv}_t + \zeta \cdot p),\, y;\, \theta\big) - \beta \cdot g_{lens}(x^{adv}_t, p, \delta_i) \Big), \tag{5}
$$

其中 $t \in T$ 为迭代步数，$m$ 表示对混合图所做尺度变换的数量，$n$ 表示随机像素块 $p \in P$ 的数量，$\beta$ 控制随机标签整合梯度的比例。另外如图 4 所示，根据 $n$ 与 $z$ 的不同设置，Foolmix 可以把一组随机像素块与一组随机标签映射为可选的一对一、一对多以及多对多关系。

Foolmix 使用不同的随机像素块来增加输入的不确定性与多样性，从而提升对抗样本的多样性与鲁棒性。此外，这些随机像素块不会把样本直接引向特定类别边界，而是增加多维潜空间探索的随机性，使样本能够探索更广阔的对抗方向。

**![图 3：Foolmix Part I 的机制示意](../../../../../wiki/adversarial-examples/input-transformation-based/papers/foolmix-dual-blending-and-direction-update-strategy/assets/fig3-mechanism-part1.png)**

**图 3.** Foolmix 中 Part I 的机制示意。(a) 混合图 $x'$ 与原图 $x$ 保持均匀距离并靠近其他类别边界；(b) $x'$ 帮助生成的对抗样本 $x^{adv}$ 更容易越过原始边界进入对抗区域；(c) 随机标签帮助 $x^{adv}$ 穿透到多个其他类别的对抗区域。

**![图 4：混合图与随机其他类别标签的映射关系](../../../../../wiki/adversarial-examples/input-transformation-based/papers/foolmix-dual-blending-and-direction-update-strategy/assets/fig4-mapping-relationships.png)**

**图 4.** Foolmix Part I 中混合图与随机其他类别标签的映射关系（以 $N=3$ 为例）。(a) one-to-N 关系；(b) one-to-one 关系；(c) N-to-N 关系（每个 $x'$ 对应的其他类别可以不同）。

## C. Part II：前向方向的更新

由于其他类别标签是随机的，它们会在潜空间多维空间中带来方向不确定性，降低样本鲁棒性。为缓解 Part I 留下的问题，我们提出一种新的更新方法，调整空间中的起始前向方向，使对抗样本在渗透进对抗区域的同时在全局上远离原始区域。我们提出两个目标：1. 更远离原始类别边界；2. 帮助对抗样本调整前进与渗透方向。

因此，在 Part I 生成对抗样本之后，我们需要一条更清晰的「前进道路」。我们借用 DeepFool [31] 利用点到平面最短距离的原理，但目的不同：DeepFool 旨在让原始样本靠近对抗边界，而我们要让对抗样本远离原始边界（增大最短距离）。如图 5 所示，由于 DNN 的分类边界是非线性的，对抗样本可能远离某一处局部原始类别边界，却靠近另一处局部原始类别边界。因此我们要讨论如何让 Part I 的输出在成为对抗样本后，在全局上尽可能远离原始边界。由此我们提出 top-$k$（$k>1$）分类。对于每轮生成的对抗样本（top-$k$ 中不含原始类别），相比其他分类，top-$k$ 分类具有更高置信度，因此既不容易过拟合到 top-1 分类，也更容易找到穿透多类区域的前进方向，从而在方向更新后提升迁移性。于是，我们在 $\infty$-范数下为 $x^{adv}_t$ 生成指向原始边界的全局最短距离方向 $d(x^{adv}_t)$：

$$
f_{topk}(x) = \frac{1}{k} \sum_{q \in Q} f_q(x) \quad \text{s.t.} \quad y \notin Q, \tag{6}
$$

$$
\omega_c(x) = \nabla_x f_c(x; \theta), \tag{7}
$$

$$
d(x^{adv}_t) = \frac{\big| f_y(x^{adv}_t) - f_{topk}(x^{adv}_t) \big|}{\big\| \omega_y(x^{adv}_t) - \omega_{topk}(x^{adv}_t) \big\|_1} \cdot \operatorname{sign}\big( \omega_y(x^{adv}_t) - \omega_{topk}(x^{adv}_t) \big), \tag{8}
$$

其中 $Q$ 表示 top-$k$ 分类的集合，$c$ 可表示任意类别，$f_c(\cdot)$ 表示类别 $c$ 对应的 logits 输出。最终，每轮我们都会得到 $d(x^{adv}_t)$，把它从 $x^{adv}_t$ 中减去，以在全局远离原始边界的同时更新前向方向：

$$
x^{adv}_t = x^{adv}_t - \gamma \cdot d(x^{adv}_t) \cdot \frac{\alpha \cdot M}{\operatorname{mean}\big(|d(x^{adv}_t)|\big)}, \tag{9}
$$

其中 $\alpha$ 是步长，$\operatorname{mean}(\cdot)$ 是求均值操作，$\gamma$ 控制前向方向 $d(x^{adv}_t)$ 的更新强度，$M$ 表示图像的最大像素值（上述公式基于图像的常规像素值范围，例如对于归一化图像 $M=1.0$）。

所提出的 Foolmix 可与任何基于梯度的或其它基于变换的方法结合，SIM 除外。我们把集成进 MI-FGSM 的 Foolmix 算法总结在算法 1 中。

**![图 5：全局远离原始区域边界的对抗样本示意](../../../../../wiki/adversarial-examples/input-transformation-based/papers/foolmix-dual-blending-and-direction-update-strategy/assets/fig5-globally-far-from-boundary.png)**

**图 5.** 全局上远离原始区域边界的对抗样本示意。

**![图 5 的 PDF 内嵌位图背景层](../../../../../wiki/adversarial-examples/input-transformation-based/papers/foolmix-dual-blending-and-direction-update-strategy/assets/page-04-image-01.png)**

*附图（嵌入位图）：PDF 第 4 页中随 Fig.5 嵌入的等高线背景层；完整图含矢量框与文字标注，见上方 fig5。*

### 算法 1：Foolmix 攻击算法

**输入：** 带参数 $\theta$ 的分类器 $f$、损失函数 $J$，带真实标签 $y$ 的原始样本 $x$。
**输入：** 最大扰动 $\epsilon$、迭代次数 $T$ 与衰减因子 $\mu$。
**输入：** 尺度变换数 $m$、随机像素块数 $n$、随机其他类别标签数 $z$ 与 top-$k$ 分类的 $k$。
**输入：** 随机像素块强度 $\zeta$、随机其他类别标签强度 $\beta$ 与扰动方向更新强度 $\gamma$。
**输出：** 对抗样本 $x^{adv} \in B_\epsilon(x)$。

1. $\alpha = \epsilon / T$；$g_0 = 0$；$x^{adv}_0 = x$
2. **for** $t \in \text{range}(T)$ **do**
3. 　通过 $f(x^{adv}_t)$ 获取 top-$k$ 分类集合 $Q$
4. 　**if** $y \notin Q$ **then**
5. 　　按式 (6) 获取 $k$ 个类别对应的整合 logits 输出 $f_{topk}(x^{adv}_t)$
6. 　　按式 (7) 获取 $\omega_y(x^{adv}_t)$ 与 $\omega_{topk}(x^{adv}_t)$
7. 　　按式 (8) 获取更新方向 $d(x^{adv}_t)$
8. 　　按式 (9) 更新前向方向后调整 $x^{adv}_t \in B_\epsilon(x)$
9. 　**end if**
10. 　在 $[0,1]$ 中生成 $n$ 个随机像素块的集合 $P$
11. 　为每个随机像素块生成 $z$ 个随机其他类别标签的集合 $L$
12. 　按式 (4) 计算随机标签的整合梯度 $g_{lens}$
13. 　按式 (5) 计算平均混合梯度 $\bar{g}^{mi}_{x_t}$
14. 　更新增强动量 $g_t$：$g_{t+1} = \mu \cdot g_t + \dfrac{\bar{g}^{mi}_{x_t}}{\|\bar{g}^{mi}_{x_t}\|_1}$
15. 　按梯度符号更新 $x^{adv}_t$：$x^{adv}_{t+1} = B_\epsilon(x^{adv}_t + \alpha \cdot \operatorname{sign}(g_{t+1}))$
16. **end for**
17. **return** $x^{adv} = x^{adv}_T$

> 译注：Part II 的式 (9) 按论文原样保留；`mean(|d|)` 的归一化与「先更新 Part II 再做 Part I」的顺序见算法 1 第 3–9 行。每步梯度数为 $n \cdot m \cdot (1+z)$（Foolmix13 = 20，Foolmix31 = 30），论文未按此与基线对齐算力。
