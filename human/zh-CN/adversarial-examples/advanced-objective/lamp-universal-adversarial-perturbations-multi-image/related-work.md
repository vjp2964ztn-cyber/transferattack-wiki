# 相关工作

[中文目录](index.md) · [原始 PDF 第 2 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=2)

**多模态对抗攻击。** 随着 CLIP [Radford et al. 2021]、BLIP [Li et al. 2022b] 等视觉-语言模型的流行，研究者开始通过设计对抗攻击策略来评估其鲁棒性。Xu et al. [2018] 证明迭代的像素级扰动能有效欺骗视觉问答模型。在此基础上，Agrawal et al. [2018]、Shah et al. [2019] 提出了针对多模态模型文本模态的攻击。更近期的方法，如 Co-Attack [Zhang, Yi, and Sang 2022] 和 SGA [Lu et al. 2023]，探索在视觉与文本模态上的联合扰动。

**通用对抗攻击。** 对抗攻击研究主要关注实例特定的方法，覆盖单模态 [Szegedy et al. 2013, Kim and Ghosh 2019] 与多模态 [Xu et al. 2018, Zhang, Yi, and Sang 2022] 设定下的白盒与黑盒假设。相比之下，通用对抗扰动（UAPs）[Moosavi-Dezfooli et al. 2017, Mopuri, Ganeshan, and Babu 2018] 提供了更实用、与样本无关的替代方案。UAPs 已在图像 [Hayes and Danezis 2018, Khrulkov and Oseledets 2018] 和文本 [Xue et al. 2024, Wallace et al. 2019] 领域得到广泛研究，但在视觉-语言预训练（VLP）模型和多模态大语言模型（MLLMs）上的应用仍然有限。UAP-VLP [Zhang, Huang, and Bai 2024] 与 Doubly-UAP [Kim, Kim, and Kim 2024] 通过子区域优化和注意力操纵，针对纯图像 UAPs。CPGC-UAP [Fang et al. 2025] 用生成器把 UAPs 扩展到两种模态；DO-UAP [Yang et al. 2024] 采用直接优化以提高效率，但仅限于单图输入。Jailbreak-MLLM [Schaeffer et al. 2025] 通过攻击 MLLM 集成来提升迁移性。

**多图对抗攻击。** 现有方法利用 MLLM 的多图能力构造复合对抗攻击。AnyDoor [Lu et al. 2024] 展示了 UAPs 在攻击视频中随机选取帧时的有效性。MLAI [Hao et al. 2025] 生成多张场景感知的对抗图像，用作协同对抗攻击。Broomfield et al. [2024] 则把有害文本切分成多张排版图像，以利用 MLLM 的多图能力。Wang et al. [2025] 通过提供少样本对抗图像与文本作为上下文，探索多模态上下文攻击。然而，这些方法都没有考虑面向 MLLM 中交错图像子集的通用对抗攻击方法。
