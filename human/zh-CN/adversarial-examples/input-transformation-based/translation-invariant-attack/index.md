# 平移不变攻击：规避防御、生成可迁移的对抗样本

*Evading Defenses to Transferable Adversarial Examples by Translation-Invariant Attacks*

作者为 Yinpeng Dong、Tianyu Pang、Hang Su、Jun Zhu（通讯作者），单位为清华大学计算机科学与技术系、BNRist 中心、智能技术与系统国家重点实验室、人工智能研究院与 THBI Lab。原文共 13 页；第 1 页左侧竖排有 `arXiv:1904.02884v1 [cs.CV] 5 Apr 2019`，版式为 CVPR 双栏（页脚无 LNCS 页眉），本文件是 v1 预印本，不是正式出版版——库内 SSA 一文的参考文献 [5] 将其记为 CVPR 2019，但本归档用的仍是预印本。方法名为平移不变方法（translation-invariant method，TIM），与具体攻击结合后分别记作 TI-FGSM、TI-BIM、TI-MI-FGSM 与 TI-DIM。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献编号，参考文献保留作者与原始书目信息。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/input-transformation-based/papers/translation-invariant-attack/paper.pdf)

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
| [附录](appendix.md) | 11 |

## 关于图 3

原文第 5 页的图 3（四个模型的损失曲面）在 PDF 里不是一张位图，而是被切成 **2708 个 50×N 的窄条**逐条嵌入。逐张归档只会得到一堆读不出内容的碎片，所以本篇归档时用 `--min-image-area 10000` 跳过了这些碎片，**图 3 没有作为图片文件归档**。[实验](experiment.md) 一节保留了图注与正文对该图的全部描述，要看图本身须翻 PDF 第 5 页。详细说明见归档侧的 `assets/spec.md`。
