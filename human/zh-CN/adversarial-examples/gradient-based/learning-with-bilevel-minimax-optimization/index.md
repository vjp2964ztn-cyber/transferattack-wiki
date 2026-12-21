# 用双层极小极大优化实现高效可靠的迁移攻击

*Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks*

作者 Yaohua Liu、Yifan Guo、Jiaxin Gao，单位分别为香港大学、大连理工大学信息与通信工程学院国际信息与软件学院、香港理工大学。原文发表于 ECCV 2026，arXiv:2608.11815v1，提交于 2026 年 8 月 12 日，共 21 页，代码见 https://github.com/callous-youth/BMAT。归档 PDF 第 1 页页脚印有该 arXiv 标识。

方法全称 **BMAT**（Bilevel-Minimax Adversarial Transfer，双层极小极大对抗迁移）。论文把迁移攻击重述为双层极小极大问题：外层学习初始化扰动 IP（δ），内层用 Soft Weight Modulator（SWM）联合适配扰动与代理的 soft weights，用 Implicit Gradient Approximator（IGA）近似超梯度。Fast 变体在第二阶段回到标准符号更新，Full 变体保留 SWM。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献顺序，参考文献保留作者与原始书目信息。原文表格的活动灰度/蓝色底色（表示增益区间）在纯文本译本中无法保留，表格数值按原文抄录。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [1 引言](introduction.md) | 1 |
| [2 相关工作](related-work.md) | 3 |
| [3 方法](method.md) | 5 |
| [4 实验](experiment.md) | 8 |
| [5 结论](conclusion.md) | 15 |
| [参考文献](reference.md) | 16 |

## 读图与读表提示

- 从 PDF 提取的 183 个嵌入图中绝大多数是公式符号、箭头、括号的碎片（尤其第 4 页 135 个），只有少数大图是完整图：第 2 页 `page-02-image-01.png` 是图 1 左上角的损失景观 3D 曲面，`image-04/05`（900×900）是图 1 的分类/分割柱状子图；第 12 页 `page-12-image-01.png`/`image-06` 是图 4 的两个面板。按文件序号推断图号会误读，须对照原页。
- 表 1–9 的数值都在 PDF 文本层，可直接读取；表格里的浅蓝/深蓝底色表示增益区间（(0,5] 与 >5），译本不保留底色。
- 正文 §4.1 的「平均增益 23.28%」是相对增长率，不是绝对百分点；逐格复算绝对增量约 +5.07 点，详见速览。
- 图 3 的代理模型在图注（Segformer）与紧邻正文（DLV3-R50）不一致，译本保留两处原文说法并加译注。
