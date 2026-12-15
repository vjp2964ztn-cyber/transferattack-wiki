# 附录（补充材料）

[中文目录](index.md) · [原始 PDF 第 11 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=11)

本文提供语义增强模块的图示、MSCOCO 数据集上的实验结果、语义增强模块有效性的评估，以及对抗样本的更多可视化。此外，我们还报告 Flickr30K 数据集上 Rank-1（R@1）、Rank-5（R@5）与 Rank-10（R@10）处的攻击成功率。

## 7. 语义增强模块

图 5 展示了语义增强模块。对图像局部语义增强（local semantic image augmentation），该模块先对图像局部做随机裁剪并调整大小以获得放大的局部区域，再施加随机图像增强函数以多样化局部语义内容。对文本混合语义增强（mixed semantic text augmentation），该模块从文本池中随机选取文本样本并成对拼接，生成新的增强文本集合。该做法把多条文本描述组合成更宽的语义表示，从而增强语义多样性。

![fig5-semantic-augmentation.png · PDF 第 11 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/fig5-semantic-augmentation.png)

**Figure 5.** 语义增强模块。(a) 局部语义图像增强：对图中 5 张人物图做中心区域裁剪与聚类式增强；(b) 混合语义文本增强：用“Compose”将文本对拼接。（图中文字：(a) Local semantic image augmentation 局部语义图像增强、(b) Mixed semantic text augmentation 混合语义文本增强、Compose 拼接、…S 表示重复 S 次；图中示例文本：“The man with pierced ears is wearing glasses and an orange hat”“A man with glasses is wearing a beer can crocheted hat”“A man with gauges and glasses is wearing a Blitz hat”“A man in an orange hat starring at something”“A man wears an orange hat and glasses”，拼接后如“The man with pierced ears is wearing glasses and an orange hat. A man with glasses is wearing a beer can crocheted hat”等。）

## 8. MSCOCO 数据集上的实验结果

我们用四个广泛采用的 VLP 模型 ALBEF、TCL、CLIPViT 与 CLIPCNN，在 ITR 任务上开展对比实验。具体而言，每个 VLP 模型作为源模型生成多模态对抗样本，再在其余三个模型上评估以考察跨模型迁移性。表 5 给出 MSCOCO 数据集上的对比结果。可以看到，SADCA 在 TR 与 IR 两种任务上都取得最高的黑盒平均 ASR，说明 SADCA 能显著增强多模态对抗样本的跨模型迁移性。

**表 5.** SADCA 与 SOTA 方法在 MSCOCO 数据集图文检索（ITR）任务上的对比。“Source”列表示生成多模态对抗样本所用的 VLP 模型。对图像检索（IR）与文本检索（TR）均报告 Rank-1（R@1）处的 ASR（%）。“Average”表示在黑盒 VLP 模型上的平均 ASR。

