---
type: Input transformation-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: human:vjp2964ztn-cyber
  at: '2026-12-07T07:22:45+00:00'
paper_title: Structure Invariant Transformation for better Adversarial Transferability
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
4. Experiment
In this section, we conduct extensive evaluations on Im-
ageNet dataset to validate the effectiveness of SIA.
4.1. Experimental Setting
Dataset. To align with previous works [10, 32, 53, 55],
we randomly sample 1, 000 images pertaining to 1, 000 cat-
egories from the ILSVRC 2012 validation set [40], which
are correctly classified by the adopted models.
Baselines. We compare our proposed SIA with five
competitive input transformation based attacks, namely
DIM [64], TIM [11], DEM [81], Admix [55], and SSA [36],
which are integrated into MI-FGSM [10]. We also integrate
the baseline methods with two model-specific approaches,
namely LinBP [19] and SGM [60].
Victim Models. We evaluate the attack performance
on two popular model architectures, namely Convolutional
Network Works, i.e., ResNet-18 [20], ResNet-101 [20],
ResNext-50 [65], DenseNet-121 [23], MobileNet [21], and
Transformers, i.e., Vision Transformer (ViT) [12] and Swin
Transfromer (Swin) [34]. Furthermore, we study several
SOTA defense methods, including one adversarial training
method, i.e., ensemble adversarially trained model (Inc-
v3ens) [48], the top-3 submissions in NIPS 2017 defense
competition, i.e., high-level representation guided denoiser
(HGD) [30], random resizing and padding (R&P) [63]
and NIPS-r31, three input pre-processing based defenses,
namely FD [35], JPEG [18] and Bit-Red [67], a certified
defense, i.e., randomized smoothing (RS) [8] and a deep
denoiser, i.e., neural representation purifier (NRP) [39].
Evaluation Settings. We follow MI-FGSM [10] with
the perturbation budget ϵ = 16, number of iteration T = 10,
step size α = ϵ/T = 1.6 and decay factor µ = 1. DIM [64]
adopts the transformation probability of 0.5 and TIM [11]
utilizes the Guassian kernel with the size of 7×7. DEM [81]
uses the resize ratios: [1.14, 1.27, 1.4, 1.53, 1.66]. Admix
admixes 3 images from other categories with the strength of
0.2 and 5 scaled images for each admixed image. SSA [36]
sets the turning factor as 0.5 and the standard deviation as
ϵ. SIA sets the splitting number s = 3 and number of trans-
formed images for gradient calculation N = 20.
4.2. Attacking a Single Model
To validate the effectiveness of the proposed SIA, we
first compare SIA with five SOTA input transformation
based attacks, namely DIM, TIM, DEM, Admix and SSA.
1https://github.com/anlthms/nips-2017/tree/
master/mmd
4611
5HV1HW 5HV1HW ,QFHSWLRQY5HV1H;W'HQVH1HW0RELOH1HW
9L7 6ZLQ





$WWDFNVXFFHVVUDWHV


