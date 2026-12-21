# 利用 ViT 的计算冗余提升对抗迁移性

*Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability*

作者 Jiani Liu、Zhiyuan Wang、Zeliang Zhang、Chao Huang、Susan Liang、Yunlong Tang、Chenliang Xu，单位为罗切斯特大学与加州大学圣塔芭芭拉分校。原文被 NeurIPS 2025 接收，arXiv:2504.10804v3，2025 年 11 月 15 日修订，共 15 页。归档 PDF 第 1 页页脚印有该 arXiv 标识。

论文的核心主张是：ViT 的计算冗余（数据级与模型级）不只会降低推理效率，也可以被当作攻击面——在代理 ViT 的注意力与 FFN 上放大这些冗余，再用 REINFORCE 在线为每层选择操作，挂到 MI-FGSM 上生成更可迁移的对抗样本。六种操作全部落在代理模型的内部计算上，攻击更新规则本身未改。

供人阅读的简体中文译本，由本次归档会话的 LLM 根据归档 PDF 生成。保留原文图号、表号、公式号与参考文献顺序，参考文献保留作者与原始书目信息。原文表格里的加粗与底色在纯文本译本中无法保留，表格数值按原文抄录。译文只是阅读辅助，不是证据；引用须回到英文原文页码。[原始 PDF](../../../../../wiki/adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/paper.pdf)

## 章节

| 章节 | PDF 起始页 |
| --- | --- |
| [摘要](abstract.md) | 1 |
| [1 引言](introduction.md) | 1 |
| [2 相关工作](related-work.md) | 2 |
| [3 从计算冗余到强对抗迁移性](method.md) | 3 |
| [4 实验](experiment.md) | 8 |
| [5 结论](conclusion.md) | 9 |
| [参考文献](reference.md) | 10 |
| [附录 A ViT 中的计算冗余](appendix.md) | 15 |

## 读图与读表提示

- 归档的 12 张图里只有 5 张是数据曲线或示意图：Fig 1 方法总览、Fig 2 注意力权重丢弃、Fig 3 头置换、Fig 4 干净 token、Fig 5 ghost MoE、Fig 7 附录冗余验证；另外 6 张是装饰用的弓箭与天平图标，不携带数据。按文件序号推断图号会误读，须对照原页。
- 表 2 的 Avg 列在三种代理下口径不同：ViT-B 档等于含白盒列的 8 列均值，PiT-B 与 Swin-T 档等于黑盒 7 列均值。引用黑盒增益须自行去掉白盒列复算，详见速览。
- 表 1 的「14%」「4%」是百分点不是相对百分比；Global robust token 在 1–100 个时全部低于基线，正文只写了 200 个以上才起效。
- 全文未报随机种子数、模型权重来源与预处理链；Fig 2–6 的消融结果只在图里，译本只抄录正文给出的方向性描述，不从曲线目测精确数值。
