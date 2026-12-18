# 用全局动量初始化提升对抗攻击的迁移性

*Boosting the transferability of adversarial attacks with global momentum initialization*

作者为 Jiafeng Wang、Zhaoyu Chen（共同第一作者）、Kaixun Jiang、Dingkang Yang、Lingyi Hong、Pinxue Guo、Haijing Guo、Wenqiang Zhang（通讯作者），单位为复旦大学计算机科学与技术学院上海智能信息处理重点实验室、复旦大学工程与应用技术研究院上海人工智能与机器人工程技术研究中心、教育部机器人工程研究中心。原文发表于 *Expert Systems With Applications* 255 (2024) 124757，DOI `10.1016/j.eswa.2024.124757`，2023-12-20 收稿、2024-07-08 录用、2024-07-14 在线。归档 PDF 为 arXiv **v3**（`2211.11236v3`，2024-07-16，12 页），与期刊版正文一致但排版与页码不同；本次译本的页码链接均按 v3。方法缩写为 **GI**（Global Momentum Initialization，全局动量初始化）；本地文件名 GMI.pdf 中的 GMI 不是论文术语。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献顺序，参考文献保留作者与原始书目信息。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/gradient-based/papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [1 引言](introduction.md) | 1 |
| [2 相关工作](related-work.md) | 2 |
| [3 方法](method.md) | 4 |
| [4 实验](experiment.md) | 6 |
| [5 结论](conclusion.md) | 10 |
| [致谢](acknowledge.md) | 11 |
| [参考文献](reference.md) | 11 |

## 读图提示

图 1（生成与迁移流程）、图 2（步长对照与对抗样本照片）、图 3（攻击过程示意）、图 4（梯度余弦相似度三幅曲线）、图 5（预收敛步数与搜索因子的消融）在 v3 里已按图号裁切成 `fig1-pipeline.png` 至 `fig5-ablation.png` 并嵌入对应章节；逐点曲线数值仍不在 PDF 文本层，译本只给出图注与正文描述，要读曲线须翻原页。各图的内嵌位图组件也一并归档，作为裁切图的补充。
