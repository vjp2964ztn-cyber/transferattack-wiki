# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/paper.pdf#page=1)

基于迁移的对抗攻击利用代理模型生成对抗样本，以误导黑盒受害模型。除扰动生成之外，迁移性从根本上受初始化、代理适配与梯度动态三者耦合的支配。我们从双层极小极大（Bilevel-Minimax）的视角重新审视这一问题，并实现为 BMAT（Bilevel-Minimax Adversarial Transfer，双层极小极大对抗迁移）。双层形式刻画了初始化与扰动之间的依赖关系，而内层极小极大问题则提升代理的鲁棒性，以获得跨架构泛化能力。在算法上，我们设计了一个自下而上的集成求解器，结合 Soft Weight Modulator（软权重调制器）与 Implicit Gradient Approximator（隐式梯度近似器），实现初始化、代理适配与扰动优化之间的三元耦合。我们进一步对所提双层极小极大框架的优化动态给出了理论洞见。在分类与分割基准上的大量实验表明，BMAT 在 30 余个受害模型上超过 10 余个强基线，同时改善架构内与跨架构迁移，并使 mIoU 最多下降 2 倍。代码见 https://github.com/callous-youth/BMAT。

**关键词**：迁移攻击 · 双层极小极大优化 · 分类 · 语义分割

**译注**：摘要中的「up to a 2× mIoU reduction（mIoU 最多下降 2 倍）」对应实验中的最好一档（以 Segformer 为代理时 CNN 受害模型上约减半），并非所有设定下的普遍效果；「10+ 强基线」「30+ 受害模型」是作者的说法。摘要中的「%」口径需参照速览：正文的平均增益 23.28% 是相对增长率，绝对增量约 +5.07 点。