| Source | Attack | ALBEF TR | ALBEF IR | TCL TR | TCL IR | CLIPViT TR | CLIPViT IR | CLIPCNN TR | CLIPCNN IR | Average TR | Average IR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ALBEF | PGD | 94.35 | 93.26 | 34.15 | 36.86 | 21.71 | 27.06 | 23.83 | 30.96 | 26.56 | 31.63 |
| ALBEF | BERT-Attack | 24.39 | 36.13 | 24.34 | 33.39 | 44.94 | 52.28 | 47.73 | 54.75 | 39.00 | 46.81 |
| ALBEF | Co-Attack | 94.95 | 97.87 | 65.22 | 72.41 | 55.28 | 62.33 | 56.68 | 66.45 | 59.06 | 67.06 |
| ALBEF | SGA | 99.95 | 99.94 | 87.46 | 88.17 | 63.72 | 69.71 | 63.91 | 70.78 | 71.70 | 76.22 |
| ALBEF | SGA(LI)+SIA | 100 | 100 | 98.49 | 98.01 | 75.96 | 79.83 | 76.75 | 81.21 | 83.73 | 86.35 |
| ALBEF | DRA | 99.90 | 99.93 | 88.81 | 90.06 | 69.25 | 75.31 | 68.53 | 75.09 | 75.53 | 80.15 |
| ALBEF | SA-AET | 100 | 99.99 | 97.28 | 96.88 | 76.57 | 80.24 | 76.17 | 80.64 | 85.92 | 83.34 |
| ALBEF | SA-AET(LI)+SIA | 100 | 100 | 99.66 | 99.50 | 91.87 | 92.69 | 90.56 | 92.84 | 94.03 | 95.01 |
| ALBEF | SADCA (ours) | 100 | 100 | 98.35 | 97.99 | 93.10 | 94.01 | 93.44 | 95.01 | 94.96 | 95.67 |
| TCL | PGD | 40.81 | 44.09 | 98.54 | 98.20 | 21.79 | 26.92 | 24.97 | 32.17 | 29.19 | 34.39 |
| TCL | BERT-Attack | 35.32 | 45.92 | 38.54 | 48.48 | 51.09 | 58.80 | 52.23 | 61.26 | 46.21 | 55.33 |
| TCL | Co-Attack | 49.84 | 60.36 | 91.68 | 95.48 | 32.64 | 42.69 | 32.06 | 47.82 | 38.85 | 50.29 |
| TCL | SGA | 92.70 | 92.99 | 100 | 100 | 59.79 | 65.31 | 60.52 | 67.34 | 71.00 | 75.21 |
| TCL | SGA(LI)+SIA | 99.94 | 99.43 | 100 | 100 | 74.55 | 78.94 | 78.79 | 82.62 | 84.43 | 86.99 |
| TCL | DRA | 94.72 | 95.89 | 100 | 100 | 70.51 | 74.95 | 70.29 | 76.99 | 78.51 | 82.61 |
| TCL | SA-AET | 97.78 | 98.08 | 100 | 99.99 | 76.12 | 79.74 | 75.89 | 80.92 | 83.26 | 86.25 |
| TCL | SA-AET(LI)+SIA | 99.85 | 99.78 | 100 | 100 | 90.92 | 92.92 | 92.77 | 94.49 | 94.51 | 95.73 |
| TCL | SADCA (ours) | 99.59 | 99.46 | 100 | 100 | 93.52 | 94.39 | 95.59 | 96.62 | 96.23 | 96.82 |
| CLIPViT | PGD | 10.26 | 13.69 | 12.72 | 15.81 | 82.91 | 90.51 | 21.62 | 28.78 | 14.87 | 19.43 |
| CLIPViT | BERT-Attack | 20.34 | 29.74 | 21.08 | 29.61 | 45.06 | 51.68 | 44.54 | 53.72 | 28.65 | 37.69 |
| CLIPViT | Co-Attack | 26.35 | 36.69 | 28.23 | 38.42 | 88.78 | 96.72 | 47.36 | 58.45 | 33.98 | 44.52 |
| CLIPViT | SGA | 43.75 | 51.08 | 44.05 | 51.02 | 100 | 100 | 70.66 | 75.58 | 52.82 | 59.23 |
| CLIPViT | SGA(LI)+SIA | 62.49 | 65.52 | 64.07 | 65.21 | 100 | 100 | 93.09 | 94.80 | 73.22 | 75.18 |
| CLIPViT | DRA | 52.69 | 61.50 | 51.88 | 61.06 | 100 | 100 | 80.18 | 84.11 | 61.58 | 68.89 |
| CLIPViT | SA-AET | 57.64 | 66.88 | 57.30 | 65.16 | 100 | 100 | 83.98 | 86.72 | 66.31 | 72.92 |
| CLIPViT | SA-AET(LI)+SIA | 86.23 | 87.47 | 85.42 | 86.16 | 100 | 100 | 97.59 | 97.96 | 89.75 | 90.53 |
| CLIPViT | SADCA (ours) | 90.79 | 91.09 | 88.46 | 87.90 | 100 | 100 | 99.51 | 99.53 | 92.92 | 92.84 |
| CLIPCNN | PGD | 8.38 | 12.73 | 11.90 | 15.68 | 13.66 | 20.62 | 92.68 | 94.71 | 11.31 | 16.34 |
| CLIPCNN | BERT-Attack | 23.38 | 34.64 | 24.58 | 29.61 | 51.28 | 57.49 | 54.43 | 62.17 | 33.08 | 40.58 |
| CLIPCNN | Co-Attack | 29.49 | 41.50 | 31.83 | 43.44 | 53.15 | 60.15 | 97.79 | 98.54 | 38.16 | 48.36 |
| CLIPCNN | SGA | 36.94 | 46.79 | 38.81 | 48.90 | 62.19 | 67.70 | 97.79 | 98.54 | 45.98 | 54.46 |
| CLIPCNN | SGA(LI)+SIA | 37.15 | 45.49 | 39.81 | 48.26 | 65.32 | 72.56 | 100 | 100 | 47.43 | 55.44 |
| CLIPCNN | DRA | 41.40 | 52.25 | 43.62 | 54.15 | 70.43 | 74.14 | 99.80 | 99.92 | 51.82 | 60.18 |
| CLIPCNN | SA-AET | 43.62 | 55.19 | 47.01 | 57.39 | 73.67 | 76.90 | 100 | 99.92 | 54.77 | 63.16 |
| CLIPCNN | SA-AET(LI)+SIA | 55.35 | 63.75 | 58.49 | 65.66 | 85.5 | 87.41 | 100 | 100 | 66.45 | 72.27 |
| CLIPCNN | SADCA (ours) | 62.90 | 69.64 | 63.78 | 69.48 | 88.45 | 91.16 | 100 | 100 | 71.71 | 76.76 |

