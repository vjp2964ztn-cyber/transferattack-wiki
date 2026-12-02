# 附录

[中文目录](index.md) · [原始 PDF 第 12 页](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/paper.pdf#page=12)

## A. 算法细节

算法 2 概述了 SI-NI-TI-DIM。删除算法 2 的第 10 步即可得到 SI-NI-DIM。从算法 2 的第 7 步中去掉 $\mathcal{T}(\cdot;p)$ 即可得到 SI-NI-TIM。

### 算法 2. SI-NI-TI-DIM

**输入。** 正常样本 $x$ 及其真实标签 $y^{\mathrm{true}}$，损失函数为 $J$ 的分类器 $f$，扰动幅度 $\epsilon$，最大迭代次数 $T$，尺度副本数 $m$ 和衰减因子 $\mu$。

**输出。** 对抗样本 $x^{\mathrm{adv}}$。

| 步骤 | 操作 |
| ---: | --- |
| 1 | 令 $\alpha=\epsilon/T$。 |
| 2 | 令 $g_0=0$，$x_0^{\mathrm{adv}}=x$。 |
| 3 | 对 $t=0,\ldots,T-1$ 执行第 4 至第 12 步。 |
| 4 | 令 $g=0$。 |
| 5 | 按式（6）计算 $x_t^{\mathrm{nes}}$。沿此前累计梯度的方向前移一步。 |
| 6 | 对 $i=0,\ldots,m-1$ 执行第 7 至第 8 步，累加输入图像各尺度副本上的梯度。 |
| 7 | 计算梯度 $\nabla_x J(\mathcal{T}(S_i(x_t^{\mathrm{nes}});p),y^{\mathrm{true}})$。以概率 $p$ 对输入应用随机尺寸调整和填充。 |
| 8 | 累加梯度，令 $g=g+\nabla_x J(\mathcal{T}(S_i(x_t^{\mathrm{nes}});p),y^{\mathrm{true}})$。 |
| 9 | 求平均梯度，令 $g=\frac{1}{m}\cdot g$。 |
| 10 | 用预定义的核 $W$ 对梯度做卷积，令 $g=W\ast g$。 |
| 11 | 更新 $g_{t+1}=\mu\cdot g_t+g/\lVert g\rVert_1$。 |
| 12 | 按式（8）更新 $x_{t+1}^{\mathrm{adv}}$。 |
| 13 | 返回 $x^{\mathrm{adv}}=x_T^{\mathrm{adv}}$。 |

![算法 2 原图](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/assets/algorithm-2.png)

## B. 对抗样本可视化

图 3 展示了随机挑选的 12 张正常图像及其对应的对抗图像。我们使用提出的 SI-NI-TI-DIM，在 Inc-v3、Inc-v4、IncRes-v2 和 Res-101 的集成模型上生成这些对抗图像。可以看到，人眼难以察觉这些对抗扰动。

![图 3. 随机选取的正常图像和对抗图像](../../../../../wiki/adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/assets/figure-3.png)

**图 3.** 随机选取的正常图像及其对应的对抗图像。对抗图像由 SI-NI-TI-DIM 在集成模型上生成。两组图像均以上排展示正常图像、下排展示对抗图像。
