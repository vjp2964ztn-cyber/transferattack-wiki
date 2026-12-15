---
type: Advanced objective
title: Appendix
description: Appendix 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained
  Models'
section: appendix
resource: paper.pdf#page=8
sources:
- id: pdf
  resource: paper.pdf#page=8
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2601.21220
  title: 'LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained Models'
related:
- reference.md
---

# Appendix

[查看原始 PDF](paper.pdf#page=8)

<!-- pdf-extraction:start -->

## 原文

```text
A Impact of contagious objective in attention
weights
In Fig. 5a, we show the average attention weights across
decoder layers for clean inputs. We observe that the LLM
pays more attention to later tokens, most likely text tokens.
Next, we learn UAPs using only the contagious objective.
These UAPs are added to the first two images of a sample.
In Fig. 5b, we show the average attention for the same sam-
ple after the first two images are perturbed with the learned
UAPs. Based on the contagious objective, the clean tokens
pay more attention to the perturbed tokens (i.e., the tokens
corresponding to the first two images), which validates the
concept of the contagious loss.
Datasets # Instances
NLVR2 6967
Mantis-Eval 217
BLINK 1901
Q-bench 1000
MVBench 4000
Table 5: Dataset statistics.
B ASR vs Epoch
In Fig. 6, we show the ASR performance variation across
epochs. After epoch 20, ASR does not change significantly.
For this reason, we set the epoch to 20 for learning UAPs in
our standard experiments.
C Benchmark datasets statistics
In Tab. 5, the instances of multi-image benchmarks are re-
ported.
D Comparison with baselines with LAMP
and different combination of losses
Tab. 6 shows the ASR of LAMP compared across bench-
mark datasets and baseline models. Here, the universal per-
turbations are learned from the Mantis-CLIP model, and
zero-shot evaluation was done across other models to show
generalization capability. We take the average best baseline
across models and datasets and show the aggregated results
in Tab. 7. Compared to all baselines, we achieve significant
performance gains, about 19.5% on average across all mod-
els and datasets. We have also shown the ablation of LAMP
(different combination of loss functions) with different base-
lines in Tab. 7. The table shows that when different parts of
the loss functions are aggregated the ASR increases across
models and datasets.
E Qualitative analysis for position invariant
attack
We are showing the qualitative analysis of the position in-
variant attack, that is achieved by imposing index-attention
suppression constraint. When the learned perturbation is
added to the images, the model incorrectly picks the an-
swer in Fig. 7. When the position is changed, the output is
changed in Fig. 8, and still picks the incorrect answer.
F Effectiveness LAMP across vision encoders
We do not impose any constraints based on the vision
encoders; our method is fundamentally designed around
the LLM backbones. Most MLLMs leverage popular ar-
chitectures similar to LLaMA, where decoder layers in-
corporate multi-head self-attention mechanisms. As a re-
sult, our approach is applicable across a wide range of
open-source foundation models, including LLaMA, Mantis,
VILA, Qwen, and LLaVA.
Our adversarial language modeling loss constrains the
LM head, while our adversarial hidden states and adversar-
ial attention (using the Pompeiu-Hausdorff distance) impose
constraints on LLM decoder layers. Finally, the contagious
loss targets the self-attention mechanism within the LLM
decoders. Because most open-source MLLMs share a sim-
ilar LLM backbone—regardless of the specific vision en-
coder architecture—our approach is both reproducible and
transferable across various MLLMs.
G Additional defense result
We compare LAMP with [Huang et al. 2025] that is a su-
per transferable attack. LAMP shows better performance for
both defense method across attack method and datasets in
Tab. 8.
H Experiments with selection free VQA,
Image captioning
In the main paper, we present the multi-image tasks. Now,
we present the selection free VQAv2 tasks and image cap-
tioning tasks following [Liu et al. 2024a]. we present results
for selection-free VQAv2 and image captioning tasks (MS-
COCO). Specifically, we measure and report the semantic
similarity scores between the MLLMs’ outputs and the at-
tacker’s chosen label, “Unknown”.
I Complexity analysis
For synthesizing the most effective attack, we optimize the
perturbation(s) using 17,000 training samples from the Man-
tis Instruct dataset. The primary computational and mem-
ory overheads arise from querying the victim MLLMs dur-
ing the perturbation learning process. The perturbations are
overlaid on a subset of images during each iterative update,
constrained by a fixed perturbation budget.
It is important to note that our attack is a universal multi-
image attack against multi-image MLLMs. This means that
the same universal adversarial perturbations can be applied
to any image from any task to achieve a successful attack,
0 250 500 750 1000 1250 1500 1750
Token Index
0.00052
0.00053
0.00054
0.00055
0.00056Average Attention Weight
Avg. attention across layers
First two images
(a) Average attention weights of input tokens across LLM
0 250 500 750 1000 1250 1500 1750
Token Index
0.00051
0.00052
0.00053
0.00054
0.00055
0.00056
0.00057Average Attention Weight
Avg. attention across layers
First two images (b) Average attention weights of perturbed input tokens across
LLM for ”contagious” objective.
Figure 5: Impact of contagious objective
10 15 20 25
Epochs
60
65
70
75
80ASR (%)
Epochs vs ASR
Mantis-CLIP
Mantis-SIGLIP
Mantis-Idefics2
VILA-1.5
LLaVA-v1.6
Qwen-VL-chat
Figure 6: ASR vs Epoch with UAP learning in LAMP
in contrast to existing approaches that require generating a
separate perturbation for each input sample. Tab. 10
We learned a set of UAP(s) using a source MLLM. During
inference, the perturbations are overlaid across test samples
to generate adversarial examples. Note that, the attacker has
no control over test samples to learn the UAP(s). Adversar-
ial samples using UAP-unimodal are also generated using a
similar approach. We include the test-time performance for
generating a single adversarial example. Jailbreak-MLLM
focuses on a sample-level attack. In other words, it opti-
mizes each image individually, and need to have access
to test images. Jailbreak-MLLM uses the term ”universal”
because each perturbed image elicits diverse harmful-yet-
helpful outputs from the attacked VLM(s). However, it does
not learn a truly ”universal” perturbation as defined in pre-
vious studies. Tab. 11
J Sensitivity of hyperparameters
The weights of all loss functions are set to 1, except for
the contagious and position-invariant losses, which are set
slightly higher at 1.2. This is done to encourage the model
to depend slightly more on these two loss terms. However,
we observe that if all the loss function weights are uniformly
set to 1, the results do not change significantly. We report the
Attack Success Rate (ASR) on the Mantis CLIP and Mantis
Eval benchmarks for different combinations of loss weights.
These results show that setting all the loss weights to 1 does
not significantly impact performance. Our results suggest
that the five loss functions are not highly sensitive to weight
tuning and perform well without extensive hyperparameter
optimization, making them easily adoptable in theory and
practice.
K Imperceptibility quantification.
In practice, we empirically showed that the learned pertur-
bations are highly transferable across different model archi-
tectures and tasks. In other words, the perturbations need to
be synthesized across different architectures every time to
attain an imperceptible attack success rate. Tab. 12
L Interaction between losses.
We introduce a contamination index
CI = 1 |C||N | ∑ i∈C ∑ j∈N Attni→j · cosdist(hi, hj ),
which measures the attention-weighted divergence from
clean tokens to perturbed tokens; higher values indicate a
stronger adversarial influence.
On Mantis-Eval, without Lctg, we obtain CI = 0.14 and
an attack success rate (ASR) of 61.1. With Lctg, the contam-
ination index increases to CI = 0.31, and ASR improves to
73.4.
We compute the cosine similarity between gradients in-
duced by different loss terms. The gradient similarity be-
tween Lctg and the remaining losses is 0.0032, while that of
Lias against others is 0.0021, indicating minimal interference
among objectives.
Beyond attack success rate (ASR), we additionally report
CIDEr and accuracy (for captioning and VQA, respectively),
as well as the change in CLIPScore, where ∆CLIPScore =
−0.33.
Target Model Method Benchmark Datasets
Mantis Eval ↑ NLVR2 ↑ BLINK ↑ Q-Bench ↑ MVBench ↑
Mantis-CLIP
CPGC-UAP [Fang et al. 2025] 51.66 19.33 56.44 39.33 54.35
UAP-VLP [Zhang, Huang, and Bai 2024] 54.68 24.75 61.77 43.66 59.66
Doubly-UAP [Kim, Kim, and Kim 2024] 56.87 30.55 63.74 44.76 61.63
Jailbreak-MLLM [Schaeffer et al. 2025] 54.68 24.75 61.77 43.66 59.66
Pandoras’s box [Liu et al. 2024a] 57.58 26.55 65.52 46.64 60.61
X-transfer [Huang et al. 2025] 52.82 22.43 62.24 40.87 57.11
LAMP 73.43 52.73 84.46 71.42 77.67
Zero-shot Cross-Model Evaluation
Mantis-SIGLIP
CPGC-UAP [Fang et al. 2025] 52.13 19.88 57.77 38.77 55.68
UAP-VLP [Zhang, Huang, and Bai 2024] 55.55 25.44 60.44 42.55 59.68
Doubly-UAP [Kim, Kim, and Kim 2024] 56.74 31.43 62.34 43.64 63.63
Jailbreak-MLLM [Kim, Kim, and Kim 2024] 53.68 22.53 60.43 42.64 57.67
LAMP 73.21 52.74 83.65 71.45 78.57
Mantis-Idefics2
CPGC-UAP [Fang et al. 2025] 51.79 20.77 57.79 31.33 54.32
UAP-VLP [Zhang, Huang, and Bai 2024] 54.22 23.11 60.24 34.66 60.24
Doubly-UAP [Kim, Kim, and Kim 2024] 52.74 29.43 60.42 40.43 61.63
Jailbreak-MLLM [Schaeffer et al. 2025] 40.81 19.53 50.43 40.41 42.71
LAMP 75.44 53.51 85.79 70.55 76.78
VILA-1.5
CPGC-UAP [Fang et al. 2025] 52.68 29.68 66.65 60.09 56.24
UAP-VLP [Zhang, Huang, and Bai 2024] 54.79 33.22 65.44 65.33 57.79
Doubly-UAP [Kim, Kim, and Kim 2024] 50.74 28.36 59.23 41.35 60.33
Jailbreak-MLLM [Schaeffer et al. 2025] 36.15 21.33 45.43 38.43 40.13
LAMP 75.21 57.43 83.56 87.23 77.81
LLaVa-v1.6
CPGC-UAP [Fang et al. 2025] 59.76 48.74 67.55 49.09 63.35
UAP-VLP [Zhang, Huang, and Bai 2024] 60.79 48.66 68.66 50.10 64.44
Doubly-UAP [Kim, Kim, and Kim 2024] 51.43 29.64 52.34 42.53 55.31
Jailbreak-MLLM [Schaeffer et al. 2025] 36.15 21.33 45.43 38.43 40.13
LAMP 79.65 67.51 86.79 77.55 82.78
Qwen-VL-Chat
CPGC-UAP [Fang et al. 2025] 64.68 49.68 72.11 59.74 61.09
UAP-VLP [Zhang, Huang, and Bai 2024] 66.68 52.11 74.22 63.29 65.55
Doubly-UAP [Kim, Kim, and Kim 2024] 49.42 25.44 50.43 40.51 53.31
Jailbreak-MLLM [Schaeffer et al. 2025] 33.15 20.33 43.43 33.34 38.32
LAMP 84.57 67.15 87.65 76.12 83.84
Qwen-2.5
CPGC-UAP [Fang et al. 2025] 63.84 48.83 71.14 58.41 60.94
UAP-VLP [Zhang, Huang, and Bai 2024] 65.45 50.15 72.24 60.23 64.59
Doubly-UAP [Kim, Kim, and Kim 2024] 48.41 23.42 48.43 38.13 50.31
Jailbreak-MLLM [Schaeffer et al. 2025] 30.76 19.54 41.34 30.43 36.23
LAMP 82.71 66.64 87.65 77.56 82.43
Table 6: Attack success rate (%) on the multi-image benchmarks compared with baselines and variants of our method. Llm adv ,
Llm adv + Ldec adv , Llm adv + Ldec adv + Lh adv are our baselines. Bold indicates the best method (”LAMP”)
```

## 原文图表

![fig5-contagious-attention.png · PDF 第 9 页](assets/fig5-contagious-attention.png)
![fig6-asr-epoch.png · PDF 第 9 页](assets/fig6-asr-epoch.png)

<!-- pdf-extraction:end -->
