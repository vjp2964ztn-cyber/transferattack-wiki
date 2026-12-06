# 3. 方法

[中文目录](index.md) · [查看原始 PDF（第 4 页）](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/paper.pdf#page=4)

## A. 被攻击层

已有研究表明，攻击中间层可得到最佳的攻击效果。因此，导引图（guidance map）从最后一层向中间层计算。各层从最后一个卷积层（i=1）开始向后连续选取，直到被攻击层（i=n）。n 的取值取决于模型深度。按照模型结构依次选取 n 层，其中第一层是计算 LAG 的起点，第 n 层是被攻击层。

![图 2 · PDF 第 4–5 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-01.png)

*图 2：多特征注意力攻击（MFAA）概览。导引图是沿类别方向传播的梯度与下一层 LAG 之和。集成梯度由变换后输入的梯度求和得到，再与被攻击层的特征图逐元素相乘，得到作为优化目标的集成注意力。*

## B. 层聚合梯度（LAG）

本方法关注如何生成能全面表征各维度特征的导引图——它不仅包含被攻击层的信息，也包含其后续各层的信息。具体而言，当前基于特征的攻击方法用某一特定层充当特征破坏层，即便把所有层集成起来作为损失，效果依然不佳。这是因为即使攻击了所有层，攻击目标（被破坏的特征）并不会因此变得更"重要"，反而可能引入更多噪声（不重要或较不重要的特征梯度），削弱攻击。为此，本文设计 LAG 来强化那些极为重要的特征、弱化噪声，使攻击更聚焦。LAG 通过从更深层层层汇聚到攻击层来聚焦于攻击层，它每层得到的特征梯度都含有一个梯度脉冲，反映其下一层的梯度。

给定原始图像 x、参数为 θ 的源模型 F、对正确类别标签的损失函数 J(F(x; θ), y_true)。设第 i 层为被攻击层，其特征记为 F_i(x; θ)，则该层梯度记为 ∇_{F_i(x;θ)} J(F(x), y_true; θ)（下文写作 ∇_{F_i(x)} J(x)）。本文整合更深特征的重要性，第 i 层的层聚合梯度定义为：

Δ_i = ⎧ ∇_{F_1(x)} J(x),  若 i=1；
　　　⎨
　　　⎩ ∇_{F_i(x)} J(x) + λ · (∇_{F_i(x)} EA_{i−1}) / ‖∇_{F_i(x)} EA_{i−1}‖₂,  其他。　　(5)

其中 λ 为层聚合梯度权重，EA 为式 (6) 定义的集成注意力。

## C. 集成注意力（EA）

本文将各层的集成注意力定义为导引图与特征图的逐元素乘积，用以引导扰动搜索。第 i 层的 EA 写作：

EA_i(F_i(x), Δ_i) = Σ(Δ_i ⊙ F_i(x))　　(6)

其中 ⊙ 表示逐元素乘积，Σ 对结果的所有元素求和。

本文提出的 EA 与作为可视化解释工具的注意力（如 Grad-CAM）有区别。后者通常在梯度图上取绝对值或用 ReLU。事实上，梯度图同时包含正、负两种表征：正特征有利于正确分类，负特征不利于正确分类。作为可解释性工具时，注意力不需要负分量；但对攻击而言，强化负特征与削弱正特征同样重要。

## D. 原始梯度与 LAG

原始梯度与 LAG 都是用于感知中间特征重要性的导引图。图 3 展示了两者的区别：原始梯度是对目标层正确分类的梯度；LAG 则是目标层的原始梯度与下一层 LAG 之和。

![图 3](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-02.png)

*图 3：现有导引图 (a) 与 LAG (b) 的对比。当前层的梯度整合了下一层的 LAG，下一层同理。J 表示分类损失。*

图 4 展示了不同方法在 Vgg-16 的 Conv3_3 层的梯度可视化：原始梯度直接在原图上计算梯度；聚合梯度在变换后的输入集（随机像素消除）上计算；层聚合梯度则从模型的多个层获得。

![图 4](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-03.png)

*图 4：不同方法在 Vgg-16 的 Conv3_3 层的梯度可视化。*

图 4 表明，LAG 导引图在非目标区域表现出更少的噪声，而在物体区域呈现脉冲式的大梯度。不同于直接使用 ∇_{F_i(x)} J(x) 的现有方法，本文用层聚合梯度作为导引图来迭代生成对抗样本。这样，导引图部分地（由 λ 控制）基于更深层特征，从而获得多维度信息。不同尺度提取的特征带有偏置（模型噪声），但它们都表征了与类别相关的特征。来自下一层的 LAG 会强化类别相关特征、抵消模型噪声，因此 LAG 对类别相关特征的表征更为准确。

## E. 多特征注意力攻击（MFAA）

本文方法以被攻击层的 EA 作为生成扰动的优化目标，算法过程如算法 1 所示。式 (5) 与式 (6) 是从最后一个卷积层（i=1）到被攻击层（i=n）的递归过程，从 i=1 开始计算：

Δ_1 = ∇_{F_1(x)} J(x),　EA_1 = Σ(Δ_1 ⊙ F_1(x))　　(7)

其中 J 为交叉熵损失，⊙ 为逐元素乘积，Σ 对结果所有元素求和。进而得到第 i 层（2 到 n）的 LAG 与 EA：

Δ_i = ∇_{F_i(x)} J(x) + λ · (∇_{F_i(x)} EA_{i−1}) / ‖∇_{F_i(x)} EA_{i−1}‖₂,
EA_i = Σ(Δ_i ⊙ F_i(x))　　(8)

最后，最后一层的 EA_n 即为优化目标。

由于梯度在源模型上计算，它含有源模型特有的痕迹。本文采用聚合策略来减少这些痕迹：对原图施加随机像素消除（类似 mask），生成多个变换版本，再对这些版本得到的梯度求平均，作为最终梯度。于是第 i 层的梯度重新定义为：

(1/m) Σ ∇_{F_i}(S(x)) J(S(x))　　(9)

其中 S(·) 表示对图像施加的随机像素消除。第 i 层（i≠1）的 LAG 相应重新定义为：

Δ_i = (1/m) Σ ∇_{F_i}(S(x)) J(S(x)) + λ · (∇_{F_i(x)} EA_{i−1}) / ‖∇_{F_i(x)} EA_{i−1}‖₂　　(10)

可以根据导引图来破坏相应特征——导引图上的值越大，表示该处对正确分类的特征越重要，因而集中扰动这些区域能显著影响特征的完整性。本方法还有一个优点：计算代价低。算法 1 的主要计算量来自梯度计算，共 T 次迭代、每次用 n 层，因此复杂度为 O(T·n)。

**算法 1　多特征注意力攻击（MFAA）**

输入：带损失函数 J 的分类器 F；带真实标签 y 的良性样本 x；最大扰动 ε；迭代次数 T；衰减因子 μ；LAG 权重 λ
输出：对抗样本

1. for t = 0 to T−1 do
2. 　按式 (9) 计算起始层的梯度 Δ_n
3. 　按式 (6) 计算起始层的集成注意力 EA_n(Δ_n, x)
4. 　计算被攻击层的 LAG：
　　Δ_i = (1/m)Σ∇_{F_i}(S(x))J(S(x)) + λ·(∇_{F_i}(x)EA_{i−1}) / ‖∇_{F_i}(x)EA_{i−1}‖₂
5. 　构造被攻击层的优化目标 EA：
　　L(F(x)) = EA_n(Δ_n, x) = Σ(Δ_n ⊗ F_n(x))
6. 　更新用于优化目标的动量：
　　g_{t+1} = μ·g_t + ∇_{x_adv^t} L(F(x_adv^t)) / ‖∇_{x_adv^t} L(F(x_adv^t))‖₁
7. 　按梯度符号更新：
　　x_adv^{t+1} = Clip_ε{ x_adv^t − α·sign(g_{t+1}) }
8. end for
9. 返回 x_adv = x_adv^t

*译注：原文公式编号在预备知识（式 1–4）与方法（式 5–13）之间连续，但正文有跳号与复用：算法第 4 步引用"式 (9)"计算起始层梯度，而式 (9) 正文定义的是像素消除后的梯度；式 (5) 的 LAG 用未加掩码的梯度，而式 (10) 与算法第 6 步用掩码后的梯度。此处按原文编号保留，不替作者统一。分式在 PDF 文本层排版错乱，按数学含义重写。*

## 原文图片抽取

以下为原文方法章节块引用的全部抽取图片。其中大量为公式片段/字符被抽取器识别成的图片碎片，按 PDF 第 4–6 页顺序保留，供逐张核对。

![page-05-image-01.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-01.png)
![page-05-image-02.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-02.png)
![page-05-image-03.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-03.png)
![page-05-image-04.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-04.png)
![page-05-image-05.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-05.png)
![page-05-image-06.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-06.png)
![page-05-image-07.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-07.png)
![page-05-image-08.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-08.png)
![page-05-image-09.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-09.png)
![page-05-image-10.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-10.png)
![page-05-image-11.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-11.png)
![page-05-image-12.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-12.png)
![page-05-image-13.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-13.png)
![page-05-image-14.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-14.png)
![page-05-image-15.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-15.png)
![page-05-image-16.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-16.png)
![page-05-image-17.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-17.png)
![page-05-image-18.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-18.png)
![page-05-image-19.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-19.png)
![page-05-image-20.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-20.png)
![page-05-image-21.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-21.png)
![page-05-image-22.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-22.png)
![page-05-image-23.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-23.png)
![page-05-image-24.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-24.png)
![page-05-image-25.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-25.png)
![page-05-image-26.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-26.png)
![page-05-image-27.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-27.png)
![page-05-image-28.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-28.png)
![page-05-image-29.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-29.png)
![page-05-image-30.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-30.png)
![page-05-image-31.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-31.png)
![page-05-image-32.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-32.png)
![page-05-image-33.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-33.png)
![page-05-image-34.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-34.png)
![page-05-image-35.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-35.png)
![page-05-image-36.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-36.png)
![page-05-image-37.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-37.png)
![page-05-image-38.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-38.png)
![page-05-image-39.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-39.png)
![page-05-image-40.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-40.png)
![page-05-image-41.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-41.png)
![page-05-image-42.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-42.png)
![page-05-image-43.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-43.png)
![page-05-image-44.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-44.png)
![page-05-image-45.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-45.png)
![page-05-image-46.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-46.png)
![page-05-image-47.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-47.png)
![page-05-image-48.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-48.png)
![page-05-image-49.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-49.png)
![page-05-image-50.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-50.png)
![page-05-image-51.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-51.png)
![page-05-image-52.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-52.png)
![page-05-image-53.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-53.png)
![page-05-image-54.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-54.png)
![page-05-image-55.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-55.png)
![page-05-image-56.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-56.png)
![page-05-image-57.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-57.png)
![page-05-image-58.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-58.png)
![page-05-image-59.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-59.png)
![page-05-image-60.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-60.png)
![page-05-image-61.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-61.png)
![page-05-image-62.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-62.png)
![page-05-image-63.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-63.png)
![page-05-image-64.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-64.png)
![page-05-image-65.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-65.png)
![page-05-image-66.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-66.png)
![page-05-image-67.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-67.png)
![page-05-image-68.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-68.png)
![page-05-image-69.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-69.png)
![page-05-image-70.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-70.png)
![page-05-image-71.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-71.png)
![page-05-image-72.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-72.png)
![page-05-image-73.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-73.png)
![page-05-image-74.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-74.png)
![page-05-image-75.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-75.png)
![page-05-image-76.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-76.png)
![page-05-image-77.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-77.png)
![page-05-image-78.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-78.png)
![page-05-image-79.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-79.png)
![page-05-image-80.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-80.png)
![page-05-image-81.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-81.png)
![page-05-image-82.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-82.png)
![page-05-image-83.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-83.png)
![page-05-image-84.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-84.png)
![page-05-image-85.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-85.png)
![page-05-image-86.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-86.png)
![page-05-image-87.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-87.png)
![page-05-image-88.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-88.png)
![page-05-image-89.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-89.png)
![page-05-image-90.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-90.png)
![page-05-image-91.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-91.png)
![page-05-image-92.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-92.png)
![page-05-image-93.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-93.png)
![page-05-image-94.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-94.png)
![page-05-image-95.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-95.png)
![page-05-image-96.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-96.png)
![page-05-image-97.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-97.png)
![page-05-image-98.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-98.png)
![page-05-image-99.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-99.png)
![page-05-image-100.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-100.png)
![page-05-image-101.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-101.png)
![page-05-image-102.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-102.png)
![page-05-image-103.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-103.png)
![page-05-image-104.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-104.png)
![page-05-image-105.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-105.png)
![page-05-image-106.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-106.png)
![page-05-image-107.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-107.png)
![page-05-image-108.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-108.png)
![page-05-image-109.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-109.png)
![page-05-image-110.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-110.png)
![page-05-image-111.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-111.png)
![page-05-image-112.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-112.png)
![page-05-image-113.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-113.png)
![page-05-image-114.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-114.png)
![page-05-image-115.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-115.png)
![page-05-image-116.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-116.png)
![page-05-image-117.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-117.png)
![page-05-image-118.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-118.png)
![page-05-image-119.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-119.png)
![page-05-image-120.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-120.png)
![page-05-image-121.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-121.png)
![page-05-image-122.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-122.png)
![page-05-image-123.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-123.png)
![page-05-image-124.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-124.png)
![page-05-image-125.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-125.png)
![page-05-image-126.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-126.png)
![page-05-image-127.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-127.png)
![page-05-image-128.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-128.png)
![page-05-image-129.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-129.png)
![page-05-image-130.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-130.png)
![page-05-image-131.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-131.png)
![page-05-image-132.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-132.png)
![page-05-image-133.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-133.png)
![page-05-image-134.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-134.png)
![page-05-image-135.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-135.png)
![page-05-image-136.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-136.png)
![page-05-image-137.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-137.png)
![page-05-image-138.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-138.png)
![page-05-image-139.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-139.png)
![page-05-image-140.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-140.png)
![page-05-image-141.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-141.png)
![page-05-image-142.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-142.png)
![page-05-image-143.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-143.png)
![page-05-image-144.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-144.png)
![page-05-image-145.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-145.png)
![page-05-image-146.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-146.png)
![page-05-image-147.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-147.png)
![page-05-image-148.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-148.png)
![page-05-image-149.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-149.png)
![page-05-image-150.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-150.png)
![page-05-image-151.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-151.png)
![page-05-image-152.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-152.png)
![page-05-image-153.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-153.png)
![page-05-image-154.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-154.png)
![page-05-image-155.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-155.png)
![page-05-image-156.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-156.png)
![page-05-image-157.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-157.png)
![page-05-image-158.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-158.png)
![page-05-image-159.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-159.png)
![page-05-image-160.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-160.png)
![page-05-image-161.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-161.png)
![page-05-image-162.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-162.png)
![page-05-image-163.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-163.png)
![page-05-image-164.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-164.png)
![page-05-image-165.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-165.png)
![page-05-image-166.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-166.png)
![page-05-image-167.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-167.png)
![page-05-image-168.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-168.png)
![page-05-image-169.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-169.png)
![page-05-image-170.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-170.png)
![page-05-image-171.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-171.png)
![page-05-image-172.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-172.png)
![page-05-image-173.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-173.png)
![page-05-image-174.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-174.png)
![page-05-image-175.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-175.png)
![page-05-image-176.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-176.png)
![page-05-image-177.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-177.png)
![page-05-image-178.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-178.png)
![page-05-image-179.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-179.png)
![page-05-image-180.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-180.png)
![page-05-image-181.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-181.png)
![page-05-image-182.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-182.png)
![page-05-image-183.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-183.png)
![page-05-image-184.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-184.png)
![page-05-image-185.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-185.png)
![page-05-image-186.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-186.png)
![page-05-image-187.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-187.png)
![page-05-image-188.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-188.png)
![page-05-image-189.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-189.png)
![page-05-image-190.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-190.png)
![page-05-image-191.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-191.png)
![page-05-image-192.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-192.png)
![page-05-image-193.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-193.png)
![page-05-image-194.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-194.png)
![page-05-image-195.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-195.png)
![page-05-image-196.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-196.png)
![page-05-image-197.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-197.png)
![page-05-image-198.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-198.png)
![page-05-image-199.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-199.png)
![page-05-image-200.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-200.png)
![page-05-image-201.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-201.png)
![page-05-image-202.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-202.png)
![page-05-image-203.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-203.png)
![page-05-image-204.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-204.png)
![page-05-image-205.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-205.png)
![page-05-image-206.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-206.png)
![page-05-image-207.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-207.png)
![page-05-image-208.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-208.png)
![page-05-image-209.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-209.png)
![page-05-image-210.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-210.png)
![page-05-image-211.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-211.png)
![page-05-image-212.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-212.png)
![page-05-image-213.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-213.png)
![page-05-image-214.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-214.png)
![page-05-image-215.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-215.png)
![page-05-image-216.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-216.png)
![page-05-image-217.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-217.png)
![page-05-image-218.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-218.png)
![page-05-image-219.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-219.png)
![page-05-image-220.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-220.png)
![page-05-image-221.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-221.png)
![page-05-image-222.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-222.png)
![page-05-image-223.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-223.png)
![page-05-image-224.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-224.png)
![page-05-image-225.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-225.png)
![page-05-image-226.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-226.png)
![page-05-image-227.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-227.png)
![page-05-image-228.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-228.png)
![page-05-image-229.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-229.png)
![page-05-image-230.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-230.png)
![page-05-image-231.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-05-image-231.png)
![page-06-image-01.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-06-image-01.png)
![page-06-image-02.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-06-image-02.png)
![page-06-image-03.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-06-image-03.png)
![page-06-image-04.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-06-image-04.png)
![page-06-image-05.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-06-image-05.png)
![page-06-image-06.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-06-image-06.png)
![page-06-image-07.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-06-image-07.png)
![page-06-image-08.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-06-image-08.png)
![page-06-image-09.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-06-image-09.png)
![page-06-image-10.png](../../../../../wiki/adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/assets/page-06-image-10.png)