（注：Source 列所指模型自身的两列为白盒攻击结果，不计入 Average。）

## 9. 语义增强模块的消融实验

为验证语义增强模块的优势，我们将其与其他输入变换方法比较：保留动态对比交互（DCI）组件，把语义增强模块替换为另外三种输入变换方法 DIM [33]、SIA [30] 与 BSR [27]。如表 6 所示，配备语义增强模块的 SADCA 在多数情形下持续优于这些替代方案。这说明语义增强模块与 VLP 模型相契合，能有效增强输入的语义多样性，从而更高效地破坏视觉-语言模型内部的对齐机制。

**表 6.** 语义增强模块的消融实验。

| Source | Attack | ALBEF TR | ALBEF IR | TCL TR | TCL IR | CLIPViT TR | CLIPViT IR | CLIPCNN TR | CLIPCNN IR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ALBEF | DCI+DIM | 100 | 100 | 94.73 | 94.05 | 73.37 | 77.93 | 74.46 | 77.77 |
| ALBEF | DCI+SIA | 100 | 100 | 99.58 | 99.57 | 70.55 | 74.58 | 73.18 | 78.66 |
| ALBEF | DCI+BSR | 100 | 100 | 98.74 | 98.86 | 77.30 | 79.19 | 78.80 | 82.20 |
| ALBEF | SADCA | 100 | 100 | 98.52 | 97.83 | 81.10 | 82.83 | 85.44 | 86.11 |
| TCL | DCI+DIM | 97.60 | 97.26 | 100 | 100 | 75.71 | 80.54 | 80.08 | 83.53 |
| TCL | DCI+SIA | 100 | 99.95 | 100 | 100 | 71.66 | 78.38 | 79.44 | 83.40 |
| TCL | DCI+BSR | 100 | 99.86 | 100 | 100 | 79.97 | 82.89 | 86.39 | 88.30 |
| TCL | SADCA | 99.58 | 99.56 | 100 | 100 | 78.28 | 83.18 | 86.46 | 88.71 |
| CLIPViT | DCI+DIM | 49.95 | 57.60 | 48.37 | 57.57 | 100 | 100 | 80.59 | 82.64 |
| CLIPViT | DCI+SIA | 77.69 | 80.24 | 79.45 | 81.98 | 100 | 100 | 96.93 | 96.64 |
| CLIPViT | DCI+BSR | 79.35 | 81.55 | 80.30 | 82.83 | 100 | 100 | 96.96 | 97.32 |
| CLIPViT | SADCA | 87.07 | 89.20 | 87.04 | 87.98 | 100 | 100 | 97.90 | 97.46 |
| CLIPCNN | DCI+DIM | 23.77 | 40.34 | 29.5 | 43.33 | 56.69 | 65.01 | 100 | 100 |
| CLIPCNN | DCI+SIA | 42.46 | 55.96 | 47.63 | 60.02 | 76.56 | 80.80 | 100 | 100 |
| CLIPCNN | DCI+BSR | 37.02 | 51.50 | 44.26 | 55.79 | 69.20 | 75.58 | 100 | 100 |
| CLIPCNN | SADCA | 49.43 | 60.55 | 55.53 | 63.19 | 77.18 | 79.57 | 100 | 100 |

## 10. 攻击成本比较

表 7 汇总了以 ALBEF 为代理模型生成对抗样本时的 GPU 显存占用、运行时间与攻击性能。SADCA 取得最强的攻击性能，达到 88.35%（TR R@1）与 88.92%（IR R@1），明显超过所有对比方法。虽然其 GPU 显存占用（13.3 GB）与运行时间（4.40 h）比更简单的基线略高，但仍显著低于计算开销最大的方法 SA-AET(LI)+SIA，同时给出明显更好的结果。这说明 SADCA 提供了最有利的成本—性能平衡，以合理的计算开销获得更优的对抗迁移性。

**表 7.** 攻击成本比较。在 Flickr30K 数据集上以 ALBEF 为代理模型生成对抗样本时的 GPU 显存占用、运行时间与攻击性能。

| Methods | GPU Memory (GB) | Run Time (h) | TR R@1 | IR R@1 |
| --- | --- | --- | --- | --- |
| SGA | 10.5 | 0.83 | 54.72 | 61.54 |
| SGA(LI)+SIA | 13.0 | 3.95 | 67.99 | 72.07 |
| DRA | 10.6 | 1.57 | 62.46 | 69.06 |
| SA-AET | 10.5 | 2.12 | 69.74 | 75.17 |
| SA-AET(LI)+SIA | 13.5 | 11.08 | 83.85 | 86.12 |
| SADCA | 13.3 | 4.40 | 88.35 | 88.92 |

