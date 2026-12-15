# 通过多尺度变换提升对抗样本对防御模型的迁移性

*Boosting Adversarial Transferability Against Defenses via Multi-Scale Transformation*

作者为 Zihong Guo、Chen Wan（通讯作者，wanchen18@outlook.com）、Yayin Zheng、Hailing Kuang、Xiaohai Lu，单位是汕头大学计算机科学与技术系。原文共 12 页，LNCS 版式（Springer 双栏、页眉带作者缩写），但 PDF 内**没有会议名、没有 DOI、没有卷号页码**，按 2025 年的投稿版或预印本处理，正式出处待补。方法名为分段高斯金字塔（segmented Gaussian pyramid，SGP），与具体攻击结合后记作 SGP-TIM、SGP-DIM、SGP-BSR 等。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献编号，参考文献保留作者与原始书目信息。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-against-defenses-via-multi-scale-transformation/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [1 引言](introduction.md) | 1 |
| [2 相关工作](related-work.md) | 3 |
| [3 方法](method.md) | 4 |
| [4 实验](experiment.md) | 7 |
| [5 结论](conclusion.md) | 11 |
| [致谢](acknowledge.md) | 11 |
| [参考文献](reference.md) | 11 |

## 关于三张图

原文的三张图都是 PDF 内嵌位图，已全部归档：

- **图 1**（第 3 页，方法流程图）嵌在[引言](introduction.md)末尾。它给出七个样本的尺寸，是核算每步反传次数的依据。
- **图 2**（第 4 页，七联 Grad-CAM 热图）嵌在[方法](method.md)的 §3.1。它是定性动机，不是机制证据。
- **图 3**（第 10 页，层数消融折线）嵌在[实验](experiment.md)的 §4.5。读数精度约 ±1 点。

## 读这篇时的三个提醒

1. **算力**：SGP 每步要 3m−2 次反传，m=3 时是 7 次。原文 §3.3 写明了这一点，但 §4.2 与基线的比较没有折算。看到「比 DIM 高 19.8 点」时，要记得 DIM 每步只有 1 次。
2. **非等比采样**：只采奇数行得 150×299、只采奇数列得 299×150，缩放回原尺寸相当于纵向或横向压缩。原文把它当作「三种采样」的附带结果，没有做隔离实验。
3. **表 3 的 SGP-SSA 行平均值有误**：表列 85.6，七个数字实算为 78.9，且 85.6 与该行第一格完全相同，疑为排版复制。详见[实验](experiment.md)的译注。
