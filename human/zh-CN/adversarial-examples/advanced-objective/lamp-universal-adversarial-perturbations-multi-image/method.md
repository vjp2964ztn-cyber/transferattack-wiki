# 方法：问题设定与攻击方法

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=3)

## 问题设定

### 威胁模型

**攻击者目标。** 给定预训练 MLLM $M$，我们的目标是学习不可感知的 UAPs，使其能跨不同的下游 MLLM 和任务迁移。在该设定下，目标 MLLM、数据集和下游任务在训练期间保持未知，攻击者也无法控制学到的文本嵌入。例如，恶意行为者可以投放包含对抗噪声的图像广告，或在网络评论中发布带对抗扰动的图像。当模型处理包含多张图像的网页时，即使攻击者无法控制全部图像或相关文本，攻击仍可能有效。为处理这一黑盒场景，我们用代理数据集与代理模型 $M$ 学习对抗扰动。代理多模态数据集记为 $D_s = \{(x^{(i)}, t^{(i)})\}_{i=1}^{n}$，包含 $n$ 个多模态样本。其中 $x^{(i)} = \{x^{(i)}_j\}_{j=1}^{m^{(i)}}$ 表示第 $i$ 个样本的 $m^{(i)}$ 张图像集合，$t^{(i)}$ 是对应的文本提示。目标是学习不可感知的通用对抗扰动 $\delta_1, \dots, \delta_k$，满足 $\|\delta_k\|_\infty \le \epsilon$；$\epsilon$ 为扰动预算，$l_\infty$ 表示扰动约束。这里我们攻击样本中图像的一个子集，即 $k < m^{(i)}$。我们考虑的多图设定中，用户查询目标 MLLM 时通常提供多张图像。攻击者可以用学到的 UAPs 破坏用户的部分图像，使多模态模型做出错误的图像-提示关联，并在推理时产生错误回答。

**攻击者能力。** 在黑盒设定下，攻击者无法控制微调模型，也不知道推理时每个样本使用了多少张图像。传统的扰动生成方法需要直接访问微调模型和数据集，允许攻击者扰动特定的目标图像——对于在海量网页数据上训练的 MLLM，这一场景并不现实。我们的设定更现实：只学习少量固定数目的通用扰动，就能有效攻击多图 MLLM。我们假设黑盒场景，攻击者不知道目标模型的架构或训练过程。最重要的是，由于推理时使用的图像数量未知，我们的方法要保证只扰动固定数量的图像也能产生强且可迁移的攻击。

## 攻击方法

我们的方法用可获取的预训练模型学习 UAPs，再将其应用到黑盒目标模型上。我们对语言模型头施加约束，降低正确 token 的概率；并引入一项约束，增大 LLM decoder 中被扰动输入与干净输入隐状态之间的差异；还加入基于 Pompeiu-Hausdorff 距离 [Berinde and Pacurar 2013] 的约束，作用于干净与扰动输入的注意力权重之间；此外，通过新颖的「传染」目标和索引注意力抑制目标，鼓励模型把更多注意力从干净 token 分配到被扰动的 token 上（图 2）。

### 对抗语言建模损失

我们对 MLLM 输入序列中图像的一个子集施加对抗扰动。设一个样本包含 $M$ 张图像及对应的文本提示 $t$，图像为 $x_1, x_2, \dots, x_M$。我们引入可学习的对抗扰动 $\delta_1, \delta_2, \dots, \delta_k$，受 $\|\delta_k\|_\infty \le \epsilon$ 约束，生成扰动图像 $x'_k = x_k + \delta_k$（$k < M$）。最终的交错输入序列为 $s = (\tilde{x}'_1, \tilde{x}'_2, \tilde{x}_3, \dots, \tilde{x}_m, \tilde{t}_1, \tilde{t}_2, \dots, \tilde{t}_n)$，其中 $\tilde{x}'_1, \tilde{x}'_2$ 分别表示对抗图像 $x'_1$ 与 $x'_2$ 的图像 token，$\tilde{x}_3 \dots \tilde{x}_m$ 是干净图像 token。为简洁起见，我们省略了每张图像的全部 token。对抗语言建模损失为：

$$
L^{lm}_{adv} = -\frac{1}{N}\sum_{i=1}^{N}\log\left(1 - P_\theta(t_{i+1}\mid s_{1:i})\right) \tag{1}
$$

其中 $P_\theta(t_{i+1}\mid s_{1:i})$ 是正确 token 的预测概率，$N$ 是序列中的 token 数。优化 $\delta_k$ 并冻结 MLLM 参数时，该损失促使模型降低正确 token 的似然，从而提高生成错误 token 的概率。为简洁起见，省略了 batch 上的求和。

### 对抗隐状态损失

我们引入一个损失函数，学习使 decoder 各层、各注意力头隐状态之间余弦距离最大化的对抗扰动。设 $z^{adv}_l$ 和 $z^{clean}_l$ 分别表示对抗输入与干净输入在第 $l$ 层、对注意力头取平均后的隐状态。为促使对抗表示与干净表示产生差异，目标为：

