# 通过幽灵网络学习可迁移对抗样本

*Learning Transferable Adversarial Examples via Ghost Networks*

作者 Yingwei Li、Song Bai、Yuyin Zhou、Cihang Xie、Zhishuai Zhang、Alan Yuille，单位为约翰斯·霍普金斯大学与牛津大学。原文为 AAAI-20 论文，arXiv:1812.03413v3（2019 年 11 月 25 日修订，共 9 页）。代码见 https://github.com/LiYingwei/ghost-network 。

论文的核心主张是：集成攻击的效果取决于集成了多少个模型，但不必独立训练这么多模型——对单个已训练好的基模型做 dropout 侵蚀（非残差网络）或跳连侵蚀（残差网络），就能按需生成大量不存储、不训练的「幽灵网络」（ghost networks）；再按迭代轮换只攻击其中一个 ghost（longitudinal ensemble），就能以接近单个模型的算力获得接近多模型集成的迁移性。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献编号，参考文献保留作者与原始书目信息。原文表格里的加粗与底色在纯文本译本中无法保留，表格数值按原文抄录。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/ensemble-based/papers/ghost-networks/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [引言](introduction.md) | 1 |
| [背景](related-work.md) | 2 |
| [幽灵网络](method.md) | 2 |
| [实验](experiment.md) | 4 |
| [结论](conclusion.md) | 7 |
| [参考文献](reference.md) | 8 |

## 读图与读表提示

- 归档的 5 张嵌入图里，第 1 页的 3 张是 Fig 1 的兔子示例照片（干净图、基模型攻击图、ghost 攻击图），第 4 页的 2 张是 Fig 5 的 JSD 热力图与色条。Fig 2（跳连示意）、Fig 3（两种集成方式示意）、Fig 4（精度随 Λ 的曲线）、Fig 6（逐目标攻击率柱状图）都是矢量图，未被嵌入图提取捕获，译本按图注翻译，不目测曲线数值。
- **表 1 的 Res-152 列在 S5 处是 60.1/64.9**，而同列 S4 为 25.6/41.9，其他源模型的 S5 只有 12.3–35.9（I-）/ 28.3–51.4（MI-）；这一格被原文加粗，但增量异常大，疑为排印或抄录错误，引用前须核对。
- **正文说 Exp. M5 比 Exp. M2 高 6.70，表 2 的数值是 52.5 对 46.8，差 5.70**；I-FGSM 为 38.3 对 33.6，差 4.7。译本照译正文并保留表内数值，引用以表 2 为准。
- 表 4 的 ε 从 {4,8,12,16} 随机选取、α=ε/10，与表 1–3 的固定 ε=8、T=10 不可横比；表 4 白盒 Inc-v3 一列从 97.30 降到 95.48，正文未提。
- 评测集是按「9 个模型都分类正确」筛出的 5000 张 ILSVRC2012 验证图；在这 5000 张上 9 个模型的 clean accuracy 恒为 100%，与别篇的随机 1000 张子集不可直接横比。
