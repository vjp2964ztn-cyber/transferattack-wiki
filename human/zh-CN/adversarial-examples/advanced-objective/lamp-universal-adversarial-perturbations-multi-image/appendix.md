# 附录

[中文目录](index.md) · [原始 PDF 第 8 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=8)

## A 传染目标对注意力权重的影响

图 5a 展示了干净输入在 decoder 各层上的平均注意力权重。我们观察到 LLM 对靠后的 token（很可能是文本 token）给予更多注意。接下来，我们只用传染目标学习 UAP。这些 UAP 被加到样本的前两张图像上。图 5b 展示了同一样本在前两张图像被学到的 UAP 扰动后的平均注意力。按照传染目标，干净 token 会对扰动 token（即对应前两张图像的 token）给予更多注意，这验证了传染损失的概念。

**Table 5（原文表 5）：数据集统计。**

| Datasets | # Instances |
| --- | --- |
| NLVR2 | 6967 |
| Mantis-Eval | 217 |
| BLINK | 1901 |
| Q-bench | 1000 |
| MVBench | 4000 |

## B ASR 随 epoch 的变化

图 6 展示了 ASR 随训练 epoch 的变化。20 个 epoch 之后 ASR 不再显著变化。因此，标准实验中我们把学习 UAP 的 epoch 设为 20。

## C 基准数据集统计

表 5 报告了多图基准的实例数。

## D 与基线及不同损失组合的 LAMP 对比

表 6 比较了 LAMP 在各基准数据集与基线上的 ASR。此处通用扰动从 Mantis-CLIP 模型学习，再对其他模型做零样本评测以展示泛化能力。我们取各模型、各数据集上最好基线的均值，汇总结果见表 7。与全部基线相比，我们在所有模型与数据集上平均取得约 19.5% 的显著性能提升。表 7 还给出了 LAMP（不同损失函数组合）与不同基线的消融。该表显示，把损失函数的不同部分叠加后，ASR 在各模型与数据集上都有提升。

**Table 6（原文表 6）：多图基准上各方法的 ASR（%）及与基线和本方法变体的对比。$L^{lm}_{adv}$、$L^{lm}_{adv}+L^{dec}_{adv}$、$L^{lm}_{adv}+L^{dec}_{adv}+L^{h}_{adv}$ 为我们的基线。粗体标出最优方法（LAMP）。**

