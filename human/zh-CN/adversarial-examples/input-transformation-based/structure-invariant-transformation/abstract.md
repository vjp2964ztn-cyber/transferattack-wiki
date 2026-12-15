# 摘要

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/paper.pdf#page=1)

鉴于深度神经网络（DNN）对对抗样本的严重脆弱性，在安全敏感的应用中，迫切需要一种有效的对抗攻击来揭示 DNN 的缺陷。作为一类主流的黑盒对抗攻击，现有的基于迁移的攻击仍然达不到与白盒攻击相当的性能。在这类方法中，基于输入变换的攻击在提升迁移性方面表现出了显著的有效性。在本工作中我们发现，现有的基于输入变换的攻击是对整幅图像做全局变换，导致变换后图像的多样性有限。我们假设：变换后的图像越多样，迁移性越好。因此，我们研究如何对输入图像局部地施加各种变换，以在保持图像结构的同时提升这种多样性。为此，我们提出一种新的基于输入变换的攻击，称为结构不变变换（Structure Invariant Transformation，SIA）[译注：此处原文摘要写作 SIA，但正文把变换记为 SIT、把攻击记为 SIA，摘要疑为笔误]，它对每个图像块施加一种随机图像变换，从而构造出一组多样的图像用于梯度计算。在标准 ImageNet 数据集上的大量实验表明，SIA 在基于 CNN 与基于 Transformer 的模型上都表现出远优于现有最先进（SOTA）输入变换类攻击的迁移性，体现了它在提升迁移性上的普适性与优越性。代码见 https://github.com/xiaosen-wang/SIT 。
