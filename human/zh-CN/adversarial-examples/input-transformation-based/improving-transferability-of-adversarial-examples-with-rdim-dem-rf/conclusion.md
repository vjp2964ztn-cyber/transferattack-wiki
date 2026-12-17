# 5. 结论

[中文目录](index.md) · [原始 PDF 第 14 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/paper.pdf#page=14)

本文提出一个三阶段流程：重缩放多样性输入（RDIM）、多样性集成（DEM）与区域拟合，三者协同生成可迁移的对抗样本。我们首先探讨 DIM 与 TIM 之间的内部关系，并提出更适合刻画这一关系的 RDIM。与 TIM 结合后，RDIM 能在梯度信息损失与条纹需求之间的矛盾中取得平衡。随后我们提出 DEM——RDIM 的多尺度版本——为 TIM 生成具有不同数量竖直和水平条纹的多尺度梯度。在前两步之后，我们在迭代过程中把值拟合转变为区域拟合。RDIM 与区域拟合不需要额外的运行时间，且这三个步骤可以很好地集成到其他攻击中。我们的最佳攻击 RF-DE-TIM 平均以 93% 的成功率骗过六个黑盒防御，高于最先进的多模型攻击。我们希望这些关于攻击方法的发现能为对抗攻击的未来研究方向带来启发。
