---
type: Input transformation-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'Foolmix: Strengthen the Transferability of Adversarial Examples by Dual-Blending and Direction
  Update Strategy'
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
17: return xadv = xadv T .
IV. EXPERIMENTS
We first outline the experimental setup and then evaluate
the attack performance on single and combined input transfor-
mations, respectively. Afterward, we evaluated the ability of
Foolmix to break through the defenses and conducted ablation
studies.
A. Experimental Setup
1) Dataset: For more convincing results, we evaluate
the proposed method on 2,000 high-quality images from
1000 classes randomly selected in the ILSVRC2012 validation
set [32], which were 100% correctly identified by all tested
models in the way of intersection extraction, with over 90%
top-1 average confidence.1
1This results in the attack performance of all methods may be lower than
other works in our experimental evaluation.
Authorized licensed use limited to: Chang'an University. Downloaded on December 18,2026 at 09:37:48 UTC from IEEE Xplore.  Restrictions apply.
LI et al.: FOOLMIX: STRENGTHEN THE TRANSFERABILITY OF ADVERSARIAL EXAMPLES 5291
TABLE III
ASRS (%) ON TWELVE NORMAL PRE-TRAINED MODELS WITH VARIOUS SINGLE TRANSFORMATIONS. THE ADVERSARIES ARE CRAFTED ON THE
INC-V3, RN101, MN-V3 AND REGN MODELS, RESPECTIVELY. * INDICATES WHITE-BOX ATTACKS, AND THE n IN FOOLMIXnz DENOTES THE
NUMBER OF RANDOM PIXEL-BLOCKS AND z DENOTES THE NUMBER OF RANDOM LABELS CORRESPONDING TO EACH
RANDOM PIXEL-BLOCK. BOLDFACE REPRESENTS THE BEST RESULT
2) Baselines: We adopt five competitive transformations as
our baseline, which have released code and provide the nec-
essary parameters for reproduction, i.e., DIM [13], TIM [29],
SNIM [14], Admix [11], ODIM [12], and their combinations,
where SNIM denotes the combination of SIM and NI-FGSM.
All transformations are integrated with MI-FGSM.
3) Models: We choose four normally pre-trained CNNs,
i.e., Inception-v3 (Inc-v3) [19], ResNet-101 (RN101)
[18], MobileNet-v3-large (MN-v3) [33], RegNet-y-32gf
(RegN) [34] as substitute (white-box) models. Concur-
rently, we choose four white-box independent normally
pre-trained CNNs, i.e., VGG16, VGG19 [35], DensNet161
(DN161) [36], EfficientNet-b7 (ENet) [37], and four ViTs,
i.e., VisionTransformer-b-16 (ViT) [20], DeiT-base (DeiT)
[38], ConViT-base (ConViT) [39] and PiT-base (PiT) [40] to
serve as target black-box models. To further demonstrate the
effectiveness of Foolmix, we consider five additional advanced
defense methods, i.e., HGD [41], FD [42], JPEG [43], RS [44]
and NRP [45], and three state-of-the-art adversarial training
defense models [46], i.e., Deflin f 4, Deflin f 8 and Defl2−3 from
ResNet50, that are proven to be robust to the black-box attacks
on the ImageNet datasets.
4) Attack Setting: We set the maximum perturbation of
ϵ = 16, number of iterations T = 15, step size α = 1.6 and
the decay factor µ = 1.0 for MI-FGSM. We adopt the
Gaussian kernel with the size 7×7 for TIM, the transformation
probability p = 0.5 for DIM and ODIM, the number of
copies m = 5 for SNIM, the admix copies m1 = 5 with
γi = 1/2i as in SNIM and randomly sample m2 = 3 images
with η = 0.2 for Admix. For a fair comparison, we set
m = 5 with δi = 1/2i , the number of random pixel-blocks
n and labels z following a rule n × z = 3 with ζ = 0.2 and
β = 1.0 respectively, γ = 0.1 and k = 5 for our Foolmix.
B. Evaluation on Single Transformation
We first evaluate the attack performance of various single
transformations, namely DIM, TIM, SNIM, Admix, ODIM
and the proposed Foolmix. To demonstrate the generality
of our method, the alternative models we craft adversaries
respectively are independent from each other. The ASRs are
shown in Table III. The models we attack are on rows, and the
models we test are on columns, and Foolmix is represented as
Foolmixnz depending on the number of random pixel-blocks
and random other-class labels, where Foolmix13 signifies
that a random pixel-block corresponds to three other-class
random labels, while Foolmix31 signifies that three random
pixel-blocks each correspond to a different other-class random
label.
We can see that, compared to other attacks, Foolmix31
shows the strongest attack performance. Both Foolmix13
and Foolmix31, achieve much better transferability on all
the models and maintain high ASRs under white-box set-
tings. Specifically, on Inc-v3 and MN-v3, both Foolmix13
and Foolmix31, they can achieve a 100% ASR for white-
box attacks. And for the black-box attacks, Foolmix13 and
Foolmix31 achieve average ASRs of 51.6% and 56.8% on
the Inc-v3, 70.2% and 76.1% on the RN101, 68.4% and
72.5% on the MN-v3, and 74.6% and 79.6% on the RegN
respectively. While the two powerful baselines, Admix only
Authorized licensed use limited to: Chang'an University. Downloaded on December 18,2026 at 09:37:48 UTC from IEEE Xplore.  Restrictions apply.
5292 IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY, VOL. 19, 2024
TABLE IV
ASRS (%) ON TWELVE NORMAL PRE-TRAINED MODELS WITH VARIOUS COMBINED TRANSFORMATIONS. THE ADVERSARIES ARE CRAFTED ON THE
INC-V3, RN101, MN-V3 AND REGN MODELS, RESPECTIVELY. * INDICATES WHITE-BOX ATTACKS, AND THE n IN FOOLMIX-TIDIMnz DENOTES
THE NUMBER OF RANDOM PIXEL-BLOCKS AND z DENOTES THE NUMBER OF RANDOM OTHER-CLASS LABELS CORRESPONDING
TO EACH RANDOM PIXEL-BLOCK. BOLDFACE REPRESENTS THE BEST RESULT
achieves average ASRs of 44.8% on the Inc-v3, 65.7% on the
RN101, 66.3% on the MN-v3, and 68.9% on the RegN, the
ODIM only achieve average ASRs of 44.0% on the Inc-v3,
64.8% on the RN101, 65.2% on the MVN3, and 68.3% on
the RegN. Especially compared to the best opponent Admix,
our black-box average ASR achieves the largest gap of 13.2%
on CNNs and 16.9% on ViTs.
C. Evaluation on Combined Transformation
At present, much work [11], [14], [29] has proven that
the proposed method combined with TIM and DIM can
further boost the transferability of crafted adversaries. In this
section, we evaluate the generalization ability of Foolmix to
other transformations. We compare the ASRs of TIDIM, SNI-
TIDIM, Admix-TIDIM, ODITIM and Foolmix-TIDIMnz. The
results are shown in Table IV.
We can see that compared with TIM and DIM, the
attack performance of TIDIM has been greatly enhanced,
and other attack methods, including our proposed Foolmix,
have also improved their attack performance when combined
with TIDIM. Compared to Foolmix, the attack performance
improvement of Foolmix-TIDIM on some models is not
significant, but overall, Foolmix-TIDIM31 still exhibits the
best transferability compared to other transform combina-
tion methods. Taking the average black-box ASRs on the
Inc-v3 as an example, compared to the two best oppo-
nents, Foolmix-TIDIM13 and Foolmix-TIDIM31 outperform
Admix-TIDIM with 4.5% and 8.4% respectively, and also
outperform ODITIM with 6.9% and 10.8% respectively. Mean-
while compared to Admix-TIDIM, our black-box average ASR
achieves the largest gap of 9.1% on CNNs and 7.4% on ViTs.
D. Evaluation on Advanced Defenses
We also evaluate the attack performance on five advanced
defense methods and three state-of-the-art adversarial training
defense models to demonstrate the strong robustness of the
adversarial examples generated by our methods. To clarify the
efficacy of the proposed methods, we attack these defenses
using a single model setting rather than an ensemble model
setting. According to the above evaluations, Admix-TIDIM
and ODITIM have the best attack performance. So we com-
pare the proposed Foolmix-TIDIMnz with Admix-TIDIM and
ODITIM under the single (i.e., Inc-v3) and ensemble models
(i.e., Inc-v3, RN101, MV-v3 and RegN by averaging the logits
of models) setting.
As shown in Table V, both Foolmix-TIDIM13 and Foolmix-
TIDIM31 have higher ASRs than Admix-TIDIM and ODITIM
on all defenses. Comparing to the strongest opponent, Admix-
TIDIM, for the single model setting, there are average gaps
of 4.9% and 6.9% on defense methods, 2.9% and 4.0%
on adversarial training defense models, respectively. For the
ensemble model setting, there are average gaps of 2.8% and
4.6% on defense methods, 3.7% and 5.1% on adversarial
training defense models, respectively. Furthermore, we dis-
cover that defense models have significantly higher resistance
performance than defense methods, making adversarial attacks
more difficult.
E. Ablation Studies
Here we conducted a series of ablation experiments on
Inc-v3 to evaluate the effect of each parameter in Foolmix
on the attack performance, they are the number of random
pixel-blocks n, random labels z, the blended proportion of
random pixel-block ζ , integrated gradients β, and the updated
strength of forward direction γ . For all ablation experiments
unless otherwise specified, all parameters other than each test
parameter were fixed according to the experimental setup. And
we fix both z in Figrue 6(a) and n in Figure 6(b) to 3.
Since Foolmix uses the blend of both random pixel-blocks
and random labels, we map them in multiple relationships.
Authorized licensed use limited to: Chang'an University. Downloaded on December 18,2026 at 09:37:48 UTC from IEEE Xplore.  Restrictions apply.
LI et al.: FOOLMIX: STRENGTHEN THE TRANSFERABILITY OF ADVERSARIAL EXAMPLES 5293
TABLE V
ASRS (%) AGAINST FIVE DEFENSE METHODS AND THREE ADVERSARIAL TRAINING DEFENSE MODELS. THE ADVERSARIAL EXAMPLES ARE CRAFTED
ON THE INC-V3 MODEL BY USING ADMIX-TIDIM, ODITIM AND FOOLMIX-TIDIMnz . BOLDFACE REPRESENTS THE BEST RESULT
Fig. 6. The ablation studies on the Inc-v3 model. (a) and (b): ASRs (%) on the other eleven models with the adversaries crafted by Foolmixnz, where z in
(a) and n in (b) are both set to 3, respectively. (c) to (e): ASRs (%) on the other three models with the adversaries crafted by Foolmix13 and Foolmix31.
TABLE VI
ASRS (%) OF FOOLMIX (WITHOUT Part II) ON TWELVE MODELS UNDER THE NORMAL MODEL SETTING
As shown in Figures 6(a) and 6(b), it is observable that an
increase in both z and n generally leads to a rise in the ASR,
more n-to-z mappings will yield stronger attack performance,
but this will undeniably lead to higher computation costs, and
for some models, 3-to-3 is their peak. Thus, on balance, the 3-
to-3 mapping relationship offers optimal transferability. For the
parameter ζ in Figure 6(c), the peak occurs between 0.2 and
0.3 for almost all models, the best can be seen at 0.25. But in
the experimental setup, we follow the rule of n × z = 3 and
set ζ = 0.2 to compare fairly with Admix. For the parameter
β in Figure 6(d), the optimal performance can be obtained
when the blended proportion of the integrated gradient is 1.0,
which means that they have the best chemistry when the ratio
of the integrated gradient to the original gradient is 1:1. For
the parameter γ in Figure 6(e), we can see that when γ = 0.1,
it not only does not bring too much interference to the Part
I of Foolmix, but also adjusts the forward direction of the
adversarial example well enough to get the best transferability.
So, we set the β and γ to 1.0 and 0.1, respectively.
In addition, to demonstrate the effectiveness of Part II of
Foolmix, we evaluated the attack performance of Foolmix
when using only Part I. As shown in Table VI, Foolmix
still maintains a high level of white-box attack capability.
But for the black-box attacks, Foolmix13 and Foolmix31 only
achieve the average ASRs of 48.5% and 52.8% on the Inc-
v3, 67.5% and 72.9% on the RN101, 67.2% and 70.5% on
the MN-v3, 71.2% and 76.4% on the RegN respectively. It is
worth noting that even so, Foolmix without Part II is still
superior to existing transformation-based attacks.
Further, in order to examine precisely which component
has the greatest influence on the effectiveness of Foolmix
attacks, or rather, to examine the interactions between the
input blending mode, the gradient blending mode, and the
direction update mechanism in Part I and Part II of Foolmix,
Table VII shows the ASRs of Admix and Foolmix under
different parameters of ablation against various target models.
We can see that when our Foolmix uses only the input blending
mode (β = 0, γ = 0), the average black-box ASRs against
the normal and defense models, achieve 57.8% and 8.6% on
Inc-v3, 82.6% and 12.7% on RN101, 80.3% and 12.0% on
MN-v3, and 82.2% and 10.6% on RegN, respectively. Its
attack performance has outperformed Admix, with average
Authorized licensed use limited to: Chang'an University. Downloaded on December 18,2026 at 09:37:48 UTC from IEEE Xplore.  Restrictions apply.
5294 IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY, VOL. 19, 2024
TABLE VII
ASRS (%) ON ADMIX AND FOOLMIX (ABLATED WITH DIFFERENT PARAMETERS) AGAINST NINE NORMAL MODELS AND THREE ADVERSARIAL
TRAINING DEFENSE MODELS. AMONG THEM, THE NUMBER OF RANDOM PIXEL-BLOCKS AND RANDOM LABELS ARE BOTH 3, AND OTHER
PARAMETER VALUES ARE CONSISTENT WITH THOSE IN THE PAPER UNLESS OTHERWISE SPECIFIED. THE ADVERSARIAL EXAMPLES ARE
CRAFTED ON THE INC-V3, RN101, MN-V3, AND REGN MODELS, RESPECTIVELY
black-box ASRs against the normal and defense models,
exceeding 1.8% and 0.5% on Inc-v3, 4.7% and 3.5% on
RN101, 3.6% and 2.0% on MN-v3, and 4.7% and 3.2% on
RegN, respectively. It is worth noting that the attack trans-
ferability advantage is particularly significant for the target
ViT model. In addition, we can also see that Foolmix does
not perform at its excellent attack performance when using
only gradient blending mode (ζ = 0, γ = 0), which can
demonstrate that the absence of the aid of performing input
blending mode using random pixel-blocks can largely limit the
effectiveness of gradient blending mode to simulate multiple
other classes of latent features and penetrate multiple other
classes of adversarial regions. Furthermore, the use of Part
II will effectively improve their attack performance, with a
maximum increase of 6.1%, regardless of the use of only input
or gradient blending mode.
Foolmix differs from Admix in two points: one is the
difference in the input blending mode (Foolmix uses random
pixel-blocks while Admix uses random other-class images),
and the other is the use of gradient blending mode and direc-
tion update mechanism (exclusive to Foolmix). The superior
strength of Foolmix is obtained through these two points. For
the first point, we have demonstrated the superior transferable
attack performance of Foolmix using only the input blending
mode by the experimental results in Table VII, but this does
not fully demonstrate its advantage of being able to more
effectively simulate latent features and penetrate adversarial
regions of multiple other classes. In fact, it is the second
point that can prove its effectiveness. We combine the gradient
blending mode and direction update mechanism in Foolmix
with Admix, called AFmix, and we show the attack per-
formance comparison of AFmix and Foolmix in Table VIII,
where n in AFmixnz denotes the number of random other-class
images, and other parameters are consistent with Foolmixnz.
As can be seen from Table VIII, Foolmix has better attack
transferability than AFmix in all cases. This proves that
random pixel-blocks can more effectively make chemistry with
the gradient blending mode and directional update mechanism
than other classes of images to generate more transferable
adversarial examples. Further, compared to Admix, AFmix
has some improvement in the average black-box ASRs due to
the combination of the gradient blending mode and direction
update mechanism. Taking AFmix31 as an example, for the
normal model, compared to Admix, its black-box ASRs are
improved by 8.6% on Inc-v3, 3.1% on RN101, 0.6% on
MN-v3, and 3.6% on RegN, respectively. At the same time,
we can also find some problems. For example, on some
models, the attack success rate of AFmix decreases instead
of rising compared to Admix, such as the black-box attacks
against ViT on RN101, MN-v3, and RegN. There is also
the fact that because other-class images are too directional
(defect 2 of Admix) and do not facilitate the penetration
of multiple classes of adversarial regions by the adversarial
examples, AFmix33 does not consistently improve attack per-
formance compared to AFmix31.
More interestingly, we additionally conducted an exper-
iment to compare the attack performance of random
pixel-blocks under different patch sizes to observe the effect of
patch size on the performance of Foolmix attacks. Specifically,
we generate random pixel-blocks at five different patch sizes:
1 × 1 pixel, 4 × 4 pixel, 8 × 8 pixel, 16 × 16 pixel, and a
random patch size (picking a random integer in [1, 16] at each
step).
Figure 7 shows the random pixel-blocks with four different
patch sizes. Figures 8 to 9 show the attack performances of
Foolmix13 and Foolmix31 with random pixel-blocks of differ-
ent patch sizes, and we can see that random pixel-blocks with
different patch sizes can indeed affect the attack performance
of Foolmix. From the experimental comparison results, the
attack performance of random patch size and patch_size =
1 × 1 is better than others, especially the latter, which has a
great advantage in the ViT model and defense model, so finally
Authorized licensed use limited to: Chang'an University. Downloaded on December 18,2026 at 09:37:48 UTC from IEEE Xplore.  Restrictions apply.
LI et al.: FOOLMIX: STRENGTHEN THE TRANSFERABILITY OF ADVERSARIAL EXAMPLES 5295
TABLE VIII
ASRS (%) ON AFMIX AND FOOLMIX UNDER DIFFERENT NUMBERS OF RANDOM PIXEL-BLOCK AND RANDOM LABEL SETTINGS, AGAINST NINE
NORMAL MODELS AND THREE ADVERSARIAL TRAINING DEFENSE MODELS. AMONG THEM, AFMIX DENOTES THE COMBINATION OF ADMIX
AND FOOLMIX, SPECIFICALLY THE COMBINATION OF ADMIX’S INPUT BLENDING MODE WITH FOOLMIX’S GRADIENT BLENDING MODE
AND THE DIRECTION UPDATE MECHANISM (Part II). THE ADVERSARIAL EXAMPLES ARE CRAFTED ON THE INC-V3, RN101,
MN-V3, AND REGN MODELS, RESPECTIVELY. BOLDFACE REPRESENTS THE RESULT OF FOOLMIX
Fig. 7. The random pixel-blocks of different patch sizes.
we choose patch_size = 1 × 1 for experimental evaluation in
the paper.
F. Evaluation of “Same Mistake”
In light of the two interesting points proposed by
Waseda et al. [17], namely:
1. The latent features of adversarial examples may lead to the
same mistakes by both the source and target models. (W1)
TABLE IX
EACH ENTRY IN THE TABLE REPRESENTS, FOR DIFFERENT ATTACK
METHODS, THE NUMBER OF ADVERSARIAL EXAMPLES OUT OF
2,000 GENERATED ON FOUR SUBSTITUTE MODELS:
“NUMBER OF ADVERSARIAL EXAMPLES RECOGNIZED
AS THE “SAME MISTAKE” BY ALL TARGET MODELS /
NUMBER OF ADVERSARIAL EXAMPLES THAT
SUCCESSFULLY ATTACKED ALL TARGET MODELS”
2. Different models may use the latent features of different
categories within adversarial examples in varying ways,
potentially leading to different prediction mistakes. (W2)
As shown in Figure 1 and Table I, our observations are actually
closer to W2, especially in the case of cross-architecture mod-
els, and inspired by this observation, we designed Foolmix.
However, what interests us more is whether W1 is also
applicable to our Foolmix. We are also curious to see how
our approach differs from existing methods in terms of “same
mistake” evaluation. Therefore, we performed the following
operations on all the adversarial examples (2000 images)
generated on each surrogate model:
• Selected and recorded the number of adversarial examples
that successfully attacked all 12 target models.
• Document the number of adversarial examples that suc-
cessfully attacked all 12 target models and exhibited the
“same mistake”.
The experimental results are shown in Table IX. We can
observe that our Foolmix generates the largest number of
Authorized licensed use limited to: Chang'an University. Downloaded on December 18,2026 at 09:37:48 UTC from IEEE Xplore.  Restrictions apply.
5296 IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY, VOL. 19, 2024
Fig. 8. ASRs of Foolmix13 with the random pixel-blocks of different patch sizes.
Fig. 9. ASRs of Foolmix31 with the random pixel-blocks of different patch sizes.
adversarial examples that successfully attack all target mod-
els, compared to all other attacks. While there is indeed a
portion of adversarial examples generated by existing attack
methods that can induce all target models to make the “same
mistake”, this aligns with W1. Although the frequency of
this phenomenon generally does not exceed 30%, its quantity
is still not negligible. In comparison, this “same mistake”
phenomenon is relatively rare in our method, which is closer
to W2. In other words, we believe that it is the algorithmic
mechanism of Foolmix that allows it to capture more diverse
latent features across different categories, thereby gradually
losing the “same mistake” characteristic in the adversarial
examples it generates, and gaining the ability to deceive more
models with different architectures.
G. Evaluation of Top-k in Part II
Here, we will verify the impact of top-k through a round-
by-round monitoring experiment of the shortest distance and
corresponding category. Specifically, we take all 2000 test
samples in the experimental setup as the subjects of monitor-
ing, to demonstrate their average number of times approaching
the original classification boundary and being predicted as the
same alternative category, respectively under top-0 (without
using Part II), top-1, and top-5 during the entire 15 rounds of
the craft adversarial example process. The experimental results
are shown in Table X.
Where each cell’s data in Table X is based on the average
of all test samples. NA represents the number of occurrences
during all rounds of crafting adversarial examples that ‘the
distance of the adversarial example from the original clas-
sification boundary in the current round is closer than in the
previous round’ by using the DeepFool distance measurement.
NSC represents the number of occurrences in all rounds where
TABLE X
AVERAGE NUMBER OF APPROACHES TO THE ORIGINAL BOUNDARY (NA),
AVERAGE NUMBER OF SAME-CATEGORY OCCURRENCES (NSC), AND
AVERAGE ATTACK TRANSFERABILITY (AT) STATISTICS, BASED
ON ADVERSARIAL EXAMPLES CRAFTED BY FOOLMIX
ON ALL FOUR SUBSTITUTE MODELS. k = 0
SIGNIFIES WITHOUT Part II
Fig. 10. The attack performance of adversarial examples crafted by Foolmix
on Inc-v3 against various models under different top-k settings. k = 0 signifies
without Part II.
‘the other-class category of the adversarial example in the
current round is consistent with the previous round.’ Please
note that this does not mean that the categories in these cases
Authorized licensed use limited to: Chang'an University. Downloaded on December 18,2026 at 09:37:48 UTC from IEEE Xplore.  Restrictions apply.
LI et al.: FOOLMIX: STRENGTHEN THE TRANSFERABILITY OF ADVERSARIAL EXAMPLES 5297
TABLE XI
A COMPARISON OF DIFFERENT DATASET DOMAINS
are all consistent. AT represents the average black-box ASR
(transferability). It should be noted that both NA and NSC start
counting occurrences after a sample is misclassified (becomes
adversarial) in a certain round. It can be seen that for both
Foolmix13 and Foolmix31, NA has the highest occurrence at
k = 0, indicating more cases of moving closer to the original
classification boundary, while this significantly decreases at
k = 1 and k = 5. However, at k = 1, the occurrence of NSC
is the highest, suggesting that adversarial examples are more
likely to advance toward the same category during the crafting
process, which can lead to overfitting and consequently a
decrease in AT. Upon comprehensive consideration, setting
k = 5 ensures the minimal occurrences of both NA and NSC,
thereby achieving the optimal attack performance.
Furthermore, regarding how to determine the value of k in
top-k within the algorithm, we have also conducted additional
experiments to ascertain this value, as shown in Figure 10.
We can see that when k = 1, the transferable attack per-
formance of Foolmix not only fails to improve but decreases
compared to k = 0, This is consistent with the phenomenon
observed in Table X, and we believe it is caused by overfitting
issues. Interestingly, although the attack performance of k =
10 shows some improvement compared to k = 5, it generally
tends to decline. We analyzed that this occurs because when
k = 10, the activation frequency of Part II decreases, or it
may not even be activated. In addition, we also experimented
with a dynamic method of setting k, where k = K − 1,
with K (K > 1) being the rank of the original class in
the predictions for the adversarial examples in the current
round, meaning that k represents the number of all other
class labels preceding the original class label. In other words,
we aim to make the sample, after it becomes adversarial, move
towards an ensemble direction of all other classes that have
higher confidence than the original class. From the results,
it was evident that this approach was not particularly effective.
Given that sometimes we even observe K exceeding 500,
we analyzed that this is because the lower the confidence of
the other-class labels, the less potential feature information
they carry, making them less helpful in updating the global
direction. Therefore, we ultimately opted for k = 5, as overall
it exhibited the optimal performance.
H. Evaluation of Other Dataset Domains
To further evaluate the generalizability and robustness
of Foolmix, we additionally selected three classic dataset
domains with different numbers of categories, categorized as
coarse-grained and fine-grained types, namely CIFAR-10 [47],
GTSRB [48], and Food-101 [49]. The Table XI provides their
specific details.
TABLE XII
ASRS (%) ON FIVE NORMAL PRE-TRAINED MODELS FROM
DIFFERENT DATASET DOMAINS. THE ADVERSARIES ARE
CRAFTED ON THE RN101, MN-V3, AND REGN MODELS,
RESPECTIVELY. * INDICATES WHITE-BOX ATTACKS, AND
THE n IN FOOLMIXnz DENOTES THE NUMBER OF
RANDOM PIXEL-BLOCKS AND z DENOTES THE
NUMBER OF RANDOM LABELS CORRESPONDING
TO EACH RANDOM PIXEL-BLOCK. BOLDFACE
REPRESENTS THE BEST RESULT
Considering that these three dataset domains do not have
publicly available pre-trained models with the same structure
for use, we therefore selected five different models and inde-
pendently trained them on each of these three datasets. The
five models are RN101, MN-v3, RegN, VGG16, and DN161,
among which the first three serve as proxy models. Our com-
petitors are DIM, SNIM, and Admix. Considering technical
compatibility, we decided to exclude the model Inc-v3 and
the method ODIM, aiming to preserve the original resolutions
across various dataset domains listed in Table XI. It ensures
a fair comparison without resizing inputs or altering models
and methods. Simultaneously, we also used the intersection
refinement method to randomly select 2000 clean samples
from each dataset domain that could be 100% correctly
recognized by the corresponding five models to serve as the
test set. Table XII shows our experimental results, from which
several phenomena can be observed:
1) Regardless of the dataset domain, the transferability of
our Foolmix’s attacks is second to none. Compared to
our strongest competitor, Admix, our Foolmix13 and
Authorized licensed use limited to: Chang'an University. Downloaded on December 18,2026 at 09:37:48 UTC from IEEE Xplore.  Restrictions apply.
5298 IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY, VOL. 19, 2024
TABLE XIII
PERCEPTUAL QUALITY SCORES FOR ADVERSARIAL ATTACKS.
THE ADVERSARIAL EXAMPLES ARE CRAFTED ON THE INC-V3,
RN101, MN-V3, AND REGN MODELS, RESPECTIVELY.
NOTE: BOLDFACE REPRESENTS THE WORST RESULT
Foolmix31 respectively outperform it by 5.7% and 7.8%
on CIFAR-10, 3.6% and 4.6% on GTSRB, and 6.1% and
8.2% on Food-101.
2) Coarse-grained domains are more challenging to attack
compared to fine-grained domains. We attribute this to
the larger inter-class variations present in coarse-grained
datasets, where models typically learn more generalized
and robust key latent feature representations. These fea-
tures endow the models with greater resilience when
confronted with adversarial examples.
I. Perception Study
Under the same perturbation constraints, it is well known
that there are significant perception differences in the adversar-
ial examples. As a result, we conducted a Foolmix perception
study in conjunction with the other baseline methods. We use
SSIM [50], PSNR [51], and LPIPS [52] as perceptual metrics,
which assess how similar two images are in a way that
corresponds to human judgment, and the results are shown
in Table XIII. It should be noted that the bold quality scores
in Table XIII indicate the worst results. The experimental
results show that Foolmix’s superior attack performance does
not come at the expense of perception.
J. Visualizations on Adversarial Examples
Figure 11 shows eight randomly chosen clean images and
their corresponding adversarial examples crafted by various
attacks. The adversarial examples are crafted on the Inc-v3 by
Fig. 11. Adversarial examples crafted by various attack methods on Inc-v3.
ODIM [12], Admix, Foolmix13 and Foolmix31, respectively.
It can be observed that these crafted adversarial examples are
```

## 原文图表

![fig6-ablation.png · PDF 第 8 页](assets/fig6-ablation.png)
![fig7-random-pixel-blocks.png · PDF 第 10 页](assets/fig7-random-pixel-blocks.png)
![fig8-patch-size-foolmix13.png · PDF 第 11 页](assets/fig8-patch-size-foolmix13.png)
![fig9-patch-size-foolmix31.png · PDF 第 11 页](assets/fig9-patch-size-foolmix31.png)
![fig10-topk-performance.png · PDF 第 11 页](assets/fig10-topk-performance.png)
![fig11-visualization.png · PDF 第 13 页](assets/fig11-visualization.png)
![page-10-image-01.png · PDF 第 10 页](assets/page-10-image-01.png)

<!-- pdf-extraction:end -->
