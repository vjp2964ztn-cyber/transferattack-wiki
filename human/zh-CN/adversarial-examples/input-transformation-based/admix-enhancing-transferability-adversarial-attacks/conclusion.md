# 5. 结论

[中文目录](index.md) · [原始 PDF 第 8 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/admix-enhancing-transferability-adversarial-attacks/paper.pdf#page=8)

本文提出一种新的输入变换方法 Admix，用于提升所构造对抗样本的迁移性。具体而言，对每张输入图像，我们随机采样一组来自其他类别的图像，并把每张采样图像的一小部分掺混进原始图像，从而构造出一组多样的图像，同时仍使用原始标签进行梯度计算。广泛的评估表明，所提出的 Admix 攻击方法比现有有竞争力的基于输入变换的攻击具有好得多的对抗迁移性，同时在白盒设定下保持高攻击成功率。我们认为，admix 操作是对抗学习中数据增强的一种新范式：掺混后的图像更靠近决策边界，能提供迁移性更强的对抗样本。我们希望这种采纳其他类别信息的 Admix 攻击能为对抗攻击的潜在方向提供启发。
