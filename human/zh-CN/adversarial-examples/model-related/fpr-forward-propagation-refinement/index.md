# 通过前向传播精修提升视觉 Transformer 上的对抗迁移性

*Improving Adversarial Transferability on Vision Transformers via Forward Propagation Refinement*

作者 Yuchen Ren、Zhengyu Zhao、Chenhao Lin、Bo Yang、Lu Zhou、Zhe Liu、Chao Shen，单位为西安交通大学、信息工程大学、南京航空航天大学与之江实验室。arXiv:2503.15404v1，2025 年 3 月 19 日提交，共 12 页。通讯作者为 Zhengyu Zhao。原文自述代码与附录见 https://github.com/RYC-98/FPR 。

论文的核心主张是：以往针对 ViT 代理模型的精修只改反向传播（梯度），本文改在前向传播上动手——用 AMD（注意力图多样化）按索引集给部分注意力图乘随机多样性矩阵，用 MTE（动量 token 嵌入）对所有 Attention 与 MLP 块的输出做时间维动量累积。作者称这是首个完全在前向阶段精修 ViT 代理的工作，在 13 个 ViT/CNN 目标上平均领先当时最好的反向精修方法 7.0 个百分点。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献编号，参考文献保留作者与原始书目信息。原文表格里的加粗与底色在纯文本译本中无法保留，表格数值按原文抄录。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [1 引言](introduction.md) | 1 |
| [2 相关工作](related-work.md) | 2 |
| [3 方法](method.md) | 3 |
| [4 实验](experiment.md) | 6 |
| [5 结论](conclusion.md) | 8 |
| [致谢](acknowledge.md) | 8 |
| [参考文献](reference.md) | 9 |
| [附录](appendix.md) | 11 |

## 读图与读表提示

- 归档的 18 张图里只有 Fig 2 是方法总览图（第 3 页的跨栏大图）、Fig 5 的 16 张是附录 C 的对抗样本可视化；第 1 页那张是装饰图标，不携带数据。Fig 1、Fig 3、Fig 4 是矢量图/文本，未被嵌入图提取，译本按正文给出的图注与描述翻译，不目测曲线数值。
- **表 2 的 Average 列明确排除白盒结果**（题注写明「excludes the white-box results with grey font」）。正文 §4.2 却把 ViT-B 档的 84.3% 写成「on six CNNs」；按表 2 数值，84.3 是 12 个黑盒目标（6 ViT + 6 CNN）的均值，6 个 CNN 单独是 83.8%。引用时以表 2 题注口径为准，详见速览。
- 表 6 的「梯度消失程度」与 ASR 不单调：GNS 的注意力图输入梯度均值比 AMD 小五个数量级，ASR 却更低（62.7 对 80.3）。作者也写明「not a simple linear correlation」，不能把 AMD 的收益简单归因为梯度更小。
- 索引集 I 是逐模型手工给定的强超参（附录 B.2 显示换成 ALL 会让 AMD 掉到 34.1/47.0）；表 7 的在线 API 结果用 0.78/0.86 这类比例写法，与正文 ASR 的百分数口径不同。
