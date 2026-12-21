# 1 引言

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=1)

对抗攻击 [2,26,34,50,83] 构造人眼不可察觉的扰动以误导深度神经网络，对现实世界的视觉系统 [1,5,24,64] 构成严重威胁。其中，基于迁移的对抗攻击尤其值得关注：它们针对代理模型生成对抗样本（Adversarial Examples，AEs），这些样本在无需查询访问的情况下即可迁移到未知的受害模型 [12,72,80]。这一黑盒特性使迁移攻击既具备高度实用性，又难以防御 [28,35,37,58]。

已有方法从多个角度探索迁移性，例如修改代理结构 [32,61,75,79]、输入变换技术 [43,53,80]、以及基于动量的策略 [12,41]。一些基于集成的方法 [3,37] 通过利用多个代理模型的集成梯度来提升迁移性。另有研究 [54,56,71] 采用更强的代理模型来探索迁移性，但往往以额外训练与任务特定的损失设计为代价。少数工作 [15,17] 通过定制方案探索初始化的作用，通常以手工方式组合数据增广与代理集成。然而，大多数方法仍只优化孤立的因素（如扰动设计或代理结构），而把其他变量视为固定或启发式设定。这种碎片化的处理无法捕捉初始化、扰动与代理适配之间的交互动态，限制了迁移性与优化效率。

我们主张，迁移性从根本上源于以下三者的三元耦合交互：初始化扰动（initialization perturbation，IP）——它播下攻击轨迹的种子并决定所探索的扰动区域；对抗扰动——它利用模型特有的脆弱性；以及代理参数——它塑造梯度地形。当这些变量被独立调优时，攻击动态常退化为在代理上的标准白盒过程，过拟合代理特有的伪影，而不是促进跨模型迁移。已有方法大多采用逐因素与启发式的设计，导致优化动态碎片化。这种解耦范式带来两个关键局限：（i）优化动态失配——分别调优的变量无法产生一致的跨模型迁移行为；（ii）缺乏统一的优化表述来系统刻画并协调这些相互依赖的因素。这些观察引出一个根本问题：如何开发一个统一的优化框架，显式建模并联合协调这些交互因素，从原理上提升迁移性？

![图 1：损失景观（左上）、分类（左下）与分割（右）](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-02-image-01.png)

**图 1**：景观（左上）：我们沿符号梯度方向 ι 与随机方向 o、以原始图像 u 为中心可视化损失 L(u + xι + yo)。与 VTA 相比，BMAT 到达更高损失区域，具有更强的跨模型迁移行为。分类（左下）：BMAT 在 ImageNet [65] 上以 16 个基础攻击、跨 10 个受害模型取得 26.2% 的 ASR 增益。分割（右）：BMAT 在 ADE20K [90] 上使 mIoU 降低 46.4%，在 Cityscapes [11] 上降低 43.7%。

**译注**：图 1 的「26.2% 增益、16 个基础攻击」与正文 §4.1 的「23.28%、24 个组合」在组合数与幅度上都不一致，原文未给 Fig 1 的组合清单。这里的 26.2% 是图注说法，能否作为精确增益引用须见速览「待核」。图注中的 46.4% / 43.7% 是 mIoU 的相对下降比例，与摘要「2× mIoU reduction」是同一组结果的不同表述（mIoU 约减半即相对降约 43–46%）。

<!-- 归档图片索引 -->

<details>
<summary>本章归档图片（3 张，含提取碎片；原图按 PDF 顺序编号）</summary>

![page-02-image-01.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-02-image-01.png)
![page-02-image-04.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-02-image-04.png)
![page-02-image-05.png](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/assets/page-02-image-05.png)

</details>
