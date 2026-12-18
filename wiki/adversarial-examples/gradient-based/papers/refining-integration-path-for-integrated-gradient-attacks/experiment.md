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
  at: '2026-12-18T10:34:35+00:00'
paper_title: Improving Integrated Gradient-based Transferable Adversarial Examples by Refining the Integration
  Path
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2412.18844v1
  title: Improving Integrated Gradient-based Transferable Adversarial Examples by Refining the Integration
    Path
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
Experimental Settings
Dataset and attack baselines. Following many previous
works (Wang and He 2021; Zhu et al. 2023; Long et al.
2022), 1k images from the ILSVRC2012 (Russakovsky et al.
2015) validation set are adopted in our experiments. We
compare our MuMoDIG to the latest IG-based attack, MIG
(Ma et al. 2023), as well as state-of-the-art transferable at-
tacks with composite operations, such as SSA (Long et al.
2022), GRA (Zhu et al. 2023), and SIA (Wang, Zhang, and
Zhang 2023). All of them are equipped with multiple in-
put transformations or special gradient modifications based
on at least one transformation. Note that Path-Augmented
Method (PAM) (Zhang et al. 2023) and Neuron Attribution-
based Attack (NAA) (Zhang et al. 2022) are path-related but
not IG-based attacks, and detailed results in the Appendix
show the superiority of our MuMoDIG over them.
Parameters. Following the common practice, for all attacks,
we set the maximum attack iterations as K = 10, the maxi-
mum perturbation bound ϵ = 16, the step size α = 1.6, the
decay factor µ = 1.0 in the momentum. We set the position
factor λ = 0.65 and the region number NR = 2 in LBQ. For
a fair comparison, we set the number of total auxiliary inputs
N = 6 at each iteration for all attacks. Specifically, for our
50
60
70
80
90
6 12 18 25 50
Number
ASR (%)
MuMoDIG GRA MIG SIA SSA
Figure 6: Average success rates (%) when adjusting the
number of total auxiliary inputs N . The surrogate model is
RN-18, and target models are the remaining seven models.
Surrogate Attack CNNs ViTs
RN-18
SGM 61.0 36.4
MuMoDIG 90.0 62.3
MuMoDIG+SGM 91.1 66.3
PiT-T
PNAPO 58.7 55.5
MuMoDIG 81.4 79.4
MuMoDIG+PNAPO 83.4 82.0
Table 3: Attack success rates (%) of integrating MuMoDIG
with other attacks averaged on CNNs and ViTs.
MuMoDIG, we set NT = 6, NB = 1, and NI = 1 such that
N = NT · NB · NI = 6. All experiments are conducted on
an RTX 4060 GPU with 8GB of VRAM. Generating one im-
age (RN-18) for MIG, GRA, SSA, SIA, and our MuMoDIG
costs: 0.21s, 0.24s, 0.19s, 0.20s, and 0.28s, respectively.
Models and defenses. Surrogate models contain three
CNNs, i.e., RN-18 (He et al. 2016), DN-121 (Huang et al.
2017) and MN-v3 (Howard et al. 2017), and three ViTs, i.e.,
PiT-T (Heo et al. 2021), Deit-T (Touvron et al. 2021) and
Swin-T (Liu et al. 2021). Target models contain four CNNs,
i.e., RN-18, RN-101, RNX-50 (Xie et al. 2017), DN-121,
and four ViTs, i.e., ViT-B (Dosovitskiy et al. 2020), PiT-B,
Vis-S (Chen et al. 2021), and Swin-T.
Defenses include adversarial training (AT) (Tram`er et al.
2018), high-level representation guided denoiser (HGD)
(Liao et al. 2018), neural representation purifier (NRP)
(Naseer et al. 2020), Bit depth reduction (BDR) (Xu, Evans,
and Qi 2018), and JPEG compression (Guo et al. 2018). We
also use MuMoDIG to attack the online Baidu Cloud API.
Attack Results
MuMoDIG vs. other IG-based attacks. We first compare
our MuMoDIG and its intermediate versions with the lat-
est IG-based attack, MIG. Table 1 shows the results, which
fully support our claims in the above section. Specifically,
Insect
 13.1%
Necklace
 9.9%
Artware 6.7%
0.4%
0.3%
Snack
Bug
Original Prediction: Pottery (83.0%)
Window
 23.7%
Picture
 17.3%
Screen 11.7%
6.1%
0.5%
Painting
Printscreen
Original Prediction: Sailboat (86.0%)
Original Prediction: Train (84.3%)
Painting
 71.1%
Building
 55.7%
40.5%
24.4%
0.6%
Temple
Park
Watercolour
Original Prediction: Plush Toy (90.0%)
Apron
 9.4%
8.9%
Painting 6.4%
3.4%
0.3%
Towel
Cartoon Figure
Toy
Figure 7: Attack examples of our MuMoDIG on Baidu
Cloud API. RN-18 is the surrogate model. Results on 100
images show that our MuMoDIG achieves a high ASR of
91.0%, compared to 74.0% for GRA and 87.0% for SIA.
MuIG performs the worst, indicating that using arbitrary
multiple baselines even harms the transferability. MuMoIG
(NB = 1, NI = 6) and MuMoIG (NB = 6, NI = 6) exhibit
stronger performance than MIG, highlighting the effective-
ness of multiple integration paths. Lastly, MuMoDIG out-
performs MuMoDIGall, confirming that removing the non-
monotonic paths from the diversified paths is reasonable.
MuMoDIG vs. state-of-the-art transformation-based at-
tacks. Table 2 shows our MuMoDIG consistently outper-
forms other advanced attacks in almost all cases. For exam-
ple, when generating adversarial examples on MN-v3 and
attacking Swin-T, our MuMoDIG achieves an attack suc-
cess rate of 62.4%, which is 10.2% higher than the best of
the other attacks. In addition, when attacking models with
defenses, MuMoDIG still outperforms others in most cases.
Figure 6 further shows that the superiority of MuMoDIG is
consistent across varied N . Note that SIA (Wang, Zhang,
and Zhang 2023) applies different transformations to spe-
cific image blocks, while our composite random transfor-
mation applies fewer transformations to the entire image.
MuMoDIG integrated with other attacks. In addition to
the above transformation-based attacks, we integrate our
MuMoDIG with another typical type of transferable attack
that refines the surrogate model. Two such attacks are in-
volved, with SGM (Wu et al. 2020) targeting CNNs with
residual blocks and PNAPO (Wei et al. 2022) targeting ViTs.
From Table 3, our MuMoDIG can further boost the transfer-
ability when being integrated with these two attacks.
MuMoDIG on attacking a real-world system. To test the
practical usefulness of MuMoDIG, we finally consider a
challenging setting with the real-world visual system, the
Baidu Cloud API. As illustrated in Figure 7, for all tested ex-
amples, adding the perturbations causes the target system to
make incorrect predictions, despite the original predictions
being correct with high confidence.
Ablation Studies
We analyze the influence of four important parameters in
MuMoDIG on the attack performance. The surrogate is RN-
Type/Number 1 6 12 18 25 50
NI 59.2 66.8 67.0 67.1 66.9 67.9
NB 59.2 69.8 71.7 72.6 73.1 75.0
NT 59.2 74.2 77.2 79.0 80.8 82.8
Table 4: Ablation studies about the interpolation point num-
ber NI , baseline number NB , or sampled transformation
number NT . Results are averaged on seven target models.
When one number is varied, the others are fixed as 1.
Type CNNs ViTs
NT = 1, NB = 1, NI = 6 84.7 53.3
NT = 1, NB = 2, NI = 3 85.8 56.5
NT = 1, NB = 3, NI = 2 87.3 57.0
NT = 1, NB = 6, NI = 1 86.6 57.2
NT = 2, NB = 1, NI = 3 88.1 57.8
NT = 2, NB = 3, NI = 1 88.4 58.8
NT = 3, NB = 1, NI = 2 89.0 59.9
NT = 3, NB = 2, NI = 1 89.4 61.1
NT = 6, NB = 1, NI = 1 90.0 62.3
Table 5: Ablation studies about combinations of the sampled
transformation number NT , baseline number NB , and inter-
polation point number NI , with N = NT · NB · NI = 6.
18, and the target CNNs are RN-101, DN-121, and RNX-50,
and ViTs are ViT-B, PiT-B, Visformer-S, and Swin-T.
The number of total auxiliary inputs N is calculated
by multiplying NI , NB , and NT . Table 4 shows that in-
creasing the number of either of these three types of aux-
iliary inputs can enhance the transferability. Specifically, in-
creasing NT is the most effective, while increasing NI is the
least effective. This is because the pixel variations of inter-
polated points are less diverse, as they only reflect pixel scal-
ing, which is more susceptible to overfitting to the surrogate
model. Results in Table 5 further support it with different
combinations of auxiliary inputs.
The position factor λ determines the position of the in-
terpolated points in each interval along the straight path. As
can be seen from Figure 8 (a), the attack performance is not
sensitive to this λ and a moderate λ = 0.65 leads to a satis-
factory attack performance.
The region number NR is a critical parameter in LBQ. A
large NR indicates that the produced baseline is close to the
input, whereas a small NR means that the generated base-
line is close to a black image baseline. Figure 8 (b) demon-
strates that transferability diminishes as NR increases. This
is because a larger NR makes the produced baseline closely
approximate the input. Therefore, the integration paths be-
come shorter, causing interpolated points along each path to
become more similar. This similarity leads to greater gra-
dient homogeneity, increasing the risk of overfitting to the
surrogate model and consequently reducing transferability.
Note that NR = 1 means the black image baseline.
The input transformation T may also influence the at-
tack performance. As can be seen from Table 6, removing
40
60
80
100
(a) Position Factor
ASR (%)
60
70
80
90
(b) Region Number
CNNs ViTs CNNs ViTs
0.55 0.6 0.65 0.7 0.75 0.9 1.00.40.2 10 20 30 40 50 60 7052
Figure 8: Ablation studies of (a) position factor λ and (b)
region number NR.
Transformation CNNs ViTs
Affine Transformation (AF) 82.1 53.1
Resizing&Padding (RP) 85.4 57.1
AF+Blur 83.1 51.2
RP+Blur 85.6 54.9
AF+Noise 85.6 55.5
RP+Noise 87.5 58.4
AF+RP (MuMoDIG) 90.0 62.3
Table 6: Ablation studies of the input transformation T .
either of the existing transformations or replacing it with an-
other, common transformation, such as blur or noise, will
decrease the transferability.
```

## 原文图表

![fig6-auxiliary-number.png · PDF 第 6 页](assets/fig6-auxiliary-number.png)
![fig7-baidu-api.png · PDF 第 6 页](assets/fig7-baidu-api.png)
![fig8-parameter-ablation.png · PDF 第 7 页](assets/fig8-parameter-ablation.png)
![page-06-image-01.png · PDF 第 6 页](assets/page-06-image-01.png)
![page-06-image-02.png · PDF 第 6 页](assets/page-06-image-02.png)
![page-06-image-03.png · PDF 第 6 页](assets/page-06-image-03.png)
![page-06-image-04.png · PDF 第 6 页](assets/page-06-image-04.png)

<!-- pdf-extraction:end -->
