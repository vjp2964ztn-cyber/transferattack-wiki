# Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks

> 本层规则：[spec.md](spec.md)；未写明的条款继承上层。

摘要提出 FRO：把输入变换视为代理模型前的预处理算子，用分块拉伸-收缩与全局相干透视形变两个算子构造「隐式集成」的前端响应，声称在 CNN 与 ViT 上同时提升黑盒迁移性，并把既有解释归为图像多样性、语义保持、注意力方差与假设空间增广四类。

论文类型为 `Input transformation-based`。章节条目标明 PDF 起始页，图表附件可单独查看。

## 目录

* [原文图表与附件](assets/index.md) - 单独查看论文图表与补充文件。

## 速览

* [论文速览](digest.md) - 先读这一页：主张、设定、关键数字、局限与待核。

## 原文

* [原始 PDF](paper.pdf) - 归档全文与原始图表。
* [PDF 提取清单](extraction.json) - 逐节页行范围和图表来源。
* [原文来源](<https://arxiv.org/abs/2511.17688v2>) - 核对公开版本和书目信息。

## 章节

* [Abstract](abstract.md) - PDF 第 1 页起。
* [Introduction](introduction.md) - PDF 第 1 页起。引言指出既有解释都停在图像级多样性或较高层响应，忽略了「变换与模型前端（早期特征编码）的交互」；据此提出把变换看作模型前置算子、把多视图视为对同一代理的隐式集成。
* [Related Work](related-work.md) - PDF 第 3 页起。相关工作分三块：迁移攻击的四类既有路线（梯度、输入变换、高级目标、生成与模型相关）、对抗防御（AT、特征压缩、HGD、NRP、DiffPure 等），以及模型集成与「隐式集成」的关系，用来说明本文视角的位置。
* [Method](method.md) - PDF 第 4 页起。方法给出两个算子（Local Scaling 的分块拉伸-收缩、Projection 的全局相干透视形变）与 MI-FGSM 上的多视图梯度聚合，另给出前端响应关系的 T-FRDM 诊断指标（Gap / Corr）与「统一 N」的公平性论证；更新规则本身未改，改动全部在梯度估计点。
* [Experiment](experiment.md) - PDF 第 12 页起。实验在五个源块 × 11 个受害模型上比较 5 个变换基线（N=21），另报 9 列防御、N 扫描与参数消融；正文的「31 个最优格」实为 38、「Swin 只低 0.8%」实为 0.2，表 2 标题的「eight」与表体 9 列冲突。
* [Conclusion](conclusion.md) - PDF 第 16 页起。结论重述「从前端响应与隐式集成的角度重看输入变换」，并称对抗训练、重建式预处理、净化与随机化防御下均有稳定提升；没有独立的局限节，未写适用边界与失败情形。
* [Reference](reference.md) - PDF 第 16 页起。Reference 的 PDF 定位与阅读记录。
* [Appendix](appendix.md) - PDF 第 21 页起。附录含实现细节（数据与基线版本、层选择）、全量结果（表 3 的 N 扫描、表 4 的 CNN–ViT 前端响应关系、表 5 的效率）；表 3 的 SID 行与表 1 的 CWT 行逐格相同，两表对 CWT 的描述互斥。