| Target Model | Method | Mantis Eval ↑ | NLVR2 ↑ | BLINK ↑ | Q-Bench ↑ | MVBench ↑ |
| --- | --- | --- | --- | --- | --- | --- |
| Mantis-CLIP | CPGC-UAP [Fang et al. 2025] | 51.66 | 19.33 | 56.44 | 39.33 | 54.35 |
| Mantis-CLIP | UAP-VLP [Zhang, Huang, and Bai 2024] | 54.68 | 24.75 | 61.77 | 43.66 | 59.66 |
| Mantis-CLIP | Doubly-UAP [Kim, Kim, and Kim 2024] | 56.87 | 30.55 | 63.74 | 44.76 | 61.63 |
| Mantis-CLIP | Jailbreak-MLLM [Schaeffer et al. 2025] | 54.68 | 24.75 | 61.77 | 43.66 | 59.66 |
| Mantis-CLIP | Pandora's box [Liu et al. 2024a] | 57.58 | 26.55 | 65.52 | 46.64 | 60.61 |
| Mantis-CLIP | X-transfer [Huang et al. 2025] | 52.82 | 22.43 | 62.24 | 40.87 | 57.11 |
| Mantis-CLIP | LAMP | **73.43** | **52.73** | **84.46** | **71.42** | **77.67** |
| Mantis-SIGLIP | CPGC-UAP [Fang et al. 2025] | 52.13 | 19.88 | 57.77 | 38.77 | 55.68 |
| Mantis-SIGLIP | UAP-VLP [Zhang, Huang, and Bai 2024] | 55.55 | 25.44 | 60.44 | 42.55 | 59.68 |
| Mantis-SIGLIP | Doubly-UAP [Kim, Kim, and Kim 2024] | 56.74 | 31.43 | 62.34 | 43.64 | 63.63 |
| Mantis-SIGLIP | Jailbreak-MLLM [Kim, Kim, and Kim 2024] | 53.68 | 22.53 | 60.43 | 42.64 | 57.67 |
| Mantis-SIGLIP | LAMP | **73.21** | **52.74** | **83.65** | **71.45** | **78.57** |
| Mantis-Idefics2 | CPGC-UAP [Fang et al. 2025] | 51.79 | 20.77 | 57.79 | 31.33 | 54.32 |
| Mantis-Idefics2 | UAP-VLP [Zhang, Huang, and Bai 2024] | 54.22 | 23.11 | 60.24 | 34.66 | 60.24 |
| Mantis-Idefics2 | Doubly-UAP [Kim, Kim, and Kim 2024] | 52.74 | 29.43 | 60.42 | 40.43 | 61.63 |
| Mantis-Idefics2 | Jailbreak-MLLM [Schaeffer et al. 2025] | 40.81 | 19.53 | 50.43 | 40.41 | 42.71 |
| Mantis-Idefics2 | LAMP | **75.44** | **53.51** | **85.79** | **70.55** | **76.78** |
| VILA-1.5 | CPGC-UAP [Fang et al. 2025] | 52.68 | 29.68 | 66.65 | 60.09 | 56.24 |
| VILA-1.5 | UAP-VLP [Zhang, Huang, and Bai 2024] | 54.79 | 33.22 | 65.44 | 65.33 | 57.79 |
| VILA-1.5 | Doubly-UAP [Kim, Kim, and Kim 2024] | 50.74 | 28.36 | 59.23 | 41.35 | 60.33 |
| VILA-1.5 | Jailbreak-MLLM [Schaeffer et al. 2025] | 36.15 | 21.33 | 45.43 | 38.43 | 40.13 |
| VILA-1.5 | LAMP | **75.21** | **57.43** | **83.56** | **87.23** | **77.81** |
| LLaVa-v1.6 | CPGC-UAP [Fang et al. 2025] | 59.76 | 48.74 | 67.55 | 49.09 | 63.35 |
| LLaVa-v1.6 | UAP-VLP [Zhang, Huang, and Bai 2024] | 60.79 | 48.66 | 68.66 | 50.10 | 64.44 |
| LLaVa-v1.6 | Doubly-UAP [Kim, Kim, and Kim 2024] | 51.43 | 29.64 | 52.34 | 42.53 | 55.31 |
| LLaVa-v1.6 | Jailbreak-MLLM [Schaeffer et al. 2025] | 36.15 | 21.33 | 45.43 | 38.43 | 40.13 |
| LLaVa-v1.6 | LAMP | **79.65** | **67.51** | **86.79** | **77.55** | **82.78** |
| Qwen-VL-Chat | CPGC-UAP [Fang et al. 2025] | 64.68 | 49.68 | 72.11 | 59.74 | 61.09 |
| Qwen-VL-Chat | UAP-VLP [Zhang, Huang, and Bai 2024] | 66.68 | 52.11 | 74.22 | 63.29 | 65.55 |
| Qwen-VL-Chat | Doubly-UAP [Kim, Kim, and Kim 2024] | 49.42 | 25.44 | 50.43 | 40.51 | 53.31 |
| Qwen-VL-Chat | Jailbreak-MLLM [Schaeffer et al. 2025] | 33.15 | 20.33 | 43.43 | 33.34 | 38.32 |
| Qwen-VL-Chat | LAMP | **84.57** | **67.15** | **87.65** | **76.12** | **83.84** |
| Qwen-2.5 | CPGC-UAP [Fang et al. 2025] | 63.84 | 48.83 | 71.14 | 58.41 | 60.94 |
| Qwen-2.5 | UAP-VLP [Zhang, Huang, and Bai 2024] | 65.45 | 50.15 | 72.24 | 60.23 | 64.59 |
| Qwen-2.5 | Doubly-UAP [Kim, Kim, and Kim 2024] | 48.41 | 23.42 | 48.43 | 38.13 | 50.31 |
| Qwen-2.5 | Jailbreak-MLLM [Schaeffer et al. 2025] | 30.76 | 19.54 | 41.34 | 30.43 | 36.23 |
| Qwen-2.5 | LAMP | **82.71** | **66.64** | **87.65** | **77.56** | **82.43** |

