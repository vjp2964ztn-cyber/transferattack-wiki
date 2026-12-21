# 附录

[中文目录](index.md) · [原始 PDF 第 11 页](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/paper.pdf#page=11)

## A 针对在线模型的攻击

表 7 给出 MIM 分别与三种先进代理精修方法（TGR、GNS 与我们的 FPR）结合后，在两个商业 API——百度云 API 与阿里云 API——上的攻击成功率（ASR），评测基于 50 张原本被正确分类的图像。其中 FPR 攻击优势明显：它在百度云 API 上取得最高的 86% ASR，在阿里云 API 上取得 80% ASR，均优于 TGR 与 GNS。这凸显了 FPR 在欺骗商业模型方面更为有效。

## B 关于索引集的更多消融

### B.1 不同方法之间的索引集

为公平起见，我们对索引集 I 做了消融，报告不同方法使用同一索引集时的表现。表 8 显示，TGR 与 GNS 在使用我们方法的索引集时都出现性能下降。此外，AMD 的性能随所选索引集提升，但施加到所有块上时表现更差，因为 AMD 对前向传播的改动更显著。另一方面，MTE 的改动相对温和，因此在前向传播中施加到所有块上时表现更好。

### B.2 索引集的敏感性

我们在表 9 中分析 AMD 所用索引集的敏感性，可以看到块的选择很重要：我们的最优设置大幅优于随机选择。此外，所选索引的数量也有影响——从最优设置中去掉任何一个块，攻击性能都会略有下降。

### B.3 如何找到最优索引集

根据我们的经验发现，最初建议从 block 0 作为基线开始。然后应每隔 3–5 个块施加一次 AMD，因为这一范围往往能在过拟合（提高注意力图的多样性）与欠拟合（向注意力图引入过多陌生信息）之间取得平衡。做完这一初步选择后，建议用相邻块替换当前块来微调索引集，这样能在保持扰动多样性的同时做更有针对性的调整。这一迭代精修过程有助于找到对抗迁移性最优的索引集。

## C 对抗样本的可视化

图 5 展示了一些制作出的对抗样本。可以看到，起初干净图像能被高置信度地分类；然而它们对应的对抗样本能有效欺骗目标模型。

**表 7.** 两个商业 API 上的 ASR，基于 50 张原本被正确分类的图像计算。

| 攻击（ViT-B） | 百度云 API | 阿里云 API |
| --- | --- | --- |
| TGR | 0.78 | 0.78 |
| GNS | 0.76 | 0.74 |
| FPR | 0.86 | 0.80 |

**表 8.** 不同攻击在不同索引集下的 ASR。原文表题写作「两个商业 API 上的 ASR，基于 50 张原本被正确分类的图像计算」，与表内内容不符，显系沿用表 7 题注的排版错误；此处按表内数据照译并加注。

| 攻击（ViT-B） | CNNs | ViTs |
| --- | --- | --- |
| TGR (All, Default) | 76.2 | 77.6 |
| TGR (0,1,4,9,11) | 60.7 | 65.6 |
| GNS (All, Default) | 74.6 | 80.0 |
| GNS (0,1,4,9,11) | 60.5 | 64.9 |
| AMD (0,1,4,9,11, Default) | 78.4 | 82.1 |
| AMD (ALL) | 47.0 | 34.1 |
| MTE (All, Default) | 79.6 | 78.4 |
| MTE (0,1,4,9,11) | 59.8 | 63.6 |
| FPR (AMD+MTE) | 83.8 | 84.7 |

**表 9.** AMD 所用索引集的敏感性分析。「Random」表示随机选取与 AMD 相同数量的块。

| 模型 | 索引集 | CNNs | ViTs |
| --- | --- | --- | --- |
| ViT-B | Random | 70.7 | 67.7 |
| | 1,4,9,11 | 81.8 | 83.4 |
| | 0,4,9,11 | 79.7 | 81.9 |
| | 0,1,9,11 | 83.7 | 84.4 |
| | 0,1,4,9 | 82.0 | 83.0 |
| | 0,1,4,11 | 83.5 | 84.6 |
| | 0,1,4,9,11 (Default) | 83.8 | 84.7 |
| CaiT-S | Random | 80.2 | 84.8 |
| | 14,25 | 84.8 | 89.8 |
| | 2,25 | 84.3 | 89.2 |
| | 2,14 | 83.6 | 89.0 |
| | 2,14,25 (Default) | 85.8 | 90.3 |
| PiT-T | Random | 76.0 | 55.0 |
| | 6,11 | 81.1 | 63.1 |
| | 1,11 | 81.3 | 64.6 |
| | 1,6 | 81.1 | 64.4 |
| | 1,6,11 (Default) | 82.4 | 64.7 |
| DeiT-B | Random | 85.9 | 89.3 |
| | 1,5,10,11 | 85.9 | 91.0 |
| | 0,5,10,11 | 87.0 | 91.0 |
| | 0,1,10,11 | 87.0 | 91.4 |
| | 0,1,5,11 | 87.7 | 92.2 |
| | 0,1,5,10 | 87.5 | 92.0 |
| | 0,1,5,10,11 (Default) | 87.9 | 92.2 |

**图 5.** 制作出的对抗样本可视化。这里代理模型是 ViT-B，目标模型是 RN-18。图中成对展示干净图像与 FPR 攻击图像，并标注模型预测类别与置信度。

![图 5 · 对抗样本可视化 1](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-01.png)
![图 5 · 对抗样本可视化 2](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-02.png)
![图 5 · 对抗样本可视化 3](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-03.png)
![图 5 · 对抗样本可视化 4](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-04.png)
![图 5 · 对抗样本可视化 5](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-05.png)
![图 5 · 对抗样本可视化 6](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-06.png)
![图 5 · 对抗样本可视化 7](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-07.png)
![图 5 · 对抗样本可视化 8](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-08.png)
![图 5 · 对抗样本可视化 9](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-09.png)
![图 5 · 对抗样本可视化 10](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-10.png)
![图 5 · 对抗样本可视化 11](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-11.png)
![图 5 · 对抗样本可视化 12](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-12.png)
![图 5 · 对抗样本可视化 13](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-13.png)
![图 5 · 对抗样本可视化 14](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-14.png)
![图 5 · 对抗样本可视化 15](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-15.png)
![图 5 · 对抗样本可视化 16](../../../../../wiki/adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/assets/page-12-image-16.png)

**译注**：

1. 表 7 的 0.78/0.86 等数值是原文写法（似为比例），与正文 ASR 的百分数口径不同，不可直接横比；原文也未说明这 50 张图像的采样方式。
2. 表 8 的题注在原文中误抄自表 7（写成「两个商业 API 上的 ASR」），但表内是 CNNs/ViTs 两列攻击成功率；译本保留该事实并加注。B.1 正文对表 8 的描述与表内数据一致。
3. B.3 原文出现拼写错误「increrasing」，按语义译为「提高」。索引集 I 是逐模型手工给定的强超参，此处只给经验准则，没有自动搜索算法。
4. 图 5 的 16 张图片是第 12 页逐对嵌入的干净图/攻击图，原 PDF 的文本层给出预测类别与置信度（如 earthstar 93.0%、Granny Smith 96.3% 等），此处不逐条重排，以免与图片配对错位；图片本身按归档顺序链接。
