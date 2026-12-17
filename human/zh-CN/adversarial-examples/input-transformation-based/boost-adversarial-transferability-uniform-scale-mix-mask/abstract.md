# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=1)

从代理模型生成的对抗样本往往具备欺骗其它黑盒模型的能力，这种性质称为迁移性。近期研究致力于提升对抗迁移性，其中输入变换是最有效的方法之一。然而，现有的输入变换方法存在两个问题：其一，某些方法（如尺度不变方法 SIM）采用指数递减的尺度不变参数，降低了在多个尺度上生成有效对抗样本的适应性；其二，大多数 mixup 方法只是把候选图像与源图像线性组合，削弱了特征融合的效果。为解决这两点，我们提出一个名为**均匀尺度与混合掩码方法（Uniform Scale and Mix Mask Method, US-MM）**的框架，用于生成对抗样本。均匀尺度方法用一个线性因子探索扰动的上界与下界，把尺度副本的负面影响降到最低。混合掩码方法以非线性方式把掩码引入混合过程，显著提升了混合策略的有效性。我们通过消融实验验证 US-MM 各组件的有效性，并考察超参数的影响。在标准 ImageNet 数据集上的实证评测表明，相比当前最优方法，US-MM 的迁移攻击成功率平均高出 7%。
