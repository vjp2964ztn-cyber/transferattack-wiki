# 用局部扰动增强提升对抗迁移性

*Improving Adversarial Transferability with Local Perturbation Augmentation*

作者 Jian-Xun Mi、Xuanhui Zhong、Weisheng Li，单位为重庆邮电大学大数据智能计算重点实验室、图像认知重庆市重点实验室与计算机科学与技术学院。原文为 CVPR 开放获取版，由计算机视觉基金会提供；页脚声明除水印外与录用版相同，最终发表版本见 IEEE Xplore。归档 PDF 共 11 页，正文多处引用附录，但提供的 PDF 未附附录。方法框架缩写为 **LPAA**（Local Perturbation Augmentation Attack），其中 LPA 指掩码子空间采样机制，PI 指扰动初始化策略；GMIPI 与 LPAPI 是 PI 的两个组成部分。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献顺序，参考文献保留作者与原始书目信息。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [1 引言](introduction.md) | 1 |
| [2 相关工作](related-work.md) | 2 |
| [3 方法](method.md) | 3 |
| [4 实验](experiment.md) | 5 |
| [5 结论](conclusion.md) | 8 |
| [致谢](acknowledge.md) | 8 |
| [参考文献](reference.md) | 9 |

## 读图提示

图 1 由 PDF 第 1 页的 12 张嵌入位图拼成，归档为 `page-01-image-01..12.png`；拼版顺序在 PDF 文本层已丢失，要按原页对照。图 2 与图 3 是矢量示意图，按 PDF 坐标裁切为 `figure2.png`、`figure3.png`，只在方法章给出。图 4 是第 8 页嵌入的热力图 `page-08-image-01.png`；位图字体编码使提取文本中的数字不可读，精确格子数值须回 PDF 第 8 页查看。正文引用的 Appendix A、C.1、C.2、C.3、D、D.1 不在归档 PDF 内。
