---
type: Gradient-based
title: Appendix
description: Appendix 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-20T09:41:00+00:00'
paper_title: Transferable Adversarial Attack based on Integrated Gradients
section: appendix
resource: paper.pdf#page=14
sources:
- id: pdf
  resource: paper.pdf#page=14
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2205.13152v1
  title: Transferable Adversarial Attack based on Integrated Gradients
related:
- reference.md
---

# Appendix

[查看原始 PDF](paper.pdf#page=14)

<!-- pdf-extraction:start -->

## 原文

```text
A APPENDIX
A.1 THE PROOF OF EQUATION 10
For ReLU networks5, it can be proven that the j-th element of ∇(IGi(x)) is:
∂IGi(x)
∂xj
=



∂IGi (x)
∂xj , if i = j,
0 , otherwise.
Considering ∂IGi (x) ∂xj = ∂ ∂xj
{
(xi −ri) ×
∫ 1
η=0
∂f (r + η× (x − r))
∂xi dη
}
. Using the product rule,
we have
∂(xi −ri)
∂xj
×
∫ 1
η=0
∂f(r + η× (x − r))
∂xi
dη + (xi −ri) ×
∫ 1
η=0
∂
∂xj
∂f(r + η× (x − r))
∂xi
dη
∂(xi −ri )
∂xj = 0, if i⁄= j; otherwise,∂(xi −ri ) ∂xj = 1. Thus, the ﬁrst term becomes
∂(xi −ri)
∂xj
×
∫ 1
η=0
∂f(r + η× (x − r))
∂xi
dη =



∫ 1
η=0
∂f (r + η× (x − r))
∂xi dη , if i = j,
0 , otherwise.
∫ 1
η=0
∂
∂xj
∂f (r + η× (x − r))
∂xi dη in the second term is zero because of the ReLU functions in the
network. Thus,
∂IGi(x)
∂xj
=



∫ 1
η=0
∂f (r + η× (x − r))
∂xi dη , if i = j,
0 , otherwise.
(14)
Since ∂IGi (x) ∂xi = ∫ 1 η=0 ∂f (r + η× (x − r)) ∂xi dη, equation 14 can be written as
∂IGi(x)
∂xj
=



∂IGi (x)
∂xj , if i = j,
0 , otherwise.
(15)
A.2 WHY USE BACKWARD DIFFERENCE
Some may question why backward difference is used in equation 12, instead of forward difference
i.e., (IGi(x + h∆x) − IGi(x))/h. If forward difference is used and the target integrated gradient,
i.e., IGi(x + h∆x) in forward difference is set to zero,
∂IGi(x)
∂xi
≈−IGi(x) h (16)
where h> 0. The attack equation would become
~x = x + α× sign(IG(fy, x)). (17)
Considering the discrete vector form of IG,
IG(f, x, r) = (x − r) ◦ 1 m
m∑
i=0
∇f(r + i m × (x − r)), (18)
5The term ReLU network is to refer to the networks with second-order derivatives being zero (Wang et al.,
2020) due to their computational unit, ReLU (wT v), where w is a network parameter and v is the input from
a previous layer.
14
Published as a conference paper at ICLR 2022
where ◦ is the Hadamard product also known as element-wise product, it is noted that when i/m,
which is the discrete version of η in equation 1, is close to one, ∇f(r+ i m×(x−r)) can approximate
∇f(x). If we only use ∇f(r + i m × (x − r)), whose i/m is close to one to compute equation 17,
equation 17 is an approximation of gradient ascent. On the contrary, if we only use ∇f(r+ i m×(x− r)), whose i/m is close to one to compute the integrated gradients in the proposed attack equation
i.e., equation 3, equation 3 is in fact an approximation of gradient decent. Since we would like to
minimize f, backward difference is applied to equation 12 and TAIG-S in equation 3 performs an
approximation of gradient decent.
A.3 COMPARISON WITH STATE-OF-THE-ARTS
A.3.1 MORE RESULT ON THE MAIN COMPARISONS
In this section, we provide more experimental results about the comparisons on LinBP, SI and AOA
omitted in the main paper. The experimental results of TAIG-S and TAIG-R for untargeted attack
under ε = 4/255, 8/255, 16/255 running with 20, 50 and 100 iterations are given in Table 6. The re-
sults of different methods using FGSM as the back-end method for one-step attacks are summarized
in Table 5. Table 7 lists the experimental results of different methods on the target attack setting.
These results highlight the effectiveness of the proposed methods, in particular, TAIG-R.
The comparison experiments between LinBP, SI, TAIG-S, and TAIG-R are also conducted under
different ε with the same number of gradient calculations, and the results are listed in Table 8. For
AOA, the calculation of SGLPR is too slow, and we ﬁnd that the average attack success rate of AOA
only changes from 32.07 (100 iterations) to 32.19 (300 iterations) under ε = 16/255. As the result
of AOA is not as good as LinBP and SI, we do not run it for more iterations. Table 8 shows that
more number of gradient calculations will slightly improve the performance of SI and LinBP, but
they are still not as good as TAIG-R.
Table 5: Attack success rate(%) of different methods using FGSM for one-step attack in the untar-
geted setting. The symbol ∗ indicates the surrogate model for generating the adversarial examples.
Method ϵ ResNet∗ Inception PNASNet SENet DenseNet MobilenNet Average
0.03 90.62 25.78 9.60 11.10 28.92 28.10 20.70
0.05 88.72 38.44 16.20 20.70 39.90 40.20 31.09AOA
0.1 88.94 62.40 33.00 44.00 60.34 72.10 54.37
0.03 61.26 20.00 10.18 10.54 20.10 32.86 18.74
0.05 77.68 37.26 23.28 24.78 49.48 54.80 37.92SI
0.1 91.90 66.10 53.50 56.82 78.66 83.96 67.81
0.03 74.46 16.06 8.02 12.08 29.82 34.12 20.02
0.05 75.58 25.46 25.62 22.56 42.66 50.42 33.34LinBP
0.1 84.84 45.12 33.00 45.50 64.46 81.44 53.90
0.03 84.00 25.32 14.96 17.48 38.80 39.30 27.17
0.05 87.16 38.56 27.24 31.16 53.70 56.30 41.39TAIG-S
0.1 91.52 61.32 51.30 57.02 76.46 83.28 65.88
0.03 92.92 34.32 24.14 24.10 49.12 48.48 36.03
0.05 96.48 53.64 44.02 46.36 68.06 66.86 55.79TAIG-R
0.1 98.94 79.16 75.98 76.48 89.22 90.24 82.22
A.3.2 COMPARISON WITH LINBP ON VGG19
Section 4.2 shows that LinBP performs the second-best among all the methods. Therefore, we com-
pare TAIG-R with LinBP using VGG19 as a surrogate model under ε = 16/255. LinBP is sensitive
to the choice of the position from where the network is modiﬁed. To ﬁnd the best position to start
the model modiﬁcation, we test all the possible position in VGG19 separately and generate adver-
sarial examples from these 16 different positions with 100 iterations. Then we use the six black-box
models to compare their performance. Table 9 gives the experimental results. We select SENet and
ResNet as two examples and show how the attack success rate of LinBP varies with the choice of
the position in VGG-19 in Fig. 4. Based on Table 9, we select the two modiﬁed positions with the
15
Published as a conference paper at ICLR 2022
Table 6: Attack success rate(%) of different methods in the untargeted setting. The symbol ∗ indi-
cates the surrogate model for generating the adversarial examples.
Method ε ResNet∗ Inception PNASNet SENet DenseNet MobileNet Average
AOA
4/255 99.80 10.64 1.50 2.64 11.18 12.34 7.66
8/255 99.86 20.50 4.44 6.98 22.36 24.16 15.69
16/255 99.78 40.70 11.50 18.92 40.78 48.44 32.07
SI
4/255 99.64 8.84 3.88 5.42 19.10 20.50 11.55
8/255 100.00 20.82 11.76 15.90 41.12 42.74 26.47
16/255 100.00 44.82 32.06 42.06 71.72 69.82 52.10
LinBP
4/255 99.98 8.78 6.60 12.20 25.04 27.32 15.99
8/255 100.00 29.98 27.26 43.40 64.88 64.68 46.04
16/255 100.00 74.30 73.98 88.50 94.78 94.00 85.11
TAIG-S
4/255 99.98 10.10 4.54 6.60 21.62 25.02 13.58
8/255 100.00 26.14 15.02 22.64 49.80 52.74 33.27
16/255 100.00 55.34 43.04 57.86 82.08 80.66 63.80
TAIG-R
4/255 99.96 17.04 8.66 11.60 35.38 37.28 21.99
8/255 100.00 45.44 34.00 41.62 73.72 73.86 53.73
16/255 100.00 84.30 78.82 84.72 97.00 95.90 88.15
Table 7: Attack success rate(%) of different methods using IFGSM in the targeted setting. The
symbol ∗ indicates the surrogate model for generating the adversarial examples.
Method ϵ ResNet∗ Inception PNASNet SENet DenseNet MobilenNet Average
0.03 99.36 0.00 0.00 0.00 0.04 0.08 0.02
0.05 99.98 0.14 0.12 0.14 0.70 0.28 0.28SI
0.10 100.00 0.48 0.00 0.98 2.60 1.02 1.02
0.03 99.00 0.08 0.34 0.78 1.56 0.76 0.70
0.05 99.58 0.94 2.00 3.58 6.90 3.56 3.40LinBP
0.10 99.48 5.58 8.22 9.18 18.58 8.96 10.10
0.03 98.06 0.02 0.04 0.12 0.76 0.34 0.26
0.05 98.28 0.42 0.66 0.98 3.46 1.76 1.46TAIG-S
0.10 98.36 1.86 3.52 4.74 11.30 4.34 5.15
0.03 98.06 0.62 1.18 1.16 4.52 2.58 2.01
0.05 98.32 4.66 7.26 7.08 18.54 9.60 9.43TAIG-R
0.10 98.04 17.00 31.12 20.48 40.98 20.56 26.03
best performance and use them to generate adversarial examples with 3000 gradient calculations.
The results are listed in Table 10.
A.3.3 COMPARISON WITH VT AND ADMIX
In this section, we compare TAIG-R with Admix (Wang et al., 2021) and VT (Wang & He, 2021),
which use other back-end methods. Admix uses MIFGSM as the basic iteration method (MI-Admix)
and VT has two different versions NI-VT and MI-VT, which use MIFGSM and NIFGSM as their
back-end methods respectively. VT and Admix both use InceptionV3 as the surrogate model in their
study and they also provided 1000 images used in their evaluation. ε was set to 16/255 in their
experiment. Thus, we run TAIG-R on InceptionV3 on the same 1000 images they used under the
same value of ε. All the methods are run with 3000 gradient calculations. Table 11 lists the attack
success rate of these methods on different models and shows that TAIG-R outperforms MI-Admix,
MI-VT, and NI-VT in all the models. NI-VT is slightly better than MI-VT. As NI-VT performs the
best, we further run NI-VT on the 5000 images used in our evaluation with ResNet50 as a surrogate
model under different ε and the results are listed in Table 12.
A.4 COMBINATIONS WITH OTHER METHODS
In Section 4.3, LinBP, DI, and ILA with different back-end attacks are investigated under ε =
0.03, 0.05, 0.1. In this section, we provide the experimental results of the same setting under
16
Published as a conference paper at ICLR 2022
Table 8: Attack success rate(%) of different methods under the same number of gradient calculations
with TAIG-S and TAIG-R using IFGSM in the untargeted setting. The symbol ∗ indicates the
surrogate model for generating the adversarial examples.
Methods ε
Number of
gradient
calculations
ResNet∗ Inception Pnasnet Senet Densenet Mobilenet Average
SI
4/255 600 99.90 8.12 3.58 4.90 17.34 19.42 10.67
8/255 1500 100.00 20.40 11.12 16.12 40.04 42.54 26.04
16/255 3000 100.00 48.48 35.68 48.96 73.92 72.84 55.98
0.03 600 100.00 22.28 12.06 17.80 42.28 44.38 27.76
0.05 1500 100.00 39.40 26.68 37.48 64.78 65.10 46.69
0.1 3000 100.00 68.68 61.26 72.56 88.66 87.56 75.74
LinBP
4/255 600 99.98 8.70 6.30 11.70 24.72 26.62 15.61
8/255 1500 100.00 29.52 27.10 43.16 64.12 63.22 45.42
16/255 3000 100.00 74.02 74.50 87.48 94.86 94.68 85.11
0.03 600 100.00 30.48 27.98 43.78 65.50 64.52 46.45
0.05 1500 100.00 61.80 59.40 77.80 89.28 88.78 75.41
0.1 3000 100.00 93.62 94.22 98.02 99.24 98.88 96.80
TAIG-S
4/255 600 99.98 10.10 4.54 6.60 21.62 25.02 13.58
8/255 1500 100.00 26.14 15.02 22.64 49.80 52.74 33.27
16/255 3000 100.00 55.34 43.04 57.86 82.08 80.66 63.80
0.03 600 100.00 24.98 14.06 20.32 48.66 50.56 31.72
0.05 1500 100.00 43.56 30.68 42.74 71.92 71.76 52.13
0.1 3000 100.00 69.68 60.06 74.78 91.54 89.70 77.15
TAIG-R
4/255 600 99.96 17.04 8.66 11.60 35.38 37.28 21.99
8/255 1500 100.00 45.44 34.00 41.62 73.72 73.86 53.73
16/255 3000 100.00 84.30 78.82 84.72 97.00 95.90 88.15
0.03 600 100.00 46.06 33.82 40.14 72.52 71.58 52.82
0.05 1500 100.00 74.22 66.30 73.46 93.62 91.56 79.83
0.1 3000 100.00 95.18 94.50 96.02 99.60 99.20 96.90
Figure 4: An illustration of how the attack success rate of LinBP varies with the choice of the
position in VGG19.
ε = 4/255, 8/255, 16/255. The results are given in Table 13. It demonstrates that TAIG-R and
TAIG-S improve the transferability of other methods. Besides, the same combinations are also ex-
amined in the target setting and the experimental results are listed in Table 14. It demonstrates that
TAIG-S and TAIG-R also improve the transferability of different methods in target attacks. How-
ever, the combinations of TAIG-S and TAIG-R with other methods do not consistently improve the
performance of TAIG-S and TAIG-R, which is different from the observations in untargeted attacks.
Through the comparison of Table 7 and Table 14, it is noted that the transferability of TAIG-R would
17
Published as a conference paper at ICLR 2022
Table 9: Attack success rate(%) of different modiﬁcation position of LinBP in the untargeted set-
ting. The surrogate model is VGG19 and the attack success rate is computed from 100 gradient
calculations.
LinBP Poistion ResNet Inception PNASNet SENet DenseNet MobileNet Average
1 35.71 20.67 9.19 17.76 24.52 47.48 25.89
2 37.81 19.76 10.19 19.05 25.92 49.38 27.02
3 44.67 20.38 10.10 20.86 27.05 54.57 29.61
4 45.29 14.14 7.00 18.86 23.05 51.81 26.69
5 40.57 18.33 10.57 22.00 27.95 55.24 29.11
6 46.71 24.52 11.19 22.38 38.71 65.62 34.86
7 25.57 22.24 13.29 15.71 28.19 54.21 26.54
8 32.14 19.05 11.33 21.29 28.05 53.81 27.61
9 23.71 16.86 20.05 31.57 54.76 27.95 29.15
10 74.90 56.10 53.48 58.90 70.48 82.29 66.03
11 30.62 23.10 16.48 24.14 32.19 51.43 29.66
12 66.71 47.19 45.57 56.00 63.76 75.24 59.08
13 51.71 35.24 32.00 46.10 51.57 65.52 47.02
14 74.43 49.10 58.57 67.10 71.38 81.10 66.95
15 62.19 37.81 43.33 53.76 59.00 74.52 55.10
16 69.52 43.57 53.00 59.52 66.10 77.52 61.54
Table 10: Attack success rate(%) of LinBP using the best two modiﬁed VGG19 as a surrogate model.
The attack success rate is computed from 3000 gradient calculations.
LinBP Poistion ResNet Inception PNASNet SENet DenseNet MobileNet Average
10 83.16 67.70 64.76 67.68 80.74 88.12 75.36
14 79.32 51.58 59.80 73.42 74.32 85.70 70.69
TAIG-R 93.96 84.70 86.20 86.88 93.64 96.24 90.27
be harmed when combined with other methods in the target setting. And the performance of TAIG-S
will decrease when combined with ILA in the target setting.
A.5 EVALUATION ON ADVANCED DEFENSE MODEL BASED ON DETECTION
In this section, we evaluate the performance of TAIG-S and TAIG-R on two advanced defense
models based on adversarial image detection. These two methods are Feature squeezing (FS (Xu
et al., 2018)) and Turning a Weakness into a Strength (TWS Hu et al. (2019)). We use their default
settings and examine their detection rate on the different methods. For each of the methods, 5000
adversarial images generated under ε = 16/255 with 3000 gradient calculations are used in this
evaluation. The detection rate and the attack success rate after detection (ASRD) are listed in Table
15. The ASRD is deﬁned as the number of successful attacks over 5000. The detection rates of both
detectors on AOA are low, but the ASRD of AOA is the lowest one. Table 15 shows that TAIG-R
has the highest ASRD among all the methods.
Table 11: success rate(%) of VT and Admix using MIFGSM and NIFGSM in the untargeted set-
ting with ε = 16/255. The symbol ∗ indicates the surrogate model for generating the adversarial
examples.
Method Inception∗ PNASNet SENet DenseNet MobilenNet ResNet Average
MI-Admix 99.10 51.80 55.10 67.80 69.60 67.70 62.40
MI-VT 98.80 60.40 60.40 68.50 70.90 69.60 65.96
NI-VT 98.90 61.40 62.10 68.60 71.80 70.70 66.92
TAIG-R 100.00 65.30 64.60 79.90 82.90 79.80 74.50
18
Published as a conference paper at ICLR 2022
Table 12: Attack success rate(%) of NI-VT under the same number of gradient calculations with
TAIG-S and TAIG-R in the untargeted setting. The symbol ∗ indicates the surrogate model for
generating the adversarial examples.
Methods ε
Number of
gradient
calculations
ResNet∗ Inception Pnasnet Senet Densenet Mobilenet Average
NI-VT
4/255 600 94.40 14.06 6.16 5.88 16.12 23.54 13.15
8/255 1500 95.20 31.82 18.28 18.50 37.58 42.00 29.64
16/255 3000 96.20 61.22 46.56 47.78 65.16 70.10 58.16
0.03 600 95.40 32.94 18.62 18.90 38.40 42.68 30.31
0.05 1500 95.80 52.70 36.16 34.86 56.94 61.14 48.36
0.1 3000 96.70 79.88 71.42 68.23 83.20 84.66 77.48
TAIG-R
4/255 600 99.96 17.04 8.66 11.60 35.38 37.28 21.99
8/255 1500 100.00 45.44 34.00 41.62 73.72 73.86 53.73
16/255 3000 100.00 84.30 78.82 84.72 97.00 95.90 88.15
0.03 600 100.00 46.06 33.82 40.14 72.52 71.58 52.82
0.05 1500 100.00 74.22 66.30 73.46 93.62 91.56 79.83
0.1 3000 100.00 95.18 94.50 96.02 99.60 99.20 96.90
Table 13: Attack success rate(%) of different combinations in the untargeted setting. The symbol ∗
indicates the surrogate model for generating adversarial examples.
Method ϵ ResNet∗ Inception Pnasnet Senet Densenet Mobilenet Average
ILA+
IFGSM
4/255 99.98 10.28 7.96 12.64 24.68 27.82 16.68
8/255 100.00 27.16 26.08 38.94 55.84 58.42 41.29
16/255 99.96 61.74 61.80 78.72 86.66 88.24 75.43
ILA+
TAIG-S
4/255 99.94 11.96 6.78 13.32 27.84 32.26 18.43
8/255 100.00 36.00 28.62 47.98 68.98 69.52 50.22
16/255 100.00 75.98 72.76 88.62 95.06 95.18 85.52
ILA+
TAIG-R
4/255 99.96 14.66 9.06 15.68 33.74 36.54 21.94
8/255 100.00 42.56 35.10 52.14 73.82 74.68 55.66
16/255 100.00 83.10 80.62 90.98 97.18 96.90 89.76
LinBP+
IFGSM
4/255 99.96 10.08 6.82 11.76 27.50 29.42 17.12
8/255 100.00 30.48 27.82 41.66 64.90 65.14 46.00
16/255 100.00 72.38 72.50 85.28 94.12 93.88 83.63
Linbp+
TAIG-S
4/255 99.66 14.30 7.32 12.32 33.88 36.96 20.96
8/255 99.9 50.66 37.14 51.12 80.40 79.62 59.79
16/255 99.98 91.58 87.92 93.24 99.10 98.44 94.06
Linbp+
TAIG-R
4/255 99.70 21.24 12.52 18.10 43.12 46.46 28.29
8/255 99.98 62.94 50.96 63.72 87.96 86.36 70.39
16/255 99.98 95.52 94.20 96.78 99.58 99.08 97.03
DI+
MIFGSM
4/255 99.94 8.56 5.80 7.08 19.80 20.98 12.44
8/255 100.00 18.55 15.20 20.32 41.72 41.08 27.37
16/255 100.00 39.32 38.12 47.74 70.06 68.00 52.65
DI+
MTAIG-S
4/255 99.98 14.22 6.74 9.64 29.44 31.62 18.33
8/255 100.00 35.76 22.60 31.56 61.40 62.00 42.66
16/255 100.00 68.32 57.68 69.16 89.44 88.24 74.57
DI+
MTAIG-R
4/255 99.96 21.32 12.26 15.30 40.62 43.38 26.58
8/255 100.00 55.48 42.88 48.92 80.12 78.54 61.19
16/255 100.00 89.50 85.72 89.16 98.00 97.26 91.93
A.6 ABLATION STUDY
In this section, we investigate the inﬂuence of the number of sampling points. In this experiment, ε is
set to 8/255 and 1000 images are sampled from the 5000 images used in the evaluation. (Sundarara-
jan et al., 2017) pointed out that the sampling points between 20 to 300 are enough to approximate
the integral. Following Sundararajan et al.’s suggestion, the number of sampling points S for TAIG-
S starts from 20 with an increment of 10 in each of the tests. We ﬁnd that with the increase of the
19
Published as a conference paper at ICLR 2022
Table 14: Attack success rate(%) of different combinations in the target setting. The symbol ∗
indicates the surrogate model for generating adversarial examples.
Method ε ResNet∗ Inception PNASNet SENet DenseNet MobilenNet Average
0.03 58.86 0.10 0.10 0.26 0.50 0.30 0.25
0.05 28.90 0.30 0.46 0.50 1.20 0.70 0.63ILA+ IFGSM 0.10 9.14 0.98 1.24 0.92 1.76 0.58 1.10
0.03 63.34 0.32 0.72 0.86 2.34 1.10 1.07
0.05 54.28 1.50 2.72 2.06 5.56 1.86 2.74ILA+ TAIG-S 0.10 25.16 3.70 6.00 2.36 6.92 1.68 4.13
0.03 69.40 0.60 1.08 1.10 3.38 1.56 1.54
0.05 62.92 2.74 5.38 3.58 9.36 2.80 4.77ILA+ TAIG-R 0.10 34.44 6.76 14.08 4.24 11.20 2.68 7.79
0.03 98.68 0.04 0.10 0.28 1.02 0.58 0.40
0.05 99.60 0.60 1.42 2.36 5.90 3.14 2.68LinBP+ IFGSM 0.10 99.60 4.84 7.96 9.54 17.52 9.18 9.81
0.03 67.40 0.50 0.72 0.74 3.90 1.78 1.53
0.05 68.66 3.82 4.60 5.40 13.56 6.20 6.72Linbp+ TAIG-S 0.10 65.42 11.50 15.28 11.02 23.20 12.32 14.66
0.03 62.54 1.18 1.56 1.80 6.64 3.48 2.93
0.05 62.62 5.40 7.06 6.74 15.70 8.20 8.62Linbp+ TAIG-R 0.10 51.98 10.34 13.58 9.30 19.90 10.76 12.78
0.03 99.84 0.02 0.02 0.02 0.08 0.16 0.06
0.05 100.00 0.02 0.10 0.20 0.28 0.18 0.16DI+ MIFGSM 0.10 100.00 0.28 0.72 0.88 1.66 0.56 0.82
0.03 98.22 0.20 0.18 0.30 1.40 0.84 0.58
0.05 98.36 0.84 1.02 1.36 4.50 1.94 1.93DI+ MTAIG-S 0.10 98.32 3.22 5.02 5.00 12.50 4.28 6.00
0.03 97.66 0.92 1.36 1.34 5.08 2.54 2.25
0.05 98.30 4.94 7.22 6.46 18.42 8.40 9.09DI+ MTAIG-R 0.10 98.14 17.58 29.40 18.88 38.66 18.70 24.64
Table 15: The detection rate(%) and attack success rate after detection (ASRD %) of different
methods.
Detector TWS FS
Method Detection rate ASRD Detection rate ASRD
AOA 5.72 31.66 4.28 4.71
SI 14.8 41.72 10.02 20.20
NI-VT 16.04 54.26 7.02 51.82
LinBP 49.46 31.36 15.04 57.58
TAIG-S 21.24 46.24 11.98 29.86
TAIG-R 21.16 68.52 12.22 67.58
number of sampling points, the attack success rate of TAIG-S only slightly ﬂuctuates. Thus, we
stop it at 70 sampling points and the results are listed in Table 16. For TAIG-R, we follow the same
setting. The number of turning points E also starts from 20 with an increment of 10 in each of
the tests. And each of the segments in the path is estimated by one sampling point. We ﬁnd that
the attack success rate is slightly improved when the number of turning points increases. But the
improvement becomes slow when the number of turning points is larger than 50. The results are
listed in Table 17. To study the inﬂuence of the number of sampling points S in each line segment,
we ﬁx the turning points E to 20 and change S from 1 to 5. With the increase of sampling points,
the success attack success rate has slight improvements. The results are listed in Table 18.
A.7 PERCEPTUAL EVALUATION
In this section, we provide the perceptual evaluation of different methods on seven full reference
objective quality metrics, namely: Root Mean Square Error (RMSE), L0 distance, Peak-Signal-to-
Noise-Ratio (PSNR), Structural Similarity Index (SSIM) (Wang et al., 2004), Visual Information
20
Published as a conference paper at ICLR 2022
Table 16: Attack success rate(%) of TAIG-S under different S in the untargeted setting. The symbol
∗ indicates the surrogate model for generating adversarial examples.
S ResNet∗ Inception PNASNet SENet DenseNet MobileNet Average
20 100.00 25.00 15.50 23.70 50.40 52.80 33.48
30 100.00 25.70 15.40 23.50 50.70 52.70 33.60
40 100.00 25.70 14.60 25.60 50.80 52.80 33.90
50 100.00 25.30 15.40 24.40 49.60 51.80 33.30
60 100.00 25.80 14.70 22.80 50.90 53.00 33.44
70 100.00 24.70 15.60 24.00 49.20 52.90 33.28
Table 17: Attack success rate(%) of TAIG-R under different E in the untargeted setting. The symbol
∗ indicates the surrogate model for generating adversarial examples.
E ResNet∗ Inception PNASNet SENet DenseNet MobileNet Average
20 100.00 44.50 34.70 42.10 71.20 72.60 53.02
30 100.00 45.50 36.20 44.60 73.10 73.70 54.62
40 100.00 46.60 36.10 43.90 74.20 75.00 55.16
50 100.00 47.50 36.40 45.70 75.70 75.30 56.12
60 100.00 48.30 36.80 44.80 75.30 75.90 56.22
70 100.00 47.80 37.30 44.50 75.60 75.00 56.04
80 100.00 47.50 37.40 46.10 76.10 75.50 56.52
90 100.00 48.30 37.50 45.70 76.70 76.10 56.86
100 100.00 47.40 37.50 45.90 77.20 76.30 56.86
150 100.00 47.70 37.90 46.00 76.30 76.40 56.86
200 100.00 47.40 37.90 46.00 77.40 75.70 56.88
Fidelity (VIFP) (Sheikh & Bovik, 2006), Multi-Scale SSIM index (MS-SSIM) (Wang et al., 2003),
Universal Quality Index (UQI) (Wang & Bovik, 2002). 1000 images are used in this evaluation. The
results are listed in Table 19. It shows that these methods perform similarly and TAIG-S is slightly
better than the others.
Table 18: Attack success rate(%) of TAIG-R under different S for E = 20 in the untargeted setting.
The symbol ∗ indicates the surrogate model for generating adversarial examples.
S ResNet∗ Inception PNASNet SENet DenseNet MobileNet Average
1 100.00 44.50 34.70 42.10 71.20 72.60 53.02
2 100.00 45.70 34.10 41.90 73.10 72.60 53.48
3 100.00 45.60 35.60 43.90 74.00 74.10 54.64
4 100.00 45.40 34.80 43.30 74.20 74.00 54.34
5 100.00 46.90 35.20 44.80 75.50 74.40 55.36
21
Published as a conference paper at ICLR 2022
Table 19: Perceptual evaluation of different methods on reference objective quality metrics. The
upward pointing arrow indicates that higher is better and the downward pointing arrow indicates
that lower is better.
Methods ε L0↓ SSIM↑ RMSE↓ PSNR↑ UQI↑ VIFP↑ MS-SSIM↑
8/255 0.968 0.913 0.027 31.36 0.973 0.988 0.969AOA 16/255 0.979 0.751 0.054 25.41 0.948 0.973 0.910
8/255 0.973 0.921 0.026 31.65 0.975 0.981 0.971SI 16/255 0.977 0.779 0.050 25.98 0.952 0.968 0.918
8/255 0.958 0.937 0.024 32.49 0.975 0.993 0.969NI-VT 16/255 0.966 0.824 0.045 27.02 0.955 0.987 0.911
8/255 0.978 0.919 0.026 31.55 0.975 0.967 0.972LinBP 16/255 0.983 0.767 0.052 25.76 0.950 0.923 0.914
8/255 0.921 0.940 0.023 32.66 0.981 0.991 0.978TAIG-S 16/255 0.937 0.846 0.041 27.67 0.965 0.995 0.942
8/255 0.952 0.931 0.025 31.96 0.976 0.987 0.968TAIG-R 16/255 0.968 0.805 0.049 26.16 0.953 0.997 0.906
22
Published as a conference paper at ICLR 2022
A.8 VISUALIZATION OF IG AND RIG
In this section, we provide more IG and RIG of different images. Fig. 5 is original images used in
the visualization. Fig. 6 and Fig. 7 are the IG and RIG of Fig. 5(a) and Fig. 5(b) from different
networks. Fig. 8 and Fig. 9 are the IG and RIG of Fig. 5(c) and Fig. 5(d) before and after attacks.
(a)
 (b)
 (c)
 (d)
Figure 5: Original images.
(a) IG
(b) RIG
Figure 6: The IG and RIG of Fig. 5(a) from ResNet, MobileNet, SENet and Inception, from left to
right.
23
Published as a conference paper at ICLR 2022
(a) IG
 (b) RIG
Figure 7: The IG and RIG of Fig. 5(b) from ResNet, MobileNet, SENet and Inception, from top to
bottom.
24
Published as a conference paper at ICLR 2022
(a) Orignal image
(b) TAIG-S attack
(c) TAIG-R attack
Figure 8: The IG and RIG of (a) the original image in Fig. 5(c), (b) the image after TAIG-S attack
and (c) the image after TAIG-R attack. The left column is IG and the right column is RIG.
25
Published as a conference paper at ICLR 2022
(a) Orignal image
(b) TAIG-S attack
(c) TAIG-R attack
Figure 9: The IG and RIG of (a) the original image in Fig. 5(d), (b) the image after TAIG-S attack
and (c) the image after TAIG-R attack. The left column is IG and the right column is RIG.
26
```

## 原文图表

![page-17-image-01.png · PDF 第 17 页](assets/page-17-image-01.png)
![page-23-image-01.png · PDF 第 23 页](assets/page-23-image-01.png)
![page-23-image-02.png · PDF 第 23 页](assets/page-23-image-02.png)
![page-23-image-03.png · PDF 第 23 页](assets/page-23-image-03.png)
![page-23-image-04.png · PDF 第 23 页](assets/page-23-image-04.png)
![page-23-image-05.png · PDF 第 23 页](assets/page-23-image-05.png)
![page-23-image-06.png · PDF 第 23 页](assets/page-23-image-06.png)
![page-23-image-07.png · PDF 第 23 页](assets/page-23-image-07.png)
![page-23-image-08.png · PDF 第 23 页](assets/page-23-image-08.png)
![page-23-image-09.png · PDF 第 23 页](assets/page-23-image-09.png)
![page-23-image-10.png · PDF 第 23 页](assets/page-23-image-10.png)
![page-23-image-11.png · PDF 第 23 页](assets/page-23-image-11.png)
![page-23-image-12.png · PDF 第 23 页](assets/page-23-image-12.png)
![page-24-image-01.png · PDF 第 24 页](assets/page-24-image-01.png)
![page-24-image-02.png · PDF 第 24 页](assets/page-24-image-02.png)
![page-24-image-03.png · PDF 第 24 页](assets/page-24-image-03.png)
![page-24-image-04.png · PDF 第 24 页](assets/page-24-image-04.png)
![page-24-image-05.png · PDF 第 24 页](assets/page-24-image-05.png)
![page-24-image-06.png · PDF 第 24 页](assets/page-24-image-06.png)
![page-24-image-07.png · PDF 第 24 页](assets/page-24-image-07.png)
![page-24-image-08.png · PDF 第 24 页](assets/page-24-image-08.png)
![page-25-image-01.png · PDF 第 25 页](assets/page-25-image-01.png)
![page-25-image-02.png · PDF 第 25 页](assets/page-25-image-02.png)
![page-25-image-03.png · PDF 第 25 页](assets/page-25-image-03.png)
![page-25-image-04.png · PDF 第 25 页](assets/page-25-image-04.png)
![page-25-image-05.png · PDF 第 25 页](assets/page-25-image-05.png)
![page-25-image-06.png · PDF 第 25 页](assets/page-25-image-06.png)
![page-26-image-01.png · PDF 第 26 页](assets/page-26-image-01.png)
![page-26-image-02.png · PDF 第 26 页](assets/page-26-image-02.png)
![page-26-image-03.png · PDF 第 26 页](assets/page-26-image-03.png)
![page-26-image-04.png · PDF 第 26 页](assets/page-26-image-04.png)
![page-26-image-05.png · PDF 第 26 页](assets/page-26-image-05.png)
![page-26-image-06.png · PDF 第 26 页](assets/page-26-image-06.png)

<!-- pdf-extraction:end -->
