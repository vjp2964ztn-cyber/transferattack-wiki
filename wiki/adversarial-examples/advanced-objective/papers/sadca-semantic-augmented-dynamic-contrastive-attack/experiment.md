---
type: Advanced objective
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Towards Highly Transferable Vision-Language Attack via Semantic-Augmented Dynamic Contrastive
  Interaction
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2603.04839
  title: Towards Highly Transferable Vision-Language Attack via Semantic-Augmented Dynamic Contrastive
    Interaction
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
4. Experiments
4.1. Experimental Setting
Dataset and VLP models. To evaluate the effectiveness
of the proposed method, we select two widely used mul-
timodal datasets, Flickr30K [20] and MSCOCO [15], to
conduct experiments on the image-text retrieval task. In
the cross-task transferability experiments, we use the Re-
fCOCO+ [38] dataset for the visual grounding task and the
MSCOCO dataset for the image captioning task. Follow-
ing [18], we employ two popular types of VLP models:
fusion-based VLP and alignment-based VLP. For fusion-
based VLP models, we consider ALBEF [10] and TCL [37].
For alignment-based VLP models, we select CLIPViT and
CLIPCNN [22] for evaluation.
Adversarial attack settings. Following [18], we adopt
BERT-Attack [12], setting the text perturbation budget ϵt =
1 and using a vocabulary W containing 10 candidate words
for the text adversarial attack. For the image adversarial at-
tack, we adopt the l∞ norm constraint with a perturbation
budget of ϵv = 8/255. We compare the proposed SADCA
with several SOTA methods, including PGD [19], Bert-
Attack [12], Co-Attack [40], SGA [18], DRA [2], and SA-
AET [7]. For the original versions of these methods, we fol-
low their default settings, configuring the image adversarial
attack with an iteration number J = 10. Furthermore, we
construct enhanced variants of SGA and SA-AET by com-
bining them with the input transformation method SIA [30],
resulting in SGA(LI)+SIA and SA-AET(LI)+SIA. These
enhanced versions use a larger number of iterations J = 50
to match the iteration budget of SADCA. For the proposed
SADCA, we set the step size α = 2/255, momentum factor
µ = 1.0, dynamic interaction iterations I = 5, image attack
iterations J = 10, the number of negative samples K = 20,
the weighting factor for negative samples λ = 0.2, and
semantic-augmentation number S = 10. All experiments
are conducted on a single NVIDIA RTX 3090 GPU.
Evaluation metrics. For image-text retrieval task , we use
Attack Success Rate (ASR) at Rank-1 (R@1) as the evalu-
ation metric for adversarial transferability. ASR represents
the proportion of successfully attacked samples among all
generated adversarial examples. A higher ASR indicates a
more effective attack with greater transferability. For visual
grounding and image captioning tasks, we compare the per-
formance of target models before and after attacks.
4.2. Experimental Results
Cross-model adversarial transferability. We evaluate
cross-model transferability on the ITR task using four
representative VLP models: ALBEF, TCL, CLIPViT, and
CLIPCNN. Each model serves as the source model to gener-
ate adversarial examples, which are then transferred to the
other three models. As shown in Table 5, SADCA achieves
the highest average ASR in both TR and IR tasks, demon-
strating strong generalization across architectures and train-
ing paradigms. For instance, when transferring from AL-
BEF to CLIPCNN, SADCA surpasses SA-AET(LI)+SIA by
9.19% (TR) and 5.7% (IR). Similarly, from CLIPCNN to
CLIPViT, it outperforms the second-best method by 7.61%
and 4.89%, respectively. This indicates that the dynamic
contrastive interaction and semantic augmentation mech-
anisms effectively promote semantic divergence, enabling
adversarial examples to explore a wider range of attack di-
rections within the semantic space. Additional results on the
Table 1. A comparison of SADCA with SOTA methods on the image-text retrieval (ITR) task using the Flickr30K dataset. The ”Source”
column indicates the VLP model used to generate the multimodal adversarial examples. For both image retrieval (IR) and text retrieval
(TR), we report the ASR (%) at Rank-1 (R@1). The ”Average” represents the average ASR on the black-box VLP models.
Source Attack ALBEF TCL CLIPViT CLIPCNN Average TR R@1 IR R@1 TR R@1 IR R@1 TR R@1 IR R@1 TR R@1 IR R@1 TR R@1 IR R@1
ALBEF
PGD 93.74 94.43 24.03 27.90 10.67 15.82 14.05 19.11 16.25 20.94
BERT-Attack 11.57 27.46 12.64 28.07 29.33 43.17 32.69 46.11 24.89 39.12
Co-Attack 97.08 98.36 39.52 51.24 29.82 38.92 31.29 41.99 33.54 44.72
SGA 99.90 99.93 87.88 88.05 36.69 46.78 39.59 49.78 54.72 61.54
SGA(LI)+SIA 100 100 99.37 99.02 49.82 56.19 54.79 60.99 67.99 72.07
DRA 99.90 99.93 91.57 91.36 46.26 56.80 49.55 59.01 62.46 69.06
SA-AET 99.90 99.98 96.42 96.02 55.58 63.89 57.22 65.59 69.74 75.17
SA-AET(LI)+SIA 100 100 99.58 99.38 75.71 78.58 76.25 80.41 83.85 86.12
SADCA (ours) 100 100 98.52 97.83 81.10 82.83 85.44 86.11 88.35 88.92
TCL
PGD 35.77 41.67 99.37 99.33 10.18 16.30 14.81 21.10 20.25 26.36
BERT-Attack 11.89 26.82 14.54 29.17 29.69 43.36 33.46 46.07 25.01 38.75
Co-Attack 49.84 60.36 91.68 93.65 32.64 42.69 32.06 47.82 38.18 50.29
SGA 92.40 92.77 100 100 36.81 46.97 41.89 51.53 57.70 63.76
SGA(LI)+SIA 99.90 99.70 100 100 52.87 59.12 62.45 65.49 71.74 74.77
DRA 95.20 95.58 100 100 47.24 57.28 52.23 62.23 64.89 71.70
SA-AET 98.85 98.50 100 100 56.20 63.47 59.77 67.86 71.61 76.61
SA-AET(LI)+SIA 99.95 99.93 100 100 77.04 81.48 80.20 84.05 85.73 88.49
SADCA (ours) 99.58 99.56 100 100 78.28 83.18 86.46 88.71 88.11 90.48
CLIPViT
PGD 3.13 6.48 4.43 8.83 69.33 84.79 13.03 17.43 6.86 10.91
BERT-Attack 9.59 22.64 11.80 25.07 28.34 39.00 30.40 37.43 17.26 28.38
Co-Attack 8.55 20.18 10.01 21.29 78.53 87.50 29.50 38.49 16.02 26.65
SGA 22.42 34.59 25.08 36.45 100 100 53.26 61.10 33.59 44.05
SGA(LI)+SIA 54.33 60.20 57.43 62.60 100 100 89.02 89.24 66.93 70.68
DRA 27.84 42.84 27.82 44.60 100 100 64.88 69.50 40.18 52.31
SA-AET 36.60 50.44 39.20 51.10 100 100 71.01 74.10 48.94 58.55
SA-AET(LI)+SIA 79.04 82.74 79.35 82.57 100 99.97 94.76 95.23 84.38 86.85
SADCA (ours) 87.07 89.20 87.04 87.98 100 100 97.90 97.46 90.68 91.55
CLIPCNN
PGD 2.29 6.15 4.53 8.88 5.40 12.08 89.78 93.04 4.07 9.04
BERT-Attack 9.86 23.27 12.33 25.48 27.12 37.44 30.40 40.10 16.44 28.73
Co-Attack 10.53 23.62 12.54 26.05 27.24 40.62 95.91 96.50 16.77 30.10
SGA 15.64 28.06 18.02 33.07 39.92 51.45 99.87 99.90 24.53 37.53
SGA(LI)+SIA 20.96 32.72 22.55 37.21 47.24 56.70 100 100 30.25 42.21
DRA 19.50 34.59 21.60 37.88 48.47 59.12 99.87 99.90 29.86 43.86
SA-AET 23.98 38.28 27.29 41.81 54.11 64.21 100 99.97 35.13 48.10
SA-AET(LI)+SIA 38.69 51.80 44.89 56.33 69.57 74.68 100 100 51.05 60.94
SADCA (ours) 49.43 60.55 55.53 63.19 77.18 79.57 100 100 60.71 67.77
MSCOCO dataset are provided in the supplementary mate-
rial.
Cross-task adversarial transferability. In addition to
evaluating the transferability of multimodal adversarial
examples across different VLP models, we also con-
duct experiments to assess the effectiveness of the pro-
posed SADCA in transferring across different vision-and-
language (V+L) tasks. Specifically, we generate adversarial
examples from the ITR task and evaluate their impact on
the VG and IC tasks. For IC task, we use the ALBEF model
pretrained on the ITR task to generate adversarial images.
These adversarial images are then fed into the BLIP [11]
model to produce image captions. For VG task, we ap-
ply the ALBEF model pretrained on the ITR task to gen-
erate adversarial images. Meanwhile, we employ the same
model pretrained on VG task to localize the image regions.
As shown in the results of Table 2, the multimodal adver-
sarial examples exhibit strong cross-task adversarial trans-
ferability, successfully affecting performance on both the
VG and IC tasks. Compared to other SOTA methods, the
adversarial examples generated by SADCA lead to signifi-
cantly larger performance drops in VG and IC metrics. This
Table 2. Cross-task transferability. We use ALBEF model to generate multimodal adversarial examples and apply them to attack the Visual
Grounding (VG) task on the RefCOCO+ dataset and the Image Captioning (IC) task on the MSCOCO dataset. The ”Clean” denotes the
performance of each task without any attack, where lower values indicate better effectiveness of the adversarial attack in both tasks.
Attack ITR → VG ITR → IC Val ↓ TestA ↓ TestB ↓ B@4 ↓ METEOR ↓ ROUGE-L ↓ CIDEr ↓ SPICE ↓
Clean 58.46 65.89 46.25 39.7 31.0 60.0 133.3 23.8
SGA 50.56 57.42 40.66 28.0 24.6 51.2 91.4 17.7
DRA 49.70 56.32 40.54 27.2 24.2 50.7 88.3 17.2
SA-AET 47.44 53.27 38.58 21.0 20.5 45.2 65.7 13.6
SADCA (ours) 46.78 52.41 37.10 17.4 17.9 42.2 50.3 10.7
Table 3. Adversarial transferability on LVLMs. We use ALBEF model to generate multimodal adversarial examples and apply them to
attack the LVLMs on the Flickr30K dataset.
Attack LLaVA-1.5-7B Qwen3-VL-8B InternVL3-8B Qwen2.5-VL-7B GPT-5 GPT-4o-mini Gemini-2.0 Claude-4.5
Clean 3.46 14.4 4.72 11.04 23.88 15.00 6.96 21.80
SGA 17.60 47.00 17.60 36.00 50.65 40.96 30.12 63.32
SGA(LI)+SIA 27.30 62.76 27.30 45.92 52.17 46.54 27.92 64.18
SA-AET 14.30 60.16 25.72 48.20 60.26 50.86 38.50 72.28
SA-AET(LI)+SIA 35.20 80.14 46.68 67.50 68.08 62.48 41.56 75.12
SADCA (ours) 40.34 86.34 69.06 82.82 78.61 79.12 52.06 79.02
Adversarial image
Generated
caption a room with a bed
and a desk
a woman in black
tights bending
down to pick up a
red fire hydrant
Three zebras are
standing in an open
field.
A cup of coffee on
a plate with a
spoon.
Adversarial
visualizationCaption
(a) Image Captioning Task
(b) Visual Grounding Task
A kid dressed in
black is on his
skateboard on a
skateboard ramp.
a man sitting on
top of a tree stump
Figure 2. Visualization on Image Captioning and Visual Ground-
ing Tasks.
demonstrates the superior effectiveness of SADCA in cross-
task adversarial transferability, consistently outperforming
all other methods. Figure 2 illustrates the results of image
captioning and visual grounding on adversarial images gen-
erated by SADCA. As shown, both the generated captions
and the localized regions deviate significantly from the ex-
pected outputs, indicating the effectiveness of SADCA.
Adversarial transferability on LVLMs. With the increas-
ing scale of data and model parameters, Large Vision-
Language Models (LVLMs) have become increasingly pop-
ular. Therefore, we evaluate the performance of SADCA
on a range of LVLMs, including open-source models such
as LLaVA [16], Qwen3-VL [36], InternVL3 [44], and
Qwen2.5-VL [1], as well as closed-source models including
GPT-5, GPT-4o-mini, Gemini-2.0, and Claude-4.5. Consid-
ering the differences between traditional VLP models and
LVLM tasks, we redesign the experimental setup. Specif-
ically, we employ a binary decision template (“Does the
picture depict that ‘...’? Only answer Yes or No.”) to con-
struct adversarial text prompts, which are combined with
adversarial images as model inputs. The LVLMs are then
prompted to make binary predictions under adversarial con-
ditions. As shown in Table 3, SADCA consistently achieves
the highest ASR across all models, revealing strong adver-
sarial transferability. Both open-source and closed-source
LVLMs exhibit poor robustness when confronted with mul-
timodal adversarial examples. This observation highlights
the importance of ensuring robustness against adversarial
threats, which is as crucial as improving accuracy and over-
all performance in the development of LVLMs.
4.3. Parameter Analysis
We conduct parameter experiments on the hyperparameters
of SADCA, including the number of dynamic interaction
iteration I, the number of semantic augmentations S, the
number of negative samples K, and the weighting factor
       
 
' \QDP LFLQWHUDFWLRQI



