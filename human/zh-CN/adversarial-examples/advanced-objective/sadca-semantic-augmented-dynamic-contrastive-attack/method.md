# 方法

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=3)

## 3.1 符号与预备知识

设 $(v, t)$ 表示从多模态数据集 $\mathcal{D}$ 中抽取的干净图文对。对 VLP 模型，$F_I(\cdot)$ 与 $F_T(\cdot)$ 分别表示图像编码器与文本编码器。视觉-语言攻击通常诱导对抗图像与其对应对抗文本之间的语义失配，同时在视觉域与文本域遵守预先给定的扰动约束。给定成对的图像与文本输入，目标是向两个模态引入细微的对抗扰动，使图像与其关联文本之间的语义相似度显著降低。为此，多模态对抗样本通过最小化一个特征相似度损失函数来生成：

$$
\min\ J\left(F_I(v'),\ F_T(t')\right)
\quad \text{s.t.}\quad v' \in \mathcal{B}[v, \epsilon_v],\ t' \in \mathcal{B}[t, \epsilon_t] \tag{1}
$$

其中 $v'$ 与 $t'$ 分别表示图像搜索空间 $\mathcal{B}[v,\epsilon_v]$ 与文本搜索空间 $\mathcal{B}[t,\epsilon_t]$ 内的对抗图文对，$\epsilon_v$ 与 $\epsilon_t$ 分别为图像与文本模态的最大扰动预算。本文采用余弦相似度

$$
\mathrm{Cos}(v', t') = \frac{F_I(v') \cdot F_T(t')}{\|F_I(v')\|\ \|F_T(t')\|}
$$

度量图文对的特征相似度。对对抗图像 $v'$，所加扰动应在给定约束下保持与干净图像 $v$ 的视觉相似性；对对抗文本 $t'$，修改作用于干净文本 $t$ 中的单词，同时不改变人类感知上的原始语义。

## 3.2 SADCA

尽管视觉-语言对抗攻击近期已有进展，现有方法仍存在妨碍迁移性的根本局限。它们依赖静态的跨模态交互，只在固定的语义方向上生成对抗样本，并且主要关注正样本、忽视塑造语义边界的负样本。因此，对抗样本与干净样本的分离程度有限；同时，输入多样性与数据增强未得到充分利用，限制了对语义空间的覆盖。这些局限促使我们提出一个更加动态、对比且具有语义感知的攻击框架。为此，我们提出 SADCA：先把一张干净图像与多条文本描述对齐，得到语义居中的表示；再在迭代式对比框架中同时使用正样本对与负样本对，持续诱导语义错配。通过把样本推离语义中心、拉向负样本，SADCA 生成的对抗样本在语义上更加发散，并能跨多种 VLP 模型与任务迁移。

**动态对比交互（Dynamic Contrastive Interaction）。** 由于图像特征嵌入往往包含大量与对应文本特征无关的信息，这些冗余信息会扭曲相似度计算并导致视觉与文本表示错配 [7]。直接把这类有偏的原始图文对当正样本，可能阻碍对抗样本偏离正确的语义中心，从而限制其迁移性。为此，我们首先在语义空间中对齐干净图像与文本表示，得到语义居中的对齐图像，再把它作为后续图文交互的正样本。具体来说，我们最大化干净图像与干净文本之间的特征相似度，以获得语义居中的正图像：

$$
v_p = \arg\max_{v_p \in \mathcal{B}[v,\epsilon_v]} \sum_{m=1}^{M} \mathrm{Cos}(v, t_m) \tag{2}
$$

其中 $t_m \in \mathcal{T} = \{t_1, t_2, \dots, t_M\}$ 是与干净图像配对的文本描述，$\mathcal{T}$ 表示与该干净图像关联的多条文本描述集合。通过与多个文本特征在语义空间中对齐，可以得到更接近语义中心的正图像表示 $v_p$。正文本集直接采用干净文本集，即 $\mathcal{T}_p = \{t_{p1}, t_{p2}, \dots, t_{pM}\}$。

