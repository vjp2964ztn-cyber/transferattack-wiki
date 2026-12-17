# 6. 结论

[中文目录](index.md) · [原始 PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/paper.pdf#page=8)

本文提出一种新的对抗样本生成方法，即 US-MM 方法。US 方法把尺度变化统一到上界与下界之间的范围内，从而细化了尺度变换。MM 方法把 mixup 策略从线性加法改进为混合掩码方法，同时考虑源图像与混合图像的取值范围。MM 方法还考虑了混合图像在正方向与负方向上的影响。消融实验考察了超参数的影响，验证了 US 方法与 MM 方法的有效性。对比实验结果清楚表明，所提出方法在对抗迁移性上具有优越性能。未来，我们尝试从模型空间、样本空间与特征空间三个方向对对抗迁移性的性质做理论分析，给出更详细的解释。
