---
type: Advanced objective
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T07:21:47+00:00'
paper_title: 'DANAA: Towards transferable attacks with double adversarial neuron attribution'
section: method
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
3 Method
3.1 Preliminaries
When an adversarial attack to the target model can be successfully launched
given an adversarial samples trained with a local DNN model, we consider there
is a strong transferability relationship between these two models. Formally, with
a deep learning network N : Rn → Rc and original image sample x0 ∈ Rn,
whose true label is t, if the imperceptible perturbation ∑t−1 k=0 △xk is applied on
the original sample x0, we may mislead the network N with the manipulated
input xt = x0 + ∑t−1 k=0 △xk to the label of m, which can also be denoted as xadv .
Assuming the output of the sample x as N (x), the optimization goal will be:
‖‖xt − x0‖‖ n < ϵ subject to N (xt) ̸= N (x0) (1)
Where ∥·∥n represents the n-norm distance. Considering the activation values in
the middle layers of network N , we denote the activation value of y-th layer as
y and the activation value of j-th neuron as yj .
3.2 Non-linear Path-based Attribution
Inspired by [25] and [36], we define the attribution results of input image xt(with
n × n pixels) as
A :=
n2 ∑
i=1
∫
△xt i ∂N (xt) ∂xt i dt (2)
As shown in Fig. 1, different from the NAA algorithm [36], our paper proposes
a new attribution idea that uses a non-linear gradient update path instead of
the original linear path, which allows the model to find the optimal path against
the attack itself. In Eq. 2, the gradient of N iterates along the non-linear path
xt = x0 + ∑t−1 k=0 △xk, in which ∂N ∂xt i (·) is the partial derivative of N to the i-th
6 Z. Jin et al.
Fig. 1. Non-linear gradient update path diagram
pixel. For each iteration, △xt = lr · sign( ∂N (xt ) ∂xt i ) + N (0, σ). We further apply the learning rate and Gaussian noise to update the perturbation.
Afterwards, we can approximate A as N (x) depending on basic advanced
mathematics and extend the attribution results to each layer. The formula of
attribution can then be expressed as:
Ayj :=
n2 ∑
i=1
∫
△xt i ∂N (xt) ∂yj (xt) ∂yj (xt) ∂xt i dt (3)
Where Ayj represents the attribution of j-th neuron in the layer y, ∑ Ayj =
A. We provide the relevant proof of our non-linear path-based attribution in
following section.
3.3 Proof of Non-linear Path-based Attribution
Since we now have Ayj as Eq. 3, assuming that the neurons on the middle layer of
the deep neural network are independent from each other, Ayj can be expressed
as
Ayj :=
∫ ∂N (xt)
∂yj (xt)
n2 ∑
i=1
△xt i ∂yj (xt) ∂xt i dt (4)
Where ∂N (xt ) ∂yj (xt ) is the gradient of N (xt) to the j-th neuron, ∑n2 i=1 △xt i ∂yj (xt ) ∂xt i is
the sum of the gradient of yj to each pixel on xt(xt ∈ Rn). Since the two gradient
sequences are zero covariance, we then convert Eq. 4 into:
Ayj :=
∫ ∂N (xt)
∂yj (xt) dt ·
∫ n2 ∑
i=1
△xt i ∂yj (xt) ∂xt i dt (5)
Combining the principles of calculus, we can prove that
∫ n2 ∑
i=1
△xt i ∂yj (xt) ∂xt i dt = yt j − y0 j (6)
then we denote yt j − y0 j as △yt j , Eq. 5 can be converted into
Ayj := △yt j
∫ ∂N (xt)
∂yj (xt) dt (7)
Towards transferable attacks with double adversarial neuron attribution 7
Denoting
∫ ∂N (xt )
∂yj (xt ) dt as γ(yj ), which means the gradient of network N along
our non-linear path with attention to the j-th neuron. Afterwards, we can get
Ayj = △yt j · γ(yj ). Since the neuron yj is on the middle layer y, finally the
attribution result of the layer y can be expressed as
Ay =
∑
yj ∈y
Ayj =
∑
yj ∈y
△yt j · γ(yj ) = △yt · γ(y) (8)
Algorithm 1 Double Adversarial Neuron Attribution Attack
Require: Deep network N, target layer y
Require: Manipulated input xt with label m
Require: Perturbation budget ϵ and iteration number T
Require: Original input x0 and integrated step τ
1: α = ϵ T , γ(yj ) = 0, g0 = 0, µ = 1, xadv 0 = xt
2: for t = 0 ← τ do
3: xt+1 = clipϵ x{xt + lr · sign( ∂N (xt ) ∂xt ) + N (0, σ)}
4: γ(yj ) = γ(yj ) + ▽y(xt )N (xt)
5: end for
6: for s = 0 ← T − 1 do
7: Ay = △yt · γ(y)
8: gs+1 = µ · gs +
▽xt Ay
∥▽xt Ay ∥1
9: xadv s+1 = Clipϵ xt
{
xadv s+1 + α · sign(gs+1) }
10: end for
Alg. 1 shows the specific pseudocode structure of our DANAA algorithm with
Non-linear Path-based attribution.
```

## 原文图表

![page-06-image-01.png · PDF 第 6 页](assets/page-06-image-01.png)

<!-- pdf-extraction:end -->

## 目标函数与关键参数（本方向 R9 必录）

| 项 | 值 | 原文位置 |
|---|---|---|
| 目标函数完整形式 | 层归因 $A_y=\Delta y^t\cdot\gamma(y)$，其中 $\gamma(y_j)=\int\frac{\partial N(x_t)}{\partial y_j}\,dt$；$A_y$ 直接作为被最大化的目标 | 式 (3)–(8)，PDF 第 5–6 页 |
| 归因路径（改变目标构造的核心） | $x_{t+1}=\mathrm{clip}_\epsilon\{x_t+\mathrm{lr}\cdot\mathrm{sign}(\partial N/\partial x_t)+\mathcal N(0,\sigma)\}$；NAA 是线性路径，本篇换成带 sign 与高斯噪声的非线性路径 | 式 (2)、Algorithm 1 第 3 步，PDF 第 5–6 页 |
| 权重 | 无显式加权项；$\Delta y^t=y^t-y^0$ 是归因的乘子，lr=0.0025、σ=0.25 控制路径，不是目标项的权重 | §4.5，PDF 第 8 页 |
| 特征目标层 k | 与 NAA 完全相同：Inc-v3 `Mixed_5b/concat`、Inc-v4 `Mixed_5e/concat`、IncRes-v2 `Conv2d_4a_3x3/Relu`、Res152-v2 `block2/unit_8/bottleneck_v2/add` | §4.5，PDF 第 8 页 |
| 约束集合 | L∞、ε=16/255（原文写 16）；无 mask、无语义约束 | 式 (1)、§4.5，PDF 第 5、8 页 |
| 求解器 | MIM（μ=1），T=15，α=ε/T≈1.07/255；$g_{s+1}=\mu g_s+\nabla A_y/\|\nabla A_y\|_1$ | Algorithm 1 第 8 步，PDF 第 6 页 |
| 归因路径步数 τ | **Algorithm 1 第 2 步需要，但 §4.5 参数节完全未报**；这是算力口径的第一缺口 | Algorithm 1 vs §4.5，PDF 第 6、8 页 |
| 分项消融 | 见 [Experiment](experiment.md) §4.7：学习率、高斯噪声尺度两项；目标层与 NAA 相同故无层消融 | §4.7，PDF 第 9 页 |

原文块中公式用 Unicode 数学字母书写，此处用 LaTeX 给出等价形式；不改 `pdf-extraction`。
