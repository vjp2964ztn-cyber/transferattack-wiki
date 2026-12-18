# 2. 相关工作

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=2)

## 可迁移攻击

可迁移攻击因其实际可用性而得到广泛研究。动量迭代法（Momentum Iterative Method, MIM）（Dong et al. 2018）在每次迭代中加入动量项。多样性输入法（Diversity Input Method, DIM）使用填充与缩放的输入变换。跳跃梯度法（Skip Gradient Method, SGM）（Wu et al. 2020）缩放流经残差模块的梯度，以减少对代理模型的过拟合。Pay No Attention and Patch Out（PNAPO）（Wei et al. 2022）截断来自注意力分支的梯度，并随机遮盖输入块以缓解过拟合。关于五类典型可迁移攻击的详尽综述见 Zhao et al. (2023)。

进一步提升迁移性的常见做法是组合不同操作，例如多种图像变换与梯度修改。具体而言，频谱模拟攻击（Spectrum Simulation Attack, SSA）（Long et al. 2022）结合随机高斯噪声与频谱遮罩；梯度相关性攻击（Gradient Relevance Attack, GRA）（Zhu et al. 2023）借助带噪输入调整梯度方向，使用梯度相关性框架与衰减指标；结构不变攻击（Structure Invariant Attack, SIA）（Wang, Zhang, and Zhang 2023）把十种不同图像变换构成的变换库作用于输入的多个局部区域。

## 积分梯度

基于梯度的归因方法在模型可解释性方面表现出色，能产生与人类视觉一致的可视化结果。积分梯度（Integrated Gradients, IG）（Sundararajan, Taly, and Yan 2017）沿一条从给定黑色基线图像到输入的直线，把模型预测归因到输入上。模糊积分梯度（Blur Integrated Gradients, BlurIG）（Xu, Venugopalan, and Sundararajan 2020）考虑由一列模糊基线图像生成的路径。引导积分梯度（Guided Integrated Gradients, GIG）（Kapishnikov et al. 2021）认为 DNN 输出流形的高曲率会产生较大的梯度，显著影响最终归因值；为解决该问题，GIG 采用自适应路径方法。重要方向梯度积分（Important Direction Gradient Integration, IDGI）（Yang, Wang, and Bilgic 2023）进一步改善与人类视觉体验的一致性：它把原始梯度拆成噪声梯度与重要梯度，只用重要梯度做归因。

最近，若干研究把 IG 引入可迁移攻击（Huang and Kong 2022；Ma et al. 2023）。其中最新的 MIG（Ma et al. 2023）通过加入动量项取得高迁移性。本工作沿这一研究方向，专门通过细化积分路径来解决现有基于 IG 的攻击存在的问题。
