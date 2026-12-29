# 用于提升对抗攻击的阶梯符号法

*Staircase Sign Method for Boosting Adversarial Attacks*

作者 Qilong Zhang、Xiaosu Zhu、Jingkuan Song、Lianli Gao、Heng Tao Shen，单位为电子科技大学未来媒体中心与计算机科学与工程学院（Center for Future Media and School of Computer Science and Engineering, University of Electronic Science and Technology of China）。原文为 arXiv:2104.09722v2（v1 2021-04-20，v2 2022-04-12，共 13 页）。代码见 https://github.com/qilong-zhang/Staircase-sign-method 。

论文的核心主张是：FGSM 族惯用的符号法（Sign Method，SM）只取梯度的符号、丢弃梯度单元之间的幅值差异，造成「差的梯度估计（poor gradient estimation）」，使对抗样本偏离代理模型与受害模型都能被欺骗的全局最优攻击区域。作者提出阶梯符号法（Staircase Sign Method，S2M）：每一步按 |梯度| 的百分位把像素分成 K 段（默认 K=64），每段赋一个阶梯权重 (2k+1)/K，再与 sign(梯度) 逐元素相乘后更新。S2M 只改 sign 这一步，可套进 FGSM 族；主实验为目标攻击，ImageNet-compatible 1000 张、ε=16、T=20、α=0.8。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献编号，参考文献保留作者与原始书目信息。原文表格里的加粗与底色在纯文本译本中无法保留，表格数值按原文抄录。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/gradient-based/papers/staircase-sign-method/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [引言](introduction.md) | 1 |
| [相关工作](related-work.md) | 2 |
| [方法](method.md) | 3 |
| [实验](experiment.md) | 5 |
| [结论](conclusion.md) | 9 |
| [参考文献](reference.md) | 9 |
| [附录](appendix.md) | 12 |

## 读图与读表提示

- 归档的 5 张嵌入图只覆盖 Fig 1（第 1 页两条 3 格示例图带）与 Fig 3（第 5 页三张扰动热力图）；Fig 2、Fig 4–7 是矢量图，未被提取，译本按图注翻译，不目测曲线或柱高数值；表 1–9 与算法 1 在文本层。
- **主实验是目标攻击**：ε=16、T=20、α=0.8；非目标攻击在附录（T=10、α=1.6、单模型代理），不要与主表混用。
- **摘要与结论的 12.8% 复算不出**：表 2 的 Hold-out 均值差为 11.15，表 3 为 12.21，两表合并 11.76；12.8 恰等于表 3 的 T-Po-M-DI2 行 21.9→34.7。摘要的 5.1% 与表 1 的 5.06 一致。
- **§4.2 的 17.1% 与表 2 不符**：T-DI2-FGS2M 相对 T-DI2-FGSM 在表 2 的 Ensemble 列为 56.5→78.1（+21.6），Fig 4(c) 曲线也约 56→78。
- 全部表格是单次运行、无种子与方差；Proposition 1 的证明忽略了符号翻转与 max/期望交换；「not more visible」与「computational overhead negligible」都没有测量数据。
- 表 1 是四个正常模型四选三（3 模型集成），表 2/3 是 9 个模型取 8（含对抗训练模型），不可横比；附录表 9 的行标签写「IncRes-v2」（应为 Res-152），表 8 有「54.38」两位小数且 MI 在 Inc-v3 上 76.1→75.8（−0.3）。
- 算法 1 的循环边界写成 `for t←0 to T`、`for k←0 to K`（应为 T−1、K−1），p 只在循环外初始化一次、内层累加不重置。
