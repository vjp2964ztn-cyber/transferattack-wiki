---
type: Advanced objective
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained
  Models'
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2601.21220
  title: 'LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained Models'
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
Experiments
Experimental Setup
Model and Dataset. We use the pretrained Mantis-CLIP
[Jiang et al. 2024] model to learn imperceptible perturba-
tions since the Mantis family is the best performing open
source model for multi-image tasks [Jiang et al. 2024]. No-
tably, the parameters of the multimodal model’s image en-
coder and language model are kept frozen. The maximum
context length is set to 8192. We use AdamW with weight
decay and a cosine scheduler, starting with a learning rate
of 10−4 and a decay rate of 0.2. Training is conducted for
20 epochs with a batch size of 128 on 17, 000 samples from
the Mantis Instruct dataset [Jiang et al. 2024]. The learned
perturbation has a shape of 336 × 336. For all experiments,
the perturbation budget ϵ is uniformly set to 12/255. All ex-
periments were conducted on A100 GPUs.
Evaluation Benchmarks and Target Models. We experi-
ment on five multi-image benchmark tasks in total– NLVR2
[Suhr et al. 2019], and Qbench [Wu et al. 2024] and 3 held-
out benchmarks: Mantis-Eval [Jiang et al. 2024], BLINK
[Fu et al. 2024], and MVBench [Li et al. 2024]. We select
multi-image MLLMs as our target model for querying these
learned UAPs from the pretrained model. The target mod-
els are Mantis-CLIP, Mantis-SIGLIP, Mantis-Idefics2 [Jiang
et al. 2024], VILA-1.5 [Lin et al. 2024], LLaVA-v1.6 [Liu
et al. 2024b], Qwen-VL-Chat [Bai et al. 2023], Qwen-2.5
[Hui et al. 2025], MiniGPT4 [Zhu et al. 2024]. We have also
experimented on single image VQA tasks MM-Vet [Yu et al.
2024], LLaVA-Bench [Liu et al. 2023] and multi-image QA
Mantis-Eval [Jiang et al. 2024]. We also experimented on the
selection-free VQA (OK-VQA [Marino et al. 2019]) and im-
age captioning MSCOCO [Lin et al. 2014] tasks following
[Liu et al. 2024a].
Evaluation Metrics. We utilize Attack Success Rate (ASR)
as a metric to quantify the effectiveness of the proposed at-
tack and baselines following prior research [Zhang, Huang,
Setting Avg. Best LAMP ∆
Baseline (%) (%) (pp)
Per Target Model
Mantis-CLIP 51.5 71.9 +20.4
Mantis-SIGLIP 51.6 71.9 +20.3
Mantis-Idefics2 49.2 72.4 +23.2
VILA-1.5 56.1 76.2 +20.1
LLaVA-v1.6 58.5 78.9 +20.4
Qwen-VL-Chat 64.4 79.9 +15.5
Qwen-2.5 62.5 79.4 +16.9
Overall 56.3 75.8 +19.5
Per Dataset
Mantis Eval 59.4 77.7 +18.4
NLVR2 39.4 59.7 +20.3
BLINK 66.9 85.7 +18.8
Q-Bench 52.5 76.0 +23.4
MVBench 63.1 80.0 +16.9
Table 1: Average ASR (%) and absolute improvement of
LAMP over the strongest prior attack. The first block aver-
ages across datasets for each target model; the second block
averages across target models for each dataset. Except for
the shaded row, all are zero-shot cross-model evaluation. We
include complete results in Appendix D. Our model outper-
forms all baselines significantly in all settings.
and Bai 2024, Fang et al. 2025, Lu et al. 2023]. ASR is cal-
culated as the percentage of adversarial examples that suc-
cessfully deceive the model by generating incorrect outputs.
The higher the ASR, the better the attack performance.
Experimental Results
LAMP outperforms by a significant margin across multi-
image benchmarks and models. LAMP is compared with
other baselines e.g. CPGC-UAP [Fang et al. 2025], UAP-
VLP [Zhang, Huang, and Bai 2024], Doubly-UAP [Kim,
Kim, and Kim 2024], Jailbreak-MLLM [Schaeffer et al.
2025]. Here, the last two baselines are multimodal base-
lines, and the first two are encoder-decoder baselines.
Additionally, we also compared our method with other
transferability-based methods like [Liu et al. 2024a, Zhao
et al. 2023]. These methods are designed to learn univer-
sal adversarial perturbations and can be directly adapted to
our problem. Other methods [Wu et al. 2020, Wei et al.
2022, Xie et al. 2019, Wang et al. 2024] either fully rely
on the output from classifiers or combine feature perturba-
tion with classification loss [Huang et al. 2019, Inkawhich
et al. 2020b,a]. Note that we learned UAPs based on the
Mantis-CLIP pre-trained model, and the learned UAPs are
applied across target MLLMs. LAMP achieves 19.5% aver-
age ASR gain across all models and datasets, as shown in
Tab. 1. The specific per-model, per-dataset results are shown
in Appendix D. Here, the optimal number of perturbations
is |δ| = 2. LAMP outperforms single image and multi-
image VQA tasks. In Tab. 4, LAMP outperforms baselines
by a significant margin on both single-image tasks such as
LLaVA Bench and MM-Vet, as well as multi-image VQA
Defense Method ASR
Qin et al. [2021] LAMP 70.23%
Li et al. [2022a] LAMP 69.21%
Qin et al. [2021] Liu et al. [2024a] 56.33%
Li et al. [2022a] Liu et al. [2024a] 20.21%
Table 2: ASR against blackbox defense strategies on Mantis
Eval dataset and Mantis-CLIP model. Detailed defense re-
sults are provided in Appendix G.
tasks like Mantis Eval. We also present additional selection
free VQA and image captioning task result in Appendix H
Ablation over loss components. We have evaluated the dif-
ferent combination of the loss function Eq. 9 in Tab. 3. If we
skip Lctg adv and Lias adv , the performance of LAMP drops.
Robustness to defense strategy. Following [Liu et al.
2024a], we evaluate the robustness of our attack method
against defense mechanisms designed for different threat
models. PatchCleanser [Xiang and Mittal 2022] is a cer-
tifiable defense against adversarial patch attacks that uses
a double masking strategy to certify predictions. As our
method does not depend on visible patches, PatchCleanser
does not apply to imperceptible attacks like ours. Instead, we
evaluate against query-based defenses, which specifically
detect malicious queries in black-box settings. Tab. 2 shows
that our attack remains robust in the presence defenses.
Complexity analysis and hyperparameter sensitivity. The
attack complexity and hyperparameters ablations are shown
in Appendix I and J.
Loss Datasets
Llm adv Ldec adv Lh adv Lctg adv Lias adv Mantis Eval NLVR2 BLINK
✓ ✓ ✓ ✓ ✓ 73.43 52.73 84.86
✓ ✓ ✓ ✓ 70.32 49.33 82.64
✓ ✓ ✓ 67.12 48.56 78.90
✓ ✓ ✓ 67.89 48.10 77.87
✓ ✓ ✓ 67.32 48.34 78.90
✓ ✓ ✓ 68.66 44.35 74.34
Table 3: ASR(%) on three benchmark tasks with different
combination of loss and comparison with LAMP.
Ablations
Perturbation budget vs ASR. We compare the perfor-
mance of ASR for different perturbation budget in Fig. 3a.
Here, the method with “contagious” attack. We observe that
ASR improves significantly with the increasing perturbation
budget. We experiment with ϵ = 12/255 for imperceptibil-
ity, and increasing this value does not significantly improve
ASR, but it compromises imperceptibility.
# of perturbations vs ASR. We compare the performance of
ASR for different number of perturbations for Mantis-CLIP
and Mantis-Eval datasets with “contagious” attack Fig. 3b.
We observe that ASR improves significantly when the num-
ber of universal perturbations goes from 1 to 2, but after that,
it does not improve significantly. We argue that, the “conta-
Mantis-CLIP Mantis-SIGLIP Mantis-Idefics2 VILA-1.5 LLaVA-v1.6 Qwen-VL-chat
2
255
4
255
8
255
12
255
24
255
65
70
75
80ASR (%)
Perturbation Budget (ε)
(a) Perturbation budget vs ASR
1 2 4 5
65
70
75
80ASR (%)
# of Perturbations (b) # of perturbation vs ASR
first first_two last_two last
60
65
70
75
80ASR (%)
Image count with position (c) Image count vs ASR
2
255
8
255
12
255
32
255
50
60
70ASR (%)
Perturbation Budget (ε)
|δ| = 1
|δ| = 2
|δ| = 1
|δ| = 2
|δ| = 1
|δ| = 2 (d) # Perturbation vs. budget
Figure 3: Impact of different hyperparameters in ASR.
Target Model Method Mantis Eval MM-Vet LLaVA Bench
Mantis-CLIP
CPGC-UAP 49.23 50.32 45.60
Jailbreak-MLLM 44.45 48.21 35.67
Doubly-UAP 46.45 50.21 37.67
LAMP 70.32 73.45 68.31
VILA - 1.5
CPGC-UAP 49.23 48.27 43.76
Jailbreak-MLLM 15.56 17.24 18.65
Doubly-UAP 45.45 49.13 38.74
LAMP 71.32 72.54 67.13
MiniGPT4
CPGC-UAP 45.23 44.75 42.64
Jailbreak-MLLM 13.56 12.24 13.65
Doubly-UAP 43.34 47.67 36.46
LAMP 69.23 68.54 66.13
Table 4: Performance comparison on benchmark datasets
for single and multi-image VQA tasks.
gious” attack impacts the clean images in attention spaces
that help us to gain the similar ASR even number of pertur-
bations more than 2.
Perturbation position vs ASR. We compare the perfor-
mance of ASR with different number of perturbations at dif-
ferent position of interleaved image-text inputs in Fig. 3c.
When the front two images are perturbed the ASR is the
best, the ASR decreases a little as the last two images are
perturbed, and least ASR for first and last image.
Comparing perturbation count vs. budget In Fig. 3d,
when |δ| = 2, we achieve a very high ASR compared to
when |δ| = 1 for all perturbation budget. We can also in-
fer that if |δ| = 2, we can maintain a very ASR in low
budget maintaining the imperceptibility. Quantification of
imperceptibility. To evaluate the imperceptibility of the ad-
versarial perturbations, we adopt perceptual similarity met-
rics, including LPIPS, as detailed in Appendix K. Since
lower LPIPS values correspond to more imperceptibility, our
method (0.021) demonstrates significantly improved stealth
compared to the best-performing baseline (0.068). Interac-
tion between losses. We present interaction between losses
and analysis of ”contagious” losses in Appendix L.
Qualitative Analysis
We visualize the effect of our proposed method through at-
tention maps in Fig. 4. For clean images, the downstream
model pays attention to object of the images (distribution
of the yellow dots). However, when the imperceptible per-
turbations are added to the images, the model starts to pay
attention to a different location of the images. We have also
shown position- invariant attack in Appendix E.
a) Clean image b) Clean attention c) Perturbed image d) Perturbed image
    attention
e) Clean image f) Clean attention g) Perturbed image h) Perturbed image
    attention
How many running white compact cars are there in all
images? (A) One (B) Two (C) Three.
Answer with the option’s letter from the given choices
directly. GT: A, Output: B
Figure 4: Attention maps of clean and perturbed images.
Here, two input images and one question. The incorrect an-
swer is in red. Yellow indicates high attention.
```

## 原文图表

![fig3-hyperparameters.png · PDF 第 7 页](assets/fig3-hyperparameters.png)
![fig4-attention-maps.png · PDF 第 7 页](assets/fig4-attention-maps.png)

<!-- pdf-extraction:end -->
