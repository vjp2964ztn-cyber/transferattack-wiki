# 集成多样性促进对抗迁移性

*Ensemble Diversity Facilitates Adversarial Transferability*

作者 Bowen Tang、Zheng Wang、Yi Bin、Qi Dou、Yang Yang、Heng Tao Shen，单位为电子科技大学、电子科技大学（深圳）高等研究院（Institute of Electronic and Information Engineering of UESTC, Guangdong）与中国香港中文大学。原文为 CVPR 2024 论文（开放获取版，页码 24377–24386，共 10 页）。代码见 https://github.com/tangbwb/SMER 。

论文的核心主张是：现有集成攻击（SVRE、AdaEA 等）在迭代中压制不同代理模型产生扰动之间的差异，这在同构场景下有效，但在混合集成与跨架构目标上会掉点；SMER 反其道而行，每个内层步只用一个随机选中的代理产生扰动（stochastic mini-batch perturbing），再用一个「奖励」信号经 SGD 更新各代理的集成权重（ensemble reweighing），把代理间的差异保留并放大。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献编号，参考文献保留作者与原始书目信息。原文表格里的加粗与底色在纯文本译本中无法保留，表格数值按原文抄录。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/ensemble-based/papers/ensemble-diversity-smer/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [引言](introduction.md) | 1 |
| [相关工作](related-work.md) | 3 |
| [方法](method.md) | 3 |
| [实验](experiment.md) | 5 |
| [结论](conclusion.md) | 8 |
| [参考文献](reference.md) | 9 |

## 读图与读表提示

- 归档的 26 张嵌入图只覆盖三类内容：第 1 页 4 张是 Fig 1(b) 的图例色块（32×32），第 2 页 3 张是 Fig 2 的组成块（噪声图、等高线、良性图），第 8 页 19 张是 Fig 3 的两张原图与 17 张注意力热力图（网格应有 18 个热力图格，缺 1 格）。Fig 1(a)、Fig 4、Fig 5 是矢量图，未被提取，译本按图注翻译，不目测曲线或柱高数值。
- **算力没有对齐**：算法 1 每个外层迭代跑 K=4×模型数 个内层步（4 个代理时 K=16），每个内层步 1 次反传，奖励还要过全部代理的前向；基线每个外层迭代只有 1 次集成反传。原文没有报 FLOPs、耗时或相对算力，读表 1–4 的增益时要记住这一点。
- **数据集只写「ImageNet-compatible datasets [30]」**，没有张数、筛选条件与目标标签；[30] 引的是 ILSVRC2015 论文而非 NIPS 2017 数据集说明。
- **正文两处数字与表对不上**：§4.2 说 MI-FGSM 相对 SVRE 在输入变换组高 16.1%，表 1 是 81.6−65.4=16.2；§4.5 说三类集成最多领先 AdaEA 12.5%/18.1%/13.9%，表 4 的 Mix 最大差是 85.7−71.7=14.0。
- 表 1 的「Average」是三组防御各自的组内平均（3 个对抗训练模型 / 6 个输入变换防御 / 3 个鲁棒 ViT），不是 12 个目标的总平均；表 2 的代理是混合 4 模型（Res-18、Inc-v3、ViT-T、DeiT-T），与表 1 的 4 个 CNN 不可直接横比；表 4 只与 AdaEA 比、只用 MI-FGSM，且各行模型集合不同。
- 表 3 题注写「with four attack baselines respectively」，但表内只有 TIM 与 TI-DIM 两行。