$65


75
,5
         
6HP DQWLFDXJP HQWDWLRQQXP EHUS



$65


75
,5
        
 
: HLJKWLQJIDFWRU


$65


75
,5
       
 
1 XP EHURIQHJDWLYHVDP SOHVK


$65


75
,5
Figure 3. The ASR (%) with different parameters, including the
dynamic interaction number I, the number of semantic augmenta-
tions S, the negative samples number K, and the weighting fac-
tor λ. The adversarial examples are generated on the Flickr30K
dataset using CLIPCNN as the source model and are evaluated on
other black-box models.
Table 4. Ablation study for negative sample selection strategy. The
adversarial examples are generated by CLIPCNN.
ALBEF TCL CLIPViT
TR R@1 IR R@1 TR R@1 IR R@1 TR R@1 IR R@1
Strategy (1) 44.00 56.13 49.43 59.33 74.11 77.51
Strategy (2) 41.81 54.58 47.84 58.17 73.13 76.80
Strategy (3) 44.53 58.40 50.16 60.38 75.58 79.22
Strategy (4) 45.15 57.48 51.42 60.43 75.71 79.06
λ for negative guidance. As shown in Figure 3, increasing
the number of dynamic interaction leads to a more thorough
disruption of cross-modal interactions, resulting in stronger
attack performance, though the effect tends to plateau at
higher values. A larger S improves transferability by en-
riching semantic diversity, with S = 10 offering a good
trade-off between performance and efficiency. Regarding
the weighting factor λ, since negative samples primarily
serve as a repulsive force in guiding the adversarial direc-
tion, smaller values of λ tend to yield better performance.
For K, a moderate value (e.g., K = 20) balances effective
guidance and noise suppression.
4.4. Ablation Study
Impact of negative sample selection strategy. We explore
several strategies for selecting negative samples: (1) select-
ing the K samples with the highest feature similarity to the
positive sample; (2) selecting the K samples with the low-
est feature similarity; and (3) selecting the K samples with
intermediate similarity based on a ranked similarity list; (4)
randomly selecting K negative samples. As shown in Table
4, random selection achieves the best performance due to its
7H[WUHWULHYDO ,PDJHUHWULHYDO




$65


%DVHOLQH
%DVHOLQH&,
%DVHOLQH',
%DVHOLQH6$
%DVHOLQH&,',
%DVHOLQH&,6$
%DVHOLQH',6$
%DVHOLQH&,',6$
%DVHOLQH&,6$6WDWLF
Figure 4. Ablation study for different modules of SADCA. The
adversarial examples are generated on the Flickr30K dataset using
CLIPCNN as the source model and are evaluated on other black-box
models.
higher sample diversity, which enhances generalization and
transferability. In contrast, selecting the most similar nega-
tives leads to overfitting to local decision boundaries, while
the least similar ones provide weak gradients. Intermediate
negatives strike a balance but still lack sufficient diversity
for strong generalization.
Impact of different modules. We conduct ablation studies
on the core components of SADCA, including Contrastive
Interaction (CI), Dynamic Interaction (DI), and the Seman-
tic Augmentation module (SA). As shown in Figure 4, each
component individually contributes to improved attack per-
formance, while the SADCA with all components achieves
the best overall results. Additionally, we replace the dy-
namic interaction with a static interaction using the same
iteration number. The observed performance drop under
static interaction highlights the effectiveness of dynamic
interaction in disrupting cross-modal alignment. Notably,
when the dynamic interaction and semantic augmentation
modules are combined, a significant performance boost is
achieved, indicating that their synergy jointly expands the
coverage and disruption depth of adversarial perturbations
in the semantic space.
```

## 原文图表

![fig2-visualization.png · PDF 第 7 页](assets/fig2-visualization.png)
![fig3-hyperparameters.png · PDF 第 8 页](assets/fig3-hyperparameters.png)
![fig4-module-ablation.png · PDF 第 8 页](assets/fig4-module-ablation.png)
![page-07-image-01.png · PDF 第 7 页](assets/page-07-image-01.png)
![page-07-image-02.png · PDF 第 7 页](assets/page-07-image-02.png)
![page-07-image-03.png · PDF 第 7 页](assets/page-07-image-03.png)
![page-07-image-04.png · PDF 第 7 页](assets/page-07-image-04.png)
![page-07-image-05.png · PDF 第 7 页](assets/page-07-image-05.png)
![page-07-image-06.png · PDF 第 7 页](assets/page-07-image-06.png)

<!-- pdf-extraction:end -->
