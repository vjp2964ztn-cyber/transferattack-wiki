# Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks

> 本层规则：[spec.md](spec.md)；未写明的条款继承上层。

摘要提出 FPA：在 CNN 的卷积层前插一个零参数零 FLOP 的虚拟层，把选中特征图的空间位置整幅重排，用置换策略 R（随机）与 N（邻域）模拟长程依赖；声称在 14 个目标上取得 CNN 7.68、ViT 14.57、MLP 14.48 的最大绝对增益。

论文类型为 `Gradient-based`。章节条目标明 PDF 起始页，图表附件可单独查看。

## 目录

* [原文图表与附件](assets/index.md) - 单独查看论文图表与补充文件。

## 速览

* [论文速览](digest.md) - 先读这一页：主张、设定、关键数字、局限与待核。

## 原文

* [原始 PDF](paper.pdf) - 归档全文与原始图表。
* [PDF 提取清单](extraction.json) - 逐节页行范围和图表来源。

## 章节

* [Abstract](abstract.md) - PDF 第 1 页起。
* [Introduction](introduction.md) - PDF 第 1 页起。用 Fig 1 展示异质迁移崩塌（ResNet-50 上生成的样本对 DenseNet121 有 58.62%，对 ViT-B 只有 6.82%），把原因假设为 CNN 缺长程依赖，据此提出 FPA，并列出四条贡献。
* [Related Work](related-work.md) - PDF 第 3 页起。把 CNN 上的迁移攻击分四类（优化、注意力、输入变换、集成），把 ViT 上的迁移攻击单列一节（PNA/PatchOut、SAPR、TGR、ATA、MIG），没有涉及跨架构迁移。
* [Method](method.md) - PDF 第 3 页起。定义 FP 层（式 3–5，只对 k ≤ γC 的通道施加置换矩阵 π，零参数零 FLOP、可微），给出两种策略 FPA-R（随机置换）与 FPA-N（邻域交换）及 Fig 2、Fig 3 的示意，再以感受野、特征空间变换、隐式集成三条理由论证有效性。
* [Experiment](experiment.md) - PDF 第 6 页起。ImageNet 5000 张、ε=8/255、T=50、ResNet-50 单代理，对 7 CNN + 4 ViT + 3 MLP 与 8 个基线比 ASR；Table 1 的 FPA-N 全列最高但 Average 列 10 行全部算错，Table 2 做三种组合，Table 3 报墙钟时间，Fig 4 扫 γ、p 与插入位置。
* [Conclusion](conclusion.md) - PDF 第 10 页起。总结 FPA 通过特征多样性改善 CNN 间迁移、通过模拟全局建模改善 CNN 到 ViT/MLP 的迁移，强调零参数零 FLOP 与即插即用；末句声称对「稳健防御机制」也有效，但全文没有防御实验。
* [Reference](reference.md) - PDF 第 10 页起。39 条参考文献，覆盖被攻击的 CNN/ViT/MLP 架构、8 个基线攻击与 ViT 迁移攻击；第 4、5 条是同一篇 MI-FGSM 的重复条目。
