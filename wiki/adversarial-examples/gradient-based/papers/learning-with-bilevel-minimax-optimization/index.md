# Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks

> 本层规则：[spec.md](spec.md)；未写明的条款继承上层。

摘要：BMAT 把迁移攻击重构成双层极小极大，耦合初始化、代理适配与梯度动态，称跨 30+ 受害模型超过 10+ 基线、mIoU 最多降 2 倍。

论文类型为 `Gradient-based`。章节条目标明 PDF 起始页，图表附件可单独查看。

## 目录

* [原文图表与附件](assets/index.md) - 单独查看论文图表与补充文件。

## 速览

* [论文速览](digest.md) - 先读这一页：主张、设定、关键数字、局限与待核。

## 原文

* [原始 PDF](paper.pdf) - 归档全文与原始图表。
* [PDF 提取清单](extraction.json) - 逐节页行范围和图表来源。
* [原文来源](<https://arxiv.org/abs/2608.11815v1>) - 核对公开版本和书目信息。

## 章节

* [Abstract](abstract.md) - PDF 第 1 页起。
* [Introduction](introduction.md) - PDF 第 1 页起。引言：提出迁移性源于初始化扰动、对抗扰动与代理参数的三元耦合，现有方法只孤立优化单一因素；图 1 给出损失景观与分类/分割增益。
* [Related Work](related-work.md) - PDF 第 3 页起。相关工作与贡献：输入/梯度、代理集成适配、对抗鲁棒性中的双层优化三条线索；BMAT 定位为最早把双层极小极大系统用于迁移黑盒攻击之一。
* [Method](method.md) - PDF 第 5 页起。方法：双层极小极大表述（式 3-4）、SWM 单步联合更新扰动与代理 soft weights（式 5）、IGA 用共轭梯度近似超梯度（式 6-7）、Fast/Full 两阶段与理论界。
* [Experiment](experiment.md) - PDF 第 8 页起。实验：表 1-9，分类 10 受害模型与分割两数据集；主增益、预算对齐、IGA/SWM 消融、单代理零先验与 Fast/Full 开销。增益口径与 SWM 收益结构见速览。
* [Conclusion](conclusion.md) - PDF 第 15 页起。结论与附录：图 5/6 超参与收敛曲线、表 10 运行时间、局限（额外适配与超梯度计算）与更轻量一阶变体的未来方向。
* [Reference](reference.md) - PDF 第 16 页起。参考文献 91 条，编号与英文原文一致。