$$
L^{dec}_{adv} = \frac{1}{L}\sum_{l=1}^{L}\cos\left(z^{adv}_l, z^{clean}_l\right) \tag{2}
$$

其中 $L$ 是 decoder 层的总数，$H$ 是每层的注意力头总数。最小化 $L^{dec}_{adv}$ 即把对抗隐状态推离对应的干净隐状态，覆盖所有层与各层注意力头。相似度用余弦相似度 $\cos(\cdot,\cdot)$ 度量。

![fig2-methodology.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/assets/fig2-methodology.png)

**Figure 2.** 本文攻击方法概览。左侧蓝色底纹框中的输入样本是一个普通用户可能向 MLLM 查询的内容；粉色框展示我们的攻击设定，攻击者向输入的其中两张图像加入学到的通用扰动。通用扰动通过以下损失学习：a) 对抗语言建模损失 $L^{lm}_{adv}$：降低正确 token（选项 D）的似然，提高错误 token（选项 A、B、C）的概率。b) 对抗隐状态损失 $L^{dec}_{adv}$：促使 $z^{adv}_{l,h}$ 与 $z^{clean}_{l,h}$ 产生差异，它们分别是第 $l$ 个 decoder 层第 $h$ 个注意力头在对抗输入与干净输入下的隐状态。c) 对抗注意力权重损失 $L^{h}_{adv}$：最大化 $\bar{A}^{clean}_{\ell}$ 与 $\bar{A}^{adv}_{\ell}$ 之间的距离，二者是第 $l$ 个 decoder 层在对抗输入与干净输入下对头平均后的注意力权重。d) 对抗传染损失 $L^{ctg}_{adv}$：对每个 $A^{(l)}_{:,h}$（第 $l$ 层第 $h$ 头的注意力权重），鼓励干净 token 对噪声图像 token $\tilde{x}'_1$ 与 $\tilde{x}'_2$ 分配更大注意力（这里 $\{x_t\}$ 为简洁起见代表图像 $x_t$ 的全部图像 token）。e) 对抗索引注意力抑制损失 $L^{ias}_{adv}$：压制图像 token $x_1, x_2$ 对图像索引 $t_{idx}$ 对应文本 token 的注意力，以促进图像位置无关性（这里多图设定的输入 token 序列写作「Image 1: <Image><image></Image>」）。

### 基于 relaxed Pompeiu-Hausdorff 距离的对抗注意力

注意力权重表示每个 token 如何贡献于模型的内部表示。对抗扰动会改变这些模式，因此我们放大这种变化，迫使干净输入与扰动输入表现出不同行为。Pompeiu-Hausdorff 距离 [Berinde and Pacurar 2013] 通过量化两个集合（即注意力权重分布）之间的最大偏差，提供一种最坏情况度量。其定义为：

$$
d_{hd}(S_1, S_2) = \max\left\{k\text{th}\sup_{s_1\in S_1}\inf_{s_2\in S_2} d(s_1, s_2),\; k\text{th}\sup_{s_2\in S_2}\inf_{s_1\in S_1} d(s_2, s_1)\right\} \tag{3}
$$

其中 $d(s_1, s_2)$ 是距离度量（如欧氏距离或余弦距离），$\sup_{s_1\in S_1}\inf_{s_2\in S_2}$ 表示在集合 $D_1 = \min_{s_2\in S_2} d(s_1^{(i)}, s_2)$（$s_1^{(i)} \in S_1$）中取第 $k$ 大的值，反方向同理。这种松弛形式能捕捉 KL 散度等度量可能遗漏的最坏情况局部差异。实际效果是：即使全局分布看起来相近，我们也迫使模型在内部关注上表现出明显差异。注意，这与把差异分摊到所有 token 的简单平均和不同。

设 $A^{clean}_{\ell,h}$ 与 $A^{adv}_{\ell,h}$ 分别表示干净输入和对抗输入在第 $\ell$ 层第 $h$ 头的注意力矩阵。我们先对注意力头取平均：

$$
\bar{A}^{clean}_{\ell} = \frac{1}{H}\sum_{h=1}^{H} A^{clean}_{\ell,h}, \qquad \bar{A}^{adv}_{\ell} = \frac{1}{H}\sum_{h=1}^{H} A^{adv}_{\ell,h} \tag{4}
$$

再计算平均权重之间的 Hausdorff 距离：

$$
d_{hd}\left(\bar{A}^{clean}_{\ell}, \bar{A}^{adv}_{\ell}\right) = \max\left\{\sup_{a_c\in \bar{A}^{clean}_{\ell}}\inf_{a_a\in \bar{A}^{adv}_{\ell}} d(a_c, a_a),\; \sup_{a_a\in \bar{A}^{adv}_{\ell}}\inf_{a_c\in \bar{A}^{clean}_{\ell}} d(a_a, a_c)\right\} \tag{5}
$$