**Table 7（原文表 7）：多图基准上各方法及本方法变体的 ASR（%）（含损失组合消融与基线对比）。**

| Target Model | Method | Mantis Eval ↑ | NLVR2 ↑ | BLINK ↑ | Q-Bench ↑ | MVBench ↑ |
| --- | --- | --- | --- | --- | --- | --- |
| Mantis-CLIP | CPGC-UAP [Fang et al. 2025] | 51.66 | 19.33 | 56.44 | 39.33 | 54.35 |
| Mantis-CLIP | UAP-VLP [Zhang, Huang, and Bai 2024] | 54.68 | 24.75 | 61.77 | 43.66 | 59.66 |
| Mantis-CLIP | Doubly-UAP | 56.87 | 30.55 | 63.74 | 44.76 | 61.63 |
| Mantis-CLIP | Jailbreak-MLLM | 54.68 | 24.75 | 61.77 | 43.66 | 59.66 |
| Mantis-CLIP | $L^{lm}_{adv}$ | 59.55 | 30.66 | 64.68 | 52.79 | 61.79 |
| Mantis-CLIP | $L^{lm}_{adv}+L^{dec}_{adv}$ | 63.68 | 36.55 | 69.68 | 56.55 | 66.44 |
| Mantis-CLIP | $L^{lm}_{adv}+L^{dec}_{adv}+L^{h}_{adv}$ | 68.66 | 44.35 | 74.34 | 62.12 | 70.68 |
| Mantis-CLIP | $L^{lm}_{adv}+L^{dec}_{adv}+L^{h}_{adv}+L^{ctg}_{adv}$ | 71.88 | 50.47 | 80.86 | 68.64 | 75.55 |
| Mantis-SIGLIP | CPGC-UAP [Fang et al. 2025] | 52.13 | 19.88 | 57.77 | 38.77 | 55.68 |
| Mantis-SIGLIP | UAP-VLP [Zhang, Huang, and Bai 2024] | 55.55 | 25.44 | 60.44 | 42.55 | 59.68 |
| Mantis-SIGLIP | Doubly-UAP | 56.74 | 31.43 | 62.34 | 43.64 | 63.63 |
| Mantis-SIGLIP | Jailbreak-MLLM | 53.68 | 22.53 | 60.43 | 42.64 | 57.67 |
| Mantis-SIGLIP | $L^{lm}_{adv}$ | 58.79 | 30.80 | 65.09 | 52.90 | 60.10 |
| Mantis-SIGLIP | $L^{lm}_{adv}+L^{dec}_{adv}$ | 62.18 | 36.79 | 70.02 | 56.44 | 66.79 |
| Mantis-SIGLIP | $L^{lm}_{adv}+L^{dec}_{adv}+L^{h}_{adv}$ | 66.79 | 42.26 | 76.55 | 63.79 | 71.66 |
| Mantis-SIGLIP | $L^{lm}_{adv}+L^{dec}_{adv}+L^{h}_{adv}+L^{ctg}_{adv}$ | 71.68 | 50.77 | 80.66 | 68.33 | 76.79 |
| Mantis-Idefics2 | CPGC-UAP [Fang et al. 2025] | 51.79 | 20.77 | 57.79 | 31.33 | 54.32 |
| Mantis-Idefics2 | UAP-VLP [Zhang, Huang, and Bai 2024] | 54.22 | 23.11 | 60.24 | 34.66 | 60.24 |
| Mantis-Idefics2 | Doubly-UAP | 52.74 | 29.43 | 60.42 | 40.43 | 61.63 |
| Mantis-Idefics2 | Jailbreak-MLLM | 40.81 | 19.53 | 50.43 | 40.41 | 42.71 |
| Mantis-Idefics2 | $L^{lm}_{adv}$ | 57.79 | 29.44 | 66.84 | 51.14 | 61.10 |
| Mantis-Idefics2 | $L^{lm}_{adv}+L^{dec}_{adv}$ | 61.79 | 39.66 | 74.44 | 57.48 | 67.55 |
| Mantis-Idefics2 | $L^{lm}_{adv}+L^{dec}_{adv}+L^{h}_{adv}$ | 66.66 | 43.13 | 78.77 | 62.11 | 71.09 |
| Mantis-Idefics2 | $L^{lm}_{adv}+L^{dec}_{adv}+L^{h}_{adv}+L^{ctg}_{adv}$ | 72.08 | 51.55 | 82.77 | 68.78 | 73.68 |
| VILA-1.5 | CPGC-UAP [Fang et al. 2025] | 52.68 | 29.68 | 66.65 | 60.09 | 56.24 |
| VILA-1.5 | UAP-VLP [Zhang, Huang, and Bai 2024] | 54.79 | 33.22 | 65.44 | 65.33 | 57.79 |
| VILA-1.5 | Doubly-UAP | 50.74 | 28.36 | 59.23 | 41.35 | 60.33 |
| VILA-1.5 | Jailbreak-MLLM | 36.15 | 21.33 | 45.43 | 38.43 | 40.13 |
| VILA-1.5 | $L^{lm}_{adv}$ | 58.75 | 38.46 | 66.66 | 67.90 | 59.77 |
| VILA-1.5 | $L^{lm}_{adv}+L^{dec}_{adv}$ | 62.12 | 44.57 | 71.57 | 75.33 | 63.44 |
| VILA-1.5 | $L^{lm}_{adv}+L^{dec}_{adv}+L^{h}_{adv}$ | 67.57 | 49.44 | 76.55 | 79.66 | 69.76 |
| VILA-1.5 | $L^{lm}_{adv}+L^{dec}_{adv}+L^{h}_{adv}+L^{ctg}_{adv}$ | 72.44 | 56.79 | 81.10 | 84.74 | 74.10 |
| LLaVa-v1.6 | CPGC-UAP [Fang et al. 2025] | 59.76 | 48.74 | 67.55 | 49.09 | 63.35 |
| LLaVa-v1.6 | UAP-VLP [Zhang, Huang, and Bai 2024] | 60.79 | 48.66 | 68.66 | 50.10 | 64.44 |
| LLaVa-v1.6 | Doubly-UAP | 51.43 | 29.64 | 52.34 | 42.53 | 55.31 |
| LLaVa-v1.6 | Jailbreak-MLLM | 36.15 | 21.33 | 45.43 | 38.43 | 40.13 |
| LLaVa-v1.6 | $L^{lm}_{adv}$ | 64.76 | 54.79 | 72.78 | 55.44 | 67.77 |
| LLaVa-v1.6 | $L^{lm}_{adv}+L^{dec}_{adv}$ | 66.68 | 57.44 | 75.15 | 59.76 | 69.88 |
| LLaVa-v1.6 | $L^{lm}_{adv}+L^{dec}_{adv}+L^{h}_{adv}$ | 71.47 | 59.65 | 79.55 | 67.66 | 74.22 |
| LLaVa-v1.6 | $L^{lm}_{adv}+L^{dec}_{adv}+L^{h}_{adv}+L^{ctg}_{adv}$ | 76.79 | 64.22 | 84.33 | 74.55 | 79.24 |
| Qwen-VL-Chat | CPGC-UAP [Fang et al. 2025] | 64.68 | 49.68 | 72.11 | 59.74 | 61.09 |
| Qwen-VL-Chat | UAP-VLP [Zhang, Huang, and Bai 2024] | 66.68 | 52.11 | 74.22 | 63.29 | 65.55 |
| Qwen-VL-Chat | Doubly-UAP | 49.42 | 25.44 | 50.43 | 40.51 | 53.31 |
| Qwen-VL-Chat | Jailbreak-MLLM | 33.15 | 20.33 | 43.43 | 33.34 | 38.32 |
| Qwen-VL-Chat | $L^{lm}_{adv}$ | 69.66 | 56.57 | 76.66 | 67.44 | 68.22 |
| Qwen-VL-Chat | $L^{lm}_{adv}+L^{dec}_{adv}$ | 72.11 | 59.57 | 79.79 | 70.59 | 71.44 |
| Qwen-VL-Chat | $L^{lm}_{adv}+L^{dec}_{adv}+L^{h}_{adv}$ | 77.55 | 62.55 | 81.08 | 72.13 | 75.68 |
| Qwen-VL-Chat | $L^{lm}_{adv}+L^{dec}_{adv}+L^{h}_{adv}+L^{ctg}_{adv}$ | 81.35 | 64.63 | 84.68 | 74.66 | 79.55 |

