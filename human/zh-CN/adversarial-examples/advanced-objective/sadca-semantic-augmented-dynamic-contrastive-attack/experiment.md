# 实验

[中文目录](index.md) · [原始 PDF 第 5 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/paper.pdf#page=5)

## 4.1 实验设置

**数据集与 VLP 模型。** 为评估所提方法的有效性，我们选取两个广泛使用的多模态数据集 Flickr30K [20] 与 MSCOCO [15]，在图文检索任务上开展实验。在跨任务迁移性实验中，我们使用 RefCOCO+ [38] 数据集做视觉定位（VG）任务，使用 MSCOCO 数据集做图像描述（IC）任务。遵循 [18]，我们采用两类常用的 VLP 模型：基于融合（fusion-based）的 VLP 与基于对齐（alignment-based）的 VLP。基于融合的模型选用 ALBEF [10] 与 TCL [37]；基于对齐的模型选用 CLIPViT 与 CLIPCNN [22] 进行评估。

**对抗攻击设置。** 遵循 [18]，我们采用 BERT-Attack [12]，设定文本扰动预算 $\epsilon_t = 1$，并使用含 10 个候选词的词表 $W$ 进行文本对抗攻击。图像对抗攻击采用 $\ell_\infty$ 范数约束，扰动预算 $\epsilon_v = 8/255$。我们将所提 SADCA 与若干 SOTA 方法比较，包括 PGD [19]、Bert-Attack [12]、Co-Attack [40]、SGA [18]、DRA [2] 与 SA-AET [7]。对这些方法的原始版本，我们遵循其默认设置，将图像对抗攻击的迭代次数配置为 $J = 10$。此外，我们将 SGA 与 SA-AET 与输入变换方法 SIA [30] 结合，构造增强版本 SGA(LI)+SIA 与 SA-AET(LI)+SIA；这些增强版本使用更大的迭代次数 $J = 50$，以与 SADCA 的迭代预算相匹配。对本文提出的 SADCA，我们设定步长 $\alpha = 2/255$、动量因子 $\mu = 1.0$、动态交互迭代次数 $I = 5$、图像攻击迭代次数 $J = 10$、负样本数 $K = 20$、负样本加权因子 $\lambda = 0.2$、语义增强次数 $S = 10$。所有实验均在单张 NVIDIA RTX 3090 GPU 上进行。

**评价指标。** 对图文检索任务，我们使用 Rank-1 处的攻击成功率（attack success rate, ASR）（即 R@1）作为对抗迁移性的评价指标。ASR 表示生成的对抗样本中成功攻击的比例；ASR 越高说明攻击越有效、迁移性越强。对视觉定位与图像描述任务，我们比较攻击前后目标模型的性能。

## 4.2 实验结果

**跨模型对抗迁移性。** 我们在 ITR 任务上，用四个代表性 VLP 模型 ALBEF、TCL、CLIPViT 与 CLIPCNN 评估跨模型迁移性：每个模型作为源模型生成对抗样本，再迁移去攻击其余三个模型。如表 1（原文正文此处误引为 Table 5）所示，SADCA 在 TR 与 IR 两种任务上都取得最高的平均 ASR，表现出跨架构与跨训练范式的强泛化能力。例如，从 ALBEF 迁移到 CLIPCNN 时，SADCA 比 SA-AET(LI)+SIA 高 9.19%（TR）与 5.7%（IR）；类似地，从 CLIPCNN 迁移到 CLIPViT 时，它比次优方法分别高 7.61% 与 4.89%。这表明动态对比交互与语义增强机制有效促成了语义发散，使对抗样本能够在语义空间内探索更广的攻击方向。MSCOCO 数据集上的附加结果见补充材料。

**表 1.** SADCA 与 SOTA 方法在 Flickr30K 数据集图文检索（ITR）任务上的对比。“Source”列表示生成多模态对抗样本所用的 VLP 模型。对图像检索（IR）与文本检索（TR）均报告 Rank-1（R@1）处的 ASR（%）。“Average”表示在黑盒 VLP 模型上的平均 ASR。

| Source | Attack | ALBEF TR | ALBEF IR | TCL TR | TCL IR | CLIPViT TR | CLIPViT IR | CLIPCNN TR | CLIPCNN IR | Average TR | Average IR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ALBEF | PGD | 93.74 | 94.43 | 24.03 | 27.90 | 10.67 | 15.82 | 14.05 | 19.11 | 16.25 | 20.94 |
| ALBEF | BERT-Attack | 11.57 | 27.46 | 12.64 | 28.07 | 29.33 | 43.17 | 32.69 | 46.11 | 24.89 | 39.12 |
| ALBEF | Co-Attack | 97.08 | 98.36 | 39.52 | 51.24 | 29.82 | 38.92 | 31.29 | 41.99 | 33.54 | 44.72 |
| ALBEF | SGA | 99.90 | 99.93 | 87.88 | 88.05 | 36.69 | 46.78 | 39.59 | 49.78 | 54.72 | 61.54 |
| ALBEF | SGA(LI)+SIA | 100 | 100 | 99.37 | 99.02 | 49.82 | 56.19 | 54.79 | 60.99 | 67.99 | 72.07 |
| ALBEF | DRA | 99.90 | 99.93 | 91.57 | 91.36 | 46.26 | 56.80 | 49.55 | 59.01 | 62.46 | 69.06 |
| ALBEF | SA-AET | 99.90 | 99.98 | 96.42 | 96.02 | 55.58 | 63.89 | 57.22 | 65.59 | 69.74 | 75.17 |
| ALBEF | SA-AET(LI)+SIA | 100 | 100 | 99.58 | 99.38 | 75.71 | 78.58 | 76.25 | 80.41 | 83.85 | 86.12 |
| ALBEF | SADCA (ours) | 100 | 100 | 98.52 | 97.83 | 81.10 | 82.83 | 85.44 | 86.11 | 88.35 | 88.92 |
| TCL | PGD | 35.77 | 41.67 | 99.37 | 99.33 | 10.18 | 16.30 | 14.81 | 21.10 | 20.25 | 26.36 |
| TCL | BERT-Attack | 11.89 | 26.82 | 14.54 | 29.17 | 29.69 | 43.36 | 33.46 | 46.07 | 25.01 | 38.75 |
| TCL | Co-Attack | 49.84 | 60.36 | 91.68 | 93.65 | 32.64 | 42.69 | 32.06 | 47.82 | 38.18 | 50.29 |
| TCL | SGA | 92.40 | 92.77 | 100 | 100 | 36.81 | 46.97 | 41.89 | 51.53 | 57.70 | 63.76 |
| TCL | SGA(LI)+SIA | 99.90 | 99.70 | 100 | 100 | 52.87 | 59.12 | 62.45 | 65.49 | 71.74 | 74.77 |
| TCL | DRA | 95.20 | 95.58 | 100 | 100 | 47.24 | 57.28 | 52.23 | 62.23 | 64.89 | 71.70 |
| TCL | SA-AET | 98.85 | 98.50 | 100 | 100 | 56.20 | 63.47 | 59.77 | 67.86 | 71.61 | 76.61 |
| TCL | SA-AET(LI)+SIA | 99.95 | 99.93 | 100 | 100 | 77.04 | 81.48 | 80.20 | 84.05 | 85.73 | 88.49 |
| TCL | SADCA (ours) | 99.58 | 99.56 | 100 | 100 | 78.28 | 83.18 | 86.46 | 88.71 | 88.11 | 90.48 |
| CLIPViT | PGD | 3.13 | 6.48 | 4.43 | 8.83 | 69.33 | 84.79 | 13.03 | 17.43 | 6.86 | 10.91 |
| CLIPViT | BERT-Attack | 9.59 | 22.64 | 11.80 | 25.07 | 28.34 | 39.00 | 30.40 | 37.43 | 17.26 | 28.38 |
| CLIPViT | Co-Attack | 8.55 | 20.18 | 10.01 | 21.29 | 78.53 | 87.50 | 29.50 | 38.49 | 16.02 | 26.65 |
| CLIPViT | SGA | 22.42 | 34.59 | 25.08 | 36.45 | 100 | 100 | 53.26 | 61.10 | 33.59 | 44.05 |
| CLIPViT | SGA(LI)+SIA | 54.33 | 60.20 | 57.43 | 62.60 | 100 | 100 | 89.02 | 89.24 | 66.93 | 70.68 |
| CLIPViT | DRA | 27.84 | 42.84 | 27.82 | 44.60 | 100 | 100 | 64.88 | 69.50 | 40.18 | 52.31 |
| CLIPViT | SA-AET | 36.60 | 50.44 | 39.20 | 51.10 | 100 | 100 | 71.01 | 74.10 | 48.94 | 58.55 |
| CLIPViT | SA-AET(LI)+SIA | 79.04 | 82.74 | 79.35 | 82.57 | 100 | 99.97 | 94.76 | 95.23 | 84.38 | 86.85 |
| CLIPViT | SADCA (ours) | 87.07 | 89.20 | 87.04 | 87.98 | 100 | 100 | 97.90 | 97.46 | 90.68 | 91.55 |
| CLIPCNN | PGD | 2.29 | 6.15 | 4.53 | 8.88 | 5.40 | 12.08 | 89.78 | 93.04 | 4.07 | 9.04 |
| CLIPCNN | BERT-Attack | 9.86 | 23.27 | 12.33 | 25.48 | 27.12 | 37.44 | 30.40 | 40.10 | 16.44 | 28.73 |
| CLIPCNN | Co-Attack | 10.53 | 23.62 | 12.54 | 26.05 | 27.24 | 40.62 | 95.91 | 96.50 | 16.77 | 30.10 |
| CLIPCNN | SGA | 15.64 | 28.06 | 18.02 | 33.07 | 39.92 | 51.45 | 99.87 | 99.90 | 24.53 | 37.53 |
| CLIPCNN | SGA(LI)+SIA | 20.96 | 32.72 | 22.55 | 37.21 | 47.24 | 56.70 | 100 | 100 | 30.25 | 42.21 |
| CLIPCNN | DRA | 19.50 | 34.59 | 21.60 | 37.88 | 48.47 | 59.12 | 99.87 | 99.90 | 29.86 | 43.86 |
| CLIPCNN | SA-AET | 23.98 | 38.28 | 27.29 | 41.81 | 54.11 | 64.21 | 100 | 99.97 | 35.13 | 48.10 |
| CLIPCNN | SA-AET(LI)+SIA | 38.69 | 51.80 | 44.89 | 56.33 | 69.57 | 74.68 | 100 | 100 | 51.05 | 60.94 |
| CLIPCNN | SADCA (ours) | 49.43 | 60.55 | 55.53 | 63.19 | 77.18 | 79.57 | 100 | 100 | 60.71 | 67.77 |

（注：Source 列所指模型自身的两列是白盒攻击结果，不计入 Average；Average 只在其余三个黑盒模型上取平均。）

**跨任务对抗迁移性。** 除了评估多模态对抗样本在不同 VLP 模型之间的迁移性，我们还实验评估 SADCA 在不同视觉-语言（V+L）任务之间的迁移效果：从 ITR 任务生成对抗样本，再考察其对 VG 与 IC 任务的影响。对 IC 任务，我们用预训练于 ITR 任务的 ALBEF 模型生成对抗图像，再将对抗图像输入 BLIP [11] 模型生成图像描述。对 VG 任务，我们用预训练于 ITR 任务的 ALBEF 模型生成对抗图像，同时用同一模型在 VG 任务上微调后的版本定位图像区域。如表 2 的结果所示，多模态对抗样本表现出很强的跨任务对抗迁移性，能同时影响 VG 与 IC 任务的性能。与其他 SOTA 方法相比，SADCA 生成的对抗样本使 VG 与 IC 指标出现显著更大的下降，这体现出 SADCA 在跨任务对抗迁移性上的优越有效性，持续优于所有其他方法。图 2 展示了 SADCA 生成的对抗图像在图像描述与视觉定位上的结果：生成的描述与定位区域均明显偏离预期输出，说明 SADCA 的有效性。

**表 2.** 跨任务迁移性。用 ALBEF 模型生成多模态对抗样本，攻击 RefCOCO+ 数据集上的视觉定位（VG）任务与 MSCOCO 数据集上的图像描述（IC）任务。“Clean”表示未受任何攻击时各任务的性能；在两个任务中数值越低表示对抗攻击越有效。

| Attack | ITR → VG Val ↓ | TestA ↓ | TestB ↓ | ITR → IC B@4 ↓ | METEOR ↓ | ROUGE-L ↓ | CIDEr ↓ | SPICE ↓ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Clean | 58.46 | 65.89 | 46.25 | 39.7 | 31.0 | 60.0 | 133.3 | 23.8 |
| SGA | 50.56 | 57.42 | 40.66 | 28.0 | 24.6 | 51.2 | 91.4 | 17.7 |
| DRA | 49.70 | 56.32 | 40.54 | 27.2 | 24.2 | 50.7 | 88.3 | 17.2 |
| SA-AET | 47.44 | 53.27 | 38.58 | 21.0 | 20.5 | 45.2 | 65.7 | 13.6 |
| SADCA (ours) | 46.78 | 52.41 | 37.10 | 17.4 | 17.9 | 42.2 | 50.3 | 10.7 |

![fig2-visualization.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/fig2-visualization.png)

（图 2 整图；以下六张为从该页抽取的其中嵌入图像。）

![page-07-image-01.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-07-image-01.png)

![page-07-image-02.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-07-image-02.png)

![page-07-image-03.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-07-image-03.png)

![page-07-image-04.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-07-image-04.png)

![page-07-image-05.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-07-image-05.png)

![page-07-image-06.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/page-07-image-06.png)

**Figure 2.** 图像描述与视觉定位任务上的可视化。（图中文字：Adversarial image 对抗图像、Generated caption 生成的描述、Adversarial visualization 对抗可视化、(a) Image Captioning Task 图像描述任务、(b) Visual Grounding Task 视觉定位任务。图像注记示例：“a room with a bed and a desk”（一间有床和书桌的房间）、“a woman in black tights bending down to pick up a red fire hydrant”（一个穿黑色紧身裤的女人弯腰去捡红色消防栓）、“Three zebras are standing in an open field.”（三匹斑马站在开阔地里）、“A cup of coffee on a plate with a spoon.”（盘子里一杯咖啡配一把勺子）、“A kid dressed in black is on his skateboard on a skateboard ramp.”（一个穿黑衣的孩子在滑板坡道上的滑板上）、“a man sitting on top of a tree stump”（一个男人坐在树桩上）。）

**LVLM 上的对抗迁移性。** 随着数据规模与模型参数的增长，大型视觉-语言模型（LVLM）日益普及。因此我们在一系列 LVLM 上评估 SADCA 的性能，包括开源模型 LLaVA [16]、Qwen3-VL [36]、InternVL3 [44]、Qwen2.5-VL [1]，以及闭源模型 GPT-5、GPT-4o-mini、Gemini-2.0、Claude-4.5。考虑到传统 VLP 模型与 LVLM 任务之间的差异，我们重新设计了实验设置：采用二分类判定模板（“Does the picture depict that ‘...’? Only answer Yes or No.”，即“这张图是否描绘了‘……’？只回答 Yes 或 No。”）构造对抗文本提示，与对抗图像一起作为模型输入，然后让 LVLM 在对抗条件下做出二分类预测。如表 3 所示，SADCA 在所有模型上都取得最高的 ASR，展现出很强的对抗迁移性。开源与闭源 LVLM 在面对多模态对抗样本时都表现出较差的鲁棒性；这一观察说明，在 LVLM 的发展中，确保对对抗威胁的鲁棒性与提升准确率和整体性能同样重要。

**表 3.** LVLM 上的对抗迁移性。用 ALBEF 模型生成多模态对抗样本，在 Flickr30K 数据集上攻击各 LVLM。

| Attack | LLaVA-1.5-7B | Qwen3-VL-8B | InternVL3-8B | Qwen2.5-VL-7B | GPT-5 | GPT-4o-mini | Gemini-2.0 | Claude-4.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Clean | 3.46 | 14.4 | 4.72 | 11.04 | 23.88 | 15.00 | 6.96 | 21.80 |
| SGA | 17.60 | 47.00 | 17.60 | 36.00 | 50.65 | 40.96 | 30.12 | 63.32 |
| SGA(LI)+SIA | 27.30 | 62.76 | 27.30 | 45.92 | 52.17 | 46.54 | 27.92 | 64.18 |
| SA-AET | 14.30 | 60.16 | 25.72 | 48.20 | 60.26 | 50.86 | 38.50 | 72.28 |
| SA-AET(LI)+SIA | 35.20 | 80.14 | 46.68 | 67.50 | 68.08 | 62.48 | 41.56 | 75.12 |
| SADCA (ours) | 40.34 | 86.34 | 69.06 | 82.82 | 78.61 | 79.12 | 52.06 | 79.02 |

## 4.3 参数分析

我们对 SADCA 的超参数进行实验，包括动态交互迭代次数 $I$、语义增强次数 $S$、负样本数 $K$ 以及负样本引导的加权因子 $\lambda$。如图 3 所示，增加动态交互次数能更彻底地破坏跨模态交互，带来更强的攻击性能，但在较大取值处效果趋于饱和。更大的 $S$ 通过丰富语义多样性提升迁移性，$S = 10$ 在性能与效率之间给出了良好折中。对加权因子 $\lambda$，由于负样本主要起排斥力、用于引导对抗方向，较小的 $\lambda$ 倾向于取得更好的性能。对 $K$，中等取值（如 $K = 20$）能平衡有效引导与噪声抑制。

![fig3-hyperparameters.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/fig3-hyperparameters.png)

**Figure 3.** 不同参数下的 ASR（%），包括动态交互次数 $I$、语义增强次数 $S$、负样本数 $K$ 与加权因子 $\lambda$。对抗样本在 Flickr30K 数据集上以 CLIPCNN 为源模型生成，并在其他黑盒模型上评估。（图中文字：Dynamic interaction 动态交互、Semantic augmentation number 语义增强次数、Weighting factor 加权因子、Number of negative samples 负样本数；纵轴 ASR (%)，系列 TR、IR。）

## 4.4 消融实验

**负样本选择策略的影响。** 我们探索了若干负样本选择策略：(1) 选择与正样本特征相似度最高的 $K$ 个样本；(2) 选择特征相似度最低的 $K$ 个样本；(3) 基于相似度排序列表，选择中等相似度的 $K$ 个样本；(4) 随机选择 $K$ 个负样本。如表 4 所示，随机选择取得了最佳性能，原因是其样本多样性更高，从而增强泛化性与迁移性。相比之下，选择最相似的负样本会导致对局部决策边界的过拟合，而最不相似的负样本提供的梯度较弱；中等相似度的负样本取得折中，但仍缺乏足够多样性以支持强泛化。

**表 4.** 负样本选择策略的消融实验。对抗样本由 CLIPCNN 生成。

| 策略 | ALBEF TR R@1 | ALBEF IR R@1 | TCL TR R@1 | TCL IR R@1 | CLIPViT TR R@1 | CLIPViT IR R@1 |
| --- | --- | --- | --- | --- | --- | --- |
| Strategy (1) | 44.00 | 56.13 | 49.43 | 59.33 | 74.11 | 77.51 |
| Strategy (2) | 41.81 | 54.58 | 47.84 | 58.17 | 73.13 | 76.80 |
| Strategy (3) | 44.53 | 58.40 | 50.16 | 60.38 | 75.58 | 79.22 |
| Strategy (4) | 45.15 | 57.48 | 51.42 | 60.43 | 75.71 | 79.06 |

（四种策略依次为：(1) 最相似、(2) 最不相似、(3) 中等相似度、(4) 随机选择。）

**不同模块的影响。** 我们对 SADCA 的核心组件做消融实验，包括对比交互（CI）、动态交互（DI）与语义增强模块（SA）。如图 4 所示，每个组件单独加入都能提升攻击性能，而包含全部组件的 SADCA 取得最佳整体结果。另外，我们在相同迭代次数下用静态交互替换动态交互，静态交互下观察到的性能下降突显了动态交互在破坏跨模态对齐上的有效性。值得注意的是，动态交互与语义增强模块结合时性能提升尤为显著，说明二者的协同共同扩大了对抗扰动在语义空间中的覆盖范围与破坏深度。

![fig4-module-ablation.png · PDF 第 8 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/assets/fig4-module-ablation.png)

**Figure 4.** SADCA 不同模块的消融实验。对抗样本在 Flickr30K 数据集上以 CLIPCNN 为源模型生成，并在其他黑盒模型上评估。（图中文字：Text retrieval 文本检索、Image retrieval 图像检索、纵轴 ASR (%)；柱例：Baseline、Baseline+CI、Baseline+DI、Baseline+SA、Baseline+CI+DI、Baseline+CI+SA、Baseline+DI+SA、Baseline+CI+DI+SA、Baseline+CI+SA+Static。）