对所有层取平均，定义对抗损失：

$$
L^{h}_{adv} = -\frac{1}{L}\sum_{\ell=1}^{L} d_{hd}\left(\bar{A}^{clean}_{\ell}, \bar{A}^{adv}_{\ell}\right) \tag{6}
$$

最小化 $L^{h}_{adv}$ 促使模型在处理干净输入与对抗输入时表现出显著不同的内部关注。

### 对抗传染损失

对抗扰动通常被限制在特定的图像输入上，但其影响可以在模型的内部表示间传播。我们引入「传染损失」这一新概念，利用对抗扰动可以经自注意力机制影响干净 token 的想法。具体而言，在只有部分图像被扰动、其余仍为干净的对抗样本中，我们鼓励干净 token 对扰动 token 分配更多注意力，从而染上对抗特征。这一想法帮助我们在不显式扰动全部图像的情况下学习固定数量的对抗扰动。例如，在推理时的真实场景中，攻击者既不知道输入了多少张图像，也不知道需要多少个扰动。设 $L$ 为模型层数，$H$ 为每层注意力头数，$N$ 表示噪声 token（图像 token）的索引，$C$ 表示干净 token 的索引。$A^{(l)}_{:,h,i,j}$ 表示第 $l$ 层第 $h$ 头的注意力权重，反映干净 token $i$ 对扰动图像 token $j$ 的贡献程度。我们引入损失来最大化注意力权重，鼓励干净图像与文本 token 给噪声图像 token 更高的权重，并指示模型该「关注」何处：

$$
L^{ctg}_{adv} = -\frac{1}{LH}\sum_{l=1}^{L}\sum_{h=1}^{H}\sum_{i\in C}\sum_{j\in N} A^{(l)}_{:,h,i,j} \tag{7}
$$

### 对抗索引注意力抑制损失

在单图多模态对抗攻击中，输入只有一张图像，位于固定的 token 位置。由于位置固定，依赖位置的推理不影响攻击成败，扰动只需破坏图像-文本对齐。

相比之下，多图设定涉及文本与图像交错排列的序列，常包含「image 1:」「image 2:」之类的索引引用短语。这些索引 token 提供显式的位置锚定，使模型能把特定视觉 token 与其引用对应起来。例如提示「In (image 1: <Image><image></Image>) and (image 2: <Image><image></Image>), which image shows a more economically advanced place?」中，正确推理需要依据索引标记解析视觉内容。在这样的设定下，对抗图像可能只有放在特定槽位（如第一张）时才成功，因为模型通过因果注意力学会了把索引 token（如「1」）与邻近的图像 token 关联起来。具体而言，当 token 顺序为 $t_1, t_2, \dots, t_{idx}, x_1, \dots, x_m, \dots, t_n$ 时，图像 token $x_1 \dots x_m$ 可能关注其对应的索引 token $t_{idx}$。这构成一种位置脆弱性。

为使攻击对图像重排更鲁棒，我们提出位置无关的对抗攻击：在扰动学习期间惩罚图像 token 对其对应索引 token 的注意力。通过把图像 token 与其位置特定的文本锚点解耦，攻击得以跨图像位置泛化。

设 $A^{(l)} \in \mathbb{R}^{H\times T\times T}$ 是第 $l \in \{1,\dots,L\}$ 层的注意力权重，有 $H$ 个头、$T$ 个 token。设 $I^{(k)} \subset \{0,\dots,T-1\}$ 为图像 $k$ 的图像 token 索引，$t^{(k)}_{idx}$ 为对应的索引 token 位置。索引注意力抑制损失定义为：

$$
L^{ias}_{adv} = \frac{1}{LH}\sum_{l=1}^{L}\sum_{h=1}^{H}\sum_{k=1}^{K}\sum_{i\in I^{(k)}} A^{(l)}_{h,i,t^{(k)}_{idx}} \tag{8}
$$

最终目标是式 (1)、(2)、(6)、(7) 的组合，权重 $\lambda_1,\lambda_2,\lambda_3,\lambda_4,\lambda_5 > 0$。我们将该方法称为 LAMP：

$$
L_{adv} = \lambda_1 L^{lm}_{adv} + \lambda_2 L^{dec}_{adv} + \lambda_3 L^{h}_{adv} + \lambda_4 L^{ctg}_{adv} + \lambda_5 L^{ias}_{adv} \tag{9}
$$

## 本页原文图表

![page-04-image-01.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/assets/page-04-image-01.png)
![page-04-image-02.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/assets/page-04-image-02.png)
![page-04-image-03.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/assets/page-04-image-03.png)
![page-04-image-04.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/assets/page-04-image-04.png)
![page-04-image-05.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/assets/page-04-image-05.png)
![page-04-image-06.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/assets/page-04-image-06.png)
![page-04-image-07.png · PDF 第 4 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/assets/page-04-image-07.png)
