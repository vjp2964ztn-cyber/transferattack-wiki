---
type: Advanced objective
title: Appendix
description: Appendix 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Disrupting Semantic and Abstract Features for Better Adversarial Transferability
section: appendix
resource: paper.pdf#page=11
sources:
- id: pdf
  resource: paper.pdf#page=11
  title: 原始 PDF
related:
- reference.md
---

# Appendix

[查看原始 PDF](paper.pdf#page=11)

<!-- pdf-extraction:start -->

## 原文

```text
Disrupting Semantic and Abstract Features for Better Adversarial Transferability MM ’25, October 27–31, 2025, Dublin, Ireland
A FURTHER EVALUATIONS
In this section, we provide more experimental results to evaluate
the proposed SAFER comprehensively. The experiments maintain
the same experimental setup as in the main body of the paper.
Evaluation on ViT models. To better validate the superiority
of our approach, in addition to attacking five different ViT models
using the adversarial samples generated on the Inc-v3 model, we
also evaluate the success rates of the attacks on the adversarial
samples generated on Inc-v4, Res-152, and VGG-16, respectively.
As shown in Tab. 6, we can observe that our proposed SAFER can
generate more transferable adversarial samples on different source
models. On average, SAFER outperforms the best baseline with a
clear margin of 2.5%, 3.5%, and 3.7% on Inc-v4, Res-152, and VGG-16,
respectively. When using Res-152 as the source model and Swin-T
as the target model, our proposed method is able to outperform the
best baseline method in terms of attack success rate by 5.4%. These
results can be more evidence of the superiority of our proposed
method.
Table 6: Attack success rates (%) on five popular ViT models.
The adversarial examples are generated on Inc-v4, Resnet-
152, and VGG-16, respectively. The best results are in bold.
Model Attack PiT-B CaiT-S DeiT-B Visformer-S Swin-T
Inc-v4
MIM 20.2 19.0 16.0 25.0 27.0
FIA 40.0 38.2 31.2 54.8 51.0
RPA 46.5 47.2 40.5 60.7 57.5
NAA 48.8 48.0 43.2 57.5 57.8
SAFER 51.2 50.2 44.8 61.5 60.2
Res-152
MIM 20.8 20.0 18.8 29.2 27.7
FIA 35.5 37.0 33.8 54.2 48.8
RPA 45.2 42.0 41.5 60.7 56.5
NAA 46.8 48.8 46.0 61.3 58.8
SAFER 50.8 51.5 47.8 65.0 64.2
VGG-16
MIM 47.8 54.2 54.0 65.5 60.0
FIA 57.2 69.8 68.5 84.8 69.0
RPA 70.2 78.8 77.5 92.5 80.2
NAA 74.2 76.5 76.5 87.8 83.2
SAFER 74.5 83.5 82.5 93.2 83.2
Evaluation on defense methods. Following the same experi-
mental setup in the main body of the paper using the eight defense
mechanisms, we further report the attack success rate of the ad-
versarial examples generated on three additional source models
including Inc-v4, Res-152, and VGG-16 in Tab. 7. Our proposed
SAFER achieves the highest attack success rates among all the
tested methods when attacking eight different defense methods.
Compared with the best results obtained from four baseline meth-
ods, there is a significant margin between the results of our method
and the best ones. On Inc-v4, Res-152, and VGG-16, our method is
able to outperform the best results among the baseline method by
2.6%, 2.8%, and 3.3% on average, respectively. Specifically, SAFER
outperforms the best baseline method with an obvious margin
from 0.5% to 7.0% when the adversarial examples are generated on
the Res-152. The experimental results fully demonstrate that our
proposed method can pose an effective threat to existing defense
methods.
Table 7: Attack success rates (%) on eight advanced defense
methods. The adversarial examples are generated on Inc-v4,
Res-152, and VGG-16, respectively. Best results are in bold.
Model Attack HGD R&P NIPS-r3 JPEG Bit-Red FD RS NRP
Inc-v4
MIM 7.1 10.7 13.5 30.2 25.9 42.6 28.3 6.8
FIA 17.2 21.2 30.2 69.8 52.3 64.2 32.3 7.2
RPA 23.8 25.8 36.8 73.9 57.6 65.4 31.9 12.7
NAA 29.2 32.0 40.1 74.6 57.9 66.8 31.9 17.2
SAFER 30.1 34.8 43.0 79.8 61.4 68.7 33.4 19.3
Res-152
MIM 15.8 14.7 16.7 37.6 30.5 47.6 29.6 10.3
FIA 34.5 30.5 40.6 76.2 56.1 70.6 35.4 15.6
RPA 42.3 38.1 49.4 79.6 59.4 76.4 35.5 19.8
NAA 49.4 45.8 53.1 80.3 60.3 78.3 35.8 21.3
SAFER 50.9 46.3 54.7 84.6 67.3 81.9 36.5 24.0
VGG-16
MIM 75.2 51.9 80.3 88.6 82.3 85.4 34.8 28.9
FIA 89.3 72.3 89.9 90.4 86.6 86.8 37.9 36.4
RPA 92.8 80.9 93.6 94.3 89.7 89.1 43.5 38.7
NAA 89.6 76.8 92.6 93.4 87.8 90 42.3 37.1
SAFER 93.6 84.8 98.2 98.7 92.3 93.4 48.1 39.4
Evaluation on gradient-based attacks Gradient-based attacks
are an essential part of transfer-based attacks and have received ex-
tensive research and attention. To further validate the compatibility
of our proposed method, we select three representative gradient-
based methods, i.e., EMI [46], GMI [42], and VMI [44], as the back-
bone attacks integrated into the feature-level attacks. We follow
the default settings in these works and choose Inc-v3 as the source
model. As shown in Tab. 8, though the combination of our method
results in a marginal reduction in the white-box attack success
rates, a notable increment is observed in the attack success rate
within black-box conditions. Compared to other baseline methods,
our method SAFER achieves higher attack success rates and sur-
passes the best baseline method by 4.7%, 3.5%, and 3.1% for EMI,
GMI, and VMI. These results highlight the good transferability and
compatibility of our proposed method SAFER.
Evaluation on input transformation-based attacks. We per-
form more comprehensive experiments on the baseline methods and
our method SAFER when combined with three input transformation-
based methods, including DIM, Admix, and SSA. The experimental
setting is kept the same as in the main body. We test the attack
success rates of the adversarial samples generated on Inc-v4, Res-
152, and VGG-16 models. The results are respectively illustrated in
Fig. 7, 8, and 9. We can observe that SAFER consistently achieves
comparable performance with the baseline methods in most cases.
Specifically, when utilizing the VGG-16 model as the source model
and IncRes-v2ens as the target model, our method achieves higher
attack success rates, with an improvement margin ranging from
1.9% to 2.2% over the best-performing baseline method. Consider-
ing that the IncRes-v2ens model has the best robustness among all
the target models, this is a good indication of the effectiveness of
our approach. Such superior results further validate SAFER’s good
compatibility with various input transformation-based attacks and
deep models.
MM ’25, October 27–31, 2025, Dublin, Ireland Luo et al.
Table 8: Attack success rates (%) of various attacks when combined with three gradient optimization attacks, i.e., EMI, GMI, and
VMI. The adversarial examples are generated on Inc-v3. * indicates the white-box model. The best results are in bold.
Attack Inc-v3 Inc-v4 IncRes-v2 Res-152 VGG-16 Inc-v3ens3 Inc-v3ens4 IncRes-v2ens
EMI 100.0* 70.1 66.0 52.2 56.5 21.9 23.7 11.1
FIA-EMI 98.3* 85.1 82.2 75.7 75.4 39.8 41.3 22.7
RPA-EMI 97.9* 84.2 84.0 79.3 76.4 47.9 49.5 28.7
NAA-EMI 96.1* 83.2 81.2 75.3 75.6 54.2 56.1 36.4
SAFER-EMI 98.3* 87.1 87.1 80.3 82.1 56.2 57.0 37.3
GMI 100.0* 51.5 48.6 38.5 47.8 15.7 16.9 7.7
FIA-GMI 98.9* 87.5 84.3 79.0 76.9 34.4 36.3 18.1
RPA-GMI 98.4* 87.8 85.3 80.1 78.6 42.1 43.7 23.8
NAA-GMI 97.7* 85.9 83.8 77.8 75.9 48.4 50.1 31.7
SAFER-GMI 97.9* 88.3 87.8 81.7 81.1 50.2 49.8 31.2
VMI 100.0* 68.8 66.5 55.6 57.3 31.5 34.5 19.6
FIA-VMI 98.1* 87.1 83.8 78.3 78.2 50.2 51.4 31.9
RPA-VMI 97.8* 87.4 85.2 80.6 79.8 58.6 58.4 39.8
NAA-VMI 96.5* 85.3 83.4 77.6 77.6 60.0 60.5 45.8
SAFER-VMI 98.3* 88.5 86.4 81.0 81.8 64.7 64.7 47.2
B SAFER VS SSA
Although SAFER and SSA [26] use similar strategies to perturb
images in the frequency domain, there are still distinctions be-
tween them in three crucial aspects. Motivation. In contrast to
SSA, which aims to yield diverse spectrum saliency maps, SAFER
intends to disrupt the semantic and abstract features to calculate the
weight matrix for highlighting crucial features. Method. Different
from the approach of SSA, which introduces Gaussian noise and
scales the spectrum randomly, our method SAFER employs Self-
Mix within the frequency domain and applies BlockMix to the
benign image during the computation of the weight matrix. This
weight matrix serves as a fundamental component in constructing
a novel feature-level loss for crafting more transferable adversarial
examples. Performance. SAFER outperforms SSA with a margin of
11.1% and can be combined with SSA to achieve better performance
as in Fig. 3 (c).
C VISUALISATION
In this study, we aim to balance perturbation between abstract
and semantic features associated with high- and low-frequency
components, respectively. To better reveal this relationship and
provide insight into abstract and semantic content, we visualize
these aspects by selectively showing either high- or low-frequency
components. Given the input image dimension 299 × 299 × 3, we
designate the upper left square region within the frequency do-
mains, spanning from 0 to 𝜏, as low-frequency components, and
the remainder as high-frequency components, indicated as 𝜏 to
299, where we assign 𝜏 = 40, 100. The results are shown in Fig. 10.
Notably, images recovered from the low-frequency band exhibit
richer semantic information, whereas those recovered from the
high-frequency band portray intricate details, i.e. texture, edges etc.,
posing perceptual challenges as frequency rises. Furthermore, it is
observed that only a small portion of low-frequency components
can yield relatively high-quality images, further confirming that
low-frequency components occupy only a minor fraction of the
entire frequency spectrum.
Disrupting Semantic and Abstract Features for Better Adversarial Transferability MM ’25, October 27–31, 2025, Dublin, Ireland
Vanilla +FIA +RPA +NAA +SAFER
VGG-16Inc-v3 Inc-v4IncRes-v2Res-152Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens
20
40
60
80
100Attack success rates (%)
(a) DIM
VGG-16Inc-v3 Inc-v4IncRes-v2Res-152Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens
40
60
80
100Attack success rates (%)
(b) Admix
VGG-16Inc-v3 Inc-v4IncRes-v2Res-152Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens
20
40
60
80
100Attack success rates (%)
(c) SSA
Figure 7: Attack success rates (%) of various attacks when combined with three input transformation-based attacks, i.e., DIM,
Admix and SSA, respectively. The adversarial examples are generated on Inc-v4.
Vanilla +FIA +RPA +NAA +SAFER
VGG-16Inc-v3 Inc-v4IncRes-v2Res-152Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens
20
40
60
80
100Attack success rates (%)
(a) DIM
VGG-16Inc-v3 Inc-v4IncRes-v2Res-152Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens
20
40
60
80
100Attack success rates (%)
(b) Admix
VGG-16Inc-v3 Inc-v4IncRes-v2Res-152Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens
40
60
80
100Attack success rates (%)
(c) SSA
Figure 8: Attack success rates (%) of various attacks when combined with three input transformation-based attacks, i.e., DIM,
Admix and SSA, respectively. The adversarial examples are generated on Res-152.
Vanilla +FIA +RPA +NAA +SAFER
VGG-16Inc-v3 Inc-v4IncRes-v2Res-152Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens
70
80
90
100Attack success rates (%)
(a) DIM
VGG-16Inc-v3 Inc-v4IncRes-v2Res-152Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens
80
90
100Attack success rates (%)
(b) Admix
VGG-16Inc-v3 Inc-v4IncRes-v2Res-152Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens
80
90
100Attack success rates (%)
(c) SSA
Figure 9: Attack success rates (%) of various attacks when combined with three input transformation-based attacks, i.e., DIM,
Admix and SSA, respectively. The adversarial examples are generated on VGG-16.
MM ’25, October 27–31, 2025, Dublin, Ireland Luo et al.
Original Image
 L-Freq. 0-40
 H-Freq. 40-299
 L-Freq. 0-100
 H-Freq. 100-299
Original Image
 L-Freq. 0-40
 H-Freq. 40-299
 L-Freq. 0-100
 H-Freq. 100-299
Original Image
 L-Freq. 0-40
 H-Freq. 40-299
 L-Freq. 0-100
 H-Freq. 100-299
Original Image
 L-Freq. 0-40
 H-Freq. 40-299
 L-Freq. 0-100
 H-Freq. 100-299
Original Image
 L-Freq. 0-40
 H-Freq. 40-299
 L-Freq. 0-100
 H-Freq. 100-299
Figure 10: Visualization of high-frequency and low-frequency components, denoted as H-Freq and L-Freq, respectively.
```

## 原文图表

![page-14-image-01.png · PDF 第 14 页](assets/page-14-image-01.png)
![page-14-image-02.png · PDF 第 14 页](assets/page-14-image-02.png)
![page-14-image-03.png · PDF 第 14 页](assets/page-14-image-03.png)
![page-14-image-04.png · PDF 第 14 页](assets/page-14-image-04.png)
![page-14-image-05.png · PDF 第 14 页](assets/page-14-image-05.png)
![page-14-image-06.png · PDF 第 14 页](assets/page-14-image-06.png)
![page-14-image-07.png · PDF 第 14 页](assets/page-14-image-07.png)
![page-14-image-08.png · PDF 第 14 页](assets/page-14-image-08.png)
![page-14-image-09.png · PDF 第 14 页](assets/page-14-image-09.png)
![page-14-image-10.png · PDF 第 14 页](assets/page-14-image-10.png)
![page-14-image-11.png · PDF 第 14 页](assets/page-14-image-11.png)
![page-14-image-12.png · PDF 第 14 页](assets/page-14-image-12.png)
![page-14-image-13.png · PDF 第 14 页](assets/page-14-image-13.png)
![page-14-image-14.png · PDF 第 14 页](assets/page-14-image-14.png)
![page-14-image-15.png · PDF 第 14 页](assets/page-14-image-15.png)
![page-14-image-16.png · PDF 第 14 页](assets/page-14-image-16.png)
![page-14-image-17.png · PDF 第 14 页](assets/page-14-image-17.png)
![page-14-image-18.png · PDF 第 14 页](assets/page-14-image-18.png)
![page-14-image-19.png · PDF 第 14 页](assets/page-14-image-19.png)
![page-14-image-20.png · PDF 第 14 页](assets/page-14-image-20.png)
![page-14-image-21.png · PDF 第 14 页](assets/page-14-image-21.png)
![page-14-image-22.png · PDF 第 14 页](assets/page-14-image-22.png)
![page-14-image-23.png · PDF 第 14 页](assets/page-14-image-23.png)
![page-14-image-24.png · PDF 第 14 页](assets/page-14-image-24.png)
![page-14-image-25.png · PDF 第 14 页](assets/page-14-image-25.png)

<!-- pdf-extraction:end -->