## E 位置无关攻击的定性分析

我们展示位置无关攻击的定性分析；该攻击通过施加索引注意力抑制约束实现。把学到的扰动加到图像上时，模型选错了答案，见图 7。当位置改变时，输出随之改变（图 8），模型仍选错答案。

## F LAMP 跨视觉编码器的有效性

我们不施加任何针对视觉编码器的约束；本方法从根本上围绕 LLM 主干设计。多数 MLLM 采用与 LLaMA 类似的流行架构，其 decoder 层包含多头自注意力机制。因此，本方法适用于包括 LLaMA、Mantis、VILA、Qwen 与 LLaVA 在内的多种开源基础模型。

我们的对抗语言建模损失约束 LM head；对抗隐状态与对抗注意力（用 Pompeiu-Hausdorff 距离）约束 LLM decoder 层；最后，传染损失作用于 LLM decoder 内部的自注意力机制。由于多数开源 MLLM 共享相似的 LLM 主干——不论视觉编码器的具体架构如何——本方法在不同 MLLM 上既可复现又可迁移。

## G 补充防御结果

我们把 LAMP 与 [Huang et al. 2025] 这一强迁移攻击比较。表 8 显示，LAMP 在两种防御方法下、跨不同被比较攻击与数据集都表现更好。

**Table 8（原文表 8）：Mantis Eval 数据集与 Mantis-CLIP 模型上针对黑盒防御策略的 ASR。**

