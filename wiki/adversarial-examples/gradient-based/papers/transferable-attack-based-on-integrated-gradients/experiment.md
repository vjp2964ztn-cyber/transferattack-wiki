---
type: Gradient-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-20T09:41:00+00:00'
paper_title: Transferable Adversarial Attack based on Integrated Gradients
section: experiment
resource: paper.pdf#page=6
sources:
- id: pdf
  resource: paper.pdf#page=6
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2205.13152v1
  title: Transferable Adversarial Attack based on Integrated Gradients
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=6)

<!-- pdf-extraction:start -->

## 原文

```text
4 EXPERIMENTAL RESULTS
In this section, we compare the performance of the proposed TAIG-S and TAIG-R with the state-of-
the-art methods, including LinBP (Guo et al., 2020), SI (Lin et al., 2020), AOA (Chen et al., 2020)
and VT (Wang & He, 2021). As LinBP had shown its superiority over methods, including SGM
(Wu et al., 2020a), TAP (Zhou et al., 2018) and ILA (Huang et al., 2019), they are not included in
the comparisons. The comparisons are done on both undefended and advanced defense models. To
verify that IG and RIG could be a good replacement of standard gradient for transferable attacks,
they are also evaluated on the combinations with different methods. In the last experiment, we use
different surrogate models to demonstrate that TAIG is applicable to different models and has similar
performances.
4.1 EXPERIMENTAL SETTING
ResNet50 (He et al., 2016) is selected as a surrogate model to generate adversarial examples to com-
pare with the state-of-the-art methods. InceptionV3 (Szegedy et al., 2016), DenseNet121 (Huang
et al., 2017), MobileNetV2 (Sandler et al., 2018), SENet154 (Hu et al., 2018) and PNASNet-5-
Large (Liu et al., 2018) are selected to evaluate the transferability of the adversarial examples. For
the sake of convenience, the names of the networks are shortened as ResNet, Inception, DenseNet,
MobileNet, SENet, and PNASNet in the rest of the paper. The networks selected for the black-box
attacks were invented after or almost at the same period of ResNet, and the architecture of PNASNet
was found by neural searching. The experiments are conducted on ImageNet (Russakovsky et al.,
2015) validation set. 5000 images are randomly selected from images that can be correctly classiﬁed
by all the networks. As with the previous works (Guo et al., 2020; Lin et al., 2020), l∞ is used to
measure the difference between benign image and the corresponding adversarial example. By fol-
lowing LinBP, the maximum allowable perturbations are set as ε = 0.03, 0.05, 0.1. We also report
the experimental results of ε = 4/255, 8/255, 16/255 in Table 6 in the appendix. The preprocessing
procedure of the input varies with models. We follow the requirement to preprocess the adversarial
examples before feeding them into the networks. For example, for SENet the adversarial examples
are preprocessed by three steps: (1) resized to 256 × 256 pixels, (2) center cropped to 224 × 224
pixels and (3) normalized using mean = [0.485, 0.456, 0.406] and std = [0.229, 0.224, 0.225]. At-
tack success rate is used as an evaluation metric to compare all the methods. Thirty sampling points
are used to estimate TAIG-S. For TAIG-R, the number of turning point E is set to 30 and τ is set
6
Published as a conference paper at ICLR 2022
equal to ε. Because the line segment is short, each segment is estimated by one sampling point in
TAIG-R. An ablation study about the number of sampling points is provided in the supplemental
material Section A.6. All the experiments are performed on two NVIDIA GeForce RTX 3090 with
the main code implemented using PyTorch.
Table 1: Attack success rate(%) of different methods in the untargeted setting. The symbol ∗ in-
dicates the surrogate model used to generate the adversarial examples. The attack success rate of
the surrogate model is not included in the calculation of average attack success rate. The images of
AOA-SI are provided by DAmageNet with VGG19 as the surrogate model.
Method ε ResNet∗ Inception PNASNet SENet DenseNet MobileNet Average
AOA
0.03 100.00 22.80 7.30 11.32 36.98 36.98 23.08
0.05 100.00 36.40 14.64 22.30 55.00 47.74 35.22
0.1 100.00 64.62 37.40 52.24 80.56 76.30 62.22
SI
0.03 100.00 21.46 12.68 15.14 42.58 43.16 27.00
0.05 100.00 36.80 25.12 37.76 62.52 61.92 44.82
0.1 100.00 58.40 48.20 56.68 91.90 79.74 66.98
LinBP
0.03 100.00 31.16 28.20 44.36 66.04 65.50 47.05
0.05 100.00 62.08 58.88 77.08 89.84 88.78 75.33
0.1 100.00 92.58 93.66 97.72 99.22 98.94 96.42
TAIG-S
0.03 100.00 24.98 14.06 20.32 48.66 50.56 31.72
0.05 100.00 43.56 30.68 42.74 71.92 71.76 52.13
0.1 100.00 69.68 60.06 74.78 91.54 89.70 77.15
TAIG-R
0.03 100.00 46.06 33.82 40.14 72.52 71.58 52.82
0.05 100.00 74.22 66.30 73.46 93.62 91.56 79.83
0.1 100.00 95.18 94.50 96.02 99.60 99.20 96.90
VGG19∗
Method ε ResNet Inception PNASNet SENet DenseNet MobileNet Average
AOA-SI 0.1 90.40 85.72 79.22 68.50 92.98 92.36 83.76
TAIG-R 0.1 98.40 95.95 95.56 95.84 95.82 98.40 97.43
4.2 COMPARISON WITH STATE-OF-THE-ARTS
Usually, one method has several versions by using different back-end attacks such as FGSM,
IFGSM, and MIFGSM. In the comparison, FGSM and IFGSM are selected as the back-end meth-
ods for one-step and multi-step attacks, respectively. In one-step attacks, the step size for all the
methods is set to ε. In multi-step attacks, for LinBP, we keep the default setting where the number
of iterations is 300 and the step size is 1/255 for all different ε. The linear backpropagation layer
starts at the ﬁrst residual block in the third convolution layer, which provides the best performance
(Guo et al., 2020). TAIG-S and TAIG-R are run 20, 50, and 100 iterations with the same step size
as LinBP for ε = 0.03, 0.05, 0.1, respectively. For SI, the number of scale copies is set to 5, which
is the same as the default setting. The default numbers of iterations of SI and AOA are 10 and
10-20 for ε = 16/255 and ε = 0.1 respectively. We found that more iterations would improve
the performance of SI and AOA. Therefore, the numbers of iterations of SI and AOA for different
ε are kept the same as TAIG-S and TAIG-R. The authors of AOA method provide a public dataset
named DAmageNet, which consists of adversarial examples generated by combining SI and AOA
with ImageNet validation set as the source images. VGG19 was taken as the surrogate model and ε
is set to 0.1. For comparison, TAIG-R is used to generate another set of adversarial examples with
ε = 0.1 and VGG19 as the surrogate model. 5000 adversarial images generated by TAIG-R and
5000 images sampled from DAmageNet with the same source images are used in the evaluation. Ta-
ble 1 lists the experimental results of untargeted multi-step attacks. It demonstrates that the proposed
TAIG-S outperforms AOA and SI signiﬁcantly but it is weaker than LinBP. The proposed TAIG-R
outperforms all the state-of-the-art methods in all models, except for SENet. In terms of average
attack success rate, TAIG-R achieves an average attack success rate of 52.82% under ε = 0.03.
Comparison results of the one-step attacks are given in Table 5 in the appendix, which also shows
the superiority of TAIG-R. We also provide the results of LinBP and SI under the same number of
gradient calculations as TAIG-S and TAIG-R in Table 8 in the appendix. VT (Wang & He, 2021)
and Admix (Wang et al., 2021), which use NIFGSM (Lin et al., 2020) and MIFGSM (Dong et al.,
7
Published as a conference paper at ICLR 2022
2018) as the back-end methods are also compared and the experimental results are given in Table 11
in the appendix.
LinBP and SI are also examined on the target attack setting. AOA is excluded because it was
not designed for target attacks. The experimental results show that TAIG-R can get an average
attack success rate of 26% under ε = 0.1, which is the best among all the examined methods. The
second best is LinBP with an average attack success rate of 10.1%. Due to limited space, the full
experimental results are given in Table 7 in the appendix.
4.3 EVALUATION ON ADVANCED DEFENSE MODELS
In addition to the undefended models, we further examine TAIG-S and TAIG-R on six advanced
defense methods. By following SI, we include the top-3 defense methods in the NIPS competition3
and three recently proposed defense methods in our evaluation. These methods are high level rep-
resentation guided denoiser (HGD, rank-1) (Liao et al., 2018), random resizing and padding (R&P,
rank-2) (Xie et al., 2018), the rank-3 submission4 (MMD), feature distillation (FD) (Liu et al., 2019),
purifying perturbations via image compression model (ComDefend) (Jia et al., 2019) and random
smoothing (RS) (Cohen et al., 2019)). ε is set to 16/255, which is the same as the setting in the SI
study (Lin et al., 2020), and ResNet is taken as the surrogate model in this evaluation. The results
are listed in Table 2. The average attack success rates of TAIG-R is 70.82%, 25.61% higher than the
second best – LinBP. It shows that TAIG-R outperforms all the state-of-the-art methods in attacking
the advanced defense models. We also evaluate the performance of TAIG-S and TAIG-R on two
advanced defense models based on adversarial image detection in Section A.5.
4.4 COMBINATION WITH OTHER METHODS
TAIG-S and TAIG-R can be used as back-end attacks, as IFGSM and M-IFGSM, by other methods
to achieve higher transferability. Speciﬁcally, IG(x) and RIG(x) in TAIG-S and TAIG-R can re-
place the standard gradients in the previous methods to produce stronger attacks. In this experiment,
LinBP, DI, and ILA with different back-end attacks are investigated. LinBP and ILA use the same
set of back-end attacks, including IFGSM, TAIG-S, and TAIG-R. For LinBP, the back-end attacks
are used to seek adversarial examples, while for ILA, the back-end attacks are used to generate di-
rectional guides. For DI, IG(x) and RIG(x) are used to replace the gradients in M-IFGSM and
produce two new attacks. The two new attacks are named DI+MTAIG-S and DI+MTAIG-R. The
numbers of iterations of all the back-end attacks are 20, 50, and 100 for ε = 0.03, 0.05, 0.1 respec-
tively. As ILA and their back-end attacks are performed in a sequence, the number of iterations for
ILA is ﬁxed to 100, which is more effective than the default setting. And the intermediate output
layer is set to be the third residual block in the second convolution layer in ResNet50 as suggested
by (Guo et al., 2020). Table 4 lists the results. They indicate that TAIG-S and TAIG-R effectively
enhance the transferability of other methods. As with other experiments, TAIG-R performs the best.
The results of ε = 4/255, 8/555, 16/255, are given in Table 13 in the appendix.
Table 2: Attack success rate(%) of different methods against the advanced defense schemes. The
adversarial examples are generated from ResNet.
HGD R&P MMD FD Comdefend RS Average
AOA 6.06 5.63 6.67 19.09 40.54 6.46 14.08
SI 26.07 13.03 16.79 41.37 66.79 7.59 28.61
LinBP 49.40 16.70 21.74 84.56 88.91 9.94 45.21
TAIG-S 32.07 16.04 20.93 49.89 81.40 8.69 34.84
TAIG-R 75.29 56.00 63.18 94.71 97.58 38.14 70.82
4.5 EVALUATION ON OTHER SURROGATE MODELS
To demonstrate that TAIG is also applicable to other surrogate models, we select SENet, VGG19,
Inception, and DenseNet as the surrogate models and test TAIG on the same group of black-box
3https://www.kaggle.com/c/nips-2017-defense-against-adversarial-attack.
4https://github.com/anlthms/nips-2017/tree/master/mmd.
8
Published as a conference paper at ICLR 2022
Table 3: Attack success rate(%) using different surrogate models. The attack success rate of the
surrogate model is not included in the calculation of average success rate.
Surrogate model ResNet Inception PNASNet SENet DenseNet MobileNet Average
SENet 90.92 83.18 84.78 99.66 91.80 89.70 88.08
VGG19 93.96 84.70 86.20 86.88 93.64 96.24 90.27
Inception 76.36 100.00 59.30 59.66 78.04 80.08 90.69
DenseNet 99.32 90.26 89.76 89.64 99.98 97.54 93.30
Table 4: Attack success rate(%) of different combinations. The symbol ∗ indicates the surrogate
model used to generate adversarial examples. The attack success rate of the surrogate model is not
included in the calculation of average success rate.
Method ε ResNet ∗ Inception PNASNet SENet DenseNet MobileNet Average
ILA+
IFGSM
0.03 99.98 30.72 30.62 42.70 59.76 61.42 45.04
0.05 100.00 52.00 51.82 68.76 80.46 82.12 67.03
0.1 100.00 84.12 85.10 93.96 96.56 97.04 91.36
ILA+
TAIG-S
0.03 100.00 40.60 33.20 51.60 70.84 72.28 53.70
0.05 100.00 66.40 60.88 80.08 90.96 90.58 77.78
0.1 100.00 93.62 93.20 97.96 99.32 98.74 96.57
ILA+
TAIG-R
0.03 100.00 49.24 41.50 57.56 78.68 78.04 61.00
0.05 100.00 74.76 71.64 85.18 94.90 93.42 83.98
0.1 100.00 96.54 96.48 98.58 99.72 99.44 98.15
LinBP+
IFGSM
0.03 99.98 28.36 25.00 36.56 61.96 61.84 42.74
0.05 100.00 57.34 55.44 71.50 87.06 86.52 71.57
0.1 100.00 88.82 90.62 95.76 98.86 98.44 94.50
LinBP+
TAIG-S
0.03 99.98 48.26 34.94 47.98 79.42 77.62 57.64
0.05 100.00 81.24 73.88 84.48 87.08 95.54 84.44
0.1 100.00 98.90 98.56 99.32 99.90 99.72 99.28
LinBP+
TAIG-R
0.03 99.98 60.14 47.70 59.26 85.52 84.70 67.46
0.05 100.00 88.80 85.80 91.18 98.52 97.58 92.38
0.1 100.00 99.34 99.24 99.62 99.92 99.86 99.60
DI+M
IFGSM
0.03 99.98 19.34 16.12 20.02 42.70 40.71 27.78
0.05 100.00 31.54 28.50 35.94 58.94 57.42 42.47
0.1 100.00 57.64 57.22 67.36 83.66 84.94 70.16
DI+M
TAIG-S
0.03 100.00 39.50 25.94 33.14 64.16 64.02 45.35
0.05 100.00 59.30 47.04 59.08 83.88 82.60 66.38
0.1 100.00 86.16 81.10 86.82 97.22 96.16 89.49
DI+M
TAIG-R
0.03 100.00 58.46 46.68 51.72 81.46 78.62 63.39
0.05 100.00 82.80 75.94 80.46 96.20 93.96 85.87
0.1 100.00 97.86 97.32 97.84 99.76 99.54 98.46
models. Because TAIG-S and TAIG-R are almost the same, except for the paths of computing
integrated gradients and TAIG-R outperforms TAIG-S in the previous experiments, we select TAIG-
R as an example. In this experiment, we set ε to 16/255, and the results are reported in Table 3. It
indicates that TAIG-R performs similarly on different surrogate models.
```

<!-- pdf-extraction:end -->
