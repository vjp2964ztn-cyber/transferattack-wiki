# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=1)

已知可迁移对抗样本会在实际的黑盒攻击场景中造成威胁。一种提升迁移性的有效做法是使用积分梯度（integrated gradients, IG），这一技术原本用于模型可解释性。本文发现，现有基于 IG 的攻击由于直接照搬模型可解释性中的 IG 实现，迁移性受限。针对这一限制，我们聚焦 IG 的积分路径，并从三个方面对其进行细化：多重性（multiplicity）、单调性（monotonicity）与多样性（diversity），且有理论分析支撑。我们提出多重单调多样积分梯度（Multiple Monotonic Diversified Integrated Gradients, MuMoDIG）攻击，它能在不同 CNN、ViT 模型与防御上生成高迁移性的对抗样本。实验验证表明，MuMoDIG 相较最新的基于 IG 的攻击最高提升 37.3%，相较其他先进攻击最高提升 8.4%。总体而言，我们的研究表明，把已有技术迁移过来提升迁移性可能需要非平凡的工作。代码见 https://github.com/RYC-98/MuMoDIG。