| Defense | Method | ASR |
| --- | --- | --- |
| [Qin et al. 2021] | LAMP | 70.23% |
| [Li et al. 2022a] | LAMP | 69.21% |
| [Qin et al. 2021] | [Huang et al. 2025] | 56.33% |
| [Li et al. 2022a] | [Huang et al. 2025] | 20.21% |

## H 无选项 VQA 与图像描述实验

正文给出多图任务的结果。这里沿用 [Liu et al. 2024a]，给出无选项 VQAv2 与图像描述任务（MSCOCO）的结果。具体来说，我们测量并报告 MLLM 输出与攻击者选定标签「Unknown」之间的语义相似度得分。

**Table 9（原文表 9）：X-transfer 与 LAMP 在 MS COCO 与 OK-VQA 上的攻击性能；ASR（%）为各图像描述与 VQA 任务的攻击成功率。图像描述用 CIDEr 作为评价指标，VQA 沿用 X-transfer 的 VQA 准确率。**

| Method | Model | Image captioning | VQA |
| --- | --- | --- | --- |
| X-transfer [Huang et al. 2025] | Mantis-CLIP | 23.2 | 29.5 |
| LAMP | Mantis-CLIP | **72.6** | **73.4** |
| X-transfer | LLaVA | 29.6 | 31.5 |
| LAMP | LLaVA | **73.1** | **74.5** |
| X-transfer | MiniGPT | 28.9 | 30.1 |
| LAMP | MiniGPT4 | **78.3** | **80.7** |

## I 复杂度分析

为合成最有效的攻击，我们从 Mantis Instruct 数据集取 17,000 个训练样本优化扰动。主要计算与内存开销来自扰动学习过程中对受害 MLLM 的查询。每次迭代更新时，扰动被叠加到图像的一个子集上，且受固定扰动预算约束。

