---
type: Input transformation-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Transferable Adversarial Examples with Bayesian Approach
section: experiment
resource: paper.pdf#page=7
sources:
- id: pdf
  resource: paper.pdf#page=7
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2208.06538v2
  title: Transferable Adversarial Examples with Bayesian Approach
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=7)

<!-- pdf-extraction:start -->

## 原文

```text
4 Experiment
4.1 Setup
Unless otherwise specified, the settings detailed below adhere to the
standard benchmark configuration [21, 28, 36].
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY Mingyuan Fan, Cen Chen, Wenmeng Zhou, and Yinggui Wang
Table 2: The attack success rates (%) on vision transformers.
The adversarial examples are crafted in Inc-v3, Inc-v4, IncRes-
v2, and Res-152, respectively.
Proxy Attack ViT-B PiT-B Visformer-S Swin
Inc-v3
Admix 32.9 39.2 48.1 51.7
SSA 36.1 44.9 55.9 59.3
PAM 38.6 49.5 61.3 63.1
BSR 42.4 54.8 65.9 68.3
BayAtk 55.6 58.2 69.3 71.2
Inc-v4
Admix 35.8 45.4 48.9 54.4
SSA 41.4 46.4 57.4 61.4
PAM 45.0 52.2 63.9 64.8
BSR 46.8 56.1 66.1 70.6
BayAtk 57.9 60.0 72.6 72.3
IncRes-v2
Admix 43.5 51.9 58.3 66.1
SSA 49.5 54.9 64.3 74.0
PAM 52.6 61.2 73.4 74.5
BSR 55.8 64.6 75.9 78.5
BayAtk 66.5 69.4 81.1 82.2
Res-152
Admix 40.9 48.1 54.5 60.4
SSA 44.7 49.8 61.4 69.2
PAM 47.9 55.5 69.7 70.2
BSR 51.7 62.5 72.6 74.5
BayAtk 61.7 65.7 78.8 78.3
Table 3: The targeted attack success rates (%) with the default
attack setting.
Proxy Attack Inc-v3 Inc-v4 IncRes-v2 Res-50 Res-101 Res-152
Inc-v3
PAM - 2.2 1.0 1.2 1.5 3.4
BSR - 3.0 2.1 2.6 2.3 3.3
BayAtk - 4.6 4.1 4.5 4.3 4.5
Inc-v4
PAM 2.3 - 0.9 1.2 1.2 3.4
BSR 3.1 - 2.3 2.7 2.1 3.1
BayAtk 4.9 - 4.4 4.3 4.6 4.5
Res-152
PAM 8.0 5.6 6.4 9.2 14.5 -
BSR 12.4 10.1 9.5 13.4 16.5 -
BayAtk 15.7 12.1 11.9 14.1 19.8 -
Models. We employ six normally-trained models to serve as our
proxy and target models, including Inceptionv3 (Inc-v3), Inceptionv4
(Inc-v4), Inception-Resnet-v2 (IncRes-v2), Resnet-v2-50 (Res-50),
Resnet-v2-101 (Res-101), and Resnet-v2-152 (Res-152). With the
emergence of vision models based on transformer architecture, we
include four transformer-based visual models, ViT, PiT, Visformer,
and Swin, to better evaluate the effectiveness of BayAtk. Additionally,
to thoroughly evaluate the effectiveness of BayAtk, we also include
nine defense models, namely Inc-v3𝑒𝑛𝑠3, Inc-v3𝑒𝑛𝑠4, IncRes-v2𝑒𝑛𝑠
[27], HGD [17], R&P [33], NIPS-r3 3, JPEG [13], RS [4], and NRP
[23]. These defenses cover the previously mentioned two mainstream
adversarial defense directions, with the first three using adversarial
training and the latter six utilizing input transformation techniques.
Normally-trained models serve as the proxy model throughout the
experiment, while normal and defense models are the target models
in Section 4.2 and Section 4.3, respectively.
3https://github.com/anlthms/nips-2017/tree/master/mmd
Table 4: The targeted attack success rates (%). The adversarial
examples are crafted in an ensemble of white-box proxy models
with iteration number of 500 and logit loss function.
Attack Inc-v3 Inc-v4 IncRes-v2 ViT-B PiT-B
PAM + Logit 17.2 13.4 10.7 5.4 6.3
BSR + Logit 22.2 18.2 12.9 6.6 7.6
BayAtk + Logit 29.8 27.1 22.0 14.6 15.6
Competitor. To demonstrate the effectiveness of BayAtk, we com-
pare it with various state-of-the-art transfer-based attacks, including
MI [6], DI [34], PI [11], SSA [21], PAM [36], and BSR [28].
Dataset. We conduct evaluations in a subset of ImageNet [21], con-
sisting of 1000 images that are well classified by the models used in
this paper. We also include CIFAR-10 to assess the generalizability
of BayAtk across different datasets.
Evaluation metric. We adopt attack success rate (ASR) as the eval-
uation metric. ASR measures the ratio of proxy-model-generated
adversarial examples that cause misclassification from target mod-
els. A higher ASR indicates better attack performance, i.e., higher
transferability of adversarial examples.
Hyperparameters. For baselines, we follow the default hyperparam-
eters specified in their original papers. In line with existing transfer-
based attacks [21, 28, 36], we use perturbation budget 𝜖 = 16 255 ,
iteration number of 10, and step size of 1.6 255 for all attacks. For Bay-
Atk, we partition a single image into 14×14 small squares, mimicking
a 14 × 14 chessboard. In each iteration, BayAtk softly removes one
of these squares and samples 20 instances (𝑄 = 20), i.e., the region-
based soft removal prior. We study the influence of sub-components
and hyperparameters (the size of chessboard) on the performance of
BayAtk in Section 4.5.
4.2 Attack Performance on Normal Models
Convolution-based models. We first evaluate the performance of
BayAtk on normally-trained models. To do this, we generate adver-
sarial examples using four proxy models and subsequently evaluate
their effectiveness across a variety of target models. Table 1 reports
the performance of different attacks over diverse proxy-target model
pairs. Overall, regardless of the specific proxy and target model
pairing, BayAtk consistently boosts the transferability of adversarial
examples across nearly all proxy models by a clear margin. This con-
sistency suggests that the effectiveness of BayAtk is not dependent
on particular proxy models being used. More impressively, the aver-
age ASR of BayAtk across all tested models stands at approximately
93%, underscoring BayAtk’s effectiveness in generating transferable
adversarial examples. This performance is particularly striking when
we consider the varying degrees of success across different attack
types, such as MI, DI, PI, SSA, PAM, and BSR. Diving deeper into
the individual results, when employing Inception-v3 as the proxy
model, the ASR of BayAtk surpasses that of the state-of-the-art
attack BSR by approximately 3% ∼ 4%. These attack results demon-
strate BayAtk’s superior ability in generating transferable adversarial
examples.
Transformer-based models. Table 2 presents the ASRs achieved
by different attack methods on four vision transformer models. The
Transferable Adversarial Examples with Bayesian Approach Conference acronym ’XX, June 03–05, 2018, Woodstock, NY
Table 5: The attack success rates (%) on three models trained
in CIFAR-10. We use Res-50 trained in CIFAR-10 as the proxy
model.
Attack Inc-v3 Inc-v4 Res-101
PAM 82.89 79.15 85.68
BSR 85.64 82.30 88.26
BayAtk 89.32 86.32 92.82
Table 6: The attack success rates (%) on three adversarially-
trained models. The adversarial examples are crafted in Inc-v3,
Inc-v4, IncRes-v2, and Res-152, respectively.
Proxy Attack Inc-v3𝑒𝑛𝑠3 Inc-v3𝑒𝑛𝑠4 IncRes-v2𝑒𝑛𝑠
Inc-v3
Admix 35.4 34.0 25.9
SSA 38.3 37.9 27.1
PAM 39.0 38.8 28.0
BSR 51.0 46.6 29.1
BayAtk 55.6 52.2 32.5
Inc-v4
Admix 45.2 44.3 30.1
SSA 47.7 45.9 31.7
PAM 55.4 50.5 33.2
BSR 57.6 52.1 34.3
BayAtk 60.5 56.8 37.8
IncRes-v2
Admix 52.6 49.9 49.5
SSA 55.3 52.0 50.2
PAM 66.0 58.3 51.0
BSR 71.4 63.1 51.0
BayAtk 75.4 66.7 52.6
Res-152
Admix 44.2 34.7 27.7
SSA 45.4 37.0 31.7
PAM 51.2 46.3 35.2
BSR 78.7 74.7 51.6
BayAtk 82.3 77.8 55.1
attack results in Table 2 demonstrate the effectiveness of BayAtk
across different vision transformer models. In particular, when using
ResNet-152 as the proxy model, BayAtk leads with ASRs of 61.7%
for ViT-B, 65.7% for PiT-B, 78.8% for Visformer-S, and 78.3% for
Swin. In contrast, BSR, which performs relatively well, still lags
behind BayAtk by substantial margins, particularly in the case of
ViT-B and Visformer-S, where the differences are most pronounced.
Targeted attack results. We also evaluate the targeted attack per-
formance of BayAtk in comparison to two state-of-the-art transfer-
based attack methods, PAM and BSR. The evaluation setup fol-
lows [38], utilizing the same target setting for consistency. Table 3
presents targeted ASRs of three attack methods. The results indicate
that BayAtk consistently surpasses PAM and BSR across various
proxy-target model pairs. For instance, in Inc-v3, BayAtk achieves
the highest ASR of 4.6% for Inc-v4 and 4.5% for both Res-50 and
Res-152, surpassing the results of PAM and BSR. Similarly, in the
Inc-v4, BayAtk records an ASR of 4.9%, which is higher than the
other methods. In Res-152, the superiority of BayAtk is even more
pronounced, with ASRs reaching 15.7% compared to 8.0% for PAM
Table 7: The attack success rates (%) on other defenses. The
adversarial examples are crafted in Inc-v3, Inc-v4, IncRes-v2,
and Res-152, respectively.
Proxy Attack HGD R&P NIPS-r3 JPEG RS NRP
Inc-v3
Admix 30.2 28.0 30.3 40.2 33.2 21.9
SSA 37.1 33.3 36.7 41.1 33.8 26.7
PAM 38.7 34.5 38.3 43.0 35.0 27.5
BSR 49.2 43.3 48.6 53.0 44.7 35.5
BayAtk 53.6 49.9 53.1 58.4 51.4 40.8
Inc-v4
Admix 53.2 47.8 51.0 59.4 48.2 34.4
SSA 54.8 51.8 55.2 60.1 52.4 39.0
PAM 60.4 57.6 61.7 67.6 58.5 43.4
BSR 66.4 62.3 66.6 73.3 63.1 46.9
BayAtk 71.4 66.3 73.3 77.0 66.4 52.5
IncRes-v2
Admix 79.5 79.3 80.2 84.9 72.2 59.7
SSA 82.4 80.6 82.4 86.1 74.2 61.6
PAM 86.7 84.6 85.2 89.8 77.6 64.5
BSR 91.4 88.9 91.4 96.0 82.0 67.5
BayAtk 93.5 93.7 95.9 97.2 85.8 70.8
Res-152
Admix 51.4 48.1 50.7 54.0 47.6 38.1
SSA 54.7 50.6 54.2 58.0 50.0 42.2
PAM 62.4 56.9 60.5 66.4 56.6 47.8
BSR 68.3 61.9 67.8 71.8 61.4 51.9
BayAtk 71.8 66.3 70.2 75.7 65.0 57.0
Table 8: The oddness scores of BIM and BayAtk. The results are
averaged over 100 samples.
Proxy Res-50 Res-152 Inc-v3
BIM 0.615 0.584 0.560
BayAtk 0.282 0.287 0.322
and 12.4% for BSR against Inception-v3. This trend highlights the
effectiveness of BayAtk in executing targeted attacks.
Moreover, we see that the targeted ASRs reported in Table 3 are
somewhat low. This is primarily because targeted attacks require
more attack iterations. To this end, following [38], we modify the
loss function to logit and increase the number of attack iterations
to 500. We then employ an ensemble of white-box proxy models,
including ResNet-50, DenseNet121, and VGG16, for re-evaluation.
Table 4 reports the targeted ASRs for various attack methods. The
results indicate a significant improvement in the targeted ASRs
across different methods, with BayAtk generating more transferable
adversarial examples.
The Evaluation on CIFAR-10. We further evaluate the effec-
tiveness of BayAtk on CIFAR-10 dataset. We train Res-50, Res-101,
Inc-v3, and Inc-v4 in the training set of CIFAR-10. ResNet-50 is then
used as the proxy model to generate 10000 adversarial examples for
the test set of CIFAR-10. The ASRs of three attack methods are sum-
marized in Table 5. We find that BayAtk consistently outperforms
both PAM and BSR on CIFAR-10 by a significant margin, demon-
strating the generalizability of BayAtk across different datasets.
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY Mingyuan Fan, Cen Chen, Wenmeng Zhou, and Yinggui Wang
Table 9: Ablation study on different sub-components of BayAtk. We report ASRs (%).
Strategy Inception-v4 Resnet-50 Resnet-101
BIM 21.7 15.2 13.4
+ Pixel-level Removal 54.5 44.8 42.2
+ Region-based Hard Removal 90.7 88.2 83.5
+ Region-based Soft Removal 95.8 94.4 88.2
+ Region-based Soft Removal & Adaptive Dynamic Weight Strategy 97.0 95.6 89.7
Table 10: The ASRs (%) of BayAtk with varying chessboard
layouts.
Chessboard Layout Inception-v4 Resnet-50 Resnet-101
7×7 95.8 94.2 87.7
14×14 97.0 95.6 89.7
28×28 96.5 94.8 88.5
56×56 94.6 92.9 86.3
4.3 Attack Performance on Defense Models
Although many attacks are capable of misleading normally trained
models, these attacks might not be as effective against models with
defense mechanisms in place. To further substantiate the superiority
of BayAtk, we examine the effectiveness of BayAtk against defense
models. Table 6 and Table 7 report the results of different attacks in
two mainstream defense paradigms, respectively.
Adversarial training, deemed a gold standard in defense, itera-
tively exposes models to adversarial examples during the training
phase, allowing them to be resilient to similar attacks in the infer-
ence stage. We assess the attack effectiveness of BayAtk against three
top-tier adversarially-trained models. Looking at the results, we see
a consistent improvement by BayAtk over baselines. Specifically,
when employing Inc-v3 as the proxy model, BayAtk yields ASRs
of 55.6%, 52.2%, and 32.5% against the three adversarially-trained
models, respectively. These results represent a substantial improve-
ment over the best-performing baseline, BSR, which records ASRs
of 51.0%, 46.6%, and 29.1%. BayAtk exceeds BSR by margins of
4.6%, 5.6%, and 3.4%. Furthermore, when evaluating the perfor-
mance of BayAtk with Inception-v4, IncRes-v2, and, Resnet-152
as the proxy models, we observe similar trends. In short, BayAtk
is effective for enhancing the cross-model transferability of crafted
adversarial examples, in spite of normal or adversarially-trained
models.
Input transformation-based defenses, which differ fundamentally
from adversarial training, tackle adversarial attacks by applying pre-
processing techniques to model inputs with the aim of diminishing
the impact of adversarial examples by transforming them back into
their benign counterparts. Overall, as outlined in Table 6, BayAtk
maintains its superiority when confronted with six state-of-the-art
input transformation-based defenses. While these defenses can strip
certain adversarial features, BayAtk appears to have a higher capac-
ity to generate adversarial examples that retain their effectiveness
after transformation, as evidenced by significantly higher ASRs. For
example, BayAtk’s ASRs are significantly higher (58.4% to 77.0%)
compared to BSR (53.0% to 73.3%) against JPEG compression de-
fense when leveraging Inception-v3 and Inception-v4 as the proxy
Figure 3: Three successful attack cases using BayAtk. On the
left are the adversarial examples generated by BayAtk, and on
the right are the Top-5 predictions from the Google MLaaS
Classification System for these examples.
models. When we shift our focus to IncRes-v2 as the proxy model,
BayAtk achieves the highest ASRs of 93.5%, 93.7%, 95.9%, 97.2%,
85.8%, and 70.8%, significantly surpassing BSR’s performance,
which records ASRs of 91.4%, 88.9%, 91.4%, 96.0%, 82.0%, and
67.5%. The improvements of 2.1% to 4.3% across these defenses
further illustrate the exceptional capability of BayAtk in generating
resilient adversarial examples.
4.4 Oddness Evaluation
We here validate that BayAtk can corrupt a wider range of features
in a more balanced manner. We employ BIM and BayAtk to generate
adversarial examples and then compute the differences between these
examples and the original images. The differences are partitioned
into 14 × 14 regions, and we calculate the sum of values for each
region. The standard deviation of these sums across different regions
Transferable Adversarial Examples with Bayesian Approach Conference acronym ’XX, June 03–05, 2018, Woodstock, NY
is defined as the oddness score. Intuitively, a lower oddness score
suggests that features contained in input samples are disrupted in a
more uniform manner. Table 8 reports the oddness scores achieved by
different methods, averaged over 100 samples. As observed, BayAtk
attains a lower oddness score, demonstrating its superior capability
to disrupt features in images more uniformly.
4.5 Sub-component Analysis and Sensitivity
Analysis
In this subsection, we investigate the contributions of different sub-
components of BayAtk to its performance, alongside examining the
influence of chessboard size on its attack effectiveness.
Sub-component analysis. Our exploration initiates with BIM, which
acts as the foundation attack, i.e., the vanilla transfer-based attack,
upon which BayAtk and other transfer-based attacks are built. Table
9 reports the attack performance of BIM combined with various
sub-components. The effectiveness of BIM alone is observed to be
relatively low, with ASRs spanning from 13.4% to 21.7%. This ini-
tial performance sets the baseline from which the impact of different
sub-components can be quantitatively measured.
Upon integrating pixel-level removal prior to BIM, a significant
surge in attack performance is noted, with ASRs jumping to 54.5%,
44.8%, and 42.2%. This substantial increase validates the effective-
ness of pixel-level removal prior as a transferability-promoting prior.
The next evolutionary step replaces the pixel-level removal prior
with the region-based hard removal prior. The performance leap
in this step is even more pronounced, propelling ASRs to impres-
sive numbers of 90.7%, 88.2%, and 83.5%. As discussed in Section
3.4, we attribute this significant improvement to its focus on coher-
ent regions rather than isolated pixels, which is key to decreasing
the value of 𝐾 and enhancing the influence of the counteracting
force term. Switching from hard to soft removal yields a further
increment in ASRs to 95.8%, 94.4%, and 88.2%, highlighting the
benefits of a gentler, perhaps more probabilistic method to region
removal. We speculate that the superior performance of soft over
hard removal may stem from its ability to more intricately scale the
feature information within images instead of outright elimination.
The final addition of the adaptive dynamic weight strategy together
with region-based soft removal pushes the ASRs to their zenith -
97.0%, 95.6%, and 89.7%. This demonstrates the effectiveness of
dynamically adjusting the weight of sampled instances based on the
richness of feature information they possess, thereby enhancing the
attack performance.
The impact of chessboard layout. Table 10 reports the performance
of BayAtk with varying chessboard sizes and a 14 × 14 chessboard
achieves the highest attack effectiveness. Intuitively, chessboard size
that is either excessively large or small detracts from the effective-
ness of BayAtk. On the one hand, enlarging chessboard layout, for
instance, from 14 × 14 to 56 × 56, results in each grid representing
a smaller subset of pixels. This change suggests a movement away
from effectively leveraging the region-based prior towards an em-
phasis on the pixel-level prior, which, in turn, leads to a degradation
in performance of BayAtk. On the other hand, a smaller chessboard
implies that an overly large part of 𝑥 is modified, leading to the elim-
ination of significant portions of image features. Hence, it appears
that the 14 × 14 chessboard size likely offers an optimal balance.
Figure 4: The ASRs and runtimes of BayAtk over different attack
iterations.
4.6 Towards Efficient BayAtk
We focus here on the practical costs associated with BayAtk. Gen-
erally, when conducting large-scale attacks in real-world scenarios,
it is crucial to consider the runtime costs of attack methods. The
primary factors influencing the runtime of BayAtk include the size of
the proxy model and the number of attack iterations. We demonstrate
that using smaller models and fewer attack iterations allows effec-
tively reducing the overall overhead of BayAtk while maintaining
competitive attack effectiveness.
Figure 4 illustrates the ASRs and time costs of BayAtk when using
Res-18 as the proxy model across different attack iterations. Here,
we adjust the step size to ensure that the product of the step size
and the number of attack iterations equals 16 255 . Besides, we employ
a batch size of 64 and use Inc-v4 as the target model. We utilize a
GTX 4090 GPU and report the average values over 10 trials. We
observe that when the number of attack iterations reaches 5, the
ASRs stabilize around 85%, with a runtime of approximately 4.9
seconds. Therefore, in practice, we can set the number of attack
iterations to 5 to reduce the attack costs.
Additionally, when using Res-152 with 10 iterations, the time
cost is about 98.8 seconds. As shown in Table 1, although replacing
Res-18 with Res-152 and using an attack iteration of 5 results in a
decrease in the ASR by about 7 percentage points, the attack cost is
reduced to one-fortieth of the original. Furthermore, by employing
mixed precision, we find that the runtime can be further reduced from
4.9 seconds to approximately 2.5 seconds, resulting in a cost that
is one-eighty of the original. We believe that generating adversarial
examples for 64 samples in just 2.5 seconds is highly efficient in
practice.
5 Real-world Evaluation
To conduct a more dependable and thorough evaluation of BayAtk,
we extend our evaluation to include attacks against Google MLaaS
Classification System4 on a multi-modal large-scale model Claude35
developed by AWS. The Google MLaaS Classification System is
recognized as one of the most advanced AI platforms available.
Claude3 ranks among the top-tier multi-modal models, according to
4https://cloud.google.com/vision/docs/drag-and-drop
5https://www.anthropic.com/claude
Conference acronym ’XX, June 03–05, 2018, Woodstock, NY Mingyuan Fan, Cen Chen, Wenmeng Zhou, and Yinggui Wang
Response: This image presents an abstract
and highly magnified view of what appears
to be some kind of biological or organic
structure. The image is dominated by
intricate patterns, textures, and shapes in
various shades of green, brown, and cream
colors.
Response: This image is a highly magnified
and abstract view that appears to be of some
kind of electronic circuit board or computer
component. The surface is dominated by
intricate patterns and textures in shades of
green, brown, and metallic hues. At the
center of the image, there is a rectangular
structure that could be a microchip or
integrated circuit.
Response: This image is a surreal and
abstract digital composition that blends
natural and technological elements in a
thought-provoking way. At the center of the
image is a realistic-looking hand, rendered
in shades of gray and white. The hand
appears to be grasping or holding something.
Figure 5: The responses of Claude3 to the adversarial examples
generated by BayAtk are presented here. We prompted Claude3
with "Describe this image.".
the report from AWS6. We employ Res-152 as the proxy model for
this evaluation. We randomly select 100 samples from the ImageNet
and craft adversarial examples using BSR and BayAtk. It is important
to highlight that the training dataset, model architecture, and task
specifics of Res-152 are markedly different from those of Claude3.
This divergence serves as a stringent test to validate whether our at-
tack can indeed effectively identify and exploit model-cross features
within given images.
5.1 Google MLaaS Classification System
We record the Top-5 predictions for the generated adversarial exam-
ples and then enlist three volunteers to evaluate their effectiveness.
The evaluation protocol is to determine whether the entities in the
adversarial examples appear in the corresponding Top-5 predictions.
The volunteers find that, for BSR, 57, 55, and 58 entities from
the samples are included in the Top-5 predictions. In contrast, Bay-
Atk yields 25, 26, and 25 entities in the Top-5 predictions. These
results indicate that the average ASRs for BSR and BayAtk against
Google Classification System are 43.33% and 74.67%, respectively,
demonstrating the superior performance of BayAtk.
Figure 3 illustrates three successful attack examples. While Google
Vision System recognizes the background colors of three images, this
6https://www.anthropic.com/news/claude-3-family
information, however, is not particularly meaningful7. For instance,
the top image depicts a butterfly, which is easily recognizable to the
human eye. However, Google Classification System misclassified
this image with high confidence, identifying it as "Arthropod, Organ-
ism, Liquid." This misclassification underscores the effectiveness of
our adversarial examples in deceiving advanced AI systems.
5.2 Claude3
We feed adversarial examples produced by BSR and BayAtk into
Claude3, prompting it with "Describe this image". Following this, we
collect Claude3’s responses and ask the same volunteers to assess the
consistency between Claude3’s responses and the semantic content
of the generated adversarial examples, responding with either a yes
or a no. For BSR, the volunteers identify that 64, 68, and 60 of the
samples, respectively, are semantically consistent, resulting in ASRs
of 36%, 32%, and 40%, respectively. For BayAtk, the volunteers find
that 25, 29, and 18 of the samples, respectively, are semantically
consistent, indicating ASRs of 75%, 71%, and 82% for BayAtk.
These ASRs further underscore the vulnerabilities of DNNs.
To provide a tangible understanding, Figure 5 presents three il-
lustrative examples. Figure 5 is divided into two columns: the left
column displays the adversarial examples, while the right column
showcases Claude3’s corresponding responses. Due to space con-
straints, only the initial summary paragraph of Claude3’s responses
is presented. Specifically, the top image in Figure 5 shows an image
of a butterfly, but Claude3 fails to recognize it. More impressively, in
the bottom images in Figure 5, Claude3 misidentifies an insect and a
hot-air balloon as an electronic circuit board and a hand, respectively.
These misclassifications highlight the significant challenges DNNs
face when confronted with adversarial examples, emphasizing the
need for improved robustness in AI systems.
```

## 原文图表

![page-10-image-01.png · PDF 第 10 页](assets/page-10-image-01.png)
![page-10-image-02.png · PDF 第 10 页](assets/page-10-image-02.png)
![page-10-image-03.png · PDF 第 10 页](assets/page-10-image-03.png)
![page-11-image-01.png · PDF 第 11 页](assets/page-11-image-01.png)

<!-- pdf-extraction:end -->
