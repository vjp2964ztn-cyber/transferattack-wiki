# 实验

[中文目录](index.md) · [原始 PDF 第 5 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/paper.pdf#page=5)

## 实验设置

**模型与数据集。** 我们使用预训练的 Mantis-CLIP [Jiang et al. 2024] 学习不可感知扰动，因为 Mantis 系列是现有多图任务上性能最好的开源模型 [Jiang et al. 2024]。值得注意的是，多模态模型的图像编码器与语言模型参数保持冻结。最大上下文长度设为 8192。优化器为带权重衰减的 AdamW 与余弦调度器，初始学习率 $10^{-4}$，衰减率 0.2。训练在 Mantis Instruct 数据集 [Jiang et al. 2024] 的 17,000 个样本上进行 20 个 epoch，批大小 128。学到的扰动形状为 $336 \times 336$。所有实验的扰动预算 $\epsilon$ 统一设为 12/255。全部实验在 A100 GPU 上完成。

**评测基准与目标模型。** 我们共在五个多图基准任务上实验：NLVR2 [Suhr et al. 2019]、Qbench [Wu et al. 2024]，以及三个留出基准 Mantis-Eval [Jiang et al. 2024]、BLINK [Fu et al. 2024] 和 MVBench [Li et al. 2024]。我们选择多图 MLLM 作为目标模型，用它们查询从预训练模型学到的 UAPs。目标模型包括 Mantis-CLIP、Mantis-SIGLIP、Mantis-Idefics2 [Jiang et al. 2024]、VILA-1.5 [Lin et al. 2024]、LLaVA-v1.6 [Liu et al. 2024b]、Qwen-VL-Chat [Bai et al. 2023]、Qwen-2.5 [Hui et al. 2025]、MiniGPT4 [Zhu et al. 2024]。我们还在单图 VQA 任务 MM-Vet [Yu et al. 2024]、LLaVA-Bench [Liu et al. 2023] 以及多图问答 Mantis-Eval [Jiang et al. 2024] 上做实验。此外，沿用 [Liu et al. 2024a]，我们实验了无选项 VQA（OK-VQA [Marino et al. 2019]）与图像描述 MSCOCO [Lin et al. 2014] 任务。

**评价指标。** 沿用先前研究 [Zhang, Huang, and Bai 2024, Fang et al. 2025, Lu et al. 2023]，我们用攻击成功率（Attack Success Rate, ASR）量化所提攻击与基线的有效性。ASR 定义为成功欺骗模型、使其生成错误输出的对抗样本百分比。ASR 越高，攻击性能越好。

**Table 1（原文表 1）：平均 ASR（%）及 LAMP 相对最强先前攻击的绝对提升。第一块为各目标模型跨数据集的平均；第二块为各数据集跨目标模型的平均。除阴影行外均为零样本跨模型评测。完整结果见附录 D。**

| Setting | Avg. Best Baseline (%) | LAMP (%) | Δ (pp) |
| --- | --- | --- | --- |
| **Per Target Model** | | | |
| Mantis-CLIP（阴影行，代理本身） | 51.5 | 71.9 | +20.4 |
| Mantis-SIGLIP | 51.6 | 71.9 | +20.3 |
| Mantis-Idefics2 | 49.2 | 72.4 | +23.2 |
| VILA-1.5 | 56.1 | 76.2 | +20.1 |
| LLaVA-v1.6 | 58.5 | 78.9 | +20.4 |
| Qwen-VL-Chat | 64.4 | 79.9 | +15.5 |
| Qwen-2.5 | 62.5 | 79.4 | +16.9 |
| **Overall** | 56.3 | 75.8 | +19.5 |
| **Per Dataset** | | | |
| Mantis Eval | 59.4 | 77.7 | +18.4 |
| NLVR2 | 39.4 | 59.7 | +20.3 |
| BLINK | 66.9 | 85.7 | +18.8 |
| Q-Bench | 52.5 | 76.0 | +23.4 |
| MVBench | 63.1 | 80.0 | +16.9 |

## 实验结果

**LAMP 在多图基准与多个模型上以显著优势胜出。** 我们将 LAMP 与 CPGC-UAP [Fang et al. 2025]、UAP-VLP [Zhang, Huang, and Bai 2024]、Doubly-UAP [Kim, Kim, and Kim 2024]、Jailbreak-MLLM [Schaeffer et al. 2025] 等基线比较。其中后两个是多模态基线，前两个是编码器-解码器基线。此外，我们还与其他基于迁移性的方法比较，如 [Liu et al. 2024a, Zhao et al. 2023]。这些方法为学习通用对抗扰动而设计，可直接适配我们的问题。其他方法 [Wu et al. 2020, Wei et al. 2022, Xie et al. 2019, Wang et al. 2024] 要么完全依赖分类器输出，要么把特征扰动与分类损失结合 [Huang et al. 2019, Inkawhich et al. 2020b,a]。注意，我们基于 Mantis-CLIP 预训练模型学习 UAPs，再把学到的 UAPs 应用到各目标 MLLM 上。如表 1 所示，LAMP 在所有模型与数据集上平均取得 19.5% 的 ASR 增益。逐模型、逐数据集的详细结果见附录 D。这里最优的扰动个数为 $|\delta| = 2$。LAMP 在单图与多图 VQA 任务上同样胜出。在表 4 中，LAMP 在 LLaVA Bench、MM-Vet 等单图任务以及 Mantis Eval 等多图 VQA 任务上都显著优于基线。无选项 VQA 与图像描述任务的补充结果见附录 H。

**Table 2（原文表 2）：在 Mantis Eval 数据集与 Mantis-CLIP 模型上针对黑盒防御策略的 ASR。详细防御结果见附录 G。**

| Defense | Method | ASR |
| --- | --- | --- |
| Qin et al. [2021] | LAMP | 70.23% |
| Li et al. [2022a] | LAMP | 69.21% |
| Qin et al. [2021] | Liu et al. [2024a] | 56.33% |
| Li et al. [2022a] | Liu et al. [2024a] | 20.21% |

**损失分量消融。** 我们在表 3 中评估了式 (9) 不同损失组合的效果。若去掉 $L^{ctg}_{adv}$ 与 $L^{ias}_{adv}$，LAMP 的性能会下降。

**对防御策略的鲁棒性。** 沿用 [Liu et al. 2024a]，我们评估攻击方法对面向不同威胁模型设计的防御机制的鲁棒性。PatchCleanser [Xiang and Mittal 2022] 是针对对抗补丁攻击的可认证防御，用双重掩码策略认证预测。由于我们的方法不依赖可见补丁，PatchCleanser 不适用于我们这种不可感知攻击。我们改为评估针对基于查询的防御，这类防御专门检测黑盒设定下的恶意查询。表 2 显示，在有防御存在时我们的攻击依然稳健。

**复杂度分析与超参数敏感性。** 攻击复杂度与超参数消融见附录 I 与 J。

**Table 3（原文表 3）：三种基准任务上不同损失组合的 ASR（%）及与 LAMP 的比较。✓ 表示使用该损失项，— 表示不使用。**

| $L^{lm}_{adv}$ | $L^{dec}_{adv}$ | $L^{h}_{adv}$ | $L^{ctg}_{adv}$ | $L^{ias}_{adv}$ | Mantis Eval | NLVR2 | BLINK |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✓ | ✓ | ✓ | ✓ | ✓ | 73.43 | 52.73 | 84.86 |
| ✓ | ✓ | ✓ | ✓ | — | 70.32 | 49.33 | 82.64 |
| ✓ | — | ✓ | — | ✓ | 67.12 | 48.56 | 78.90 |
| ✓ | ✓ | — | ✓ | — | 67.89 | 48.10 | 77.87 |
| ✓ | — | ✓ | ✓ | — | 67.32 | 48.34 | 78.90 |
| ✓ | ✓ | ✓ | — | — | 68.66 | 44.35 | 74.34 |

## 消融

**扰动预算 vs ASR。** 我们在图 3a 中比较不同扰动预算下的 ASR。所用方法带「传染」攻击。可以观察到 ASR 随扰动预算增加而显著提升。为不可感知性我们取 $\epsilon = 12/255$；继续增大该值不会显著提升 ASR，却会牺牲不可感知性。

**扰动个数 vs ASR。** 我们在图 3b 中比较 Mantis-CLIP 与 Mantis-Eval 数据集上不同扰动个数（带「传染」攻击）的 ASR。可以观察到，通用扰动个数从 1 增至 2 时 ASR 显著提升，此后不再明显提升。我们认为，「传染」攻击在注意力空间中影响干净图像，使得扰动个数多于 2 时仍能获得相近的 ASR。

**扰动位置 vs ASR。** 我们在图 3c 中比较交错图文输入中扰动放在不同位置时的 ASR。扰动前两张图像时 ASR 最好，扰动后两张时略降，扰动第一张与最后一张时 ASR 最差。

**扰动个数与预算的比较。** 图 3d 中，在所有扰动预算下，$|\delta| = 2$ 的 ASR 都远高于 $|\delta| = 1$。我们还可以推断，$|\delta| = 2$ 时即使在低预算下也能保持很高的 ASR，从而兼顾不可感知性。

**不可感知性量化。** 为评估对抗扰动的不可感知性，我们采用包括 LPIPS 在内的感知相似性指标，详见附录 K。LPIPS 越低表示越不可感知，我们的方法（0.021）相比表现最好的基线（0.068）显著提升了隐蔽性。

**损失之间的交互。** 我们在附录 L 中给出各损失项的交互以及「传染」损失的分析。

![fig3-hyperparameters.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/assets/fig3-hyperparameters.png)

**Figure 3.** 不同超参数对 ASR 的影响。(a) 扰动预算 vs ASR；(b) 扰动个数 vs ASR；(c) 图像数量与位置 vs ASR；(d) 扰动个数与预算。

**Table 4（原文表 4）：单图与多图 VQA 任务基准数据集上的性能比较。**

| Target Model | Method | Mantis Eval | MM-Vet | LLaVA Bench |
| --- | --- | --- | --- | --- |
| Mantis-CLIP | CPGC-UAP | 49.23 | 50.32 | 45.60 |
| Mantis-CLIP | Jailbreak-MLLM | 44.45 | 48.21 | 35.67 |
| Mantis-CLIP | Doubly-UAP | 46.45 | 50.21 | 37.67 |
| Mantis-CLIP | LAMP | 70.32 | 73.45 | 68.31 |
| VILA-1.5 | CPGC-UAP | 49.23 | 48.27 | 43.76 |
| VILA-1.5 | Jailbreak-MLLM | 15.56 | 17.24 | 18.65 |
| VILA-1.5 | Doubly-UAP | 45.45 | 49.13 | 38.74 |
| VILA-1.5 | LAMP | 71.32 | 72.54 | 67.13 |
| MiniGPT4 | CPGC-UAP | 45.23 | 44.75 | 42.64 |
| MiniGPT4 | Jailbreak-MLLM | 13.56 | 12.24 | 13.65 |
| MiniGPT4 | Doubly-UAP | 43.34 | 47.67 | 36.46 |
| MiniGPT4 | LAMP | 69.23 | 68.54 | 66.13 |

## 定性分析

我们用图 4 的注意力图可视化所提方法的效果。对干净图像，下游模型关注图像中的物体（黄色点的分布）。然而，当加入不可感知扰动后，模型开始关注图像中不同的位置。位置无关攻击的示例见附录 E。

![fig4-attention-maps.png · PDF 第 7 页](../../../../../wiki/adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/assets/fig4-attention-maps.png)

**Figure 4.** 干净图像与扰动图像的注意力图。此处输入为两张图像与一个问题。错误答案以红色标出，黄色表示高注意力。图中 a) Clean image 为干净图像，b) Clean attention 为干净图像注意力，c) Perturbed image 为扰动图像，d) Perturbed image attention 为扰动图像注意力，e)–h) 为第二个样本的对应四项；问题为「所有图像中一共有多少辆行驶中的白色紧凑型汽车？（A）一辆（B）两辆（C）三辆。直接以选项字母作答」，GT 为 A，Output 为 B。
