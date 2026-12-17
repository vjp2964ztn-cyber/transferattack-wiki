# 4. 方法

[中文目录](index.md) · [原始 PDF 第 4 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=4)

![图 2：SIM 攻击五个预训练模型时的平均攻击成功率（%）。样本在 Inc-v3 模型上生成；m 增大到一定程度后成功率下降，motivate 了均匀尺度的引入。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/fig-sim-scale-m.png)

本节先介绍 Admix 方法，然后给出我们提出的均匀尺度方法与混合掩码方法，并提供一个算法以便更好地理解所提出的方法。

## 4.1 Admix

Admix[31]用一组掺混图像（admixed images）计算平均梯度。它先从其它类别中随机选若干图像。然后对每个采样图像 `x′`，通过对原图像 `x` 采用线性混合方式得到混合图像 `x̃`：

`x̃ = γ · x + η′ · x′ = γ · (x + η · x′)`　　(3)

其中 `γ` 与 `η′` 分别是原图像与采样图像在掺混图像中的混合比例，满足 `0 ≤ η′ < γ ≤ 1`，且 `η = η′/γ`。Admix 沿用 SIM 的规则，用 `S(x)` 得到 `γ` 的值。因此 Admix 的工作方式为：

`ḡ_{t+1} = (1/(m1·m2)) · Σ_{x′∈X′} Σ_{i=0}^{m1−1} ∇_{x_adv_t} J(f(S_i(x_adv_t + η · x′); θ), y)`　　(4)

`x_adv_{t+1} = x_adv_t + α · sign(ḡ_{t+1})`　　(5)

其中 `m1` 是每个 `x′` 的掺混图像数，`X′` 是包含 `m2` 张与 `x` 标签不同的随机采样图像的集合。

## 4.2 均匀尺度方法

解决 SIM[16] 问题最直接的办法是定义一个下界，避免生成无意义或近乎黑色的图像。这可以通过在 `S_i(x)` 的表达式中同时考虑上界来实现，改写为：

`S_i(x, L, H) = (L + (H − L)/2^i) · x`　　(6)

其中 `x` 是输入图像，`L` 是尺度下界，`H` 是尺度上界。`L` 与 `H` 都是 0 到 1 之间的浮点数，且满足 `L ≤ H`。这些参数可用于控制尺度范围，在合适范围内增强对抗迁移性。在 `L = 0`、`H = 1` 的特殊情形下，该式退化为原始 SIM 方法。然而，由于指数尺度函数的作用，当尺度副本数量很大时，大多数副本接近 `L · x`，它们具有相似的梯度信息，记为 `g_L`。最终计算出的平均梯度趋向 `g_L`，反而降低了输入多样性。

为克服这一问题，我们进一步用一个转换函数 `U_i(x, m, L, H)` 做均匀尺度来生成尺度副本，称之为均匀尺度方法（Uniform Scale Method, USM）。USM 在尺度下界 `L` 与上界 `H` 之间等距取值：

`U_i(x, m_us, L, H) = (L + i · (H − L)/(m_us − 1)) · x`　　(7)

其中 `x` 是输入图像，`m_us` 是表示均匀尺度副本数的正整数。特别地，当 `m_us = 1` 时，规定 `U_i(x, m_us, L, H) = H · x`。

## 4.3 混合掩码方法

为解决线性 mixup 的局限，我们提出混合掩码方法（Mix Mask Method, MM）：从一张不同类别的图像生成一个混合掩码，并施加到输入图像上。该方法有两点改进：其一，变换范围与源图像的逐像素值相关；其二，变换同时包含正方向与负方向。在 MM 的第一步，根据混合图像按如下公式生成混合掩码：

`M_mix = (1 − r) · 1 + 2r · x′`　　(8)

其中 `M_mix` 是掩码，`r` 是混合范围大小，`x′` 是混合图像，`1` 是与 `x′` 同形状的全 1 矩阵。由于图像被归一化到 `[0, 1]`，`M_mix` 中每个元素的值被映射到 `[1−r, 1+r]`。

随后，把包含混合图像信息的掩码 `M_mix` 用于影响源图像 `x`：

`x_m = M_mix ⊙ x`　　(9)

其中 `x_m` 是由源图像与掩码生成的混合图像，`⊙` 表示逐元素乘积。

在 MM 中，源图像每个像素的变换范围被一个对称区间所限制，这意味着一种可靠且双向的变换度量。于是 MM 能比线性方式更有效地引入其它类别图像的特征。

## 4.4 US-MM 方法的算法

US-MM 方法与 Admix 一样包含两部分：尺度变换与 mixup 策略。US-MM 方法的结构如 Figure 3 所示。均匀尺度与混合掩码方法的伪代码总结在算法 1 中。注意，我们的 US 组件能在任何合适的情形替换 SIM，且 MM 组件很容易集成到其它基于迁移的攻击中。

**算法 1　均匀尺度与混合掩码方法（US-MM）**

- 输入：带参数 `θ` 与损失函数 `J` 的分类器 `f`
- 输入：带真实标签 `y` 的良性图像 `x`
- 输入：最大扰动 `ϵ` 与迭代次数 `T`
- 输入：均匀尺度副本数 `m_us`，尺度下界 `L`，尺度上界 `H`
- 输入：混合图像数 `m_mix`，混合范围大小 `r`
- 输出：对抗样本 `x_adv`

1. `α = ϵ/T`；`x_adv_0 = x`
2. `for t = 0 to T−1 do`
3. 　`G = 0`
4. 　`for i = 0 to m_us−1 do`
5. 　　`x_scaled_i = U_i(x_adv_t, m_us, L, H)`
6. 　　`for j = 0 to m_mix−1 do`
7. 　　　由式 (8) 得到一个混合掩码 `M_mix`
8. 　　　`x_m_{i,j} = M_mix ⊙ x_scaled_i`
9. 　　　`x_m_{i,j} = Clip(x_m_{i,j}, 0, 1)`
10. 　　 `G = G + ∇_{x_m_{i,j}} J(f(x_m_{i,j}; θ), y)`
11. 　`end for`
12. `end for`
13. `x_adv_{t+1} = x_adv_t + α · sign(G)`
14. `end for`
15. `return x_adv = x_adv_T`

![Figure 3：均匀尺度与混合掩码方法（US-MM）示意图。首先对源图像均匀缩放，生成多个尺度副本；然后在采样得到的混合图像上构造混合掩码，并施加到每个尺度副本上；最后由所有变换后的图像计算梯度。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-01.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-02.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-03.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-04.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-05.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-06.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-07.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-08.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-09.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-10.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-11.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-12.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-13.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-14.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-15.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-16.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-17.png)

![Figure 3（续）：框架示意。](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/assets/page-05-image-18.png)
