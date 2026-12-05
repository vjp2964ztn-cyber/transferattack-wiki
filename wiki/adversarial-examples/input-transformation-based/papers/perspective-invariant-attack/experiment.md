---
type: Input transformation-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-05T10:48:33+00:00'
paper_title: Perspective-Invariant Attack with Enhanced Transferability of Adversarial Examples
section: experiment
resource: paper.pdf#page=6
sources:
- id: pdf
  resource: paper.pdf#page=6
  title: 原始 PDF
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=6)

<!-- pdf-extraction:start -->

## 原文

```text
IV. EXPERIMENTS
In this section, we first introduce the experimental setup in
Section IV-A. We then systematically evaluate our methods
7
by progressively answering the following questions. These
questions are designed to assess PIA from multiple perspectives,
ranging from standard transfer settings to more challenging
scenarios such as defended models and multimodal systems: (1)
Effectiveness (Section IV-B): Does PIA improve transferability
over existing input transformation methods? (2) Compatibility
(Section IV-C): Can PIA be combined with other attack
frameworks? (3) Robustness (Section IV-D): Does PIA remain
effective under defenses? (4) Generalization (Section IV-E):
Does PIA generalize across datasets and multimodal systems?
A. Experimental Setup
Datasets. We evaluate our method on two widely-used
benchmark datasets. Following previous work [12], [19], [20],
the primary dataset is the ImageNet-compatible dataset from
the NIPS 2017 adversarial attack challenge. It consists of 1,000
images from the ILSVRC 2012 dataset [50] specifically curated
for adversarial attack evaluation. Additionally, we conduct
experiments on CIFAR-10 [51], where we construct a test set
of 1,000 images by randomly sampling 100 images from each
of the 10 classes. The input image resolution is set to 299×299
for ImageNet and 32×32 for CIFAR-10.
General Settings. We evaluate the transferability of adver-
sarial examples in untargeted attack scenarios. We employ an
ℓ∞-norm bounded attack with perturbation budget 𝜖= 16/255.
The decay factor 𝜇 is set to 1.0, and step size 𝜂 is set to
2/255. We run the iterative attack for 10 iterations (𝑇 = 10).
All methods utilize the negative cross-entropy loss function
for optimizing the adversarial examples.
Models. For the ImageNet-compatible dataset, we evaluate
our method on eight pre-trained DNN models, comprising four
CNN-based models and four transformer-based architectures.
The CNN-based models include ResNet-50 (RN-50) [2],
DenseNet-121 (DN-121) [52], MobileNet-v2 (MB-v2) [53], and
Inception-v3 (Inc-v3) [3]. For transformer-based architectures,
we employ Vision Transformer (ViT) [54], LeViT [55], ConViT
[56], and Pooling-based Vision Transformer (PiT) [57]. We
also use three secured DNNs: Inc-v3𝑒𝑛𝑠3 (an ensemble of
three Inception-v3 networks), Inc-v3𝑒𝑛𝑠4 (an ensemble of four
Inception-v3 networks), and IR-v2𝑒𝑛𝑠 (an ensemble of three
IncRes-v2 networks). These models were adversarially trained
and have been widely used in previous work [12], [34], [13].
For the CIFAR-10 dataset, we primarily evaluate our method on
Inc-v3, MB-v2, and RN-20. Given that CIFAR-10’s small image
dimensions are not well-suited for vision transformers, we only
use CNN-based architectures. Additionally, we incorporate two
adversarially trained models for CIFAR-10: RN-20-ens-gal [58]
and RN-20-ens-dv [59].
Attacks. We comprehensively evaluate our method against
existing transfer-based attack techniques: DI [11], TI [34],
DeCoWA [35], SIA [19], BSR [20], and SID [21]. We
also evaluate the attack performance in the search-based
frameworks: L2T [36] and OPS [37]. We incorporate MI [12]
as a fundamental baseline component across all attack methods.
For clarity in presentation, we omit the ‘MI’ prefix when
referring to these methods. All experiments strictly follow the
original parameter settings proposed in their respective papers.
Evaluation Metric. We use the Attack Success Rate
(ASR) as our primary evaluation metric. ASR is defined as
the percentage of generated adversarial examples that are
successfully misclassified by the target model (i.e., the predicted
label differs from the ground-truth label).
Implementation Details of Our Methods. We use 𝛿𝑚𝑎𝑥 =
0.6 and vertex mode distribution 𝜋=(0.4, 0.3, 0.2, 0.1) for our
PIA. For the transformation pool 𝒫 in PIA-Mix, we include
PIA and SID with probabilities (0.5, 0.5). The number of
transformed copies 𝑁 is set to 20.
B. Comparison with Input Transformation Methods
Table II shows the attack success rates of our methods against
eight target models on the ImageNet-compatible dataset. We
use different surrogate models, including RN-50, DN-121, Inc-
v3, and MB-v2. We compare PIA and PIA-Mix with existing
input-transformation-based attack methods: DI, TI, DeCoWA,
SIA, BSR, and SID. The framework of all methods is based on
MI-FGSM, which is a widely used framework for adversarial
attacks. Our PIA and PIA-Mix consistently achieve the highest
average attack success rates across all four surrogate model
settings. For example, when using RN-50 as the surrogate
model, our PIA-Mix achieves an average attack success rate
of 85.5%, which is 3.3% higher than the next best method,
SID (82.2%).
Notably, our PIA involves only perspective transformation,
an effective geometric transformation that has been overlooked
in existing input-transformation-based attacks. Despite using
only a single type of transformation, PIA alone outperforms all
existing methods across all surrogate settings. Compared with
BSR and SIA, two block-wise shuffling-based methods that also
operate in the pixel space, PIA shows clear advantages. When
using RN-50 as the surrogate model, PIA achieves an average
ASR of 82.9%, compared to 76.0% for SIA and 77.1% for BSR,
demonstrating the superiority of perspective transformation over
block-wise shuffling. Compared with SID, a concurrent method
that leverages multi-scale resizing and local image fusion, PIA
achieves slightly higher ASRs (e.g., 82.9% vs. 82.2% on RN-
50, 82.5% vs. 81.8% on DN-121) using only a single type of
geometric transformation, highlighting the strong potential of
perspective transformation.
Furthermore, PIA-Mix, which combines PIA with SID via
random selection, consistently outperforms both PIA and SID
by notable margins (e.g., 85.5% vs. 82.9% and 82.2% on RN-
50). This indicates that the diversity introduced by perspective
transformation is complementary to SID’s multi-scale spatial
transformations, and the two can be effectively combined for
stronger transferability.
C. Combining with Other Attack Methods
Table III further evaluates the compatibility of PIA with
existing attack frameworks. We consider two categories of
combination strategies: fixed transformation combinations and
search-based transformation combinations.
Fixed Transformation Combination. We combine PIA
and PIA-Mix with the widely used DI-TI framework. As
shown in Table III, DI-TI-PIA-Mix achieves the highest average
8
Source Attack RN-50 DN-121 Inc-v3 MB-v2 ViT LeViT ConViT PiT Average
RN-50
DI 100 97.0 76.1 95.3 29.7 32.4 19.8 29.8 60.0
TI 100 90.5 59.8 87.2 31.6 29.0 18.9 25.7 55.3
DeCoWA 100 99.7 95.9 99.4 53.3 68.6 41.1 59.2 77.2
SIA 100 99.9 96.2 99.7 45.6 68.9 39.0 59.0 76.0
BSR 100 99.9 95.5 99.6 48.8 71.6 40.6 60.7 77.1
SID 100 99.9 97.9 99.6 58.1 82.1 52.8 67.4 82.2
PIA (Ours) 100 99.9 98.1 99.8 60.0 81.9 54.3 69.3 82.9
PIA-Mix (Ours) 100 99.9 98.5 99.8 64.5 86.9 58.5 76.2 85.5
DN-121
DI 96.7 100 77.5 93.2 32.2 38.5 23.2 34.3 61.9
TI 90.5 100 62.9 86.4 33.9 35.1 22.2 33.3 58.0
DeCoWA 99.5 100 95.7 99.0 52.9 69.3 43.3 64.0 78.0
SIA 99.7 100 96.6 99.2 50.5 73.1 42.9 65.5 78.4
BSR 99.5 100 95.0 98.9 49.6 71.8 41.7 63.7 77.5
SID 99.5 100 97.4 99.3 60.0 79.3 49.7 69.0 81.8
PIA (Ours) 99.6 100 97.9 99.3 61.6 80.7 49.5 71.0 82.5
PIA-Mix (Ours) 99.7 100 98.3 99.4 64.2 83.8 58.0 77.2 85.1
Inc-v3
DI 74.0 74.7 99.6 79.5 29.5 30.8 20.8 29.3 54.8
TI 59.3 61.7 100 67.8 30.1 25.7 19.1 26.8 48.8
DeCoWA 93.7 96.3 100 96.1 46.4 64.7 41.8 60.2 74.9
SIA 94.8 96.7 100 96.4 47.6 67.7 42.7 62.4 76.0
BSR 91.8 95.8 100 94.0 44.8 58.8 38.8 57.4 72.7
SID 95.2 97.6 100 96.5 52.0 70.1 45.4 66.6 77.9
PIA (Ours) 95.3 97.3 100 96.9 54.5 71.4 47.7 68.4 78.9
PIA-Mix (Ours) 96.0 97.8 100 97.2 56.8 74.1 50.7 69.9 80.3
MB-v2
DI 89.8 88.3 70.0 100 28.2 34.0 17.9 30.1 57.3
TI 78.4 75.8 53.1 100 28.5 29.0 18.8 24.5 51.0
DeCoWA 99.0 99.2 94.8 100 48.6 73.4 40.8 65.4 77.7
SIA 99.2 98.8 90.2 100 41.1 65.7 32.6 53.0 72.6
BSR 99.1 99.3 95.2 100 47.2 73.6 38.7 62.5 77.0
SID 99.3 99.5 95.4 100 55.2 78.0 46.2 71.4 80.6
PIA (Ours) 99.2 99.5 95.6 100 54.9 79.3 46.0 70.9 80.7
PIA-Mix (Ours) 99.5 99.5 96.8 100 57.6 84.4 50.8 73.3 82.7
TABLE II: Attack success rates (%) against eight target models on the ImageNet-compatible dataset. All methods are based on
MI. The best results are shown in bold.
Source Category Attack RN-50 DN-121 Inc-v3 MB-v2 ViT LeViT ConViT PiT Average
RN-50
Fixed
Transformation
Combination
MI 100 84.4 53.0 82.7 21.1 22.0 13.7 19.1 49.5
MI-PIA (Ours) 100 98.6 78.2 96.3 34.5 35.8 26.1 36.4 63.2
DI-TI-SIA 100 99.9 97.0 99.7 59.2 81.2 49.1 69.7 82.0
DI-TI-BSR 100 99.9 96.3 99.8 58.8 78.3 48.2 68.2 81.2
DI-TI-SID 100 99.8 98.0 99.8 66.6 84.8 57.2 76.9 85.4
DI-TI-PIA (Ours) 100 99.9 98.6 99.7 68.4 84.3 59.1 77.0 85.9
DI-TI-PIA-Mix (Ours) 100 99.9 98.5 99.8 72.7 87.6 64.9 79.6 87.9
Search-based
Transformation
Combination
L2T 100 99.9 98.9 99.8 73.6 89.3 76.5 88.8 90.9
L2T + PIA (Ours) 100 99.9 99.1 99.7 77.1 90.7 79.2 91.1 92.1
OPS 100 99.8 99.3 99.8 79.5 92.2 82.7 92.2 93.2
OPS + PIA (Ours) 100 99.9 99.5 99.8 82.3 94.4 83.6 93.8 94.2
DN-121
Fixed
Transformation
Combination
MI 86.8 100 55.7 83.2 25.4 27.2 15.1 24.3 52.2
MI-PIA (Ours) 97.6 100 79.1 95.3 36.6 43.9 26.9 38.8 64.8
DI-TI-SIA 99.6 100 97.2 99.1 60.3 81.3 51.7 73.6 82.9
DI-TI-BSR 99.5 100 95.2 98.5 56.5 75.0 46.0 68.4 79.9
DI-TI-SID 99.7 100 98.0 99.0 65.6 83.0 58.1 76.6 85.0
DI-TI-PIA (Ours) 99.8 100 98.4 99.2 67.2 83.3 60.6 76.1 85.6
DI-TI-PIA-Mix (Ours) 99.6 100 98.4 99.3 70.1 86.5 62.4 80.5 87.1
Search-based
Transformation
Combination
L2T 99.9 100 98.7 99.9 73.1 88.4 75.6 88.1 90.5
L2T + PIA (Ours) 99.9 100 99.0 99.9 75.0 90.7 78.5 89.0 91.5
OPS 99.9 100 99.2 99.9 78.2 92.4 81.6 91.8 92.9
OPS + PIA (Ours) 99.9 100 99.2 99.9 81.3 93.2 83.4 93.0 93.7
TABLE III: Attack success rates (%) of combining PIA with existing methods under both fixed transformation (DI-TI) and
search-based transformation (L2T, OPS) frameworks against eight target models on the ImageNet-compatible dataset. The best
results within each subgroup are shown in bold.
ASR among all fixed transformation combinations across both
surrogate settings. For example, with RN-50 as the surrogate
model, DI-TI-PIA-Mix achieves an average ASR of 87.9%,
outperforming DI-TI-SID (85.4%) by 2.5% and DI-TI-SIA
(82.0%) by 5.9%. With DN-121 as the surrogate model, DI-
TI-PIA-Mix achieves 87.1%, surpassing DI-TI-SID (85.0%)
9
Attack RN-50* DN-121* Inc-v3* MB-v2* ViT LeViT ConViT PiT Average
DI 100* 100* 99.6* 100* 41.5 71.6 40.6 62.1 76.9
TI 100* 100* 99.7* 100* 42.0 59.6 38.1 53.4 74.1
SIA 100* 100* 100* 100* 68.7 94.3 69.6 89.1 90.2
BSR 100* 100* 99.9* 100* 68.3 93.6 67.8 85.6 89.4
SID 100* 100* 100* 100* 77.6 95.7 76.1 92.9 92.8
PIA (Ours) 100* 100* 100* 100* 78.8 95.5 77.7 93.4 93.2
PIA-Mix (Ours) 100* 100* 100* 100* 80.1 97.3 80.9 94.1 94.1
TABLE IV: Attack success rates (%) using an ensemble of models as the surrogate model on the ImageNet-compatible dataset.
All methods are based on MI. * indicates the surrogate models. The best results are shown in bold.
by 2.1%. These results confirm that PIA is compatible with
existing attack methods, and can be integrated into common
attack pipelines for further improvement.
Search-based Transformation Combination. We also
evaluate PIA within search-based transformation frameworks,
including L2T [36] and OPS [37]. Unlike fixed combinations
where the transformation pipeline is pre-defined, L2T and
OPS search for optimal transformation combinations from a
group of candidate transformations during the attack process.
This search procedure incurs substantially higher computational
costs, typically over 5× that of fixed combination methods. Note
that PIA, as a fixed transformation method, is fundamentally
different from these search-based approaches. To evaluate
whether our perspective transformation can provide comple-
mentary diversity even within these sophisticated frameworks,
we add PIA to their candidate pools (denoted as L2T +
PIA and OPS + PIA) without modifying other configurations.
As shown in the lower part of Table III, incorporating PIA
consistently improves both L2T and OPS across both surrogate
settings. With RN-50 as the surrogate, L2T + PIA achieves
92.1% compared to 90.9% for L2T (+1.2%), and OPS +
PIA achieves 94.2% compared to 93.2% for OPS (+1.0%).
Similar improvements are observed with DN-121 (91.5% vs.
90.5% for L2T, 93.7% vs. 92.9% for OPS). This demonstrates
that perspective transformation introduces diversity that is
complementary to existing transformations, and PIA can serve
as a plug-in component to enhance both fixed and search-based
attack frameworks without significant additional computational
cost (see Table V).
Combining with Ensemble-based Attack Framework.
Table IV shows the attack success rates using an ensemble-
based attack framework [38], where we use the ensemble of
RN-50, DN-121, Inc-v3, and MB-v2 as the surrogate models.
Our PIA-Mix achieves the highest average ASR of 94.1%
against all eight target models, outperforming SID (92.8%)
by 1.3%. PIA alone also surpasses all existing methods with
an average ASR of 93.2%. These results further confirm the
effectiveness and generality of our methods across different
attack frameworks.
Computational Efficiency. Table V reports the average
time for generating one adversarial example on the ImageNet-
compatible dataset using an RTX 3090 GPU. Among fixed
transformation methods, PIA requires only 0.739 seconds per
image, which is comparable to BSR (0.729s), faster than SIA
(0.823s), and notably more efficient than SID (1.217s). PIA-
Mix requires 0.962 seconds, still faster than SID. For search-
based methods, L2T and OPS require 8.127s and 6.311s per
image respectively, as they need to search over candidate
transformations during the attack. Adding PIA to their candidate
pools introduces negligible overhead (L2T + PIA: 8.184s, OPS
+ PIA: 6.373s), confirming that PIA can be integrated as a
plug-in component with only marginal additional cost.
Category Attack Copy Number Iteration Number Average Time (s)
Fixed
Transformation
SIA 20 10 0.823
BSR 20 10 0.729
SID 20 10 1.217
PIA (Ours) 20 10 0.739
PIA-Mix (Ours) 20 10 0.962
Search-based
Transformation
Combination
L2T 225 10 8.127
L2T + PIA (Ours) 225 10 8.184
OPS 200 10 6.311
OPS + PIA (Ours) 200 10 6.373
TABLE V: Average time (s) for each attack to generate an
adversarial example on the ImageNet dataset. The surrogate
model is RN-50. Note that for each attack iteration in L2T,
the copy number is variable and capped at 225.
D. Evaluation under Defense Mechanisms
Table VI shows the attack success rates against various
defense mechanisms on the ImageNet-compatible dataset. We
evaluate on a comprehensive set of 12 defense configurations,
including three standalone defenses (HGD [43], AT [10],
RS [46]), purification-based defenses (HGD, NRP [47], Diff-
Pure [48]) applied to protect ViT and ConViT (the most
difficult models to attack in Table II), and three ensemble-based
adversarially trained models (Inc-v3ens3, Inc-v3ens4, IR-v2ens).
Our PIA-Mix achieves the highest average ASR across all
defense configurations in both surrogate settings. With RN-50
as the surrogate model, PIA-Mix achieves an average ASR
of 45.4%, outperforming SID (42.1%) by 3.3% and BSR
(36.8%) by 8.6%. With DN-121 as the surrogate model, PIA-
Mix achieves 45.7%, surpassing SID (42.6%) by 3.1%. PIA
alone also outperforms all existing methods (e.g., 42.9% vs.
42.1% for SID on RN-50), further confirming the effective-
ness of perspective transformation even under strong defense
mechanisms.
E. Generalization and Additional Analysis
Results on CIFAR-10. Table VII shows the attack success
rates on the CIFAR-10 dataset, evaluating whether our methods
generalize beyond ImageNet. Notably, all hyperparameters of
our methods, including the maximum distortion budget 𝛿𝑚𝑎𝑥,
10
Source Attack HGD AT RS Protected Model: ViT Protected Model: ConViT Inc-v3ens3 Inc-v3ens4 IR-v2ens Average
HGD NRP DiffPure HGD NRP DiffPure
RN-50
SIA 63.5 41.0 37.2 29.6 36.9 24.5 25.1 25.6 19.9 46.0 42.3 23.2 34.6
BSR 63.7 40.9 36.0 34.0 37.3 26.0 29.1 27.9 22.9 50.4 45.3 27.9 36.8
SID 73.7 42.2 41.6 34.3 42.3 31.0 33.7 32.0 28.4 58.1 54.5 33.2 42.1
PIA (Ours) 74.2 42.4 40.1 36.8 42.5 30.2 35.9 34.1 27.7 59.0 55.8 35.8 42.9
PIA-Mix (Ours) 76.4 43.5 42.2 38.8 43.0 32.9 38.2 35.8 29.9 65.3 59.8 39.4 45.4
DN-121
SIA 55.9 40.7 36.0 31.5 37.1 26.3 26.2 26.1 22.5 47.3 43.6 24.2 34.8
BSR 58.9 40.5 35.9 35.3 36.7 26.7 31.9 25.5 22.8 50.7 46.5 28.0 36.6
SID 71.1 41.0 41.5 32.5 42.8 32.9 32.8 33.1 29.6 60.8 56.5 37.1 42.6
PIA (Ours) 70.2 41.8 40.7 35.8 43.3 33.8 34.5 33.3 30.4 61.4 56.2 38.1 43.3
PIA-Mix (Ours) 73.8 43.1 42.5 41.2 42.8 33.5 38.3 33.7 30.9 66.9 61.1 40.6 45.7
TABLE VI: Attack success rates (%) against various defense methods on the ImageNet-compatible dataset. All methods are
based on MI. The best results are shown in bold.
Source Attack Inc-v3 MB-v2 RN-20- ens-gal RN-20- ens-dv Avg
Inc-v3
DI 88.8 78.5 34.4 33.5 58.8
TI 86.0 77.3 37.6 35.7 59.2
SIA 100 99.6 65.6 66.4 82.9
BSR 100 96.0 63.2 62.6 80.5
SID 100 97.0 65.0 65.7 81.9
PIA (Ours) 100 98.6 69.6 70.9 84.8
PIA-Mix (Ours) 100 99.7 74.6 75.0 87.3
MB-v2
DI 99.4 100 46.7 50.1 74.1
TI 97.9 100 49.4 49.7 74.2
SIA 100 100 60.2 63.4 80.9
BSR 99.5 100 58.6 59.5 79.4
SID 99.7 100 61.8 63.4 81.2
PIA (Ours) 99.7 100 64.5 68.5 83.2
PIA-Mix (Ours) 100 100 69.0 70.8 85.0
Ens
DI 96.8 99.2 48.1 52.5 74.2
TI 88.3 95.6 50.1 50.2 71.0
SIA 100 100 73.6 74.8 87.1
BSR 100 100 69.3 74.3 85.9
SID 100 100 73.1 75.2 87.1
PIA (Ours) 100 100 77.3 77.6 88.7
PIA-Mix (Ours) 100 100 83.6 81.1 91.2
TABLE VII: Attack success rates (%) against four target models
on the CIFAR-10 dataset. All methods are based on MI. The
best results are shown in bold.
are kept exactly the same as in the ImageNet experiments.
We use three surrogate settings: Inc-v3, MB-v2, and their
ensemble (Ens), and evaluate on four target models, including
two adversarially trained models (RN-20-ens-gal and RN-20-
ens-dv). Our PIA and PIA-Mix consistently achieve the highest
average ASRs across all three surrogate settings. With Inc-v3
as the surrogate, PIA-Mix achieves an average ASR of 87.3%,
outperforming SIA (82.9%) by 4.4% and SID (81.9%) by 5.4%.
With the ensemble surrogate, PIA-Mix further achieves 91.2%,
surpassing both SIA and SID (87.1%) by 4.1%. Notably, our
methods demonstrate particularly strong advantages against
adversarially trained models. With Inc-v3 as the surrogate,
PIA-Mix achieves ASRs of 74.6% and 75.0% against RN-20-
ens-gal and RN-20-ens-dv, surpassing SIA (65.6% and 66.4%)
by 9.0% and 8.6%, respectively. These results confirm that our
methods generalize well across different datasets.
Attacking Multimodal LLMs. Table VIII evaluates the
attack effectiveness against multimodal large language mod-
els (MLLMs). We randomly sample 100 images from the
ImageNet-compatible dataset and use ResNet-50 as the surro-
gate model. We evaluate three commercial MLLMs: Qwen2-VL,
Claude-3.5, and GPT-4o. To comprehensively assess adversarial
transferability, we adopt two evaluation protocols. The first is a
closed-ended protocol, where we prompt the MLLM with “Is
this image a photo of {true label}? Yes or No?” and consider
a “No” response as a successful attack. The second is an
open-ended protocol designed to address the concern that
adversarial examples may only be effective under constrained
binary questions. Specifically, we prompt the MLLM with
“What is the main object in this image?” without revealing the
true label, and employ a separate LLM judge (Claude-3.5) to
determine whether the model’s free-form response correctly
identifies the true label or any of its synonyms; if not, the
attack is considered successful.
As shown in Table VIII, our methods achieve the highest
ASRs under both evaluation protocols. Under the basic MI-
based framework, PIA-Mix achieves an average ASR of 66.0%
/ 75.0% (closed / open), outperforming SID (59.3% / 66.0%)
by 6.7% / 9.0%. When combined with DI-TI, PIA-Mix further
improves to 69.6% / 79.3%, surpassing DI-TI-SID (64.6% /
72.3%) by 5.0% / 7.0%. Importantly, our methods maintain
clear advantages under the open-ended protocol, where the
MLLM must freely describe the image content without any
label hint. This demonstrates that the adversarial transferability
of PIA is not limited to constrained binary questions, but
extends to more general and challenging evaluation settings.
Attack Qwen2-VL Claude-3.5 GPT-4o Average
SIA 83 / 70 49 / 68 40 / 54 57.3 / 64.0
BSR 80 / 69 49 / 66 38 / 51 55.6 / 62.0
SID 85 / 72 54 / 72 39 / 54 59.3 / 66.0
PIA (Ours) 87 / 73 56 / 76 43 / 58 62.0 / 69.0
PIA-Mix (Ours) 89 / 79 59 / 79 50 / 67 66.0 / 75.0
DI-TI-SIA 86 / 73 52 / 71 51 / 67 63.0 / 70.3
DI-TI-BSR 81 / 71 49 / 67 47 / 64 59.0 / 67.3
DI-TI-SID 86 / 74 57 / 77 51 / 66 64.6 / 72.3
DI-TI-PIA (Ours) 89 / 78 58 / 77 53 / 70 66.6 / 75.0
DI-TI-PIA-Mix (Ours) 91 / 81 61 / 82 57 / 75 69.6 / 79.3
TABLE VIII: Attack success rates (%) against multimodal
LLMs. Results are reported as Closed / Open-ended, corre-
sponding to two evaluation protocols: a closed-ended binary
prompt (“Is this image a photo of {true label}? Yes or No?”)
and an open-ended descriptive prompt (“What is the main
object in this image?”). We randomly sample 100 images from
the ImageNet-compatible dataset and use ResNet-50 as the
surrogate model. The best results are shown in bold.
11
Stability Analysis. As our methods involve random sampling
of four corner points, there might be concerns about the
statistical robustness of the reported single-run results. It is
important to note that other recent state-of-the-art methods also
rely heavily on randomness during their transformations. For in-
stance, SIA randomly selects block positions and transformation
operations, BSR randomizes block positions and rotation angles,
and SID applies random positional perturbations. To ensure
a rigorous comparison and to verify that our improvements
are consistent, we report the mean and standard deviation of
the attack success rates over 5 independent runs in Table IX.
As shown, both PIA and PIA-Mix exhibit very low variance
across all target models; in particular, the maximum standard
deviation of PIA-Mix is only 0.30%, which is smaller than
the corresponding maxima of BSR (0.81%) and SID (0.64%).
These results confirm that the performance of our methods is
highly stable and the reported improvements are robust.
V. ABLATION STUDY
We conduct systematic ablation studies to validate the
contribution of each component in our method. All experiments
use RN-50 as the surrogate model and are evaluated on the
ImageNet-compatible dataset. Sections V-A and V-B study PIA
in isolation (without the complementary transformation pool),
directly demonstrating the effectiveness of our perspective
transformation itself. Section V-C then investigates the pool
composition of PIA-Mix.
A. Effect of Multi-DOF Vertex Sampling
Table X isolates the effect of our multi-DOF vertex sampling
within PIA, without the complementary transformation pool.
We first examine the impact of using a single fixed DOF.
The results show a clear monotonic trend: increasing the DOF
consistently improves attack performance, with average ASRs
of 73.6%, 75.2%, 76.9%, and 80.7% for 2, 4, 6, and 8 DOF,
respectively. This validates our motivation that higher geometric
flexibility produces more diverse transformations and leads
to stronger adversarial transferability. The improvement is
particularly pronounced on challenging target models such
as ViT and ConViT, where the ASR increases from 43.0% and
36.4% (2-DOF) to 55.4% and 49.3% (8-DOF), respectively.
Moreover, forcing ℎ31=ℎ32=0 (reducing the 8-DOF map to
a 6-DOF affine one) lowers the average ASR from 80.7%
to 77.0%, confirming that the higher-order terms contribute
meaningfully under the budget.
We then evaluate our multi-DOF vertex sampling strategy,
which mixes transformations of different DOFs according to
a categorical distribution π =(𝜋4,𝜋3,𝜋2,𝜋1). Two of the
three multi-DOF configurations outperform the best single-
DOF setting (8-DOF, 80.7%), confirming the benefit of
covering the full geometric subspace hierarchy rather than
relying on a single DOF level. Among them, the distribution
(0.4, 0.3, 0.2, 0.1), which assigns higher probability to higher-
DOF modes, achieves the best average ASR of 82.9%,
outperforming the single 8-DOF setting by 2.2%. We adopt
this distribution as the default for all subsequent experiments.
B. Effect of Distortion Rate
Table XI examines the effect of the maximum distortion rate
𝛿𝑚𝑎𝑥, which controls the displacement range of corner positions
in Equation 8. We use PIA with the optimal multi-DOF vertex
sampling distribution(0.4, 0.3, 0.2, 0.1).
The average ASR increases steadily as 𝛿𝑚𝑎𝑥 grows from 0.1
(76.2%) to 0.6 (82.9%), then decreases for larger values (82.1%
at 0.7, 78.1% at 0.9). This reveals a clear trade-off: a small
𝛿𝑚𝑎𝑥 limits the diversity of perspective transformations, while
an excessively large 𝛿𝑚𝑎𝑥 introduces heavily distorted views
that degrade gradient quality. The optimal value 𝛿𝑚𝑎𝑥 = 0.6
achieves the best balance between transformation diversity and
gradient reliability, and we adopt it as the default setting.
C. Effect of Complementary Transformation Pool
Table XII investigates the composition of the complementary
transformation pool 𝒫 in PIA-Mix. Importantly, the total
number of transformed copies 𝑁 per iteration is kept strictly
constant across all configurations, ensuring that any perfor-
mance improvement arises purely from transformation diversity
rather than additional computation.
We fix PIA’s sampling probability at 0.5 and distribute the
remaining probability evenly among auxiliary methods. We
consider three recent input transformation methods as pool
candidates: BSR, SIA, and SID. Adding any single method to
PIA’s pool consistently improves over PIA alone (82.9%):
PIA + SIA achieves 83.6%, PIA + BSR achieves 83.4%,
and PIA + SID achieves 85.5%. Among all configurations,
PIA + SID yields the highest average ASR of 85.5%, slightly
outperforming the full four-method pool (PIA + SID + BSR +
SIA, 85.2%) and notably surpassing the pool without SID (PIA
+ BSR + SIA, 84.4%). This suggests that SID provides the
strongest complementarity to PIA, likely because its multi-scale
spatial transformations with local image fusion are inherently
orthogonal to PIA’s global geometric transformations. Adding
BSR and SIA on top of PIA + SID does not yield further
improvement, indicating diminishing returns from pooling
methods that operate in similar (spatial) domains.
Notably, replacing PIA with the combination of SID, BSR,
and SIA achieves only 83.5%, which is substantially lower than
PIA + SID (85.5%) and only marginally exceeds PIA alone
(82.9%). This demonstrates that PIA is the primary driver of
the transferability improvement in PIA-Mix, and that simply
combining existing methods without PIA cannot replicate its
effectiveness. Based on these results, we adopt PIA + SID with
probabilities(0.5, 0.5) as the default PIA-Mix configuration.
D. Comparison with Alternative Transformations
As discussed in our motivation (Section III-B), a natural
question is whether transformations with different degrees of
freedom, such as lower-DOF global or higher-DOF non-rigid
operations, could yield better adversarial transferability than our
8-DOF perspective transformation. To systematically address
this, we conduct comprehensive hyperparameter sweeps for
three representative alternative transformations and compare
their best-case performance against our method. All exper-
iments use the MI-FGSM framework with RN-50 as the
12
Method Runs RN-50 DN-121 Inc-v3 MB-v2 ViT LeViT ConViT PiT
SIA 5 100.0±0.00 99.9±0.04 95.3±0.50 99.6±0.08 45.9±0.48 69.3±0.38 38.6±0.51 58.3±0.47
BSR 5 100.0±0.00 99.8±0.12 95.0±0.19 99.7±0.10 47.6±0.81 70.0±0.73 40.1±0.74 58.5±0.78
SID 5 100.0±0.00 99.9±0.06 97.6±0.18 99.6±0.09 57.9±0.44 81.6±0.38 52.4±0.47 66.7±0.64
PIA (Ours) 5 100.0±0.00 99.9±0.08 97.8±0.19 99.7±0.12 60.3±0.39 82.2±0.50 54.5±0.42 69.0±0.35
PIA-Mix (Ours) 5 100.0±0.00 99.9±0.06 98.5±0.21 99.8±0.10 64.3±0.28 87.4±0.30 58.1±0.20 76.3±0.14
TABLE IX: Mean and standard deviation of attack success rates (%) over 5 independent runs on the ImageNet-compatible
dataset. The surrogate model is RN-50.
Method Degrees of Freedom Vertex Mode Distribution RN-50 DN-121 Inc-v3 MB-v2 ViT LeViT ConViT PiT Average
PIA
8 (1,0,0,0) 100 99.9 98.0 99.7 55.4 79.0 49.3 64.2 80.7
8→6 (1,0,0,0), ℎ31=ℎ32=0 100 99.9 97.1 99.4 47.6 71.8 41.7 58.2 77.0
6 (0,1,0,0) 100 99.9 97.3 99.3 47.3 71.9 41.3 57.9 76.9
4 (0,0,1,0) 100 99.4 95.2 97.9 45.7 69.1 37.8 56.8 75.2
2 (0,0,0,1) 100 99.0 92.8 96.1 43.0 66.6 36.4 55.2 73.6
8/6/4/2 (0.25,0.25,0.25,0.25) 100 99.9 98.0 99.8 58.7 80.6 52.3 67.0 82.0
8/6/4/2 (0.1,0.2,0.3,0.4) 100 99.9 97.8 99.6 55.2 78.4 48.6 63.1 80.3
8/6/4/2 (0.4,0.3,0.2,0.1) 100 99.9 98.1 99.8 60.0 81.9 54.3 69.3 82.9
TABLE X: Ablation study on the degrees of freedom (DOF) and multi-DOF vertex sampling strategy. All experiments use PIA
without the complementary transformation pool, with RN-50 as the surrogate model on the ImageNet-compatible dataset. The
vertex mode distribution (𝜋4,𝜋3,𝜋2,𝜋1) specifies the sampling probabilities for 8, 6, 4, and 2 DOF modes, respectively. The
ℎ31=ℎ32=0 row forces the projective terms of the 8-DOF sampling to zero, reducing it to a 6-DOF affine map, as a direct
ablation of the higher-order terms. The best results are shown in bold.
Method Distortion Rate RN-50 DN-121 Inc-v3 MB-v2 ViT LeViT ConViT PiT Average
PIA
0.1 100 99.5 96.1 99.3 46.9 68.2 41.0 58.6 76.2
0.2 100 99.7 96.5 99.5 49.2 70.7 42.5 61.1 77.4
0.3 100 99.7 97.0 99.6 53.7 75.9 48.0 63.1 79.6
0.4 100 99.9 97.3 99.7 56.6 77.2 50.8 65.2 80.8
0.5 100 99.9 97.9 99.8 58.8 79.5 52.0 66.4 81.8
0.6 100 99.9 98.1 99.8 60.0 81.9 54.3 69.3 82.9
0.7 100 99.9 98.2 99.7 59.1 80.5 52.5 67.1 82.1
0.8 100 99.6 97.5 99.7 56.7 78.3 51.8 63.4 80.9
0.9 100 99.5 96.8 98.3 49.8 74.4 44.8 61.3 78.1
TABLE XI: Ablation study on the distortion rate 𝛿𝑚𝑎𝑥. All experiments use PIA with the multi-DOF vertex sampling distribution
(0.4, 0.3, 0.2, 0.1), with RN-50 as the surrogate model on the ImageNet-compatible dataset. The best results are shown in bold.
Method Pool Method Probability List RN-50 DN-121 Inc-v3 MB-v2 ViT LeViT ConViT PiT Average
PIA-Mix
PIA (1.0) 100 99.9 98.1 99.8 60.0 81.9 54.3 69.3 82.9
PIA, SIA (0.5, 0.5) 100 99.9 98.3 99.8 62.1 82.5 55.2 70.8 83.6
PIA, BSR (0.5, 0.5) 100 99.8 98.4 99.6 62.6 81.7 55.1 70.2 83.4
PIA, SID (0.5, 0.5) 100 99.9 98.5 99.8 64.5 86.9 58.5 76.2 85.5
PIA, BSR, SIA (0.5, 0.25, 0.25) 100 99.9 98.4 99.8 62.8 84.3 55.9 73.7 84.4
SID, BSR, SIA (0.5, 0.25, 0.25) 100 99.9 98.2 99.8 61.0 82.5 54.4 72.2 83.5
PIA, SID, BSR, SIA (0.5, 1/6, 1/6, 1/6) 100 99.9 98.5 99.7 63.8 85.8 57.2 76.5 85.2
TABLE XII: Ablation study on the composition of the complementary transformation pool 𝒫 in PIA-Mix. The probability
list specifies the sampling probability of each method in the pool. All experiments use RN-50 as the surrogate model on the
ImageNet-compatible dataset. The best results are shown in bold.
surrogate model, and we report the average ASR across all
eight target models. The red dashed line in Figure 5 indicates
the ASR of our 8-DOF perspective transformation (80.7%),
which uses only a single DOF level without multi-DOF vertex
sampling or the complementary transformation pool, serving
as a clean baseline.
Affine Transformation (6-DOF). We parameterize the
affine transformation using randomized corner displacements
controlled by a maximum distortion rate relative to the image
width, and sweep this rate from 0.05 to 0.5. As shown in
Figure 5(Left), affine transformation reaches its optimal ASR
of approximately 76% at a distortion rate around 0.3, which is
about 4.7% below our perspective baseline. This confirms that
affine’s 6-DOF geometric space, while preserving structural
integrity, lacks sufficient diversity for strong transferability.
Thin-Plate Spline (TPS) Transformation. We adopt a
3 × 3 grid of control points, where each point is independently
displaced within a bounded range. With 9 control points each
having 2D displacements, TPS has 18 effective DOF, which is
more than double that of our perspective transformation. We
sweep the maximum displacement from 0.05 to 0.5. As shown
in Figure 5(Middle), TPS reaches its optimal ASR below 75%
at a displacement around 0.25, still well below our baseline.
Despite having considerably higher DOF, TPS introduces non-
rigid warping that bends straight lines and distorts object
structures, producing unreliable adversarial gradients.
13
Fig. 5: Comparison of our 8-DOF perspective transformation against three alternative transformations with exhaustive
hyperparameter tuning, using RN-50 as the surrogate model. The red dashed line indicates the average ASR of our 8-
DOF perspective transformation (80.7%). (Left) Affine transformation (6-DOF), sweeping the maximum distortion rate.
(Middle) Thin-plate spline (TPS) with a 3 × 3 control grid (18-DOF), sweeping the maximum displacement. (Right) Elastic
deformation (high-DOF), sweeping the elastic strength. Our perspective transformation consistently outperforms all alternatives
at their respective optimal settings.
Elastic Deformation. Elastic deformation generates a dense
pixel-wise displacement field smoothed by an averaging kernel,
representing an extremely high effective DOF. We sweep the
elastic strength from 10 to 80. As shown in Figure 5(Right),
elastic deformation achieves its optimal ASR below 70% at
a strength around 30, falling short of our baseline by over
10%. The unconstrained pixel-level warping severely disrupts
semantic and geometric structures of the input, leading to
highly unreliable gradient directions for transfer attacks.
These results comprehensively validate our transformation
choice. Even after exhaustive hyperparameter tuning, no
alternative transformation, whether lower-DOF global (affine)
or higher-DOF non-rigid (TPS, elastic), surpasses our 8-
DOF perspective transformation. This confirms the conjecture
in Section III-B: the projective transformation achieves an
effective balance between geometric diversity and structural
preservation. It is the highest-DOF global transformation
that still preserves straight lines and geometric structures,
maximizing input diversity without the destructive warping
introduced by non-rigid operations.
```

<!-- pdf-extraction:end -->
