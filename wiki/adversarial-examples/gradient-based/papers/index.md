# Gradient-based 论文

> 本层规则：[spec.md](spec.md)；未写明的条款继承上层。

此处按原始标题列出 `type: Gradient-based` 的论文。每篇论文的索引直达 PDF、章节与已归档图表。阅读时重点核对梯度估计、更新规则与迭代预算。

## 目录

* [Adversarial Examples in the Physical World](adversarial-examples-in-the-physical-world/index.md) - ICLR 2017 Workshop 论文。把打印出来的对抗图像用手机拍下来再喂给 ImageNet 分类器，验证对抗样本在物理世界里仍然有效；方法侧给出 basic iterative method（I-FGSM）与 least-likely class 迭代。
* [Boosting Adversarial Attacks with Momentum](boosting-adversarial-attacks-with-momentum/index.md) - 作者在迭代式对抗样本方法中引入动量，并用单模型与集成评估研究其对跨模型迁移的影响。
* [Boosting the transferability of adversarial attacks with global momentum initialization](boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/index.md) - ESWA 2024 论文。用 P=5 步、步长放大 S=10 的预收敛动量作为正式攻击的初始动量（GI），只改动量历史状态；表 8 在基线同样跑满 P+T 步后仍领先 13.2 点。
* [Explaining and Harnessing Adversarial Examples](explaining-and-harnessing-adversarial-examples/index.md) - ICLR 2015 论文。把对抗样本的成因归到高维线性而非非线性，由此得到单步的 fast gradient sign method，并用对抗训练把对抗样本上的错误率从 89.4% 压到 17.9%。
* [Improving Adversarial Transferability with Local Perturbation Augmentation](improving-adversarial-transferability-with-local-perturbation-augmentation/index.md) - Abstract 的 PDF 定位与阅读记录。
* [Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks](nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/index.md) - ICLR 2020 论文。提出 NI-FGSM 与尺度不变攻击方法 SIM，并在 ImageNet 上比较单模型和集成模型生成的对抗样本的迁移性。