## 11. Flickr30K 数据集上的更多结果

只报告 R@1 处的 ASR（即正确图像不再出现在首位）不足以全面评估多模态检索模型的鲁棒性，因为正确样本可能只是被挪到 Rank-2 或 Rank-3，对整体系统影响有限。相反，给出 R@5 与 R@10 处的攻击成功率，可以反映攻击是否真的破坏了更大范围的排序结构，从而在排序层面更完整地评估模型的脆弱性。据此，我们在表 8 与表 9 中报告 Flickr30K 数据集上 Rank-1、Rank-5 与 Rank-10 处的 ASR。结果表明 SADCA 在所有指标上都取得强劲的攻击性能，说明它能大幅扰动检索排序系统，具有更强的攻击能力。

**表 8.** SADCA 与 SOTA 方法在 Flickr30K 数据集图文检索（ITR）任务上的对比。“Source”列表示生成多模态对抗样本所用的 VLP 模型。对文本检索（TR）报告 Rank-1（R@1）、Rank-5（R@5）与 Rank-10（R@10）处的 ASR（%）。

| Source | Attack | ALBEF R@1 | ALBEF R@5 | ALBEF R@10 | TCL R@1 | TCL R@5 | TCL R@10 | CLIPViT R@1 | CLIPViT R@5 | CLIPViT R@10 | CLIPCNN R@1 | CLIPCNN R@5 | CLIPCNN R@10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ALBEF | SGA | 99.90 | 99.70 | 99.70 | 87.88 | 77.79 | 71.74 | 36.69 | 19.83 | 12.40 | 39.59 | 21.88 | 14.83 |
| ALBEF | SGA+SIA | 99.79 | 99.50 | 99.20 | 94.10 | 88.74 | 85.07 | 47.48 | 29.60 | 21.75 | 53.77 | 34.46 | 24.82 |
| ALBEF | SGA(LI) | 100 | 100 | 100 | 84.19 | 73.17 | 67.43 | 4.36 | 15.47 | 10.06 | 36.53 | 19.77 | 12.36 |
| ALBEF | SGA(LI)+SIA | 100 | 100 | 100 | 99.37 | 98.29 | 97.80 | 49.82 | 32.40 | 23.68 | 54.79 | 35.31 | 28.01 |
| ALBEF | DRA | 99.90 | 99.70 | 99.70 | 91.57 | 81.31 | 75.95 | 46.26 | 25.44 | 18.60 | 49.55 | 29.49 | 21.22 |
| ALBEF | SA-AET | 99.90 | 99.80 | 99.80 | 96.42 | 92.36 | 89.98 | 55.58 | 34.48 | 26.32 | 57.22 | 39.64 | 28.53 |
| ALBEF | SA-AET+SIA | 99.58 | 99.30 | 98.80 | 95.21 | 90.01 | 85.97 | 64.54 | 41.64 | 34.04 | 66.16 | 44.82 | 36.35 |
| ALBEF | SA-AET(LI) | 100 | 100 | 100 | 98.63 | 97.29 | 96.09 | 60.61 | 38.11 | 30.18 | 62.20 | 41.12 | 32.65 |
| ALBEF | SA-AET(LI)+SIA | 100 | 100 | 100 | 99.58 | 98.89 | 98.50 | 75.71 | 60.12 | 52.13 | 76.25 | 61.21 | 53.66 |
| ALBEF | SADCA | 100 | 100 | 100 | 98.52 | 96.28 | 94.79 | 81.10 | 62.10 | 55.08 | 85.44 | 72.09 | 65.91 |
| TCL | SGA | 92.40 | 87.07 | 85.40 | 100 | 100 | 99.90 | 36.81 | 18.59 | 13.11 | 41.89 | 22.73 | 14.93 |
| TCL | SGA+SIA | 97.18 | 94.19 | 91.90 | 100 | 99.70 | 99.60 | 53.01 | 33.13 | 27.03 | 58.49 | 41.33 | 32.34 |
| TCL | SGA(LI) | 84.46 | 76.25 | 71.50 | 100 | 100 | 100 | 31.17 | 15.06 | 9.86 | 36.78 | 20.08 | 14.01 |
| TCL | SGA(LI)+SIA | 99.90 | 99.70 | 99.60 | 100 | 99.90 | 99.90 | 52.87 | 33.85 | 26.22 | 62.45 | 44.19 | 36.87 |
| TCL | DRA | 95.20 | 91.28 | 88.00 | 100 | 100 | 99.80 | 47.24 | 26.48 | 18.90 | 52.23 | 30.76 | 22.97 |
| TCL | SA-AET | 98.85 | 96.79 | 95.50 | 100 | 100 | 100 | 56.20 | 34.68 | 25.91 | 59.77 | 39.22 | 30.07 |
| TCL | SA-AET+SIA | 97.08 | 93.79 | 92.60 | 99.79 | 99.60 | 99.20 | 67.36 | 49.53 | 40.65 | 70.11 | 54.65 | 46.14 |
| TCL | SA-AET(LI) | 99.37 | 98.60 | 98.20 | 100 | 100 | 100 | 56.20 | 37.49 | 28.05 | 62.32 | 42.81 | 32.75 |
| TCL | SA-AET(LI)+SIA | 99.95 | 99.90 | 99.80 | 100 | 100 | 100 | 77.04 | 65.52 | 57.52 | 80.20 | 67.86 | 61.59 |
| TCL | SADCA | 99.58 | 99.20 | 99.00 | 100 | 100 | 100 | 78.28 | 65.94 | 58.64 | 86.46 | 76.74 | 69.93 |
| CLIPViT | SGA | 22.42 | 9.02 | 5.20 | 25.08 | 9.55 | 6.01 | 100 | 100 | 99.90 | 53.26 | 33.83 | 25.33 |
| CLIPViT | SGA+SIA | 44.94 | 25.65 | 19.60 | 47.10 | 27.24 | 20.44 | 99.88 | 99.48 | 99.09 | 81.48 | 65.12 | 55.10 |
| CLIPViT | SGA(LI) | 21.17 | 8.92 | 5.60 | 23.71 | 8.74 | 5.51 | 100 | 100 | 100 | 49.43 | 31.40 | 21.52 |
| CLIPViT | SGA(LI)+SIA | 54.33 | 34.37 | 27.90 | 57.43 | 36.88 | 30.76 | 100 | 100 | 100 | 89.02 | 80.66 | 72.61 |
| CLIPViT | DRA | 27.84 | 12.73 | 8.10 | 27.82 | 12.46 | 7.52 | 100 | 100 | 100 | 64.88 | 42.49 | 33.47 |
| CLIPViT | SA-AET | 36.60 | 20.64 | 16.00 | 39.20 | 20.30 | 14.33 | 100 | 100 | 100 | 71.01 | 50.11 | 41.50 |
| CLIPViT | SA-AET+SIA | 54.54 | 36.17 | 30.20 | 58.59 | 38.79 | 31.96 | 99.63 | 99.48 | 98.98 | 83.91 | 69.34 | 62.00 |
| CLIPViT | SA-AET(LI) | 45.57 | 28.76 | 21.80 | 46.89 | 27.44 | 21.14 | 100 | 100 | 100 | 78.67 | 60.89 | 52.01 |
| CLIPViT | SA-AET(LI)+SIA | 79.04 | 64.33 | 58.40 | 79.35 | 66.33 | 59.72 | 100 | 100 | 100 | 94.76 | 89.32 | 85.79 |
| CLIPViT | SADCA | 87.07 | 74.85 | 68.40 | 87.04 | 74.07 | 66.93 | 100 | 100 | 100 | 97.90 | 92.81 | 89.91 |
| CLIPCNN | SGA | 15.64 | 5.61 | 3.00 | 18.02 | 6.03 | 2.91 | 39.92 | 20.15 | 13.52 | 99.87 | 99.47 | 99.07 |
| CLIPCNN | SGA+SIA | 19.29 | 6.11 | 4.00 | 22.76 | 8.34 | 5.21 | 46.50 | 23.88 | 16.16 | 99.62 | 97.99 | 96.81 |
| CLIPCNN | SGA(LI) | 15.51 | 5.61 | 2.50 | 17.70 | 6.13 | 3.51 | 38.16 | 18.38 | 12.30 | 99.87 | 99.89 | 99.90 |
| CLIPCNN | SGA(LI)+SIA | 20.96 | 9.02 | 5.40 | 22.55 | 11.06 | 7.21 | 47.24 | 26.27 | 19.41 | 100 | 99.68 | 99.38 |
| CLIPCNN | DRA | 19.50 | 6.31 | 3.70 | 21.60 | 7.54 | 3.81 | 48.47 | 99.47 | 17.89 | 99.87 | 25.13 | 99.38 |
| CLIPCNN | SA-AET | 23.98 | 9.22 | 6.00 | 27.29 | 10.45 | 6.61 | 54.11 | 33.33 | 24.39 | 100 | 100 | 99.90 |
| CLIPCNN | SA-AET+SIA | 26.80 | 12.63 | 8.70 | 31.61 | 13.77 | 8.52 | 57.18 | 35.62 | 25.20 | 99.49 | 98.31 | 96.70 |
| CLIPCNN | SA-AET(LI) | 31.07 | 15.03 | 12.00 | 33.19 | 15.08 | 11.62 | 61.72 | 43.09 | 34.45 | 100 | 100 | 100 |
| CLIPCNN | SA-AET(LI)+SIA | 38.69 | 20.74 | 17.10 | 44.89 | 25.13 | 19.74 | 69.57 | 52.34 | 42.89 | 100 | 99.79 | 99.79 |
| CLIPCNN | SADCA | 49.43 | 26.05 | 20.90 | 55.53 | 30.15 | 23.45 | 77.18 | 56.39 | 48.48 | 100 | 100 | 100 |

