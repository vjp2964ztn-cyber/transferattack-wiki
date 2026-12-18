# 1. 引言

[中文目录](index.md) · [原始 PDF 第 1 页](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/paper.pdf#page=1)

深度神经网络（DNN）已知容易受到对抗攻击：只需对输入样本做轻微改动，就能使模型预测出错（Szegedy et al. 2014；Goodfellow, Shlens, and Szegedy 2015）。对抗攻击可分为白盒攻击与黑盒攻击。白盒攻击假设目标模型的全部信息都是透明的。相比之下，黑盒攻击（Wang and He 2021；Brendel, Rauber, and Bethge 2018；Ren et al. 2024）因缺少模型细节而更具挑战性。尤其是可迁移黑盒攻击（Liu et al. 2017）甚至无法访问目标模型的输出，只能依赖在已知代理模型上生成的对抗样本的迁移性。为在实际场景中评估并进而提升 DNN 模型的鲁棒性，已有多种可迁移攻击被提出（Long et al. 2022；Wu et al. 2020；Zhao, Liu, and Larson 2021）。

最近，若干可迁移攻击（Huang and Kong 2022；Ma et al. 2023）把积分梯度（integrated gradients, IG）（Sundararajan, Taly, and Yan 2017）的思想从模型可解释性任务迁移过来。IG 原本沿给定路径把模型的预测归因到输入特征上。在可迁移攻击中，IG 的累积效应使对抗梯度获得稳定的更新方向，从而显著提升迁移性。特别是，现有基于 IG 的攻击直接采用了依赖单一路径的 IG 实现。

然而本文表明，这种直接照搬在很大程度上限制了基于 IG 的攻击的迁移性，因为算出的梯度容易受输出流形高曲率位置的影响（Kapishnikov et al. 2021）。为解决这一限制，我们提出从三个关键方面细化积分路径：多重性、单调性与多样性。首先，我们做理论分析表明，直接采用任意多条积分路径反而会因路径与梯度之间的冲突而损害迁移性；因此必须保证路径的单调性，具体通过新提出的下界量化（Lower Bound Quantization, LBQ）方法实现。其次，基于「路径上插值点之间的余弦相似度过高、不足以规避过拟合」这一发现，我们提出用复合输入变换来增加路径多样性。

![图 1：MuMoDIG 与 MIG 在目标模型 PiT-T 上的模型归因对比](../../../../../wiki/adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/assets/fig1-attribution.png)

按上述步骤，我们最终提出多重单调多样积分梯度（Multiple Monotonic Diversified Integrated Gradients, MuMoDIG）攻击，它能生成高迁移性的对抗样本。如图 1 所示，与最新基于 IG 的攻击 MIG（Ma et al. 2023）相比，MuMoDIG 生成样本的归因更集中在图像背景而非前景物体上。这解释了我们的对抗样本为何比 MIG 更强地扰乱目标模型的预测。

综上，我们的主要贡献如下：

- 我们证明现有基于 IG 的攻击因直接采用单一积分路径而迁移性受限；通过从多重性、单调性与多样性三个关键方面细化积分路径来解决这一问题。
- 我们提出一种新的可迁移攻击 MuMoDIG，并做全面分析支撑其设计。特别是为强制单调性，我们提出下界量化（LBQ）方法。
- 我们在 ImageNet 上针对多种 CNN、ViT 模型与常见防御做了大量实验，验证 MuMoDIG 的优越性。结果显示，MuMoDIG 相较最新基于 IG 的攻击最高提升 37.3%，相较其他先进攻击最高提升 8.4%。