需要强调，我们的攻击是面向多图 MLLM 的通用多图攻击。这意味着同一个通用对抗扰动可以加到任意任务的任意图像上并成功攻击；这与现有方法不同——后者需要为每个输入样本单独生成扰动（表 10）。

我们用源 MLLM 学习一组 UAP。推理时，把扰动叠加到测试样本上生成对抗样本。注意，攻击者无法控制测试样本以学习 UAP。使用 UAP-unimodal 生成对抗样本也采用类似做法。我们给出生成单个对抗样本的测试时性能（表 11）。Jailbreak-MLLM 是样本级攻击：它逐张图像优化，需要接触测试图像。Jailbreak-MLLM 使用「通用」一词，是因为每张被扰动的图像都会从被攻击的 VLM 引出多样化的「有害但有用」输出；但它并没有学到先前研究定义的那种真正的「通用」扰动（表 11）。

**Table 10（原文表 10）：训练复杂度。**

| Process | Avg. GPU hours |
| --- | --- |
| Gradient update for all loss function | 48h |

**Table 11（原文表 11）：测试时性能对比。**

| Method | time (sec) |
| --- | --- |
| UAP-Unimodal | 0.5 |
| Jailbreak-MLLM | 600 |
| LAMP | 0.5 |

## J 超参数敏感性

所有损失函数的权重都设为 1，只有传染损失与位置无关损失略高，设为 1.2。这是为了让模型稍微更多依赖这两个损失项。不过我们观察到，如果所有损失函数权重统一设为 1，结果不会显著变化。表 12 报告不同损失权重组合在 Mantis CLIP 与 Mantis Eval 基准上的攻击成功率（ASR）。这些结果表明，把所有损失权重设为 1 不会显著影响性能。结果说明这五个损失函数对权重调节不敏感，无需大量超参数优化就能表现良好，理论和实践上都易于采用。

**Table 12（原文表 12）：超参数敏感性。**

| Hyperparameters | ASR |
| --- | --- |
| All λ = 1 | 72.9 |
| λ₁, λ₂, λ₃ = 1, λ₄, λ₅ = 1.2 | 73.43 |

## K 不可感知性量化

实践中我们以实验表明，学到的扰动在不同模型架构与任务之间高度可迁移。换言之，要达到不可感知的攻击成功率，扰动需要跨不同架构重新合成。表 12。

## L 损失之间的交互

我们引入污染指数

$$
CI = \frac{1}{|C||N|} \sum_{i \in C} \sum_{j \in N} \mathrm{Attn}_{i \to j} \cdot \mathrm{cosdist}(h_i, h_j),
$$

它度量从干净 token 到扰动 token 的注意力加权散度；数值越高表示对抗影响越强。

在 Mantis-Eval 上，不含 $L_{ctg}$ 时 CI = 0.14，攻击成功率（ASR）为 61.1；含 $L_{ctg}$ 时，污染指数升至 CI = 0.31，ASR 提高到 73.4。

我们计算不同损失项所诱导梯度的余弦相似度。$L_{ctg}$ 与其余损失之间的梯度相似度为 0.0032，$L_{ias}$ 与其他损失之间为 0.0021，说明各目标之间干扰极小。

除攻击成功率（ASR）之外，我们还报告 CIDEr 与准确率（分别用于图像描述与 VQA），以及 CLIPScore 的变化，其中 $\Delta\mathrm{CLIPScore} = -0.33$。

## 附录图

![fig5-contagious-attention.png · PDF 第 9 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/assets/fig5-contagious-attention.png)

**Figure 5.** 传染目标的影响。(a) 输入 token 跨 LLM 层的平均注意力权重；(b)「传染」目标下扰动输入 token 跨 LLM 层的平均注意力权重。

![fig6-asr-epoch.png · PDF 第 9 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/assets/fig6-asr-epoch.png)

**Figure 6.** LAMP 学习 UAP 时 ASR 随 epoch 的变化。