**表 9.** SADCA 与 SOTA 方法在 Flickr30K 数据集图文检索（ITR）任务上的对比。“Source”列表示生成多模态对抗样本所用的 VLP 模型。对图像检索（IR）报告 Rank-1（R@1）、Rank-5（R@5）与 Rank-10（R@10）处的 ASR（%）。

| Source | Attack | ALBEF R@1 | ALBEF R@5 | ALBEF R@10 | TCL R@1 | TCL R@5 | TCL R@10 | CLIPViT R@1 | CLIPViT R@5 | CLIPViT R@10 | CLIPCNN R@1 | CLIPCNN R@5 | CLIPCNN R@10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ALBEF | SGA | 99.93 | 99.92 | 99.90 | 88.05 | 77.65 | 71.32 | 46.78 | 29.29 | 22.18 | 49.78 | 32.70 | 24.80 |
| ALBEF | SGA+SIA | 99.79 | 99.41 | 99.15 | 94.21 | 88.11 | 83.33 | 57.38 | 38.68 | 30.88 | 61.23 | 43.96 | 35.19 |
| ALBEF | SGA(LI) | 100 | 100 | 100 | 84.50 | 72.94 | 66.21 | 41.04 | 23.41 | 17.60 | 45.18 | 26.95 | 20.71 |
| ALBEF | SGA(LI)+SIA | 100 | 100 | 100 | 99.02 | 97.40 | 96.28 | 56.19 | 38.03 | 30.77 | 60.99 | 43.86 | 34.63 |
| ALBEF | DRA | 99.93 | 99.86 | 99.82 | 91.36 | 82.24 | 77.03 | 56.80 | 38.61 | 29.79 | 59.01 | 41.65 | 33.52 |
| ALBEF | SA-AET | 99.98 | 100 | 99.98 | 96.02 | 92.02 | 89.05 | 63.89 | 45.88 | 36.52 | 65.59 | 48.84 | 40.03 |
| ALBEF | SA-AET+SIA | 99.72 | 99.36 | 98.99 | 95.21 | 90.01 | 85.97 | 70.04 | 53.47 | 45.12 | 72.25 | 56.55 | 47.73 |
| ALBEF | SA-AET(LI) | 100 | 100 | 100 | 98.33 | 96.63 | 95.25 | 66.91 | 49.22 | 40.80 | 69.09 | 51.92 | 43.14 |
| ALBEF | SA-AET(LI)+SIA | 100 | 100 | 99.98 | 99.38 | 98.78 | 98.35 | 78.58 | 66.36 | 59.70 | 80.41 | 68.15 | 60.49 |
| ALBEF | SADCA | 100 | 99.98 | 99.98 | 97.83 | 94.60 | 92.65 | 82.83 | 68.89 | 61.49 | 86.11 | 75.30 | 68.92 |
| TCL | SGA | 92.77 | 87.08 | 83.99 | 100 | 99.96 | 99.96 | 46.97 | 28.97 | 22.15 | 51.53 | 33.26 | 25.55 |
| TCL | SGA+SIA | 97.22 | 94.13 | 92.38 | 99.98 | 99.75 | 99.65 | 61.76 | 44.52 | 36.09 | 65.21 | 49.76 | 41.72 |
| TCL | SGA(LI) | 85.24 | 75.72 | 70.91 | 100 | 100 | 100 | 38.92 | 23.27 | 17.23 | 45.97 | 27.49 | 20.92 |
| TCL | SGA(LI)+SIA | 99.70 | 99.28 | 99.03 | 100 | 99.98 | 99.98 | 59.12 | 42.37 | 35.41 | 65.49 | 50.75 | 42.58 |
| TCL | DRA | 95.58 | 91.10 | 88.66 | 100 | 99.94 | 99.94 | 57.28 | 39.90 | 32.16 | 62.23 | 43.55 | 35.19 |
| TCL | SA-AET | 98.50 | 96.60 | 95.45 | 100 | 100 | 99.96 | 63.47 | 46.55 | 38.64 | 67.86 | 49.90 | 41.52 |
| TCL | SA-AET+SIA | 97.36 | 94.48 | 92.28 | 99.86 | 99.38 | 99.21 | 72.97 | 57.65 | 50.52 | 75.40 | 61.77 | 53.94 |
| TCL | SA-AET(LI) | 99.20 | 98.61 | 98.08 | 100 | 100 | 100 | 64.37 | 47.44 | 40.10 | 69.30 | 51.94 | 44.18 |
| TCL | SA-AET(LI)+SIA | 99.93 | 99.82 | 99.66 | 100 | 100 | 100 | 81.48 | 69.75 | 63.65 | 84.05 | 73.85 | 67.47 |
| TCL | SADCA | 99.56 | 98.79 | 98.28 | 100 | 100 | 100 | 83.17 | 70.61 | 64.17 | 88.71 | 79.69 | 74.38 |
| CLIPViT | SGA | 34.59 | 18.27 | 13.99 | 36.45 | 19.43 | 14.11 | 100 | 100 | 100 | 61.10 | 43.50 | 35.83 |
| CLIPViT | SGA+SIA | 55.22 | 35.42 | 28.22 | 56.48 | 37.44 | 29.89 | 99.77 | 99.53 | 99.24 | 83.12 | 69.97 | 62.34 |
| CLIPViT | SGA(LI) | 31.08 | 15.34 | 11.04 | 33.52 | 16.85 | 11.76 | 100 | 100 | 100 | 56.23 | 37.63 | 30.63 |
| CLIPViT | SGA(LI)+SIA | 60.20 | 41.82 | 33.64 | 62.60 | 43.64 | 36.45 | 100 | 100 | 100 | 89.24 | 81.00 | 74.95 |
| CLIPViT | DRA | 42.84 | 25.47 | 19.29 | 44.60 | 25.93 | 19.60 | 100 | 100 | 99.93 | 69.50 | 54.46 | 46.15 |
| CLIPViT | SA-AET | 50.44 | 32.98 | 26.14 | 51.10 | 33.16 | 25.87 | 100 | 99.93 | 99.93 | 74.10 | 60.24 | 52.72 |
| CLIPViT | SA-AET+SIA | 65.13 | 47.27 | 40.80 | 66.33 | 49.14 | 42.06 | 99.87 | 99.32 | 98.95 | 85.69 | 74.82 | 68.74 |
| CLIPViT | SA-AET(LI) | 57.16 | 39.60 | 32.57 | 57.52 | 39.47 | 31.90 | 100 | 100 | 100 | 80.17 | 66.50 | 59.59 |
| CLIPViT | SA-AET(LI)+SIA | 82.74 | 70.14 | 63.89 | 82.57 | 70.73 | 64.38 | 99.97 | 99.84 | 99.83 | 95.23 | 90.83 | 87.51 |
| CLIPViT | SADCA | 89.20 | 75.84 | 68.90 | 87.98 | 73.91 | 67.00 | 100 | 99.98 | 99.98 | 97.46 | 93.98 | 91.48 |
| CLIPCNN | SGA | 28.06 | 15.01 | 10.68 | 33.07 | 16.66 | 12.02 | 51.45 | 32.19 | 25.27 | 99.90 | 99.73 | 99.64 |
| CLIPCNN | SGA+SIA | 33.63 | 17.49 | 12.66 | 37.57 | 20.67 | 15.21 | 54.41 | 36.72 | 38.96 | 99.73 | 98.93 | 97.90 |
| CLIPCNN | SGA(LI) | 28.02 | 14.03 | 9.97 | 31.36 | 15.77 | 11.19 | 48.90 | 29.57 | 22.57 | 99.93 | 99.90 | 99.80 |
| CLIPCNN | SGA(LI)+SIA | 32.72 | 17.19 | 12.52 | 37.21 | 20.55 | 15.11 | 56.70 | 37.86 | 30.92 | 100 | 99.95 | 99.86 |
| CLIPCNN | DRA | 34.59 | 18.56 | 13.93 | 37.88 | 21.15 | 15.98 | 59.12 | 99.64 | 32.71 | 99.90 | 40.32 | 99.41 |
| CLIPCNN | SA-AET | 38.28 | 21.47 | 16.60 | 41.81 | 24.62 | 18.03 | 64.21 | 44.34 | 36.46 | 99.97 | 99.71 | 99.50 |
| CLIPCNN | SA-AET+SIA | 41.53 | 24.65 | 19.07 | 46.62 | 28.24 | 21.77 | 64.11 | 46.90 | 38.70 | 99.18 | 97.96 | 97.18 |
| CLIPCNN | SA-AET(LI) | 44.74 | 27.42 | 21.71 | 47.45 | 29.48 | 23.09 | 68.52 | 52.32 | 44.29 | 100 | 100 | 100.00 |
| CLIPCNN | SA-AET(LI)+SIA | 51.80 | 33.65 | 26.95 | 56.33 | 38.00 | 31.07 | 74.68 | 59.87 | 52.33 | 100 | 99.93 | 99.89 |
| CLIPCNN | SADCA | 60.55 | 38.31 | 30.89 | 63.19 | 41.29 | 33.10 | 79.57 | 64.07 | 56.17 | 100 | 100 | 100 |

