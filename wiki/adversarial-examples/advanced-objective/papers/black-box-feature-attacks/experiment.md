---
type: Advanced objective
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T07:02:45+00:00'
paper_title: Improving the transferability of adversarial examples through black-box feature attacks
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://doi.org/10.1016/j.neucom.2024.127863
  title: Improving the transferability of adversarial examples through black-box feature attacks
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
4. Experimental evaluation
In this section, we first present our experimental setup, including
models, datasets, and parameter settings. As well as an evaluation anal-
ysis of our proposed attack method, the results show that our method
can significantly improve transferability in various environments. We
conducted an ablation study of the parameters and settings.
4.1. Experiment setup
4.1.1. Models and dataset
To evaluate the performance difference between our approach
and the mainstream approaches, we chose four normal classification
models. These include Inception v3 (Inc-v3) [46], Inception v4 (Inc-
v4) [47], and Inception Resnet v2 (IncRes-v2) [47], Resnet v2-152
(Res-152) [7]. In addition, two adversarially trained models were
chosen to assist in the testing, Inc-v3𝑒𝑛𝑠4 and IncRes-v2𝑒𝑛𝑠 [20,41]. We
also selected five state-of-the-art defense methods, including Random
Resize and Padding (R&P) [44], NIPS-r3, Feature Distillation (FD) [45],
Compression Defense (ComDefend) [48], and JPEG [49]. Next, the
dataset used for the experiments was randomly selected from the
ILSVRC 2012 validation set with 1000 images related to different
categories. To be able to accurately represent the effectiveness of the
attack method, the images selected in this paper can be correctly
classified by almost all tested models.
4.1.2. Baseline methods
We chose the momentum-based MIM [23], which will also be used
in our method. Meanwhile, we choose four feature attacks, NRDM [39],
FDA [40], FIA [28], and NAA [29], SFVA [38], as our baseline com-
parison methods. FIA is our baseline. Among them, SFVA is the most
advanced attack method. In addition, in order to demonstrate the gen-
erality of our method, we also choose the input transformation-based
method DIM and PIM for the combined attack experiment [34,35]. We
added the outstanding input transformation method Admix as a com-
parison baseline in the input conversion combination experiments [36].
4.1.3. Parameter settings
To be fair, we follow the parameter settings of NAA. The maximum
perturbation 𝜖 = 16, the step size 𝛼 = 1.6, and the number of iterations
𝑇 = 10. for the MIM the attenuation factor 𝜇 = 1.0. In the input
transformation method, the transformation probability of the DIM is
0.7, the amplification factor of the PIM is 2.5, and the kernel size is
3. In the FIA, pd = 0.3, and the set number of aggregated gradients 𝑁
= 30. The synthesis step of the NAA is 30. In the proposed SFVA, We
let the masking probability P = 0.1, the set of alternative sizes S = 0,
20, 40, 60, 80 and use the random noise patch; the set the maximum
range of the random sample 𝜇 = 0.5 and the variance factor 𝛾 = 1. In
the proposed BFA, we set the fitting iteration step 30; the fitted image
perturbation is 28, and the 𝜔 controlling the weights of the positive
and negative factors is set to 1.2. Regarding the intermediate layers of
the feature-level attack extraction model, we choose the same layers,
Mixed 5b for Inc- v3, Mixed 5d for Inc-v4, and IncRes-V2 using Conv
4a, and for Res-152 using the last layer of the second block.
4.2. Attack results
In this section, we evaluate the proposed attack method fully.
The attack experiments are performed on the regular model and the
adversarial training model, respectively. Specifically, we first execute
seven attack methods under a single normally trained neural network,
and the adversarial examples generated from them are tested on three
other normally trained neural networks as well as two adversarially
trained models to test the transferability of the attack methods, i.e., the
attack success rate. Also, we perform combined attack tests, where we
combine feature-based methods with input transformation methods for
experiments to test generalizability.
4.2.1. Single attack comparison experiment results
The attack test results for the normally trained model are shown in
Table 1. The columns in the table are the attack model and the behavior
test model. When the attack model is the same as the test model it
indicates a white-box attack, and when it is different it is a black-box
attack. Our attack method BFA generates adversarial examples on Inc-
v3 and achieves attack success rates of 95.8%, 91.7%, and 80.9% on the
other three normal training models, respectively. This outperforms NAA
by 84.8%, 79.1%, and 67.0%. It also outperforms the state-of-the-art
method SFVA by 89.4%, 86.7%, and 74.8%. The generated adversarial
examples on Inc-v3 and Res-152 models achieve over 90% of trans-
ferability on all other models. The adversarial examples generated on
Inc-v4 and IncRes-v2 models, only on Res-152, did not reach more
than 90%, and all of them surpassed our baseline comparison method.
Meanwhile, our proposed method performs equally well on white-box
attacks, almost all of which reach 100% and outperform the comparison
baseline. After the experiments, our proposed method dominated by
attacking black-box features outperforms the comparison baseline on
both white-box and black-box compared to the baseline method on the
regular model.
On the adversarially trained models, our proposed method has
the same advantages over the comparison baseline. For example, the
adversarial examples generated on Inc-v3 achieve 65.7% and 39.2%
attack success rates on 𝐼𝑛𝑐 − 𝑣3𝑎𝑑𝑣 and 𝐼𝑛𝑐𝑅𝑒𝑠 − 𝑣2𝑒𝑛𝑠, respectively,
which also have significant advantages over the baseline of 60.2% and
39.0%. Under the same experimental setup, our proposed black-box
feature-driven attack method has an all-around significant advantage
over the baseline and is more effective in improving transferability.
4.2.2. Combination attack experimental results
Such methods based on input transformation play the role of en-
hancing data in attacks. Therefore, we choose the method of input
transformation for the combined attack. In addition, we added the
excellent input conversion scheme Admix as a comparison baseline. In
Neurocomputing 595 (2024) 127863
6
M. Wang et al.
Table 1
The success rates (%) of non-targeted adversarial attacks against the six models we study. The adversarial examples are produced against Inc-v3,
Inc-v4, IncRes-v2, and Res-152 using MIM, NRDM, FDA, FIA, NAA, SFVA, and BFA, respectively.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-152 Inc-v3𝑎𝑑𝑣 IncRes-v2𝑒𝑛𝑠
Inc-v3
MIM 99.3a 48.4 40.0 27.2 33.5 14.9
NRDM 91.1a 62.8 54.0 42.1 29.5 10.0
FDA 92.4a 67.5 62.5 47.5 44.3 17.8
FIA 98.9a 83.9 74.6 64.5 54.2 29.0
NAA 99.0a 84.8 79.1 67.0 60.2 39.0
SFVA 99.1a 89.4 86.7 74.8 64.2 34.4
BFA (Ours) 99.9a 95.8 91.7 80.9 65.7 39.2
Inc-v4
MIM 53.8 98.2a 42.4 28.2 33.8 16.6
NRDM 65.6 96.4a 54.8 46.5 28.4 12.0
FDA 68.6 98.3a 54.6 43.8 33.7 14.6
FIA 83.1 99.4a 75.2 60.1 49.1 28.2
NAA 83.4 99.3a 78.7 63.1 53.6 34.6
SFVA 90.7 98.3a 85.8 80.3 53.5 31.6
BFA (Ours) 92.7 100.0a 86.5 72.1 52.5 35.8
IncRes-v2
MIM 57.9 55.1 99.3a 28.9 39.1 22.8
NRDM 57.1 55.3 85.2a 40.6 32.3 12.4
FDA 59.1 58.3 77.2a 37.1 48.4 18.5
FIA 76.1 75.5 98.6a 50.0 57.9 37.1
NAA 75.2 72.8 91.8a 52.4 58.5 44.9
SFVA 86.3 82.9 95.8a 62.8 67.9 49.9
BFA (Ours) 88.6 90.1 99.7a 68.2 65.0 47.6
Res-152
MIM 53.5 52.0 39.0 100.0a 34.0 18.2
NRDM 61.5 63.7 46.4 94.0a 27.4 11.3
FDA 61.4 64.6 49.4 94.2a 33.5 14.2
FIA 83.4 85.2 76.5 99.6a 53.5 39.6
NAA 88.1 87.1 81.6 100.0a 56.6 39.8
SFVA 91.7 86.6 75.5 100.0a 48.6 38.0
BFA (Ours) 95.4 93.9 89.5 100.0a 56.0 42.9
a Indicates the white-box attacks.
Table 2
Attack success rates (%) for four normally trained models and two adversarially trained models via MIM, NRDM, FDA, Admix, FIA, NAA, SFVA,
and BFA combined with PIM and DIM, respectively. PIDIM represents PIM and DIM, respectively. adversarial examples are produced on Inc-v3,
Inc-v4, IncRes-v2 and Res-v2, respectively. The best results are in bold.
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-152 Inc-v3𝑎𝑑𝑣 IncRes-v2𝑒𝑛𝑠
Inc-v3
MIM+PIDIM 99.6a 72.3 67.3 48.3 43.3 21.7
NRDM+PIDIM 96.0a 75.1 66.2 56.4 36.1 11.6
FDA+PIDIM 96.7a 72.6 69.9 53.6 48.9 19.0
Admix+PIDIM 99.7a 89.4 82.6 69.0 62.9 46.0
FIA+PIDIM 99.4a 93.7 88.2 77.5 69.2 43.2
NAA+PIDIM 99.7a 90.9 89.3 75.2 66.8 49.3
SFVA+PIDIM 100.0a 94.9 90.3 79.0 63.0 40.8
BFA (Ours)+PIDIM 100.0a 97.0 93.9 86.0 70.8 44.3
Inc-V4
MIM+PIDIM 72.7 98.4a 64.9 45.2 42.3 23.7
NRDM+PIDIM 73.2 98.8a 60.2 50.8 32.3 13.3
FDA+PIDIM 70.3 99.0a 59.6 49.3 40.5 16.6
Admix+PIDIM 84.7 99.9a 83.1 67.7 50.5 39.5
FIA+PIDIM 90.4 99.9a 86.4 72.9 58.4 37.4
NAA+PIDIM 90.7 100.0a 85.9 72.7 60.0 40.2
SFVA+PIDIM 91.9 100.0a 86.4 75.7 55.2 34.2
BFA (Ours)+PIDIM 95.2 100.0a 91.9 80.3 62.2 38.6
IncRes-v2
MIM+PIDIM 73.9 74.7 99.7a 50.2 48.6 33.4
NRDM+PIDIM 68.3 66.5 92.9a 50.7 39.5 13.4
FDA+PIDIM 63.1 63.8 84.3a 45.0 50.8 20.3
Admix+PIDIM 82.7 80.8 97.5a 59.2 61.1 49.6
FIA+PIDIM 88.8 89.7 98.2a 70.7 71.7 57.4
NAA+PIDIMD 80.3 78.2 94.7a 60.8 66.8 53.9
SFVA+PIDIM 87.3 86.1 98.0a 67.8 65.4 55.9
BFA (Ours)+PIDIM 90.4 91.6 99.5a 73.4 70.4 60.6
Res-152
MIM+PIDIM 82.8 80.5 70.5 100.0a 46.2 28.6
NRDM+PIDIM 74.9 77.1 61.9 97.9a 32.6 13.3
FDA+PIDIM 66.5 68.8 56.0 96.9a 41.0 17.9
Admix+PIDIM 88.7 86.2 82.3 99.9a 60.2 41.9
FIA+PIDIM 91.7 90.9 87.1 100.0a 64.1 43.8
NAA+PIDIM 92.6 91.3 87.3 100.0a 65.1 50.6
SFVA+PIDIM 93.0 91.7 89.0 100.0a 65.8 49.3
BFA (Ours)+PIDIM 96.4 95.9 92.9 100.0a 68.5 52.3
a Indicates the white-box attacks.
Neurocomputing 595 (2024) 127863
7
M. Wang et al.
Table 3
The attack success rates (%) of the adversarial examples on six advanced defense mechanisms. The adversarial examples are generated on the
Inc-v3 model. The best result is in bold.
Model Attack NIPS-r3 FD JPEG R&P ComDefend Average
Inc-v3
FIA+PIDIM 60.2 79.7 86.2 48.4 86.7 72.2
NAA+PIDIM 64.7 84.0 85.1 53.6 84.2 74.8
SFVA+PIDIM 80.7 91.4 92.1 56.6 87.0 81.6
BFA (Ours)+PIDIM 82.0 97.2 93.9 57.3 91.4 84.4
Fig. 4. The visual analysis was compared with the state-of-the-art method SFVA. The source model used to produce the adversarial examples was Inc-v3. We have expanded the
perturbation by a factor of 5 for display in order to make the perturbation more significant.
our experiments, we choose the method of PIM and DIM input trans-
formation for the combined attack experiments. The momentum-based
method MIM is combined with both PIM and DIM input transformations
to reflect the enhancement of transferability by these two input trans-
formation methods. Compare Admix as an excellent data enhancement
method in combination with PIM and DIM. Also, we combine some
methods of feature attacks with PIM and DIM, including our baseline
FIA, and our method BFA.
The experimental results are shown in Table 2. After a comparative
analysis with Table 2, the intermediate layer feature-based approach
is able to combine naturally with the input transformation approach
to achieve further improvement in the transferability of the attack.
In the specific comparison, combining the same input transformation,
our method improves by 1.5% to 2.5%. Our baseline FIA improves
by 6% to 10%. Since the improvement in transferability is nonlinear,
our baseline transferability is higher, and more difficult to pass the
improvement. Even so, in the experimental results after combining
the input conversions, our method still significantly outperforms all
comparison baselines, including the state-of-the-art SFVA.
This excellent data performance fully demonstrates the effectiveness
of our proposed method, which still outperforms competitive bench-
marks in combination with the attack method of input transformation.
It further demonstrates the excellent performance of our proposed
black-box feature-driven attack method, which can effectively improve
transferability.
4.2.3. Attacking other advanced defense models
For the experiment to be more adequate, we also evaluate the
performance of our proposed BFA and other baseline attacks against
Table 4
Imperceptibility regarding two metrics. The source model is Inc-v3.
MIM NRDM FDA FIA NAA SFVA BFA (Ours)
PSNR 26.81 26.43 25.92 26.39 26.34 26.38 26.38
SSIM 0.64 0.61 0.61 0.64 0.64 0.64 0.64
models with advanced defense mechanisms. We first use Inc-v3 as
the source model and generate adversarial examples for all baseline
approaches with transformed input methods: the PIM and the DIM. we
then test the predictive accuracy of the adversarial examples on the
advanced defense model, as shown in Table 3. Our proposed method
achieves an average attack success rate of 84.4%, which is more than
9.6% higher than NAA and FIA, and 2.6% higher than the state-of-the-
art feature-level attack SFVA. This is a threat to state-of-the-art defense
methods.
4.2.4. Imperceptibility analysis experiment
In adversarial attacks, imperceptibility is also one of the important
metrics of the performance of an attack method. We have selected
two image quality metrics, peak signal-to-noise ratio (PSNR) and struc-
tural similarity(SSIM) [50,51], to quantify imperceptibility. We have
calculated PSNR and SSIM for 1000 pre-attack and post-attack images
respectively. The experimental results are illustrated in Table 4, where
MIM achieves the best performance in both PSNR and SSIM metrics.
Our proposed method BFA is only 0.43 lower than MIM in PSNR,
and equal to MIM in SSIM. To summarize, the imperceivability of the
Neurocomputing 595 (2024) 127863
8
M. Wang et al.
Fig. 5. The attack success rate (%) of the proposed method BFA in different methods
of generating fitted images with the source model Inc-v3.
Fig. 6. The effect of different loss functions on attack success with the source model
is Inc-v3.
attack is almost the same for the same perturbation size since both our
proposed method and the comparison method are attacking at 𝑙∞. We
visualize our attack BFA and the state-of-the-art attack SFVA in Fig. 4.
As can be seen in Fig. 4, our attack BFA is similar to SFVA in terms
of imperceivability. In summary, we propose a method with higher
transferability at similar image quality.
4.3. Ablation study
In this section, we ablate four factors that affect the performance
of BFA. The first is what type of method we use to generate the
fitted images with higher transferability. The second is the effect of
the different intermediate layers of the model, on transferability. Then
there is the perturbation strength of the fitted image for each iteration,
which relates to the degree of white-box feature corruption of the fitted
image. And the number of fitted gradient iterations 𝑁. Finally, there
is the 𝜔 that controls the weights of the positive and negative factors
when calculating the loss.
4.3.1. Effect of the fitted image generation method
We choose four attacks I-FGM, I-FGSM, MI-FGSM, and VMI-FGSM
to generate the fitted images respectively. The transferability of MI-
FGSM is higher than I-FGSM/I-FGM. The transferability of VMI-FGSM
is higher than MI-FGSM. Fig. 5 illustrates that using the attacks with
high transferability to generate the fitted images results in low trans-
ferability of our proposed attack BFA. By analysis, the attacks with high
Fig. 7. The attack success rate (%) of the proposed method BFA in different feature
layers with the source model Inc-v3.
transferability have low damage to the white-box attacks and are not
conducive to our enhancement of black-box features. To better fit our
proposed method, we optimize the I-FGM. The detailed method is in
Section 3.3.
4.3.2. Effect of the loss function
Different loss functions paired with fitted gradients also produce
different performances. We compare our loss function 𝐿1 with the
NAA loss function 𝐿2 and the FIA loss function 𝐿3 for our comparison
experiments, respectively. As can be seen from Fig. 6, the performance
of these three loss functions is not much different in general. However,
the loss 𝐿1 that we use is slightly ahead of 𝐿2 and 𝐿3 in terms
of performance. The 𝐿1, 𝐿2 and 𝐿3 loss functions are given in the
following equations:
𝐿1 =
∑
𝐹 ≥0
𝐹 − 𝜔 ⋅
∑
𝐹<0
−𝐹 (12)
𝐿2 =
∑
𝛥⊙(𝑓𝑘 (𝑥) − 𝑓𝑘 (𝑥𝑏𝑙𝑎𝑛𝑘 )) (13)
𝐿3 =
∑
𝛥⊙(𝑓𝑘 (𝑥) ) (14)
4.3.3. Effect of target layer
The early layers of a DNN may be dedicated to constructing a
basic feature set, and the features of the early intermediate layers
are universal. The later layers of different DNNs are affected by some
aspects such as depth and structure, thus leading to some degree
of variability in the features they extract. Therefore, we choose to
extract the earlier layers for feature attack. As illustrated in Fig. 7,
we generated an adversarial example on Inc-v3’s model and selected
the layers represented in the shallow, intermediate, and deep layers
for the feature attack, respectively. As can be seen from the figure,
the success rate of the white-box attack for choosing different layers
is almost 100%, and the main difference is in the migratory black-
box attack. transferability for conducting feature attacks on Conv2d
1a, Conv2d 2b, and Conv2d 3b is significantly lower than that of the
intermediate layer Mixed 5b. The deeper layers Mixed 6a and Mixed 7a
after the intermediate layer Mix 5b again show a significant decreasing
trend. Therefore, attacking the intermediate layer features achieves the
best transferability.
4.3.4. Effect of fitting iterations step and the size of the perturbation
The fitting iterations step and the size of the perturbation that
generates the fitted image are the two factors that affect the fitted
Neurocomputing 595 (2024) 127863
9
M. Wang et al.
Fig. 8. The success rate (%) of the proposed method BFA attack at different fitting
iteration steps with Inc-v3 as the source model.
Fig. 9. The success rate (%) of the proposed method BFA attack at different fitting
perturbations with Inc-v3 as the source model.
Fig. 10. The success rate (%) of the proposed method BFA attack with different loss
factor weights 𝜔 with source model Inc-v3.
gradient. The more accurate fitting gradients enable us to destroy
the black-box features more efficiently. As the number of iterations
increases, the more the white-box features of the generated fitted image
are corrupted, boosting the weight of the black-box features of the
fitted image. As the weight of the black-box features of the fitted image
is higher, the direction of the fitted gradient is more accurate. As
illustrated in Fig. 8, we generate adversarial examples on Inc-v3 for the
ablation study of the number of fitted iterations. There is a clear upward
trend of transferability in the interval from 0 to 100 for the number
of fitted iterations. In the interval from 100 to 200, the transferability
rises slowly and there is a flattening of the oscillation region on the Res-
152 and IncRes-v2 models. As the number of fitting iterations increases
there is a corresponding increase in computational overhead. We set the
number of fitting iterations to 30 in order to maintain uniformity with
the baseline method.
On the other hand, the original image is the fitted image generated
at 𝑙2 parametric. The higher perturbation intensity of the fitted image
also affects the intensity of the white-box feature disruption. As illus-
trated in Fig. 9, we also generate adversarial examples on Inc-v3 for the
ablation study of the perturbation intensity of the fitted image. It can be
seen from the figure that the transferability of the generated adversarial
examples rises significantly when the perturbation intensity of the fitted
image is on the interval of 0 to 10. When the perturbation intensity
of the fitted image is on the interval from 10 to 28, the generated
adversarial examples show an oscillating upward trend, but the rise is
slow. The increase in the number of fitting iterations does not increase
the computational overhead. Therefore, we consider a perturbation
strength of 28 for the fitted images to be optimal.
4.3.5. Effect of loss factor weights 𝜔
Finally, the weights of the positive and negative loss factors are
controlled 𝜔. For the loss function, different errors may have differ-
ent importance. Therefore, we classify the calculated loss factors into
positive and negative factors by positivity and negativity. We modulate
the weights of positive and negative factors by setting weights 𝜔 on the
negative factors. As illustrated in Fig. 10, we also generate adversarial
examples on Inc-v3 for the ablation study of weight 𝜔. As can be seen
from the figure, the effect of weight 𝜔 is smaller, but the transferability
of 𝜔 at 1.2 is better than other values. Therefore, we consider a 𝜔 of
1.2 as the best.
```

## 原文图表

![page-07-image-01.png · PDF 第 7 页](assets/page-07-image-01.png)
![page-07-image-02.png · PDF 第 7 页](assets/page-07-image-02.png)
![page-07-image-03.png · PDF 第 7 页](assets/page-07-image-03.png)
![page-07-image-04.png · PDF 第 7 页](assets/page-07-image-04.png)
![page-07-image-05.png · PDF 第 7 页](assets/page-07-image-05.png)
![page-07-image-06.png · PDF 第 7 页](assets/page-07-image-06.png)
![page-07-image-07.png · PDF 第 7 页](assets/page-07-image-07.png)
![page-07-image-08.png · PDF 第 7 页](assets/page-07-image-08.png)
![page-07-image-09.png · PDF 第 7 页](assets/page-07-image-09.png)
![page-07-image-10.png · PDF 第 7 页](assets/page-07-image-10.png)
![page-07-image-11.png · PDF 第 7 页](assets/page-07-image-11.png)
![page-07-image-12.png · PDF 第 7 页](assets/page-07-image-12.png)
![page-07-image-13.png · PDF 第 7 页](assets/page-07-image-13.png)
![page-07-image-14.png · PDF 第 7 页](assets/page-07-image-14.png)
![page-07-image-15.png · PDF 第 7 页](assets/page-07-image-15.png)

<!-- pdf-extraction:end -->

## 分项消融索引（本方向 R9 必录）

§4.3 是本方向判断增益归属的主要证据，六项消融逐项列在下表。**曲线数值只存在于 PDF 图 5–10 里，文本层拿不到**，这里只记作者结论与方向，不抄精确百分点：

| 消融项 | 图 | 原文结论 | 本库读法 |
|---|---|---|---|
| 拟合图像生成方法 | Fig 5，PDF 第 8 页 | I-FGM 最好；改用迁移性更高的 MI-FGSM / VMI-FGSM 反而更差 | `[我的]` 支持「要破坏白盒特征、不是要迁移性更强」的机制叙事；但只有迁移率曲线，没有白盒特征被破坏程度的直接测量 |
| 损失函数 | Fig 6，PDF 第 8 页 | 本文 L1 略优于 NAA 的 L2、FIA 的 L3，差别整体不大 | `[我的]` 按方向 R2.1，差别不大意味着 I² 正则项的贡献有限，不能把主要增益归给它 |
| 特征目标层 | Fig 7，PDF 第 8 页 | 中间层 Mixed 5b 最好；浅层 Conv2d 1a/2b/3b 与深层 Mixed 6a/7a 都更低 | `[我的]` 有同代理、不同层的对照，符合方向 R2.2；白盒列几乎都是 100%，差异只在黑盒列，与领域 R2.3 一致 |
| 拟合迭代数 | Fig 8，PDF 第 9 页 | 0→100 上升、100→200 趋平；取 30 是为与基线一致 | `[我的]` 30 不是最优点，报出的增益是在未充分优化下取得；拟合迭代本身增加开销 |
| 拟合扰动强度 | Fig 9，PDF 第 9 页 | 0→10 明显上升、10→28 缓升；取 28 | `[我的]` 原文说这一项「does not increase the computational overhead」，指强度而非迭代数，引用时须分清 |
| 权重 ω | Fig 10，PDF 第 9 页 | 1.2 最优，但「effect is smaller」 | `[我的]` 幅度小，不能单独把收益归给权重选择 |

完整的数值表（Table 1–4）在原文块内；本页只做索引，不复制表格，避免产生第二个版本。
