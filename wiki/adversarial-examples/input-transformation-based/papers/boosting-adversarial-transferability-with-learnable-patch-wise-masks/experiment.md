---
type: Input transformation-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Boosting Adversarial Transferability with Learnable Patch-wise Masks
section: experiment
resource: paper.pdf#page=6
sources:
- id: pdf
  resource: paper.pdf#page=6
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2306.15931v2
  title: Boosting Adversarial Transferability with Learnable Patch-wise Masks
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=6)

<!-- pdf-extraction:start -->

## 原文

```text
IV. EXPERIMENTS
A. Experimental Settings
Dataset. We apply the ImageNet-compatible dataset2 fol-
lowing previous work [2], [34], [37], which contains 1000
images from ImageNet [10] with size 299 × 299 × 3.
Models. The proposed method is evaluated on six nor-
mally trained models, including Inception-v3 (Inc-v3) [23],
Inception-v4 (Inc-v4) [22], Inception-Resnet-v2 (IRes-v2)
[22], ResNet-101 (Res-101) [6] and ResNet-152 (Res-152),
and three adversarially trained models, i.e., adv-Inception-v3
(adv-Inc-v3), ens4-adv-Inception-v3 (Inc-v3ens4) and ens-adv-
Inception-ResNet-v2 (IRes-v2ens) [25].
It should be mentioned that all the models used in our
paper are implemented in an open source manner, coming
from PyTorch’s official pretrained models or the open source
model library timm 3, and our code is based on the PyTorch
framework. Due to the different implementations, there may
be small differences between the compared transfer-based
attacks versus the attack success rates in their original papers;
however, we ensure that all the performances claimed in the
paper are obtained by fair testing under the same models.
In addition, we also evaluate our methods on four other
advanced defense strategies, including R&P [32], FD [16], RS
[9], and NRP [19]. The purified images of FD, RS, and NRP
are fed to adv-Inc-v3 to give the final prediction.
SOTA Methods. We choose some existing state-of-the-art
attacks, including baseline methods I-FGSM [11], advanced
gradient calculation methods, i.e., MI-FGSM [2], NI-FGSM
[13], and VNI-FGSM [26], and input transformation attacks,
i.e., TI-FGSM [3], DI-FGSM [34], and S2I-FGSM [18].
Hyperparameters. We follow the setting in [2], [26], [34]
with the maximum perturbation ϵ = 16, the attack iteration
T = 10, and the step size α = 1.6/255 among all experiments.
For MI-FGSM, we set µ = 1.0 as recommended in [2].
The diverse probability of DI-FGSM is set as 0.5. We adopt
Gaussian kernel size of 7 × 7 for the TI-FGSM. The spectrum
transformation number of S2I-FGSM is 20 following the
original setting. For our LPM, we set TDE = 10, P = 40,
ρ = 0.3, and r = 0.1. The number of masks is set to 12, and
the patch size is set to 32. The attack iterations Tm in searching
model-specific regions is set to 10. Attack Success Rates is
used as the evaluation metric, and it refers to the percentage
of images that are misclassified by the target model.
B. Effect of Hyperparameters in the Proposed Method
In the experiments, we find that the patch size plays an
important role in boosting transferability, and we explore its
effect on the results. The curves of different patch sizes are
shown in Figure 4 (left). The patch size of 1, i.e., pixel-level
2https://github.com/cleverhans-lab/cleverhans/tree/master/cleverhans v3.1.
0/examples/nips17 adversarial competition/dataset
3https://github.com/rwightman/pytorch-image-models
,5HVY 5HV DGY,QFY







$WWDFN6XFFHVV5DWH


 














0,)*60
50,)*60
/300,)*60
/300,)*60
/300,)*60
Fig. 5. The attack success rates against four models with adversarial images
generated on Inc-v3. RI-FGSM represents I-FGSM with random patch-wise
masks. LPM-I-FGSM1, LPM-I-FGSM2, LPM-I-FGSM3 represent I-FGSM
with learned patch-wise masks, and the numbers of simulated models are 1,
2, and 3, respectively.
drop, has a negative effect on transferability. We think that
pixel-level drop is not effective enough to prune the model-
specific regions, resulting in poor gradients. As the patch size
increases within a certain range, the attack success rate is
continuously improved. Based on the results, the patch size
is set to 32 in later experiments.
In addition to the patch size ps, the number of masks is
also an important hyperparameter. Figure 4 (right) shows the
results of adjusting the mask number (i.e., how many patch-
wise masks to learn for each image by using the differential
evolution algorithm). It can be found that the greater the mask
number is, the stronger the transferability of generated ad-
versarial examples. Considering the computational complexity
and attack success rate, we set the number of masks to 12.
C. Ablation Study
To explore the effectiveness of the proposed learning strat-
egy based on the differential evolution algorithm, we con-
ducted ablation studies. The experimental results are shown
in Figure 5. RMI-FGSM represents MI-FGSM with random
patch-wise masks (randomly generate a set of masks with the
same number and size of LPM, other settings are the same
as LPM-MI-FGSM as described in Section IV.A.). LPM-MI-
FGSM1, LPM-MI-FGSM2, and LPM-MI-FGSM3 represent
MI-FGSM with learnable patch-wise masks, and the numbers
of simulated models are 1 (ResNet-50), 2 (ResNet-50 and
VGG-16), and 3 (ResNet-50, VGG-16, and DenseNet-161),
respectively. As seen from the results, attacks with learned
patch-wise masks outperform random masks and no masks,
which demonstrates the effectiveness of the proposed learnable
strategy for searching model-specific regions on images and
improving adversarial transferability. For example, the success
rate of RMI-FGSM is 34.4% on adv-Inc-v3, while that of the
proposed learning-based attack LPM-MI-FGSM1 is 35.2%. As
the number of simulated models increases, the attack success
rate of LPM-MI-FGSM1 is 36.6% on adv-Inc-v3. The results
for the IRes-v2 and Res-152 also follow this trend.
D. Comparison of Transferability
We conduct experiments based on the existing advanced
methods (i.e.,I-FGSM [11], TI-FGSM [3], DI-FGSM [34], MI-
IEEE TRANSACTIONS ON MULTIMEDIA 7
TABLE I
THE ATTACK SUCCESS RATES (%) OF I-FGSM [11], TI-FGSM [3], DI-FGSM [34], MI-FGSM [2], S2 I-FGSM [18], AND ENHANCED VERSION BY OUR
METHOD (LPM). THE ADVERSARIAL EXAMPLES ARE GENERATED BY INC-V3. ∗ INDICATES THE WHITE-BOX MODEL BEING ATTACKED.
Attack Inc-v3 IRes-v2 Inc-v4 Res-101 Res-152 adv-Inc-v3 Inc-v3ens4 IRes-v2ens R&P FD RS NRP Avg
I-FGSM 100∗ 16.7 26.7 24.1 21.5 20.3 10.6 8.9 5.9 22.9 17.1 27.8 25.21
LPM-I-FGSM 100∗ 21.2 33.3 30.2 28.8 21.5 11.0 8.3 5.6 25.2 18.1 28.7 27.66
TI-FGSM 100∗ 16.8 24.8 21.0 19.6 20.8 11.6 9.9 7.8 26.5 18.0 27.6 25.37
LPM-TI-FGSM 100∗ 22.4 34.6 28.6 24.3 22.3 13.8 11.4 8.0 30.7 19.4 28.0 28.63
DI-FGSM 99.7∗ 29.8 46.4 33.2 32.9 22.3 12.7 10.9 7.3 27.7 17.9 28.7 30.79
LPM-DI-FGSM 100∗ 44.6 59.5 47.7 45.3 25.6 17.4 12.0 10.6 32.4 19.6 28.8 36.96
MI-FGSM 100∗ 40.1 48.3 43.1 41.0 31.4 16.8 14.1 10.5 36.3 24.6 32.6 36.57
LPM-MI-FGSM 100∗ 51.5 60.7 56.1 53.7 36.6 20.9 16.5 12.4 43.3 26.8 34.4 42.74
S2 I-FGSM 99.5∗ 53.1 61.6 42.0 44.3 35.3 27.2 18.5 15.9 48.5 23.9 35.3 42.09
LPM-S2 I-FGSM 100∗ 67.2 73.0 58.7 56.9 40.7 32.2 23.0 20.8 55.3 25.7 36.1 49.13
TABLE II
THE ATTACK SUCCESS RATES (%) OF I-FGSM [11], TI-FGSM [3], DI-FGSM [34], MI-FGSM [2], S2 I-FGSM [18], AND ENHANCED VERSION BY OUR
METHOD (LPM). THE ADVERSARIAL EXAMPLES ARE GENERATED BY IRES-V2. ∗ INDICATES THE WHITE-BOX MODEL BEING ATTACKED.
Attack IRes-v2 Inc-v3 Inc-v4 Res-101 Res-152 adv-Inc-v3 Inc-v3ens4 IRes-v2ens R&P FD RS NRP Avg
I-FGSM 99.7∗ 24.3 23.8 19.8 17.5 21.7 9.8 10.7 5.5 23.9 17.0 27.5 25.10
LPM-I-FGSM 100∗ 27.2 26.5 23.0 20.0 21.8 11.1 10.6 6.7 26.5 18.4 28.7 26.71
TI-FGSM 99.5∗ 26.6 26.3 19.4 18.4 22.6 11.2 13.0 7.6 30.4 17.6 27.9 26.71
LPM-TI-FGSM 100∗ 30.5 30.3 24.5 21.4 23.7 12.3 14.0 8.0 32.5 19.4 29.4 28.83
DI-FGSM 98.4∗ 39.7 41.5 28.6 27.2 25.0 13.9 13.5 8.1 32.0 18.7 29.6 31.35
LPM-DI-FGSM 100∗ 49.7 52.4 37.2 35.4 27.1 15.8 16.1 10.7 36.3 20.5 30.0 35.93
MI-FGSM 99.6∗ 49.8 48.0 44.5 40.2 34.5 18.3 20.6 11.6 39.6 27.5 34.4 39.05
LPM-MI-FGSM 100∗ 63.1 59.2 54.7 50.9 38.2 21.4 23.8 14.2 45.8 29.6 34.9 44.65
S2 I-FGSM 99.2∗ 59.2 58.2 41.0 40.6 40.2 27.7 28.3 18.6 54.3 25.0 36.3 44.05
LPM-S2 I-FGSM 99.9∗ 64.7 64.1 49.3 48.7 43.8 27.4 29.6 21.6 58.6 26.8 36.5 47.58
TABLE III
THE ATTACK SUCCESS RATES (%) OF I-FGSM [11], TI-FGSM [3], DI-FGSM [34], MI-FGSM [2], S2 I-FGSM [18], AND ENHANCED VERSION BY OUR
METHOD (LPM). THE ADVERSARIAL EXAMPLES ARE GENERATED BY RES-152. ∗ INDICATES THE WHITE-BOX MODEL BEING ATTACKED.
Attack Res-152 Inc-v3 IRes-v2 Inc-v4 Res-101 adv-Inc-v3 Inc-v3ens4 IRes-v2ens R&P FD RS NRP Avg
I-FGSM 100∗ 27.8 14.6 26.1 87.5 19.9 10.8 8.8 7.0 22.2 19.0 27.8 30.96
LPM-I-FGSM 100∗ 34.0 18.3 31.5 95.7 20.7 11.2 9.8 7.3 23.0 19.9 28.5 33.33
TI-FGSM 100∗ 31.5 17.5 26.7 88.2 22.2 12.4 10.4 10.0 28.4 22.3 28.0 33.13
LPM-TI-FGSM 100∗ 41.0 24.8 37.7 95.6 23.9 16.2 12.8 11.3 31.2 24.6 29.8 37.41
DI-FGSM 100∗ 53.3 33.3 51.9 95.8 23.6 14.9 11.8 11.4 28.6 21.9 29.4 39.66
LPM-DI-FGSM 100∗ 71.5 45.9 69.3 99.5 25.9 18.8 14.7 14.1 32.0 24.1 30.7 45.54
MI-FGSM 100∗ 52.2 36.7 46.8 96.3 30.2 18.3 15.0 12.4 32.8 31.1 34.1 42.16
LPM-MI-FGSM 100∗ 64.9 45.7 57.8 98.9 31.6 20.7 17.6 14.9 37.4 34.1 36.6 46.68
S2 I-FGSM 100∗ 72.6 62.8 71.4 98.7 41.3 33.8 27.7 29.5 53.3 33.7 37.5 55.19
LPM-S2 I-FGSM 100∗ 78.2 65.9 76.3 99.2 43.4 36.1 32.6 31.6 56.7 34.6 38.6 57.77
FGSM [2], and S2I-FGSM [18]) and enhance these methods
with our LPM. The results are reported in Table I, Table
II, and Table III. From the table, we can see that the LPM
can effectively strengthen the existing SOTA methods when
attacking white-box models. More importantly, the proposed
method can significantly improve the success rate of transfer
attacks. Specifically, when we generate adversarial examples
using Inc-v3 as the white-box model, LPM-I-FGSM, LPM-
TI-FGSM, LPM-DI-FGSM, LPM-MI-FGSM, and LPM-S2I-
FGSM achieve average transfer success rates of 27.66%,
28.63%, 36.96%, 42.74%, and 49.13%, which outperform the
original attack performance of 2.45%, 3.26%, 6.17%, 6.17%,
and 7.04% respectively. This reveals that our LPM can further
improve the adversarial transferability of existing methods.
E. Combined with Existing Methods
The momentum term can stabilize update directions and
improve adversarial transferability [2]. Lin et al. [13] show that
the combination (DTS) of translation-invariant (TI) [3], diverse
inputs (DI) [34], and scale invariant (SI) [13] can further
improve attack success rates. Liu et al. [15] find that attacking
multiple models simultaneously can effectively improve the
transferability of adversarial images. Here, we combine all
of them with existing SOTA methods and adopt a model
ensemble attack by averaging the logit outputs of Inc-v3, IRes-
v2, and ResNet-152 to calculate the loss to generate adversarial
examples, and the results are reported in Table IV. We can
observe that our LPM can further enhance the adversarial
transferability for existing methods MI-FGSM-DTS [2], NI-
FGSM-DTS [13], VNI-FGSM-DTS [26], and S2I-MI-FGSM-
DTS [18], which can achieve an increase in the attack success
rate of 5.39%, 6.68%, 1.58%, and 0.41%, respectively. This is
a remarkable improvement and indicates that our approach has
good scalability and can be combined with existing methods
to further improve transferability. The effect of the attack is
shown in Figure 6.
V. ATTACK ON VISION TRANSFORMER MODEL
To comprehensively evaluate the proposed method, we con-
duct experiments on vision transformers (ViTs). Eight ViTs are
IEEE TRANSACTIONS ON MULTIMEDIA 8
TABLE IV
THE ATTACK SUCCESS RATES (%) TOWARD SEVEN DEFENSE METHODS IN THE ENSEMBLE ATTACK SETTING. DTS DENOTES THE COMBINATION OF
TI-FGSM [3], DI-FGSM [34], AND SI-FGSM [13]. THE ADVERSARIAL EXAMPLES ARE GENERATED VIA AN ENSEMBLE OF INC-V3, IRES-V2, AND
RES-101, THE WEIGHT OF EACH IS 1/3.
Attack Inc-v4 Res-152 adv-Inc-v3 Inc-v3ens4 IRes-v2ens R&P FD RS NRP Avg
MI-FGSM-DTS 94.5 98.0 83.4 87.9 80.5 85.6 93.1 78.5 55.0 80.57
LPM-MI-FGSM-DTS 98.1 99.5 89.8 93.1 87.0 90.5 96.7 86.1 58.5 85.96
NI-FGSM-DTS 96.2 98.5 83.7 90.1 82.1 85.3 93.5 78.7 41.8 79.31
LPM-NI-FGSM-DTS 98.2 99.7 88.6 94.3 87.7 91.7 96.2 85.9 57.5 85.99
VNI-FGSM-DTS 93.9 96.7 89.6 90.9 85.2 86.9 96.3 86.5 74.5 87.13
LPM-VNI-FGSM-DTS 95.9 98.0 92.3 92.6 88.1 88.2 96.7 85.1 78.0 88.71
S2 I-MI-FGSM-DTS 96.9 97.5 95.8 95.6 92.7 94.1 97.7 92.4 79.9 92.60
LPM-S2 I-MI-FGSM-DTS 98.0 97.8 96.3 96.4 93.1 94.5 98.2 94.3 78.3 93.01
Benign Image S2I-MI-FGSM-DTS LPM-S2I-MI-FGSM-DTS
Fig. 6. Benign images (left) and the adversarial examples generated by S2I-
MI-FGSM-DTS (middle) and our LPM-S2I-MI-FGSM-DTS (right).
selected, i.e., ViT-B [39], PiT-B [42], DeiT-B [43], ViT-S [39],
PiT-S [42], Visformer-S [38], LeViT-256 [41], and ConViT-
B [40]. All ViTs are pretrained on ImageNet. We adopt
model ensemble attack and use Inc-v3, IRes-v2, and Res-101
as white-box models to generate adversarial examples. The
results are reported in Table V. We can see that LPM can
effectively improve the average attack success rate for the
existing methods MI-FGSM-DTS [2], NI-FGSM-DTS [13],
VNI-FGSM-DTS [26], and S2I-MI-FGSM-DTS [18], which
can achieve an increase in the attack success rate of 7.29%,
6.13%, 1.85%, and 0.55%, respectively. The experimental
results in Table V illustrate the applicability of the proposed
method to ViTs, and indicate that the current ViTs are prone
to the threat of adversarial examples.
A. Trade-off between Performance and Efficiency
In this subsection, we discuss the trade-off between the
performance and efficiency of the LPM. As a preprocessing
method, the time consumption of LPM is mainly concentrated
in the process of searching the model-specific regions (DE).
The time complexity of the DE algorithm is determined by
these hyperparameters: the DE iterations TDE (step 2 in
Algorithm 1), the population size P (step 4 in Algorithm 1),
and the attack iterations Tm (step 6 in Algorithm 1). Because
the time cost caused by P can be avoided by parallelizing the
processing of the population, we mainly discuss the impact of
the DE iterations TDE and the attack iterations Tm. The TDE
and Tm determine whether proper individual masks can be
selected and alleviate the instability of the performance caused
by randomness. The experiments are conducted on LPM-I-
FGSM with NVIDIA GeForce RTX 3080.
The results in Table VI show that TDE and Tm will
obviously affect the time cost. When TDE and Tm decrease,
the time cost will correspondingly decrease. Meanwhile, the
attack performance will have a minor fluctuation in a certain
range and still maintain a competitive performance, e.g.,
TDE = 5 and Tm = 8 is a cost-effective solution compared
with the original setting. Therefore, our LPM can be chosen
with different hyperparameter settings in the DE algorithm
according to the actual requirement.
B. Quantification of Gradient Aggregation
To measure the impact of our method on gradient aggre-
gation, we introduce the clustering coefficient [7], [29] to
measure the aggregation degree of saliency maps [21] for clean
images and images masked by our DE algorithm.
Figure 1(a) shows that owing to model-specific regions,
the saliency maps show a cluttered distribution. When these
model-specific regions are masked, the saliency maps become
clustered (Figure 1(b)). Therefore, we can use the aggregation
degree of saliency maps in an image to reflect whether our
hypothesis about the model-specific is true. Here we introduce
the local clustering coefficient [7], [29] to compute quantitative
evidence. In saliency maps, if one pixel is greater than a certain
threshold, it is seen as a vertex. We compute Ci for each
vertex, which denotes how close one vertex’s neighbors are to
being a clique. The Ci can be defined as follows:
C = 1 N
N∑
i=1
Ci, Ci = 2|{ejk : vj , vk ∈ Li}| ki(ki − 1) , (10)
where N is the total vertex, and Li represents the set of
immediately connected vertices with vertex vi. vj and vk
are two vertices that belong to Li. ejk denotes the edge
connecting vertex vj with vertex vk, and ki denotes the number
of neighbors of vertex vi. | · | denotes the number of edges.
IEEE TRANSACTIONS ON MULTIMEDIA 9
TABLE V
THE ATTACK SUCCESS RATES (%) TOWARD VITS IN THE ENSEMBLE ATTACK SETTING. DTS DENOTES THE COMBINATION OF TI [3], DI [34], AND SI
[13]. THE ADVERSARIAL EXAMPLES ARE GENERATED VIA AN ENSEMBLE OF INC-V3, IRES-V2, AND RES-101, THE WEIGHT OF EACH IS 1/3.
Attack ViT-B ViT-S DeiT-S PiT-B PiT-S Visformer-S LeViT-256 ConViT-B Avg
MI-FGSM-DTS 67.2 79.1 64.4 75 83.2 87.8 87.2 68.2 76.51
LPM-MI-FGSM-DTS 74.8 85.2 73.4 82.6 89.7 93.4 93.7 77.6 83.80
NI-FGSM-DTS 67.3 78.8 66.0 75.6 84.4 90.0 89.3 69.6 77.63
LPM-NI-FGSM-DTS 74.1 85.0 73.3 82.6 89.8 94.2 94.6 76.5 83.76
VNI-FGSM-DTS 77.0 84.5 64.2 68.7 81.5 84.8 85.2 69.0 76.86
LPM-VNI-FGSM-DTS 78.9 86.1 65.4 70.9 83.6 86.6 88.5 69.7 78.71
S2 I-MI-FGSM-DTS 83.6 89.9 76.7 83.2 89.6 92.1 92.9 79.3 85.91
LPM-S2 I-MI-FGSM-DTS 84.2 90.8 77.4 84.1 89.9 92.5 93.2 79.6 86.46
TABLE VI
THE ATTACK SUCCESS RATES (%) AND TIME COST (S) WITH DIFFERENT
TDE AND Tm OF LPM, OTHER SETTING IS THE SAME AS MENTIONED
BEFORE. THE TIME COST REFERS TO THE TIME APPLYING A SINGLE
IMAGE TO SEARCH FOR A LEARNABLE MASK. THE ADVERSARIAL
EXAMPLES ARE GENERATED BY INC-V3. TDE = 0 DENOTES THAT WE
APPLY GENERATED PATCH-WISE MASKS WHILE THE ITERATION OF DE IS
0, WHICH IS EUQAL TO RANDOM GENERATED MASKS.
TDE Tm IRes-v2 Inc-v4 Res-101 Res-152 Time (s)
0 - 19.3 30.8 27.4 23.8 2.7
5 5 21.2 32.9 28.7 25.8 3.8
5 8 21.2 35.0 29.8 27.0 6.5
5 10 22.9 32.5 28.5 26.7 8.3
10 5 22.1 33.1 29.8 25.6 7.5
10 8 22.1 34.1 30.9 27.0 11.9
10 10 21.2 33.3 30.2 28.8 14.9
Here we also compute the average clustering coefficient of
saliency maps generated by three DNN models, i.e., ResNet-
50, Inception-v3, and VGG-16. The result in Table VII shows a
higher aggregation degree of mask images than benign images,
which means that our masks prune model-specific regions and
lead to clustered saliency maps.
TABLE VII
THE AVERAGE CLUSTERING COEFFICIENT OF THREE DNN MODELS.
Saliency map Inc-v3 VGG-16 Res-50
Benign image 0.179 0.153 0.20
Masked image 0.212 0.190 0.23
```

## 原文图表

![fig-ablation-de.png · PDF 第 6 页](assets/fig-ablation-de.png)
![page-08-image-01.png · PDF 第 8 页](assets/page-08-image-01.png)
![page-08-image-02.png · PDF 第 8 页](assets/page-08-image-02.png)
![page-08-image-03.png · PDF 第 8 页](assets/page-08-image-03.png)
![page-08-image-04.png · PDF 第 8 页](assets/page-08-image-04.png)
![page-08-image-05.png · PDF 第 8 页](assets/page-08-image-05.png)
![page-08-image-06.png · PDF 第 8 页](assets/page-08-image-06.png)
![page-08-image-07.png · PDF 第 8 页](assets/page-08-image-07.png)
![page-08-image-08.png · PDF 第 8 页](assets/page-08-image-08.png)
![page-08-image-09.png · PDF 第 8 页](assets/page-08-image-09.png)

<!-- pdf-extraction:end -->