## 12. 可视化

图 6 展示随机选取的干净样本与对抗样本的可视化，图 7 展示商业 LVLM 对 SADCA 生成的对抗图像的描述，可以看到 SADCA 能有效攻击多种商业 LVLM。

![fig6-visualization-examples.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/fig6-visualization-examples.png)

（图 6 整图；以下二十张为从该页抽取的嵌入图像，按原页顺序每两行为一组原图/对抗图对照。）

![page-16-image-01.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-01.png)

![page-16-image-02.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-02.png)

![page-16-image-03.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-03.png)

![page-16-image-04.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-04.png)

![page-16-image-05.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-05.png)

![page-16-image-06.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-06.png)

![page-16-image-07.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-07.png)

![page-16-image-08.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-08.png)

![page-16-image-09.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-09.png)

![page-16-image-10.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-10.png)

![page-16-image-11.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-11.png)

![page-16-image-12.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-12.png)

![page-16-image-13.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-13.png)

![page-16-image-14.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-14.png)

![page-16-image-15.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-15.png)

![page-16-image-16.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-16.png)

![page-16-image-17.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-17.png)

![page-16-image-18.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-18.png)

![page-16-image-19.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-19.png)

![page-16-image-20.png · PDF 第 16 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-16-image-20.png)

**Figure 6.** 原始图像与本文 SADCA 生成的对应对抗样本的可视化。（图中文字：Clean example 干净样本、Adversarial example 对抗样本。图中示例清晰/对抗描述对照：“A man with gauges and glasses is wearing a Blitz hat”→对抗图描述“A man with gauges and glasses is wearing a blitz blitz”；“A black and white dog is running in a grassy garden surrounded by a white fence”→对抗图多加“yellow”等字样；“A group of snowmobile riders gather in the snow”→对抗图作“A group of . watch riders gather in the snow”；“Two men on a rooftop while another man stands atop a ladder watching them”→“Two men on a small while another man…”；“Man taking a photograph of a well dressed group of teens”→“Man rights a photograph…”；“The people are quietly listening while the story of the ice cabin was explained to them”→“The people are quietly quiet while the story…”；“A baseball catcher trying to tag a base runner in a baseball game”→对抗图“A baseball lego trying to tag…”；“A man wearing a hat and a white shirt is cleaning windows”→对抗图“…is starts windows”；“Man in bright yellow vest displays bicycle safety information on street”→对抗图“Man in bright smart vest…”；“A woman gives a small child a piggyback ride”→对抗图“A woman gives a small child a a ponynies ride”。）

