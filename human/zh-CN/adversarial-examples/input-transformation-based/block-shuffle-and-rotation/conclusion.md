# 5. 结论

[中文目录](index.md) · [原始 PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/paper.pdf#page=8)

直观上，对抗样本在不同模型上具有一致的注意力热图会有更好的迁移性。然而，我们发现现有的基于输入变换的攻击往往在各种模型上导致不一致的注意力热图，限制了迁移性。为此，我们提出一种新的基于输入变换的攻击，称为块打乱与旋转（block shuffle and rotation，BSR），它在若干具有不同注意力热图的变换图像上优化扰动，以消除各种模型之间注意力热图的方差。在 ImageNet 数据集上的实证评估表明，在各种攻击设定下 BSR 取得了比 SOTA 攻击更好的迁移性。我们希望我们的方法能通过生成在不同模型上具有更稳定注意力热图的对抗样本，为提升迁移性提供新的洞见。