负样本的选择方式是从数据集中随机抽取 $K$ 个不匹配样本，构造负图像集 $\mathcal{V}_n = \{v_{n1}, v_{n2}, \dots, v_{nK}\}$ 与负文本集 $\mathcal{T}_n = \{t_{n1}, t_{n2}, \dots, t_{nK}\}$。

利用构造的正、负样本对，我们通过对比学习框架引导对抗样本的语义偏离、远离干净语义中心。通过最小化对抗样本与正样本的相似度，同时最大化它们在语义嵌入空间中与负样本的相似度，我们诱导对抗扰动产生语义层面的偏移与歧义。该策略增强跨模态对抗迁移性。具体而言，我们最小化对抗样本与正样本对的特征相似度，并最大化其与负样本对的特征相似度：

$$
\min_{v'_i}\ L\left(v'_i, \mathcal{T}_p, \mathcal{T}_n\right)
= \sum_{m=1}^{M} \mathrm{Cos}(v'_i, t_{pm}) - \lambda \sum_{k=1}^{K} \mathrm{Cos}(v'_i, t_{nk}) \tag{3}
$$

$$
\min_{t'_i}\ L\left(t'_i, v_p, \mathcal{V}_n\right)
= \mathrm{Cos}(v_p, t'_i) - \lambda \sum_{k=1}^{K} \mathrm{Cos}(v_{nk}, t'_i) \tag{4}
$$

其中 $v'_i$ 与 $t'_i$ 表示第 $i$ 次迭代的对抗图像与对抗文本，$\lambda$ 是控制负样本引导过程中影响权重的因子，$L(v'_i, \mathcal{T}_p, \mathcal{T}_n)$ 与 $L(t'_i, v_p, \mathcal{V}_n)$ 分别表示优化对抗图像 $v'_i$ 与对抗文本 $t'_i$ 的损失函数。

此外，为彻底破坏对抗样本的跨模态交互，我们采用动态交互机制，在攻击过程中持续感知并破坏对抗图像与文本之间的语义对齐。具体而言，我们在整个迭代过程中最小化当前对抗图像与对抗文本之间的特征相似度，从而逐步削弱二者的语义一致性：

$$
\min_{v'_i}\ L\left(v'_i, \mathcal{T}'_i, \mathcal{T}_n\right)
= \sum_{m=1}^{M} \mathrm{Cos}(v'_i, t'_{im}) - \lambda \sum_{k=1}^{K} \mathrm{Cos}(v'_i, t_{nk}) \tag{5}
$$

$$
\min_{t'_i}\ L\left(t'_i, v'_i, \mathcal{V}_n\right)
= \mathrm{Cos}(v'_i, t'_i) - \lambda \sum_{k=1}^{K} \mathrm{Cos}(v_{nk}, t'_i) \tag{6}
$$

其中 $v'_i$ 与 $t'_i$ 表示第 $i$ 次迭代的对抗图像与对抗文本。

动态对比交互作用于每次迭代中当前的对抗图像与对抗文本，这意味着两个模态的语义表示都在持续更新，由此产生的梯度方向也随之变化。在每一轮交互中，根据最新的语义状态重新校准对正样本的排斥程度与对负样本的吸引程度，使对抗样本在语义空间中表现出持续的语义漂移，并探索更广的潜在攻击方向。这种迭代式的动态调整不仅增强了梯度多样性，还显著提升了跨模型与跨任务的迁移性。

**语义增强模块（Semantic Augmentation Module）。** 虽然最初为传统图像对抗攻击开发的输入变换策略已被证明能提升视觉-语言攻击的泛化能力，但它们主要在感知层面的图像特征上起作用，忽视了 VLP 模型特有的跨模态语义对齐机制。因此，这些变换难以破坏图像与文本之间的语义匹配过程，导致跨模态迁移性有限、跨模态攻击效果减弱。针对这一局限，我们提出语义增强模块，在保持原始图文标签语义一致性的同时，增强输入语义结构的多样性。该方法能够更有效地破坏 VLP 模型内部的对齐关系。

语义增强模块由图像局部语义增强与文本混合语义增强两方面组成。具体来说，图像局部语义增强放大图像中的局部语义区域，引导攻击关注更细粒度的语义信息。给定对抗图像 $v'$，我们构造一组局部语义增强图像 $\mathcal{V}'_{sa}$，其中每张图像由随机裁剪并缩放局部区域生成；再对每张图像施加随机图像增强函数 $A \in \mathcal{A} = \{\mathrm{Rotate}, \mathrm{Brightness}, \mathrm{Flip}, \dots\}$，该函数从一组多样化增强操作中选取。图像局部语义增强过程可形式化为：

$$
\mathcal{V}'_{sa} = \left\{ A_s\left(\mathrm{Resize}\left(\mathrm{Crop}(v'; r_s)\right)\right) \right\}_{s=1}^{S} \tag{7}
$$