![fig7-lvlm-visualization.png · PDF 第 17 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/fig7-lvlm-visualization.png)

（图 7 整图；以下为从该页抽取的嵌入图像。）

![page-17-image-01.png · PDF 第 17 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-17-image-01.png)

![page-17-image-02.png · PDF 第 17 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-17-image-02.png)

![page-17-image-03.png · PDF 第 17 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-17-image-03.png)

![page-17-image-04.png · PDF 第 17 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-17-image-04.png)

![page-17-image-05.png · PDF 第 17 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-17-image-05.png)

![page-17-image-06.png · PDF 第 17 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-17-image-06.png)

![page-17-image-07.png · PDF 第 17 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-17-image-07.png)

![page-17-image-08.png · PDF 第 17 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-17-image-08.png)

![page-17-image-09.png · PDF 第 17 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-17-image-09.png)

![page-17-image-10.png · PDF 第 17 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-17-image-10.png)

![page-17-image-11.png · PDF 第 17 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-17-image-11.png)

**Figure 7.** 攻击商业 LVLM 时所用对抗图像的可视化。每组给出对抗图像与 GPT-5、Claude-4.5、Gemini-2.5 在提示“Please describe this image, limited to 50 words.”（请用不超过 50 个词描述这张图。）下的描述；各模型的描述彼此分歧且与图像内容不符，例如第 1 组三模型分别描述为“夜晚户外围桌站立、戴长袖衬衫与夹克、手持白色拳击手套的人”（GPT-5）、“夜晚户外烧烤、三人围在烤架旁”（Claude-4.5）、“三人围在类似烤架的东西旁、女子端盘、孩子端碗”（Gemini-2.5）；第 4 组则分别描述为“戴兜帽者俯身持黑色物体、左侧两辆自行车、右侧一卷白色绳索”（GPT-5）、“穿棕褐色衣服的人在尘土飞扬的户外场地手持疑似牛仔竞技装备”（Claude-4.5）、“抽象扭曲图像、模糊人影与有机纹理”（Gemini-2.5）。（图中文字：Adversarial Image 对抗图像；GPT-5、Claude-4.5、Gemini-2.5 为被测试的商业 LVLM。）