7,0 ',0 '(0 $GPL[ 66$ 6,$
Figure 4: Attack success rates (%) of eight models on the
adversarial examples generated on ResNet-18 when inte-
grating TIM, DIM, DEM, Admix, SSA, and SIA into SGM,
respectively.
We generate the adversarial examples on a single model and
test them on the other models. The attack success rates, i.e.,
the misclassification rates of the victim model on the crafted
adversarial examples, are summarized in Fig. 3.
From the figure, we can observe that all the attackers can
achieve the attack success rate of 100.0% or near 100.0%,
showing that the input transformation based attacks do not
degrade the white-box attack performance. As for the
black-box performance, TIM exhibits the poorest transfer-
ability on these normally trained models. Admix consis-
tently achieves better transferability than DIM and DEM on
CNN-based models. Surprisingly, DIM achieves even bet-
ter transferability than Admix when generating adversarial
examples on transformer-based models. SSA exhibits the
best transferability among the baselines in most cases. Also,
even for the transformer-based models, the adversarial ex-
amples generated on Swin show the poorest transferability
on ViT than other CNN-based models. Hence, we argue
that it is necessary to evaluate the effectiveness of transfer-
based attacks on both CNN-based and transformer-based
models. We need an in-depth analysis of the transferability
among the emerging transformer-based models. Compared
with the baselines, SIA consistently performs much better
than the best baselines on all eight models with different
architectures. In particular, SIA outperforms the winner-
up method with a clear margin of 14.3% on average and
achieves an attack success rate higher than the best base-
line of at least 2.8% on all the models. Such consistent and
superior performance demonstrates that the proposed SIA is
general to various model architectures (either CNN or trans-
former) to boost transferability effectively.
5HV1HW 5HV1HW ,QFHSWLRQY5HV1H;W'HQVH1HW0RELOH1HW
9L7 6ZLQ





$WWDFNVXFFHVVUDWHV


7,0 ',0 '(0 $GPL[ 66$ 6,$
Figure 5: Attack success rates (%) of eight models on the
adversarial examples generated on ResNet-18 when inte-
grating TIM, DIM, DEM, Admix, SSA, and SIA into LinBP,
respectively.
4.3. Integration to model-specific approaches
To further verify the scalability of the proposed SIA, we
integrate existing input transformation-based attacks into
two model-specific approaches, namely SGM and LinBP.
The adversarial examples are generated on ResNet-18 and
test them on the other models.
As depicted in Fig. 4 and Fig. 5, SGM and LinBP can
significantly boost the adversarial transferability of val-
lina input transformation-based attacks. Compared with
the baselines, SIA still achieves much better transferability,
which has been boosted by an average margin of 3.3% and
3.6% when integrated into SGM and LinBP, respectively.
These superior results validate the generality of SIA to var-
ious transfer-based attacks and underscore the potential of
SIA in augmenting adversarial transferability through the
fusion of different strategies.
4.4. Attacking Ensemble Models
Liu et al. [33] have shown that attacking ensem-
ble models can effectively improve transferability. As
shown in Sec. 4.2, the adversarial examples often exhibit
poorer transferability across the CNN-based models and
transformer-based models than being transferred among the
CNN-based models. Hence, we generate adversarial exam-
ples on ensemble CNN-based and ensemble transformer-
based models and test them on the remaining models to
evaluate SIA when attacking ensemble models.
As shown in Fig. 6, when attacking ensemble models,
the adversarial examples generated by all attacks exhibit
better transferability than that crafted on a single model,
showing the excellent compatibility of all the input trans-
4612
5HV1HW 5HV1HW ,QFHSWLRQY5HV1H;W'HQVH1HW0RELOH1HW
9L7 6ZLQ





$WWDFNVXFFHVVUDWHV


7,0 ',0 '(0 $GPL[ 66$ 6,$
Figure 6: Attack success rates (%) of eight models on the
adversarial examples crafted on ensemble models by TIM,
DIM, DEM, Admix, SSA, and SIA, respectively. We gener-
ate adversarial examples on the CNN-based models and test
them on the transformer-based models, and vice versa.
formation based attacks with such a setting. When gener-
ating the adversarial examples on ViT and Swin, DIM and
DEM achieve better transferability than Admix and SSA,
highlighting the difference between crafting adversarial ex-
amples on different architectures and the necessity to eval-
uate the transferability on these models. On all eight mod-
els, SIA achieves the attack success rate of at least 88.3%.
It outperforms the winner-up approach with a clear mar-
gin of 6.5%, showing its superior effectiveness in gener-
ating transferable adversarial examples. In particular, SIA
achieves 94.9% and 99.3% attack success rates on ViT and
Swin, respectively, when the adversarial examples are gen-
erated on CNN-based models without access to the attention
module in the transformer. This further supports our moti-
vation that improving the diversity of transformed images
can significantly boost transferability, even on models with
completely different architectures.
4.5. Attacking Defense Methods
SIA has achieved superior attack performance on eight
normally trained models with different architectures when
attacking single model as well as ensemble models. Re-
cently, several defenses have been proposed to mitigate the
threat of adversarial examples on ImageNet dataset. To val-
idate the effectiveness of these defenses, we adopt the ad-
versarial examples generated on these eight models simulta-
neously to attack the defense models, including Inc-v3ens,
HGD, R&P, NIPS-r3, FD, JPEG, Bit-Red, RS and NRP.
The attack results on these defense methods are sum-
marized in Fig. 7. Overall, DIM is on par with TIM on
,QF5 HVYens +*' 5	3 1,36U )' -3(* %LW5HG 56 153





$WWDFNVXFFHVVUDWHV


7,0 ',0 '(0 $GPL[ 66$ 6,$
Figure 7: Attack success rates (%) of various defense meth-
ods on the adversarial examples generated by TIM, DIM,
DEM, Admix, SSA, and SIA under ensemble model setting.
The adversarial examples are generated on the eight models
simultaneously.
these defense methods while Admix can consistently outper-
form the other four baselines. SIA can consistently achieve
better transferability than the baselines. In particular, SIA
achieves the attack success rate of 78.2% on the certified
defense method (i.e., RS), and SIA can achieve the attack
success rate of at least 89.9% on the other eight defense
methods, including the powerful denoising method NRP.
Such high attack performance indicates the insufficiency of
existing defense methods and raises a new security issue to
designing more robust deep learning models.
4.6. Ablation Studies
To further gain insights on the superior attack perfor-
mance achieved by SIA, we conduct a series of ablation
studies to validate that all the transformations and splitting
the image into blocks can help improve transferability. We
generate the adversarial examples on ResNet-18 and test
them on the other seven models for all the experiments.
Are all the transformations beneficial for boosting the
transerability? There are ten different input transforma-
tions that SIA might apply to each image block. To inves-
tigate whether each transformation is of benefit to gener-
ate more transferable adversarial examples, we first adopt
one or two transformations to implement SIA. The results
are summarized in Fig. 8. The average attack success rate
of MI-FGSM is 59.7%. On the diagonal line of Fig. 8,
we only adopt a single transformation for each block and
the lowest average attack success rate is 67.3% by adopt-
ing DCT, which outperforms MI-FGSM with a margin of
7.6%. This demonstrates the high effectiveness of SIA and
4613
SIA -VShift -HShift -VFlip -HFlip -Rotate -Sclae -Add Noise -Resize -DCT -Dropout
92.1 89.7 90.1 90.1 88.4 88.3 90.1 90.6 90.2 90.1 90.7
Table 3: The average attack success rates of adversarial examples crafted by SIA and SIA without a single transformation. The
adversaries are generated on ResNet-18 and tested on the other seven deep models. - indicates removing such transformation.
VShift Hshift VFlip HFlip Rotate ScaleAdd NoiseResize DCT Dropout
VShift
Hshift
VFlip
HFlip
Rotate
Scale
Add Noise
Resize
DCT
Dropout
84.0 89.4 89.2 84.5 90.7 87.9 85.2 83.8 79.2 81.8
89.4 83.9 87.2 82.1 89.0 85.7 85.5 86.3 85.0 82.2
89.5 87.7 84.5 83.6 87.5 86.1 84.8 85.6 84.6 81.8
85.2 90.3 90.1 90.2 90.2 90.3 90.1 89.8 89.9 89.9
90.2 89.0 87.2 83.5 81.0 86.3 87.5 88.1 86.5 84.8
87.8 85.5 85.6 74.5 86.2 73.2 84.6 85.8 82.9 81.5
85.5 84.8 84.9 80.7 87.2 84.4 76.6 80.9 79.2 75.2
83.6 86.1 85.8 82.9 87.9 85.8 81.5 74.6 77.4 75.9
79.7 85.0 85.2 79.3 86.4 82.9 79.4 77.3 67.3 74.6
81.4 81.9 81.2 78.2 84.9 81.8 75.5 75.1 74.1 67.9
70
75
80
85
90
Figure 8: The average attack success rates (%) on the ad-
versarial examples generated by SIA using one (diagonal)
or two (other) transformations.
its generality to various transformations. We can also ob-
serve that the transferability can be further improved when
we combine any two transformations, showing the advan-
tage of combining these transformations. To further vali-
date the necessity of each transformation, we generate ad-
versarial examples by SIA without each transformation and
summarize the results in Tab. 3. Since removing a single
transformation does not significantly decrease the diveristy
of the transformation, these attacks achieve similar attack
performance. However, no matter which transformation is
removed, the transferability will be decreased, supporting
that each transformation is of benefit to generate more trans-
ferable adversarial examples.
Are the image blocks beneficial for boosting transfer-
ability? We have shown that the abundant transformations
can effectively improve transferability. Here we further ex-
plore whether it is useful to apply these transformations to
the image block instead of the raw image. For compari-
son, we randomly apply the transformation to the raw im-
age s × s times, denoted as SIAr. The results are reported
in Fig. 9. We can observe that SIAr exhibits better transfer-
ability than MI-FGSM, which also validates our motivation
that improving the diversity of transformed images can gen-
erate more transferable adversarial examples. Our SIA con-
sistently performs better than SIAr, indicating that applying
5HV1HW 5HV1HW,QFHSWLRQY5HV1H;W'HQVH1HW0RELOH1HW
9L7 6ZLQ







$WWDFNVXFFHVVUDWHV


6,$ r
6,$
Figure 9: The average attack success rates (%) of adversar-
ial examples generated by SIA and SIAr (randomly trans-
form the image without the block partition).
the transformation onto each image block is of great benefit
to improve transferability.
4.7. Parameter Studies
In this subsection, we conduct parameter studies to ex-
plore the impact of two hyper-parameters, namely the num-
ber of blocks s and the number of transformed images for
gradient calculation N . All the adversarial examples are
generated on ResNet-18 and tested on the other seven mod-
els in the black-box setting.
On the number of blocks s. The number of blocks de-
termines how diverse the transformed images are, which can
influence the attack performance. To find a good value for
s, we conduct SIA with s from 1 to 5 and summarize the
attack results in Fig. 10. When s ≤ 3, increasing the value
of s leads to better diversity, which can improve the attack
performance. However, when we continually increase the
value of s, the diversity is increased, but it also introduces
more variance to the gradient, decaying the attack perfor-
mance slightly. Hence, we adopt s = 3 to balance the
diversity of images and variance of the gradient for better
attack performance.
On the number of images for gradient calculation N .
SIA calculates the average gradient on N images to elimi-
nate the variance introduced by the transformation. To de-
4614
    
1XPEHURIEORFNV






$YHUDJHDWWDFNVXFFHVVUDWHV


5HV1HW
5HV1HW
,QFHSWLRQY
5HV1H;W
'HQVH1HW
0RELOH1HW
9L7
6ZLQ
Figure 10: Attack success rates (%) of adversarial examples
generated by SIA with various number of blocks s.
termine a good value for N , we evaluate SIA with N from
1 to 30 and report the attack success rates in Fig. 11. As
we can observe, when N = 1, SIA introduces massive
variance into the gradient and achieves the lowest perfor-
mance on all models. When we increase the value of N ,
the variance among the gradients can be eliminated, and
SIA achieves better transferability before N = 20. When
N > 20, increasing N can only introduce computation cost
without performance improvement. To balance the attck
performance and computation cost, we adopt N = 20 in
our experiments.
```

## 原文图表

![page-08-image-01.png · PDF 第 8 页](assets/page-08-image-01.png)

<!-- pdf-extraction:end -->