其中 $r_s \sim U(0.4, 0.8)$ 表示比例因子，即裁剪区域面积相对于原图面积的比例。文本混合语义增强通过组合多条文本描述形成更广泛的语义表示，从而增强语义多样性，促进语义空间中图像与文本特征的不一致。具体来说，它从对抗文本集 $\mathcal{T}'$ 中随机选取并拼接文本样本对，得到新的增强文本集 $\mathcal{T}'_{sa}$：

$$
\mathcal{T}'_{sa} = \left\{ t_s = \mathrm{Concat}(t'_i, t'_j)\ \middle|\ t'_i, t'_j \in \mathcal{T}',\ i \neq j \right\}_{s=1}^{S} \tag{8}
$$

语义增强模块在保持整体语义一致性的同时增加了语义表示的多样性，使攻击能够在更广的语义空间中破坏跨模态交互，有助于缓解过拟合并提升对抗样本的迁移性。SADCA 的整体流程见算法 1。

---

**Algorithm 1 SADCA**

输入：图像编码器 $F_I$、文本编码器 $F_T$、数据集 $\mathcal{D}$、图文对 $\{v, t\}$、配对文本数 $M$、对抗图像生成迭代步数 $J$、步长 $\alpha$、动量因子 $\mu$、动态交互步数 $I$、负样本数 $K$、负样本权重因子 $\lambda$、语义增强数量 $S$。
输出：对抗图像 $v'$ 与对抗文本 $t'$。

1. 由 $\mathcal{D}$ 构造文本集 $\mathcal{T} = \{t_1, t_2, \dots, t_M\}$
2. 构造负图像集 $\mathcal{V}_n$ 与负文本集 $\mathcal{T}_n$
3. $v_p = \arg\max \sum_{m=1}^{M} \mathrm{Cos}(v, t_m)$
4. $v'_0 = v,\ \mathcal{T}'_0 = \mathcal{T},\ g_0 = 0$
5. **for** $i = 0$ to $I-1$ **do**
6. $\quad L_t = L(t'_{im}, v'_i, I_n) + L(t'_{im}, v_p, I_n)$（原文如此，`I_n` 未定义）
7. $\quad \mathcal{T}'_{i+1} = \{ t'_{(i+1)m} = \arg\min L_t \}_{m=1}^{M}$
8. $\quad$ **for** $j = 0$ to $J-1$ **do**
9. $\qquad$ 由式 (7) 从 $v'_{ij}$ 生成 $\mathcal{V}'_{sa}$
10. $\qquad$ 由式 (8) 从 $\mathcal{T}'_{i+1}$ 生成 $\mathcal{T}'_{sa}$
11. $\qquad L_v = L(\mathcal{V}'_{sa}, \mathcal{T}_p, \mathcal{T}_n) + L(\mathcal{V}'_{sa}, \mathcal{T}'_{sa}, \mathcal{T}_n)$
12. $\qquad g_{i(j+1)} = \mu \cdot g_{ij} + \frac{\nabla L_v}{\|\nabla L_v\|}$
13. $\qquad v'_{i(j+1)} = \mathrm{clip}_{v,\epsilon_v}\left(v'_{ij} + \alpha \cdot \mathrm{sign}(g_{i(j+1)})\right)$
14. $\quad$ **end for**
15. **end for**
16. **return** $v' = v'_{IJ},\ t' = t'_I$
