# 2. 相关工作

[中文目录](index.md) · [原始 PDF 第 3 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/paper.pdf#page=3)

本节简要回顾相关的黑盒攻击方法。把对抗扰动生成过程视为一个优化问题，基于梯度的方法通常利用现有优化算法提升对抗样本的可迁移性 [10, 19, 18, 39, 6, 22, 42]。

对于网络中间阶段，已有工作提出扰动中间特征空间以提升黑盒方法的可迁移性。可迁移对抗扰动（Transferable Adversarial Perturbations，TAP）[49] 最大化干净图像与其对抗版本在所有隐层之间的距离。为搜索具有更好可迁移性的扰动，中间层攻击（Intermediate Level Attack，ILA）[13] 最大化对抗样本在特定隐层上沿某个引导方向的标量投影。受 ILA [13] 启发，[21] 利用基线攻击产生的辅助样本作为后一阶段的方向引导，得到可迁移性更好的对抗样本。

对于网络输入阶段，可利用输入增广同时促进鲁棒性与可迁移性。EOT [2] 采用这一原则，通过单形式仿射变换增广生成鲁棒对抗样本。输入多样性方法（Diverse Input Method，DIM）[47] 以固定概率对输入施加随机缩放与填充，进一步证明了输入增广的有效性。尺度不变方法（Scale-Invariant Method，SIM）[22] 在输入图像的多尺度副本集成上丰富梯度信息，生成可迁移性更强的对抗样本。
