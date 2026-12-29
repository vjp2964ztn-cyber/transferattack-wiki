# 附录

[中文目录](index.md) · [原始 PDF 第 11 页](../../../../../wiki/adversarial-examples/ensemble-based/papers/svre/paper.pdf#page=11)

## A. 训练时间分析

与 Ens 相比，SVRE 引入了一个额外的循环，为构造对抗样本带来额外开销。复杂度与总查询次数成正比，因此 SVRE 是 Ens 的 (2M + n)/n 倍，其中 M（M = 16）是内层更新频率，n（n = 4）是集成模型数。注意，其他提升对抗迁移性的工作也会引入额外开销。例如，SIM [16] 为查询制作输入的 m = 5 份副本，VT [31] 采样 N = 20 个邻域做方差调优，Admix [32] 从其他类别随机采样 m_2 = 3 张图像并对每张图像复制 m_1 = 5 次。考虑到性能的提升，额外的时间开销是可以接受的。

**译注**：按 M = 16、n = 4 计算，(2M + n)/n = 36/4 = 9，与正文第 4.5 节的「9 times」一致。该计数假设内层每个迭代步在 x̃_m 与 x^adv_t 两处各算一次 J_k 的梯度（2M 次）；∇_x J_k(x^adv_t, y) 对每个模型是固定值，若缓存只需 K 次。

## B. SVRE 与其他先进方法结合

为展示 SVRE 与最先进黑盒对抗攻击相比如何，我们进一步把 SVRE 与 Admix [32]——当时最新的黑盒攻击方法——结合，展示 SVRE 如何促进其性能。具体来说，我们分别用 SVRE-Admix-TI-DIM 与 Ens-Admix-TI-DIM 在 Inc-v3、Inc-v4、IncRes-v2 与 Res-152 的集成上生成对抗样本，并在三个对抗训练模型上测试；而基方法 Admix-TIM-DIM（原文如此，按上下文应为 Admix-TI-DIM）在 Inc-v3 模型上构造对抗样本。

结果汇总在表 4 中。可以看到，Ens-Admix-TI-DIM 的集成攻击迁移性远高于 Admix-TI-DIM，而我们的 SVRE-Admix-TI-DIM 进一步提升性能。

**表 4.** 以 Admix-TI-DIM 为基方法时，针对三个对抗训练模型的黑盒攻击成功率（%）。

| 攻击方法 | Inc-v3_ens3 | Inc-v3_ens4 | IncRes-v2_ens | 平均 |
| --- | --- | --- | --- | --- |
| Admix-TI-DIM | 80.8 | 78.9 | 63.2 | 74.3 |
| Ens-Admix-TI-DIM | 96.5 | 96.4 | 93.6 | 95.5 |
| SVRE-Admix-TI-DIM | 98.6 | 98.3 | 96.8 | 97.9 |

## C. 构造样本的可视化

在图 6 中，我们分别可视化六张随机选取的原始图像及其由 Ens-MI-FGSM 与 SVRE-MI-FGSM 构造的对抗样本。对抗样本在 Inc-v3、Inc-v4、IncRes-v2 与 Res-152 模型的集成上构造。图中显示，我们的 SVRE 方法构造的对抗样本对人眼不可察觉。

![图 6 · 原始图像（第 1 行）、Ens-MI-FGSM（第 2 行）与 SVRE-MI-FGSM（第 3 行）的示例图网格](../../../../../wiki/adversarial-examples/ensemble-based/papers/svre/assets/page-11-image-01.png)

**图 6.** 分别由 Ens-MI-FGSM 与 SVRE-MI-FGSM 生成的对抗样本。对抗样本在 Inc-v3、Inc-v4、IncRes-v2 与 Res-152 模型的集成上构造。

**译注**：

- 正文写「六张随机选取的原始图像」，但图 6 实际只有 **4 列**（熊猫、蝴蝶、穹顶、棕榈树），每列自上而下为 Raw image、Ens-MI-FGSM、SVRE-MI-FGSM；行标签竖排在图的左侧。归档图片 `page-11-image-01.png` 就是这张 3 行 × 4 列的网格。
- 图 6 中没有 ASR、扰动幅度或感知指标，只能作定性展示。
- 表 4 的 Admix-TI-DIM 是在单模型 Inc-v3 上生成的，Ens-Admix-TI-DIM 与 SVRE-Admix-TI-DIM 是在 4 模型集成上生成的，三者算力不同；表 4 数值只有 1 位小数，是否 5 个种子平均原文未说明，也未报 ε、T、M 等超参数。
- 本节及附录 B 写代理为 Res-152，而表 1/2 用 Res-101，§4.3 写「Res-15」，命名不一致见速览「待核」。
