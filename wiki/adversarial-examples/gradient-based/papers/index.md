# Gradient-based 论文

> 本层规则：[spec.md](spec.md)；未写明的条款继承上层。

此处按原始标题列出 `type: Gradient-based` 的论文。每篇论文的索引直达 PDF、章节与已归档图表。阅读时重点核对梯度估计、更新规则与迭代预算。

## 目录

* [Adversarial Examples in the Physical World](adversarial-examples-in-the-physical-world/index.md) - ICLR 2017 Workshop 论文。把打印出来的对抗图像用手机拍下来再喂给 ImageNet 分类器，验证对抗样本在物理世界里仍然有效；方法侧给出 basic iterative method（I-FGSM）与 least-likely class 迭代。
* [Boosting Adversarial Attacks with Momentum](boosting-adversarial-attacks-with-momentum/index.md) - CVPR 2018。给迭代攻击加动量项与 L1 归一化梯度，在 ε=16/255、T=10 下把四个代理模型的黑盒成功率均值抬到 I-FGSM 的 2.15–2.36 倍，白盒仍近 100%；集成后打 Inc-v3\_ens4 达 40.3%。是全库「MI-FGSM 设定」的出处。
* [Boosting the transferability of adversarial attacks with global momentum initialization](boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/index.md) - ESWA 2024 论文。用 P=5 步、步长放大 S=10 的预收敛动量作为正式攻击的初始动量（GI），只改动量历史状态；表 8 在基线同样跑满 P+T 步后仍领先 13.2 点。
* [Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks](enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/index.md) - 摘要提出 FPA：在 CNN 的卷积层前插一个零参数零 FLOP 的虚拟层，把选中特征图的空间位置整幅重排，用置换策略 R（随机）与 N（邻域）模拟长程依赖；声称在 14 个目标上取得 CNN 7.68、ViT 14.57、MLP 14.48 的最大绝对增益。
* [Explaining and Harnessing Adversarial Examples](explaining-and-harnessing-adversarial-examples/index.md) - ICLR 2015 论文。把对抗样本的成因归到高维线性而非非线性，由此得到单步的 fast gradient sign method，并用对抗训练把对抗样本上的错误率从 89.4% 压到 17.9%。
* [Improving Adversarial Transferability with Local Perturbation Augmentation](improving-adversarial-transferability-with-local-perturbation-augmentation/index.md) - Abstract 的 PDF 定位与阅读记录。
* [Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks](learning-with-bilevel-minimax-optimization/index.md) - 摘要：BMAT 把迁移攻击重构成双层极小极大，耦合初始化、代理适配与梯度动态，称跨 30+ 受害模型超过 10+ 基线、mIoU 最多降 2 倍。
* [Strong Transferable Adversarial Attacks via Ensembled Asymptotically Normal Distribution Learning](multianda/index.md) - Abstract 的 PDF 定位与阅读记录。
* [Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks](nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/index.md) - ICLR 2020。NI-FGSM 用 Nesterov 前瞻取代普通动量，零额外反传（BP=10）；SIM 用 5 个缩小尺度副本把 BP 抬到 50。两者叠加后 Inc-v3 单代理打 Inc-v3\_ens3 从 24.0 到 51.8，7 模型集成下六防御平均 90.3%（其中 RS 只有 71.4）。
* [Improving Integrated Gradient-based Transferable Adversarial Examples by Refining the Integration Path](refining-integration-path-for-integrated-gradient-attacks/index.md) - Abstract 的 PDF 定位与阅读记录。
* [Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets](skip-gradient-method/index.md) - Abstract 的 PDF 定位与阅读记录。
* [Staircase Sign Method for Boosting Adversarial Attacks](staircase-sign-method/index.md) - Abstract 的 PDF 定位与阅读记录。
* [Transferable Adversarial Attack based on Integrated Gradients](transferable-attack-based-on-integrated-gradients/index.md) - Abstract 的 PDF 定位与阅读记录。
