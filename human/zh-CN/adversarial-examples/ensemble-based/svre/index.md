# 通过随机方差缩减集成对抗攻击提升对抗迁移性

*Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability*

作者 Yifeng Xiong、Jiadong Lin、Min Zhang、John E. Hopcroft、Kun He，单位为华中科技大学计算机科学与技术学院与康奈尔大学计算机科学系。原文为 CVPR 2022 录用论文（arXiv:2111.10752v2，2022-04-23，共 11 页）。代码见 https://github.com/JHL-HUST/SVRE 。

论文的核心主张是：现有集成攻击只是把多个代理模型的输出（预测、logits 或损失）均匀融合，忽略了不同模型上梯度的方差，导致攻击对集成模型过拟合、迁移性受限。作者把迭代式集成攻击看作一个随机梯度下降过程，借用 SVRG 的预测方差缩减思想，提出 SVRE：每个外层迭代先取集成梯度，再在内层随机抽取单个代理跑 M=4×模型数 步方差缩减更新，最后只把内层累积梯度接进外层更新。这样在外层得到更准确的梯度方向，从而提升黑盒迁移性。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献编号，参考文献保留作者与原始书目信息。原文表格里的加粗与底色在纯文本译本中无法保留（SVRE 行数值按原文加粗），表格数值按原文抄录。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/ensemble-based/papers/svre/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [引言](introduction.md) | 1 |
| [相关工作](related-work.md) | 2 |
| [方法](method.md) | 3 |
| [实验](experiment.md) | 5 |
| [致谢](acknowledge.md) | 8 |
| [结论](conclusion.md) | 8 |
| [参考文献](reference.md) | 9 |
| [附录](appendix.md) | 11 |

## 读图与读表提示

- 归档的 2 张嵌入图只覆盖 Fig 1（第 3 页的 7×7 余弦相似度热力图）与 Fig 6（第 11 页的 3 行 × 4 列示例图）；Fig 2–5 是矢量图，未被提取，译本按图注翻译，不目测曲线数值；表 1–4 与算法 1 在文本层。
- **算力没有对齐**：每个外层迭代，Ens 需 K 次模型梯度，SVRE 需外层 K 次 + 内层每步 2 次 × M（M=16、K=4 时 36 次，约 9 倍，附录 A 的 (2M+n)/n）。只有 Fig 5 在 MI-FGSM、3 个对抗训练目标上按「总梯度计算次数」对齐。
- **种子**：只有 SVRE 做 5 个随机种子平均；表 1–3 的 Ens 列全是 0.1 的整数倍（单次）；全文无标准差，表 4 只有 1 位小数。
- **代理模型命名不一致**：§4.1 只列 Res-152，表 1 题注与表 2 表头写 Res-101，§4.3 写「Res-15」，§4.5 与 Fig 6 题注写 Res-152；表 1 是 3 模型留出集成，表 2/3 是 4 模型全体集成，不可横比。
- 正文笔误：§4.2 的「DIM」实为 TI-DIM；§4.5 两处「SI-MI-DIM」实为 SI-TI-DIM，且「Section 4.2」应为 4.3；附录 B 的「Admix-TIM-DIM」实为 Admix-TI-DIM。
- 附录 C 正文写「six randomly selected raw images」，Fig 6 只有 4 列。
- 表 2 的白盒列：I-FGSM 四列 SVRE 均略低于 Ens，与正文「can slightly improve … in most cases」不完全一致。
