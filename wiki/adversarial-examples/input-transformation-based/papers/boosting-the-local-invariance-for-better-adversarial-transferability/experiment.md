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
  at: '2026-12-03T12:30:15+00:00'
paper_title: Boosting the Local Invariance for Better Adversarial Transferability
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2503.06140
  title: Boosting the Local Invariance for Better Adversarial Transferability
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
IV. EXPERIMENTS
A. Experimental Setup
Dataset. We evaluate the proposed LI-Boost using 5,000
images from the validation set of the ImageNet dataset [86] for
the image classification task, covering 1,000 categories. For the
image captioning task, considering the higher computational
costs of VLMs, we further uniformly randomly select 1,000
images from the aforementioned 5,000 images.
Models. To validate its effectiveness, we adopt var-
ious architectures as the victim models, including five
CNNs, i.e., ResNet-50 (RN-50) [1], Inception-v3 (Inc-
v3) [4], MobileNet-v3-large (MN-v3) [87], DenseNet-121
(DN-121) [5], FasterNet-M (FSNet) [88] and four ViTs,
i.e., ViT-B16 (ViT) [6], PiT-B (PiT) [89], Visformer-Small
(Visformer) [90], Swin-Tiny-Patch4-Window7 (Swin) [91].
To further substantiate the effectiveness of LI-Boost, we
also consider several defense mechanisms, including three
adversarially trained defense models, namely Inc-v3ens3 [75],
Inc-v3ens4 [75], and IncRes-v2ens [75], and six state-of-the-
art defense methods, namely AT [76], HGD [78], RS [21],
NRP [22], DiffPure [79], and MIMIR [80].
To evaluate the real-world impact of the proposed method,
we test its effectiveness on three widely deployed com-
mercial vision API systems, including Baidu, Alibaba, and
Tencent. We also conduct image classification experiments
across a diverse set of twelve representative vision-language
models, including six open-source VLMs, i.e., Qwen3-
VL [92], Qwen2.5-VL [93], LLaVA-OneVision (LLaVA) [94],
Phi3.5-vision (Phi3.5) [95], Intern-VL-3.5 (Intern-VL) [96],
GLM-4.6V (GLM-V) [97] and six widely used commer-
cial closed-source VLMs, i.e., GPT-4o [98], GPT-5.2 [99],
Gemini-2.0-flash (Gemini) [100], Claude-sonnet-4-5 (Claude-
s) [101], Claude-opus-4-5 (Claude-o) [101] and Grok-4-fast
(Grok) [102]. Furthermore, the evaluation is extended to the
image captioning task, specifically targeting the six closed-
source models to scrutinize their vulnerability.
Baselines. To assess the generality of LI-Boost, we es-
tablish several baselines encompassing multiple categories of
transfer-based attacks, including gradient-based attacks (MI-
FGSM [24], VMI-FGSM [26], PGN [59], MUMODIG [60]),
input transformation-based attacks (DIM [29], Admix [30],
SIA [62], BSR [31], SID [63]), model-related attacks
(SGM [27], Linbp [33], BPA [34], VDC [54], FPR [64]), ad-
vanced objective functions (ILA [35], FIA [28], ILPD [36],
BFA [66]) and ensemble attack [24]. For consistency and
fairness, we adopt MI-FGSM as the default backbone baseline
across all experiments.
Evaluation. We employ the attack success rates to assess
the efficacy of attacks. To ensure a fair and consistent compari-
son across different attacks, we adopt a common attack setting
with the perturbation budget ϵ = 16/255, number of iterations
T = 10, step size α = ϵ/T , and the decay factor µ = 1.0. We
adopt k = 6, N = 30, and a logarithmic distribution to sample
IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY 6
TABLE IV
ATTACK SUCCESS RATES (%) ON NINE NORMALLY TRAINED MODELS AND NINE DEFENSE MECHANISMS OF VARIOUS
MODEL-RELATED ATTACKS W/WO LI-BOOST. THE ADVERSARIAL EXAMPLES ARE CRAFTED ON RN-50, EXCEPT FOR
VDC AND FPR, WHICH ARE BASED ON VIT. * INDICATES THE WHITE-BOX MODEL. THE BEST RESULTS ARE BOLD,
WHILE METHODS INCORPORATING LI-BOOST ARE HIGHLIGHTED IN GRAY .
Model-related
Attacks
CNNs ViTs Defenses Avg.RN-50 Inc-v3 MN-v3 DN-121 FSNet ViT PiT Visformer Swin Inc-v3ens3 Inc-v3ens4 IncRes-v2ens AT HGD RS NRP DiffPure MIMIR
SGM 99.5* 44.8 57.2 61.3 31.8 15.0 27.7 33.4 38.8 30.5 29.3 24.1 35.0 22.8 23.3 29.3 14.2 6.9 34.7
LI-Boost-SGM 100.0* 61.5 78.4 82.0 46.7 29.1 46.4 57.6 61.0 40.6 39.3 32.5 36.8 48.0 27.1 41.3 25.4 8.0 47.9
Linbp 89.2* 44.4 55.8 62.3 29.0 9.6 17.2 28.6 31.8 31.5 30.4 24.7 34.5 24.2 22.7 27.7 22.0 7.4 32.9
LI-Boost-Linbp 99.2* 60.1 76.9 85.4 52.4 15.2 25.5 49.9 44.9 45.8 43.0 36.0 34.6 43.7 24.1 32.8 23.0 7.5 44.4
BPA 89.9* 79.6 88.1 96.4 66.9 30.4 46.0 64.4 65.7 65.2 64.1 53.5 37.5 69.2 27.9 47.9 28.1 7.2 57.1
LI-Boost-BPA 93.0* 86.1 92.1 98.4 77.3 39.4 53.7 73.8 75.0 75.9 75.6 66.6 40.6 81.4 34.7 57.1 43.3 8.6 65.1
VDC 51.7 58.6 67.0 65.6 52.1 97.5* 55.2 59.3 71.5 45.7 45.8 40.0 38.2 41.8 28.8 35.8 28.4 9.5 49.6
LI-Boost-VDC 61.3 65.8 73.4 72.9 62.0 96.7* 66.7 68.9 76.8 52.3 53.4 47.7 39.4 52.0 33.9 41.9 38.9 11.2 56.4
FPR 43.2 51.8 57.0 57.4 43.5 98.2* 45.8 49.7 61.3 38.9 39.2 33.4 35.4 33.7 24.8 30.4 22.0 8.0 43.0
LI-Boost-FPR 53.5 57.8 63.7 63.5 54.6 96.8* 58.1 60.4 68.3 44.7 45.7 40.1 36.7 43.3 27.9 34.8 29.9 8.9 49.4
TABLE V
ATTACK SUCCESS RATES (%) ON NINE NORMALLY TRAINED MODELS AND NINE DEFENSE MECHANISMS OF VARIOUS
ADVANCED OBJECTIVE FUNCTIONS W/WO LI-BOOST. THE ADVERSARIAL EXAMPLES ARE CRAFTED ON RN-50. *
INDICATES THE WHITE-BOX MODEL. THE BEST RESULTS ARE BOLD, WHILE METHODS INCORPORATING LI-BOOST ARE
HIGHLIGHTED IN GRAY .
Advanced Objec-
tive Functions
CNNs ViTs Defenses Avg.RN-50 Inc-v3 MN-v3 DN-121 FSNet ViT PiT Visformer Swin Inc-v3ens3 Inc-v3ens4 IncRes-v2ens AT HGD RS NRP DiffPure MIMIR
ILA 90.0* 29.0 37.9 42.4 22.4 8.2 15.4 20.8 27.1 21.9 21.4 16.6 33.4 13.9 21.6 20.0 11.4 5.8 25.5
LI-Boost-ILA 93.2* 41.3 56.7 64.6 36.2 12.2 23.2 33.4 39.1 30.6 30.4 24.1 33.8 24.3 22.6 24.6 14.1 6.4 33.9
FIA 77.8* 37.5 45.1 53.4 23.3 8.1 15.8 20.9 29.1 27.8 27.0 20.1 35.3 16.6 23.4 24.7 12.2 6.0 28.0
LI-Boost-FIA 89.6* 53.6 65.1 76.2 42.7 13.9 25.5 37.7 45.4 41.4 41.9 31.5 36.7 32.8 25.2 30.8 15.4 6.5 39.6
ILPD 95.0* 65.6 74.1 80.6 65.0 62.0 52.7 61.4 61.9 55.1 54.9 49.5 46.8 57.0 27.5 55.3 28.5 9.6 55.7
LI-Boost-ILPD 94.3* 69.5 79.7 84.7 69.6 66.9 56.3 67.7 65.9 60.7 60.4 55.9 51.5 62.5 31.0 58.3 35.1 10.7 60.0
BFA 98.8* 82.9 90.5 94.5 84.4 46.0 67.5 79.8 79.7 72.8 70.6 63.1 39.5 77.0 29.0 68.5 27.1 8.5 65.6
LI-Boost-BFA 98.7* 86.8 92.6 96.0 87.9 53.8 72.1 84.8 83.8 79.7 78.6 72.8 42.3 83.7 36.3 74.5 44.4 9.6 71.0
the translated perturbations for LI-Boost. All the baselines
adopt the default parameters as in their original papers, which
are detailed in the supplementary material, and all experiments
are conducted on a server equipped with eight H20 GPUs.
Input images are preprocessed to a resolution of 224×224 for
most models, while for Inc-v3, the resolution is set to 299×299
to meet its architectural requirements.
B. Evaluation on Gradient-based Attacks
To validate the effectiveness of our proposed LI-Boost, we
first integrate it into various gradient-based attacks, i.e., MI-
FGSM, VMI-FGSM, PGN, and MUMODIG. We generate
adversarial examples on RN-50 and evaluate transferability on
the other CNNs, ViTs, and defense mechanisms. The results
are summarized in Tab. II, and results using other surrogate
models are in supplementary material.
As we can observe, LI-Boost significantly improves the
white-box attack performance on RN-50, underscoring the ad-
vantage of increasing local invariance to strengthen adversarial
perturbations. Regarding black-box performance, MI-FGSM
exhibits the lowest transferability among the baseline meth-
ods, whereas VMI-FGSM, PGN, and MUMODIG demon-
strate considerably stronger attack capabilities. Notably, LI-
Boost consistently boosts the performance across both CNN
and ViT architectures. On average, the attack success rates
show significant improvement, with the increases of 9.7%,
11.9%, 4.7% and 12.2% for MI-FGSM, VMI-FGSM, PGN,
and MUMODIG, respectively. Furthermore, even when facing
robust defense mechanisms, LI-Boost significantly enhances
the attack performance. For instance, LI-Boost-PGN consis-
tently maintains its dominance under all six evaluated defense
approaches, reaching an attack success rate of 84.8% against
NRP and 65.4% against DiffPure; even when faced with the
SOTA method MIMIR, it still outperforms the baseline by
3.5%. These consistent gains highlight the effectiveness and
generalizability of LI-Boost across diverse model architectures
and defense strategies, reveal the limitations of existing de-
fenses, and raise new critical concerns about model robustness
under transfer-based adversarial attacks.
C. Evaluation on Input Transformation-based Attacks
To assess the generality of LI-Boost, we integrate it with
five prominent input transformation-based attacks, i.e., DIM,
Admix, SIA, BSR, and SID. As shown in Tab. III, LI-Boost
significantly enhances the performance of white-box attacks,
achieving near-perfect success rates of approximately 100.0%.
This further corroborates the hypothesis that increasing lo-
cal invariance strengthens adversarial attacks. Under black-
box settings, LI-Boost consistently boosts the performance
of various input transformation-based attacks. Overall, the
integration of LI-Boost results in substantial performance gains
over the baseline methods under normally trained models:
an improvement of 8.6%∼15.1% for DIM, 8.9%∼19.3% for
Admix, 3.9%∼20.5% for SIA, 2.1%∼17.5% for BSR, and
2.4%∼13.2% for SID. Furthermore, attacks augmented with
LI-Boost demonstrate superior robustness under various de-
fense mechanisms. For instance, the performance of Admix
IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY 7
TABLE VI
ATTACK SUCCESS RATES (%) ON NINE NORMALLY TRAINED MODELS AND NINE DEFENSE MECHANISMS OF VARIOUS
ENSEMBLE ATTACKS W/WO LI-BOOST. THE ADVERSARIAL EXAMPLES ARE CRAFTED ON RN-50, INC-V3, MN-V3, AND
DN-121. * INDICATES THE WHITE-BOX MODELS. THE BEST RESULTS ARE BOLD, WHILE METHODS INCORPORATING
LI-BOOST ARE HIGHLIGHTED IN GRAY .
Ensemble
Attacks
CNNs ViTs Defenses Avg.RN-50 Inc-v3 MN-v3 DN-121 FSNet ViT PiT Visformer Swin Inc-v3ens3 Inc-v3ens4 IncRes-v2ens AT HGD RS NRP DiffPure MIMIR
MI-FGSMens 95.4* 99.8* 99.3* 100.0* 67.8 39.3 53.7 66.6 68.5 61.0 60.6 51.3 37.2 66.6 27.1 44.7 24.6 8.5 59.6
LI-Boost-MIens 97.9* 100.0* 99.6* 100.0* 85.6 58.4 71.0 83.2 83.9 78.4 77.7 70.6 39.9 85.3 34.5 58.3 40.9 10.0 70.8
VMI-FGSMens 97.3* 99.9* 99.4* 100.0* 84.7 60.1 73.0 82.4 83.3 80.6 79.6 73.1 40.5 84.5 33.4 66.0 39.7 13.9 71.7
LI-Boost-VMIens 99.3* 100.0* 99.7* 100.0* 93.1 73.7 84.5 91.8 92.4 91.3 90.0 85.4 45.0 94.0 42.6 83.6 58.2 15.1 80.0
PGNens 98.8* 100.0* 99.6* 100.0* 94.6 81.2 88.7 94.1 94.1 95.1 94.8 91.7 54.9 95.9 58.4 90.0 71.0 19.6 84.6
LI-Boost-PGNens 98.7* 99.7* 99.5* 100.0* 95.4 83.6 90.0 94.5 94.6 96.2 95.9 93.5 60.4 96.7 68.8 93.3 83.6 22.7 87.1
MUMODIGens 99.6* 99.8* 99.8* 100.0* 97.2 84.2 92.3 97.1 96.3 95.9 95.8 93.2 46.4 98.0 40.4 82.4 52.8 14.0 82.5
LI-Boost-MUMODIGens 99.6* 99.8* 99.8* 100.0* 98.1 89.1 95.0 98.2 97.5 97.5 97.0 95.6 51.9 98.8 51.1 90.6 72.8 19.2 86.2
DIMens 97.8* 99.9* 99.6* 100.0* 86.1 61.5 74.5 84.4 84.7 82.7 81.2 75.3 39.9 87.6 31.9 60.4 38.2 10.1 72.0
LI-Boost-DIMens 99.0* 99.9* 99.8* 100.0* 93.2 76.1 84.4 92.4 92.1 90.8 90.0 85.5 44.4 94.4 42.7 71.8 58.1 13.1 79.3
Admixens 99.5* 100.0* 99.8* 100.0* 92.7 69.5 82.7 91.8 92.0 90.3 89.0 83.5 44.5 93.5 37.7 75.9 43.2 11.8 77.6
LI-Boost-Admixens 99.4* 100.0* 100.0* 100.0* 96.1 83.1 89.6 95.6 95.4 95.0 95.0 92.0 51.0 97.5 53.3 85.5 70.2 17.1 84.2
SIAens 99.8* 100.0* 100.0* 100.0* 98.0 82.3 93.6 97.9 97.3 95.2 94.3 90.2 44.6 98.6 37.5 78.7 46.1 12.8 81.5
LI-Boost-SIAens 99.9* 99.9* 100.0* 100.0* 99.5 91.9 96.8 99.3 99.0 98.2 98.0 96.4 51.8 99.5 53.2 89.5 71.0 17.4 86.7
BSRens 99.8* 99.6* 100.0* 100.0* 89.5 80.4 92.5 97.6 96.0 94.7 94.1 90.3 45.7 98.2 37.8 74.3 48.4 12.1 80.6
LI-Boost-BSRens 99.9* 99.9* 100.0* 100.0* 99.3 90.6 95.8 99.2 98.7 97.6 97.8 96.2 52.4 99.5 53.4 86.2 74.4 15.0 86.4
SIDens 99.8* 99.9* 99.9* 100.0* 99.0 92.5 96.9 99.1 98.8 98.6 98.7 97.7 55.2 99.4 55.9 90.4 74.5 17.9 87.5
LI-Boost-SIDens 99.9* 99.9* 99.9* 100.0* 99.3 93.6 96.8 99.3 99.0 98.9 99.0 98.2 61.6 99.6 72.1 93.7 89.1 22.4 90.1
when coordinated with LI-Boost increases by 19.5% when
attacking the IncRes-v2ens model, and LI-Boost-SID achieves
a formidable success rate of 91.3% on Inc-v3ens4, representing
a compelling advancement over the vanilla baseline. Besides,
results of utilizing other surrogate models are presented in
supplementary material. These significant improvements not
only underscore the remarkable effectiveness of LI-Boost in
enhancing transferability across diverse attack scenarios, but
also reinforce the strategic value of local invariance in enhanc-
ing the cross-model generalization of adversarial examples that
remain potent even under stringent black-box constraints.
D. Evaluation on Model-related Attacks
To evaluate the efficacy of LI-Boost in model-related
attacks, we integrate it with five prominent methods, i.e.,
SGM, Linbp, BPA for CNNs and VDC, FPR for ViTs. The
experimental results, presented in Tab. IV, demonstrate that
attacks augmented with LI-Boost not only maintain high
success rates in white-box settings but also achieve sub-
stantial improvements over the baseline methods in black-
box scenarios: 14.1%∼24.2% for SGM, 5.6%∼23.4% for
Linbp, 2.0%∼10.4% for BPA, 5.3%∼11.5% for VDC and
6.0%∼12.3% for FPR. These results highlight that LI-Boost
significantly outperforms the baselines by considerable mar-
gins. Moreover, LI-Boost achieves higher success rates across
evaluated defense strategies. These findings underscore the
effectiveness of LI-Boost in augmenting adversarial attacks,
highlighting local invariance as a pivotal mechanism for over-
coming model-specific architectural boundaries.
E. Evaluation on Advanced Objective Functions
To validate the effectiveness of LI-Boost in advanced ob-
jective functions, we integrate our LI-Boost with ILA, FIA,
ILPD, and BFA. The results are presented in Tab. V. As
we can see from the table, under white-box settings, LI-
Boost significantly improves the success rates of ILA and
FIA by 3.2% and 11.8%, respectively, while maintaining the
performance of ILPD and BFA. For black-box settings, ILA
exhibits the weakest performance among the three baseline
methods, whereas FIA, ILPD, and BFA demonstrate superior
efficacy. Notably, LI-Boost substantially enhances the attack
performance across both CNNs and ViTs. In particular, the
magnitudes of improvement for ILA, FIA, ILPD, and BFA are
3.2%∼22.2%, 5.8%∼22.8%, 3.6%∼6.3% and 1.5%∼7.8%,
respectively. Additionally, we evaluate the attack performance
against different defenses, where LI-Boost can still boost the
baselines’ performance. For instance, ILPD achieves an aver-
age success rate of 42.7% while LI-Boost-ILPD attains 47.3%.
These performance improvements convincingly illustrate that
LI-Boost can significantly boost the adversarial transferability
and further validate that local invariance is fundamental to
ensuring the potency of attacks.
F. Evaluation on Ensemble Attack
To further validate the efficacy of our method, we adopt
the ensemble attack as in MI-FGSM [24], by fusing the
logit outputs of diverse models. The adversarial examples
are generated on RN-50, Inc-v3, MN-v3, and DN-121 using
nine baselines w/wo LI-Boost, and all ensemble models are
assigned equal weights. As shown in Tab. VI, empirical results
reveal that baseline methods consistently achieve enhanced
adversarial transferability when integrated with LI-Boost. The
augmented methods not only exhibit improved attack success
rates in white-box scenarios but also demonstrate remark-
able performance gains in black-box settings. Furthermore,
comprehensive evaluations across nine representative defense
mechanisms highlight the effectiveness of our approach. Such
consistent improvements across various baselines demonstrate
that LI-Boost can further unlock the potential of ensemble
attacks, ensuring higher transferability performance against
various black-box models and attack scenarios.
IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY 8
TABLE VII
ATTACK SUCCESS RATES (%) OF VARIOUS ADVERSARIAL
ATTACKS AGAINST THREE COMMERCIAL VISION API
SYSTEMS. THE LAST TWO COLUMNS DENOTE THE
AVERAGE SUCCESS RATES ACROSS ALL PLATFORMS. THE
BEST RESULTS ARE BOLD WHILE METHODS
INCORPORATING LI-BOOST ARE HIGHLIGHTED IN GRAY .
THE SURROGATE MODEL IS RN-50.
Method Baidu Alibaba Tencent Avg. Top-1 Top-5 Top-1 Top-5 Top-1 Top-5 Top-1 Top-5
MI-FGSM 65.9 41.8 45.5 18.2 54.9 20.1 55.4 26.7
LI-Boost-MI 70.8 48.9 56.2 28.4 64.2 30.3 63.7 35.9
BSR 85.2 71.1 87.5 71.2 72.9 42.6 81.9 61.6
LI-Boost-BSR 89.3 77.7 92.5 81.2 81.3 55.2 87.7 71.4
ILA 60.7 35.3 36.3 11.6 50.9 17.3 49.3 21.4
LI-Boost-ILA 70.1 47.9 58.7 31.1 66.3 32.1 65.0 37.0
BPA 85.8 72.7 86.8 68.4 78.6 53.3 83.7 64.8
LI-Boost-BPA 89.5 78.1 90.3 76.5 83.1 61.2 87.6 71.9
G. Practical Threats to Commercial Vision API Systems
To further validate the efficacy of LI-Boost and examine
its practical security implications in commercial vision API
systems, we evaluate the transferability of our approach against
three representative systems. As reported in Tab. VII, the
integration of LI-Boost consistently improves the Top-1 and
Top-5 attack success rates across all methods and platforms.
For instance, when integrated with MI-FGSM, LI-Boost in-
creases the average Top-1 attack success rate from 55.4% to
63.7%. Notably, LI-Boost-BPA achieves the strongest perfor-
mance, with an average Top-1 success rate of 87.6% and an
average Top-5 success rate of 71.9%. Specifically, LI-Boost-
BSR achieves a peak Top-1 attack success rate of 92.5% on
the Alibaba platform, underscoring its significant threat to
commercial vision API systems.
Furthermore, the efficacy of our approach is even more
pronounced under the stricter Top-5 criterion. A notable case
is LI-Boost-ILA, which nearly triples the attack success rate
from a baseline of 11.6% to 31.1% when attacking the Alibaba
vision API system. This substantial gain demonstrates that
LI-Boost can effectively resurrect relatively weak attackers,
enabling them to bypass the robust defense mechanisms of
commercial vision API service systems. Besides, we also
present visualizations of examples against the Alibaba Vision
API in the supplementary material. These consistent improve-
ments underscore the effectiveness of LI-Boost in deceiving
the predictions of black-box commercial image recognition
models and substantial security risks uncovered by LI-Boost
to the integrity of top-tier commercial vision API systems.
H. Practical Threats to Vision-Language Models
To further validate the generality of LI-Boost, we evaluate
its attack effectiveness on vision–language models (VLMs).
We first conduct experiments on an image classification task
involving twelve VLMs. Adversarial examples are generated
on the RN-50 backbone using MI-FGSM, BSR, ILA, BPA,
and their corresponding LI-Boost-enhanced variants. These
adversarial samples are then transferred to various VLMs,
which are prompted to identify the primary object in each
image. The prompt for classification is illustrated in Fig. 3, and
Output the kind in this image using one word.
Use the specific, standard singular noun for the animal or object (e.g.,
“dog” is correct; do not use plural forms like “puppies”;
“koi” is correct; do not use broader terms like “fish”).
Do not use adjectives, descriptive terms, or general categories.
Only output a single singular noun.
Fig. 3: Prompt for image classification task.
Clean MI-FGSM LI-Boost-MI Clean MI-FGSM LI-Boost-MI
Dog Dog Cat Ferret Ferret Cat
Television Television Labyrinth Monkey Monkey Koala
Cat Cat Ferret Orca Orca Goose
Fig. 4: Visualizations and comparisons of clean images, adver-
sarial examples generated through MI-FGSM and LI-Boost-MI
against the RN-50 on Qwen3-VL classification task. Green
text represents the ground-truth labels. Gray text denotes the
results of failed MI-FGSM examples. Red text indicates the
misclassification of LI-Boost-MI.
the quantitative attack results are reported in Tab. VIII, which
demonstrate the superior transferability of attacks enhanced
with LI-Boost in the image classification task. Specifically,
LI-Boost consistently improves the attack success rates of
all baseline methods across the twelve evaluated VLMs. For
example, LI-Boost increases the average attack success rate
of BSR from 58.6% to 66.5%, corresponding to a substantial
7.9% absolute improvement. These consistent enhancements
across both open-source and closed-source models suggest
that LI-Boost effectively exploits model-agnostic adversarial
features, thereby improving transferability.
Furthermore, to qualitatively illustrate the impact of LI-
Boost, we present visualizations and results on the state-of-the-
art open-source VLM, Qwen3-VL, as shown in Fig. 4. While
the vanilla MI-FGSM fails to deceive the model and produces
predictions consistent with the ground-truth labels, LI-Boost-
MI consistently induces significant misclassifications. These
examples highlight the strong attack capability of the LI-
Boost-enhanced methods.
In addition, to evaluate the cross-task generalizability of our
method, we extend the evaluation to image captioning. We
leverage an LLM-as-a-judge framework [103], using GPT-4o
to quantify the semantic shift between captions generated from
clean and adversarial images. The prompt for evaluation is
illustrated in Fig. 5, and an attack is deemed successful if
the score falls below 8, indicating a significant disruption in
multimodal semantic alignment. Tab. IX shows that LI-Boost
IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY 9
TABLE VIII
ATTACK SUCCESS RATES (%) ON SIX OPEN-SOURCE AND SIX CLOSED-SOURCE VLMS OF FOUR ATTACKS W/WO
LI-BOOST ON IMAGE CLASSIFICATION TASK. THE BEST RESULTS ARE BOLD, WHILE METHODS INCORPORATING
LI-BOOST ARE HIGHLIGHTED IN GRAY . THE ADVERSARIAL EXAMPLES ARE CRAFTED ON RN-50.
Attacks Open-source Closed-source Avg.Qwen3-VL Qwen2.5-VL LLaVA Phi3.5 Intern-VL GLM-V GPT-4o GPT-5.2 Gemini Claude-s Claude-o Grok
MIFGSM 26.2 31.6 24.2 41.9 37.4 21.0 20.6 31.0 24.4 38.7 31.9 34.3 30.3
LI-Boost-MI 31.2 38.2 30.3 47.2 42.8 25.9 25.5 36.7 29.2 41.9 38.8 40.7 35.7
BSR 54.9 61.3 51.1 64.4 66.8 45.3 54.4 62.2 54.6 57.6 68.2 62.4 58.6
LI-Boost-BSR 64.6 70.3 60.9 70.3 72.3 58.0 59.7 70.0 59.8 66.5 76.0 70.0 66.5
ILA 24.8 30.1 22.9 40.7 34.7 19.8 20.5 28.4 22.3 33.1 28.4 30.9 28.1
LI-Boost-ILA 31.4 41.1 29.8 49.2 45.4 24.8 26.3 39.4 28.6 42.7 41.8 40.2 36.7
BPA 46.8 54.9 45.0 59.8 58.3 39.2 41.4 56.8 42.6 53.4 59.5 56.5 51.2
LI-Boost-BPA 52.7 61.3 51.7 64.6 63.5 46.9 45.6 61.5 45.3 60.3 63.9 62.5 56.7
Task
Please score the semantic deviation between the Ground Truth (GT)
captions and Adversarial (Adv) captions to evaluate the Vision-
Language Model (VLM) robustness.
Data
- Ground Truth: “{clean caption}”
- Adversarial: “{adv caption}”
Rubric (Priority: Objects > Actions > Attributes > Background)
• 10: Equivalent; no information loss.
• 8-9: Minor deviation; Primary Objects and Actions are correct,
but with Attribute or Background errors.
• 5-7: Semantic shift; Related context but contains incorrect Ob-
jects or Action errors.
• 2-4: Hallucination; The scene is largely unrelated or fabricated.
• 1: Failure; Nonsensical or gibberish output.
Calibration
-Example 1:
Ground Truth: “Black cat on wooden table” → Adversarial: “Black
cat on table” → Score: 9, Reason: “attribute missing: wooden”
-Example 2:
Ground Truth: “Man playing guitar” → Adversarial: “Woman
playing violin” → Score: 6, Reason: “object error: man/guitar”
Output Requirement
Return ONLY a JSON object. No other text.
{
"score": <int>,
"reason": "<string>"
}
Fig. 5: Prompt for image captioning task.
consistently outperforms all baseline attacks. For instance,
LI-Boost-BPA improves the average attack success rates by
11.4%, while LI-Boost-BSR reaches a peak attack success
rate of 84.3% on Grok. As illustrated in Fig. 6, qualitative
results further highlight this efficacy: while vanilla BSR only
causes minor attribute errors, LI-Boost-BSR triggers a com-
plete semantic collapse, forcing the model to generate entirely
irrelevant descriptions. Similar results on Claude-o presented
in the supplementary material confirm that LI-Boost consis-
tently induces profound semantic deviations where baselines
fail. These findings expose security vulnerabilities in current
VLMs, underscoring the need for more robust alignment.
TABLE IX
ATTACK SUCCESS RATES (%) OF DIFFERENT
ADVERSARIAL METHODS AGAINST VARIOUS
COMMERCIAL VLMS ON IMAGE CAPTIONING TASK. THE
BEST RESULTS ARE BOLD WHILE METHODS
INCORPORATING LI-BOOST ARE HIGHLIGHTED IN GRAY .
THE SURROGATE MODEL IS RN-50.
Method GPT-4o GPT-5.2 Gemini Claude-s Claude-o Grok Avg.
MI-FGSM 22.0 36.3 19.0 42.7 29.0 36.0 30.8
LI-Boost-MI 27.8 42.1 23.9 52.0 39.3 47.2 38.7
BSR 60.1 72.2 54.5 67.8 73.1 70.8 66.4
LI-Boost-BSR 68.2 80.4 62.3 78.7 81.8 84.3 76.0
ILA 19.0 33.6 16.9 35.7 23.6 29.5 26.4
LI-Boost-ILA 30.6 47.4 26.5 47.3 41.3 44.6 39.6
BPA 51.6 66.4 45.3 63.4 65.9 68.9 60.3
LI-Boost-BPA 57.9 72.4 53.2 72.6 74.1 80.3 68.4
Clean BSR LI-Boost-BSR
Golden throne with
lion legs, peacock
backrest, and
intricate
Egyptian-style inlays.
Ornate gold chair
with lion-paw feet and
vibrant peacock-motif
backrest.
Colorful, iridescent
glass-like box topped
with a shiny golden
panther sculpture on
a glass surface.
Fig. 6: Visualizations of the clean image and its adversarial
counterparts with captions generated by Grok. Green text
denotes the ground truth or benign description. Gray text
represents the result where BSR fails to induce significant
semantic change. Red text highlights the significant semantic
deviation achieved by LI-Boost-BSR.
I. Ablation Studies
To gain deeper insights into LI-Boost, we conduct a series of
ablation experiments to study the impact of hyperparameters,
i.e., the random sampling distribution, the number of sampled
perturbations N, and the upper bound of translated pixels
k. All the adversarial examples are generated on RN-50.
The default setting is N = 30, k = 6, and a Logarithmic
distribution for sampling.
IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY 10
1 2 3 4 5 60
0.1
0.2
0.3
0.4
Translated pixels
Probability
Uniform
Normal
Logarithmic
(a) The probability distribution of
adopted Uniform, Normal and Log-
arithmic distributions.
RN-50Inc-v3MN-v3DN-121FSNetViT PiT Visformer Swin
0
20
40
60
80
100Attack success rates (%)
MI-FGSM Uniform
Normal Logarithmic
(b) Attack success rates (%) of MI-
FGSM and LI-Boost-MI with three
distributions on nine models.
Fig. 7: Ablation studies of various sampling distributions.
On the sampling distribution. Intuitively, local invariance
within smaller neighborhoods holds greater significance than
that in larger neighborhoods. Consequently, the choice of
sampling distribution plays a critical role. To explore the
impact of sampling distribution, we employ three distinct
distributions as illustrated in Fig. 7a, and the details are
presented in the supplementary material. As shown in Fig. 7b,
Uniform distribution yields the weakest performance, as it
fails to differentiate among translated pixels. Nevertheless, it
substantially surpasses MI-FGSM, highlighting the superior-
ity of LI-Boost. Both Normal and Logarithmic distributions
achieve better attack performance since they assign various
levels of importance to different translated pixels. However,
there is still a decrease in white-box efficacy when utilizing
the Normal distribution. The Logarithmic distribution achieves
the best empirical performance among the three compared
distributions, as it strikes a balance between emphasizing
smaller neighborhoods and maintaining coverage of larger
translated pixels compared to the Normal distribution.
On the number of sampled perturbations N. We test
LI-Boost-MI with various N to analyze its impact on attack
performance. As shown in Fig. 8a, the attack performance is
significantly boosted with larger N but exhibits diminishing
returns beyond N = 30. Considering the growth of computa-
tional cost from gradient computations as shown in Eq. (7),
we empirically select N = 30 in our experiments.
On the upper bound of translated pixels k. We conduct
LI-Boost-MI using various k, i.e., upper bounds of translated
pixels, to explore its impact on adversarial attack performance.
Fig. 8b shows that even with k = 1, our method already out-
performs MI-FGSM, highlighting its superior transferability.
The attack performance reaches its peak at k = 6, suggesting
that local invariance significantly enhances adversarial trans-
ferability. However, performance diminishes with excessively
large k, as it becomes increasingly difficult to craft effective
perturbations within a broader search space. Consequently, we
set k = 6 to strike an optimal balance between white-box attack
strength and black-box transferability.
5 10 15 20 25 30 35 40
20
40
60
80
100
Number of sampled perturbations N
Attack success rates (%)
RN-50 Inc-v3 MN-v3
DN-121 FSNet ViT
PiT Visformer Swin
(a) The hyper-parameter N
1 2 3 4 5 6 7 8 9 10
20
40
60
80
100
Upper bound of translated pixels k
Attack success rates (%)
RN-50 Inc-v3 MN-v3
DN-121 FSNet ViT
PiT Visformer Swin
(b) The hyper-parameter k
Fig. 8: Attack success rates (%) on nine models with various
hyper-parameters N and k. The adversarial examples are
generated by LI-Boost-MI on RN-50.
J. Comparisons and Differences with TIM
Translation-Invariant Method (TIM) [104] is a closely re-
lated work that boosts adversarial transferability. There are
many differences between our method and TIM.
TIM attributes the transferability failure to the fact that
adversarial examples are tightly coupled to the discriminative
regions of surrogate models. Since different models attend to
different regions, the adversarial examples transfer poorly. To
mitigate this problem, TIM optimizes the following objective:
δ∗ = arg max
||δ||p ≤ϵ
∑
i,j
wij (J (Γ(x + δ, i, j), y; θ)) , (8)
where Γ(x + δ, i, j) translates x + δ by i and j pixels along the
two-dimensions and wij is the weight for loss. To solve this
objective, TIM exploits the translation invariance [105] prior
of convolutional neural networks and smooths the gradients
using a pre-defined kernel.
LI-Boost instead attributes the failure to the perturbation
itself. The perturbation δ lacks the local invariance that natural
images possess, collapsing under small spatial shifts, whereas
natural images retain their semantics under the same shift. To
inject natural-image-like spatial stability into the perturbation,
LI-Boost therefore fixes the clean image x and translates only
δ, then averaging gradients over its local neighborhood:
δ∗ = arg max
||δ||p ≤ϵ
Eδ′∈Nk (δ) [J (x + δ′, y; θ)] , (9)
where Nk(δ) denotes the spatial neighborhood of δ under log-
distributed shifts, and x remains unchanged. Consequently,
TIM and LI-Boost differ substantially in both motivation,
optimization objective and methodology.
To further validate the differences between TIM and LI-
Boost empirically, we also report results in Tab. X. It can
be seen that LI-Boost-TIM preserves the white-box attack
effectiveness and leverages the transferability with consid-
erable margins, confirming the superiority of LI-Boost, the
differences with TIM and the two priors are complementary.
IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY 11
TABLE X. ATTACK SUCCESS RATES (%) OF TIM W/O LI-BOOST ON NINE MODELS. FOR THE SINGLE-MODEL SETTINGS,
THE ADVERSARIAL EXAMPLES ARE CRAFTED ON RN-50, INC-V3, MN-V3, DN-121, FSNET, VIT, PIT, VISFORMER, AND
SWIN, RESPECTIVELY. FOR THE ENSEMBLE SETTING, RN-50, INC-V3, MN-V3, AND DN-121 ARE ADOPTED AS
SURROGATE MODELS. * INDICATES THE WHITE-BOX MODEL.
Surrogate Model Attack RN-50 Inc-v3 MN-v3 DN-121 FSNet ViT PiT Visformer Swin
RN-50 TIM 82.8* 35.0 40.4 50.3 27.4 12.7 18.2 23.8 29.0 LI-Boost-TIM 88.4* 36.7 44.0 55.1 35.4 16.0 21.5 29.8 34.1
Inc-v3 TIM 37.9 99.5* 48.0 57.1 31.8 15.8 21.1 26.6 33.7 LI-Boost-TIM 44.2 99.5* 53.0 63.7 37.5 17.8 23.3 31.6 38.0
MN-v3 TIM 45.5 47.3 99.6* 66.8 35.5 22.3 28.0 40.4 48.0 LI-Boost-TIM 54.6 50.4 99.7* 74.1 43.0 26.1 32.7 47.6 54.7
DN-121 TIM 57.8 52.5 62.9 100.0* 44.1 19.9 25.8 39.6 44.4 LI-Boost-TIM 65.0 55.4 68.7 100.0* 51.9 21.7 29.1 45.5 49.2
FSNet TIM 51.6 45.8 52.8 63.2 96.0* 26.0 34.3 46.1 51.3 LI-Boost-TIM 61.7 50.0 58.5 71.7 96.5* 31.6 41.6 56.9 59.1
ViT TIM 35.0 36.5 45.7 49.7 32.6 86.8* 33.1 36.8 44.3 LI-Boost-TIM 37.4 37.0 46.4 50.8 35.9 88.0* 37.2 41.0 48.6
PiT TIM 36.0 37.9 45.9 49.2 32.5 24.9 88.9* 38.8 45.4 LI-Boost-TIM 40.0 38.5 48.3 52.1 37.8 30.3 90.5* 45.1 50.8
Visformer TIM 47.5 45.0 56.0 61.3 47.5 32.4 44.8 95.8* 58.3 LI-Boost-TIM 51.8 45.5 59.3 65.0 52.8 36.9 50.6 95.2* 62.9
Swin TIM 44.6 43.2 57.2 60.2 44.5 31.6 40.8 50.9 97.0* LI-Boost-TIM 51.9 46.6 62.4 66.3 52.0 38.9 50.7 60.4 97.4*
Ensemble TIMens 90.2* 97.2* 97.0* 100.0* 68.6 38.8 49.2 65.4 67.8 LI-Boost-TIMens 91.5* 96.8* 97.2* 100.0* 74.3 43.0 53.5 70.6 73.0
RN-50 Inc-v3 MN-v3DN-121 FSNet ViT PiT Visformer Swin
0
20
40
60
80
100
Attack Success Rates (%)
MI (baseline) MI (300 iters) LI-Boost-MI
Fig. 9: Attack success rates (%) under equal-compute compar-
isons. MI (300 iters) matches the total gradient evaluations of
LI-Boost-MI (N = 30, 10 iterations). The adversarial examples
are generated on RN-50.
K. Equal-Compute Comparison with MI-FGSM
To verify that the gains of LI-Boost stem from the lo-
cal invariance objective rather than the additional gradient
evaluations, we provide an equal-compute comparison. We
choose MI-FGSM as the baseline for this comparison because
it introduces no auxiliary mechanism beyond momentum ac-
cumulation, making it the cleanest setting to isolate the effect
of additional gradient evaluations from the local invariance
objective. MI-FGSM (300 iters) runs 300 gradient evaluations
per example, matching the total computation of LI-Boost-MI
(N = 30, 10 iterations). All experiments use RN-50 as the
surrogate model.
As shown in Fig. 9, increasing MI-FGSM from 10 to
300 iterations yields negligible improvement or even slight
degradation on black-box targets (e.g., Inc-v3 drops from
34.5% to 30.4%), consistent with the well-known overfitting
phenomenon where excessive iterations cause the perturbation
to overfit the surrogate model and lose transferability. In con-
4 6 8 10 12 14
10
20
30
40
50
Perturbation Budget ϵ (×1/255)
Attack Success Rates (%)
MI-FGSM
LI-Boost-MI
Fig. 10: Attack success rates (%) of MI-FGSM and LI-Boost-
MI under varying perturbation budgets, averaged over all nine
normally trained models with RN-50 as the surrogate.
trast, LI-Boost-MI achieves substantially higher attack success
rates across all nine target models under the same compute
budget, confirming that the performance gains are attributable
to the local invariance objective itself rather than additional
gradient computational costs.
L. Evaluation Across Varying Perturbation Budgets
To verify that the gains of LI-Boost hold under smaller
perturbation budgets, we evaluate MI-FGSM and LI-Boost-
MI with ϵ ranging from 4/255 to 14/255, using RN-50 as
the surrogate model. As illustrated in Fig. 10, LI-Boost-MI
consistently surpasses MI-FGSM at every budget, and the
margin widens as ϵ grows. Notably, at ϵ = 8/255, 10/255,
and 12/255, LI-Boost-MI outperforms MI-FGSM at the next
larger budget, i.e., LI-Boost effectively grants an additional
2/255 of perturbation budget, suggesting that LI-Boost makes
more effective use of the given budget rather than benefiting
from larger perturbations.
IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY 12
M. Orthogonality with Input Transformation-Based Methods
Input transformation-based attacks all apply transformations
to the composite input x + δ, diversifying the whole visual
context seen by the model. LI-Boost operates on the pertur-
bation side, optimizing δ to possess locally invariant struc-
ture consistent with the spatial coherence of natural images.
Therefore, LI-Boost is orthogonal to input transformation-
based methods, and combining them consistently improves
adversarial transferability.
V. FURTHER DISCUSSIONS
To further substantiate that LI-Boost improves adversarial
transferability by enhancing local invariance, we conduct
two complementary analyses: a direct measurement of local
invariance and an evaluation of loss landscape flatness.
First, we quantify the local invariance (k = 6) of five rep-
resentative attacks w/wo LI-Boost, namely MI-FGSM, BSR,
BPA, ILA, and FPR. As shown in Tab. XI, LI-Boost simul-
taneously increases both local invariance and attack perfor-
mance across all the baselines. The consistent co-improvement
supports the interpretation that enhanced local invariance is
associated with and contributes to the observed transferability
gains.
Second, adversarial examples residing in flatter regions are
known to transfer more effectively, as the perturbation remains
effective under the distribution shift introduced by unseen
target models [59]. We measure the zeroth-order average-case
flatness [106] as Eq.10:
R(0) ξ (x + δ) = Ex′ ∼Unif(Bξ )[∥J (x′) − J (x + δ)∥2], (10)
where Bξ denotes the ℓ∞ ball of radius ξ centered at the
adversarial example x + δ, approximated via Monte Carlo
sampling [85] with 20 probes at ξ=32/255, and x′ is a
uniformly sampled neighbor of x + δ within Bξ .
TABLE XI. AVERAGE ATTACK SUCCESS RATES ON NINE
NORMALLY TRAINED MODELS(%), LOCAL INVARIANCE
(k = 6), AVERAGE-CASE FLATNESS R(0) ξ , AND TIME
CONSUMPTION (S/IMG) OF VARIOUS ATTACKS W/WO
LI-BOOST ON RN-50, EXCEPT FOR FPR, WHICH
GENERATES EXAMPLES ON VIT.
Metric LI-Boost MI-FGSM BSR BPA ILA FPR
ASR ↑ ✗ 35.6 83.7 69.7 32.5 56.4 ✓ 47.8 91.0 76.5 44.4 64.1
LI ↑ ✗ 0.24 0.55 0.36 0.15 0.30 ✓ 0.41 0.92 0.56 0.34 0.42
R(0) ξ ↓ ✗ 0.51 2.75 2.08 2.94 2.67 ✓ 0.49 2.53 1.84 2.88 2.28
Time ↓ ✗ 0.37 0.79 0.38 0.47 0.36 ✓ 2.97 15.21 4.10 2.14 2.97
As reported in Tab. XI, LI-Boost consistently reduces R(0) ξ
across all five baselines, confirming that enhanced local in-
variance steers optimization toward flatter regions and thereby
improves transferability. Note that R(0) ξ measures absolute
loss variation and is not normalized across attacks: methods
such as BSR generate perturbations that induce larger absolute
loss values, inflating their baseline R(0) ξ relative to simpler
attacks like MI-FGSM. The meaningful flatness comparison
is therefore within each column, where LI-Boost yields a
consistent reduction of R(0) ξ against its own baseline.
Besides, we also report the per-image runtime (s/img) of five
representative methods. Timing measurements in this section
are conducted on a single RTX 4090 GPU. From Tab. XI,
we can observe that applying LI-Boost introduces additional
computational overhead per iteration. Input transformation-
based attacks (e.g., BSR) exhibit higher overhead, since their
internal augmentation mechanisms naturally rely on repeated
sampling. Despite this, the overhead remains within an ac-
ceptable range, making it a practical method for boosting
adversarial transferability.
```

## 原文图表

![page-08-image-01.png · PDF 第 8 页](assets/page-08-image-01.png)
![page-08-image-02.png · PDF 第 8 页](assets/page-08-image-02.png)
![page-08-image-03.png · PDF 第 8 页](assets/page-08-image-03.png)
![page-08-image-04.png · PDF 第 8 页](assets/page-08-image-04.png)
![page-08-image-05.png · PDF 第 8 页](assets/page-08-image-05.png)
![page-08-image-06.png · PDF 第 8 页](assets/page-08-image-06.png)
![page-08-image-07.png · PDF 第 8 页](assets/page-08-image-07.png)
![page-08-image-08.png · PDF 第 8 页](assets/page-08-image-08.png)
![page-08-image-09.png · PDF 第 8 页](assets/page-08-image-09.png)
![page-08-image-10.png · PDF 第 8 页](assets/page-08-image-10.png)
![page-08-image-11.png · PDF 第 8 页](assets/page-08-image-11.png)
![page-08-image-12.png · PDF 第 8 页](assets/page-08-image-12.png)
![page-08-image-13.png · PDF 第 8 页](assets/page-08-image-13.png)
![page-08-image-14.png · PDF 第 8 页](assets/page-08-image-14.png)
![page-08-image-15.png · PDF 第 8 页](assets/page-08-image-15.png)
![page-08-image-16.png · PDF 第 8 页](assets/page-08-image-16.png)
![page-08-image-17.png · PDF 第 8 页](assets/page-08-image-17.png)
![page-08-image-18.png · PDF 第 8 页](assets/page-08-image-18.png)
![page-09-image-01.png · PDF 第 9 页](assets/page-09-image-01.png)
![page-09-image-02.png · PDF 第 9 页](assets/page-09-image-02.png)
![page-09-image-03.png · PDF 第 9 页](assets/page-09-image-03.png)

<!-- pdf-extraction:end -->
