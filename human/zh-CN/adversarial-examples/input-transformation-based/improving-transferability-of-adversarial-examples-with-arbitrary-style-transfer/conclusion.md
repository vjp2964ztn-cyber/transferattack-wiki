# 5. 结论

[中文目录](index.md) · [原始 PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/paper.pdf#page=8)

受「领域偏差会影响正常训练模型泛化能力」这一事实启发，我们假设它也可能影响对抗样本的迁移性。然而，我们发现现有基于输入变换的方法主要采用同一源域内的变换数据，这可能限制对抗迁移性。基于这一发现，我们提出一种新的攻击方法——风格迁移方法（Style Transfer Method，STM）：它使用任意风格迁移网络把数据变换到不同域，以增强对抗迁移性。为保持语义一致性、避免风格化图像误导代理模型并在迭代过程中产生不精确梯度，我们细调风格迁移网络，并把原始图像的内容与其风格变换图像混合。我们的方法可以与现有基于输入变换的方法很好地结合，进一步提高对抗迁移性。在 ImageNet-compatible 数据集上的实证结果表明，与当前最优的基于输入变换的攻击相比，我们的 STM 在正常训练模型与对抗训练模型上都能取得更高的攻击成功率，并在非目标攻击与目标攻击上都表现优异。
