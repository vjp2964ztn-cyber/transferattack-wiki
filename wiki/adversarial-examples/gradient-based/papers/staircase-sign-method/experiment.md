---
type: Gradient-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Staircase Sign Method for Boosting Adversarial Attacks
section: experiment
resource: paper.pdf#page=5
sources:
- id: pdf
  resource: paper.pdf#page=5
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2104.09722v2
  title: Staircase Sign Method for Boosting Adversarial Attacks
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=5)

<!-- pdf-extraction:start -->

## 原文

```text
4. Experiments
To demonstrate the effectiveness of our staircase sign
mechanism, we conduct extensive experiments based on the
family of FGSM methods. Firstly, we introduce the setup
of experiments in Sec. 4.1. Secondly, we analyze the effect
of staircase number in Sec. 4.2. Then the attack success
rates for normally trained models, black-box robust mod-
els and white-box robust models are reported in Sec. 4.3,
Sec. 4.4 and Sec. 4.5, respectively. After that, we discuss
the effect of different ϵ in Sec. 4.6. Finally, we give an in-
sight into our method in Sec. 4.7. Due to the space limita-
tion, non-targeted attacks are discussed in Appendix Sec.3.
Notably, our non-targeted FGS2M variants can outperform
vanilla FGSM ones by 19.1% at most.
4.1. Setup
Networks: In this paper, we consider sixteen well-
known models, including six normally trained models:
Inception-v3 (Inc-v3) [39], Inception V4 (Inc-v4) [38],
Inception-ResNet V2 (IncRes-v2) [38], ResNet-50 (Res-
50), ResNet-101 (Res-101) and ResNet-152 (Res-152) [14],
three ensemble adversarial training models: Inc-v3ens3,
Inc-v3ens4 and IncRes-v2ens [43], another four widely
used defenses2: HGD [23], NIPS-r3 [42], R&P [47], and
NRP [31], and three white-box robust feature denosing
models: Res152B, Res152D and ResNext101DA [48].
Dataset: We conduct our experiments on ImageNet-
compatible dataset3. This dataset is comprised of 1,000 im-
ages, and widely used in recent FGSM-based attacks [5, 6,
10,11,22,49]. The target label for each image in this dataset
is pre-set and usually different.
Parameters: To comprehensively compare the perfor-
mance between different attack methods, in our experi-
ments, the maximum perturbation ϵ is set to 16 unless oth-
erwise stated, the iteration T of all methods is 20, and thus
the step size α = ϵ/T = 0.8. When attacking an ensem-
ble of M models simultaneously, the weight for the logits
of each model is equal, i.e., 1/M. For MI-FGSM [5], the
decay factor µ = 1.0. For DI-FGSM [49], the transfor-
mation probability p = 0.7. For TI-FGSM [6], when the
victim model is in normally trained models, the Gaussian
kernel length is 5 × 5, and 15 × 15 for defense models. For
Po-FGSM [22], we set λ = 0.1. For PI-FGSM [10] and
PI-FGSM++ [11], the project kernel length is 3 × 3, the am-
pliﬁcation factor β = 10, and the project factor γ = 0.8βα
unless otherwise stated. The temperature τ for PI-FGSM++
is set to 1.5. For our S2M, the number of staircase K is set
to 64. Please note that the parameters of each method are
2For HGD, R&P, NIPS-r3, we adopt the ofﬁcial models provided in
corresponding papers. NRP uses Inc-v3ens3 to classify puriﬁed images.
3https : / / github . com / tensorflow / cleverhans /
tree / master / examples / nips17 _ adversarial _
competition/dataset
5
1 2 4 8 16 32 64 128 256
Staircase number K
92
94
96
98
100Targeted Attack success rate (%)
(a)
I-FGS2M
DI2-FGS2M
MI-FGS2M
TI-FGS2M
Po-FGS2M
PI-FGS2M
1 2 4 8 16 32 64 128 256
Staircase number K
90
92
94
96
98Targeted Attack success rate (%)
(b)
M-DI2-FGS2M
T-DI2-FGS2M
T-Po-M-DI2-FGS2M
P-T-DI2-FGS2M
1 2 4 8 16 32 64 128 256
Staircase number K
50
60
70
80
90Targeted Attack success rate (%)
(c)
T-DI2-FGS2M
T-M-DI2-FGS2M++
T-Po-M-DI2-FGS2M
P-T-DI2-FGS2M++
Figure 4. The success rates (%) of targeted white-box attack (Ensemble) for different methods w.r.t. staircase number K (K = 1 denotes
SM and K≥ 2 denotes S2M). For (a) and (b), the adversarial examples are crafted via an ensemble of Inc-v4, IncRes-v2 and Res-152. For
(c), the white-box models are an ensemble of Inc-v3, Inc-v4, IncRes-v2, Res-152, Res-101, Res-50, Inc-v3ens4 and IncRes-v2ens.
1 2 4 8 16 32 64 128 256
Staircase number K
0
5
10
15
20
25
30Targeted Attack success rate (%)
(a)
I-FGS2M
DI2-FGS2M
MI-FGS2M
TI-FGS2M
Po-FGS2M
PI-FGS2M
1 2 4 8 16 32 64 128 256
Staircase number K
15
20
25
30
35
40
45
50Targeted Attack success rate (%)
(b)
M-DI2-FGS2M
T-DI2-FGS2M
T-Po-M-DI2-FGS2M
P-T-DI2-FGS2M
1 2 4 8 16 32 64 128 256
Staircase number K
20
30
40
50
60Targeted Attack success rate (%)
(c)
T-DI2-FGS2M
T-M-DI2-FGS2M++
T-Po-M-DI2-FGS2M
P-T-DI2-FGS2M++
Figure 5. The success rates (%) of targeted black-box attack (Hold-out) for different methods w.r.t. staircase number K (K = 1 denotes
SM and K≥ 2 denotes S2M). For (a) and (b), the adversarial examples are crafted via an ensemble of Inc-v4, IncRes-v2 and Res-152,
and the hold-out model is Inc-v3. For (c), the white-box models are an ensemble of Inc-v3, Inc-v4, IncRes-v2, Res-152, Res-101, Res-50,
Inc-v3ens4 and IncRes-v2ens, and the hold-out model is Inc-v3ens3.
ﬁxed no matter what methods are combined.
Evaluation Metrics: We use attack success rate (%) to
evaluate the performance of targeted attacks. In particular,
“Hold-out” is the success rate of the black-box models (i.e.
transferability), “Ensemble” denotes the white-box success
rates for an ensemble of models, and “AoE” [11] averages
the white-box success rate of each model.
4.2. The Effect of Staircase Number K
In this section, we analyze the effect of the staircase
number K for the state-of-the-art FGSM-based attacks.
Here we tune K = 2, 4, 8,..., 256. Please note that our
methods only take K ≥ 2 as the input. K = 1 denotes their
corresponding FGSM-based baseline.
The experimental results of white-box attacks (Ensem-
ble) are illustrated in Figure 4 (the discussion on AoE is left
in Appendix Sec.2). A ﬁrst glance shows that our FGS2M
variants have achieved an impressive improvement even
when K = 2. When the substitute model is an ensemble of
six normally trained and two ensemble adversarial training
models (i.e. Figure 4(c)), T-DI2-FGS2M signiﬁcantly out-
performs T-DI2-FGSM by 17.1%. As the number of stair-
case increases, the success rate continues to rise and then
remains stable after K exceeds 64. For the methods whose
success rates are already close to 100%, e.g Po-FGSM in
Figure 4(a), our FGS2M variant does not degrade their great
white-box performance.
We also depict the improvement curve for the black-box
attacks (Hold-out) in Figure 5. Compared with the vanilla
FGSM implementation, our FGS2M variants improve the
transferability by a large margin as a whole. Specially,
when transferring adversarial examples to normally trained
models (Figure 5(a)), DI-FGS2M with K = 64 sharply in-
creases the success rate by 13.4% (from 15.4% to 28.8%).
Besides, as shown in Figure 5(c), our methods also boost the
attack performance on defenses, i.e., consistently outper-
form the corresponding baseline attacks by 4.3% ∼ 16.5%.
Considering that the curves turn to remain stable when K is
big and most of methods reach the peak when K = 64 in
Figure 4 and Figure 5, we set the staircase number K = 64
6
Table 1. The success rates (%) of targeted FGSM-based/FGS2M-based attacks. We study four models—Inc-v3, Inc-v4, Res-152 and
IncRes-v2, and adversarial examples are crafted via an ensemble of three of them. In each column, “-” denote the hold-out model.
Metrics Attacks -Inc-v3 -Inc-v4 -Res-152 -IncRes AVG.
Ensemble
I – (FGSM / FGS2M) 99.9 / 100.0 99.9 / 100.0 100.0 / 100.0 100.0 / 100.0 100.0 / 100.0
MI – (FGSM / FGS2M) 99.9 / 99.9 99.9 / 100.0 100.0 / 100.0 100.0 / 100.0 100.0 / 100.0
DI2 – (FGSM / FGS2M) 91.8 / 98.3 93.3 / 98.2 94.5 / 98.7 94.8 / 98.5 93.6 / 98.4
TI – (FGSM / FGS2M) 99.9 / 99.9 99.8 / 99.9 97.0 / 99.9 100.0 / 100.0 99.2 / 99.9
Po – (FGSM / FGS2M) 100.0 / 100.0 99.9 / 100.0 100.0 / 100.0 100.0 / 100.0 100.0 / 100.0
PI – (FGSM / FGS2M) 99.9 / 99.7 99.9 / 99.9 100.0 / 99.9 99.8 / 99.8 99.9 / 99.8
M-DI2-FGSM – (FGSM / FGS2M) 88.9 / 95.7 90.4 / 96.7 91.0 / 96.2 92.8 / 98.3 90.8 / 96.7
T-DI2-FGSM – (FGSM / FGS2M) 92.0 / 97.7 92.2 / 97.7 93.2 / 98.2 94.0 / 98.5 92.9 / 98.0
T-Po-M-DI2 – (FGSM / FGS2M) 91.4 / 97.4 93.0 / 97.4 91.9 / 96.5 94.9 / 97.5 92.8 / 97.2
P-T-DI2 – (FGSM / FGS2M) 99.0 / 99.2 99.3 / 99.1 99.2 / 99.3 99.4 / 99.5 99.2 / 99.3
AoE
I – (FGSM / FGS2M) 94.7 / 97.2 88.6 / 93.3 92.5 / 97.0 89.7 / 93.1 91.4 / 95.2
MI – (FGSM / FGS2M) 94.5 / 96.6 90.1 / 93.5 93.4 / 97.0 90.5 / 93.2 92.1 / 95.1
DI2 – (FGSM / FGS2M) 77.8 / 89.1 76.3 / 86.8 84.4 / 93.7 77.8 / 86.0 79.1 / 88.9
TI – (FGSM / FGS2M) 94.0 / 97.0 87.2 / 92.3 92.5 / 96.6 88.6 / 92.3 90.6 / 94.6
Po – (FGSM / FGS2M) 88.7 / 92.8 82.4 / 88.5 78.6 / 85.9 87.1 / 91.6 84.2 / 89.7
PI – (FGSM / FGS2M) 98.1 / 97.9 97.1 / 97.4 98.1 / 98.0 96.6 / 96.9 97.5 / 97.6
M-DI2 – (FGSM / FGS2M) 75.4 / 84.8 74.6 / 83.7 80.9 / 89.8 76.6 / 85.0 76.9 / 85.8
T-DI2 – (FGSM / FGS2M) 78.6 / 89.1 75.9 / 87.0 83.8 / 93.6 76.8 / 86.6 78.8 / 89.1
T-Po-M-DI2 – (FGSM / FGS2M) 79.4 / 86.3 76.4 / 83.8 77.0 / 84.6 78.0 / 84.6 77.7 / 84.8
P-T-DI2 – (FGSM / FGS2M) 94.8 / 94.5 93.3 / 93.1 97.0 / 97.2 92.7 / 93.5 94.5 / 94.6
Hold-out
I – (FGSM / FGS2M) 1.2 / 4.6 1.2 / 3.4 0.0 / 1.1 0.9 / 1.9 0.8 / 2.8
MI – (FGSM / FGS2M) 6.3 / 6.5 3.6 / 3.7 1.6 / 1.4 3.0 / 3.6 3.6 / 3.8
DI2 – (FGSM / FGS2M) 15.4 / 28.8 13.8 / 27.6 3.2 / 8.6 9.4 / 20.6 10.5 / 21.4
TI – (FGSM / FGS2M) 1.6 / 6.1 1.3 / 4.2 0.3 / 1.3 0.8 / 3.2 1.0 / 3.7
Po – (FGSM / FGS2M) 1.1 / 4.8 0.9 / 2.9 0.0 / 0.4 0.3 / 2.3 0.6 / 2.6
PI – (FGSM / FGS2M) 22.4 / 28.9 17.2 / 23.2 4.2 / 6.2 13.9 / 20.9 14.4 / 19.8
M-DI2 – (FGSM / FGS2M) 23.8 / 31.5 24.1 / 30.8 12.3 / 14.2 21.3 / 28.3 20.4 / 26.2
T-DI2 – (FGSM / FGS2M) 15.5 / 29.8 15.9 / 30.6 3.9 / 9.7 11.3 / 25.1 11.6 / 23.8
T-Po-M-DI2 – (FGSM / FGS2M) 34.7 / 41.8 32.3 / 40.4 17.3 / 18.0 28.3 / 34.4 28.2 / 33.7
P-T-DI2 – (FGSM / FGS2M) 46.9 / 50.2 47.1 / 50.8 14.2 / 19.4 41.3 / 44.7 37.4 / 41.3
in the following experiments. Note that the computational
overhead of the percentage calculation is almost negligible
compared to the cost of forward pass and backpropagation.
4.3. Attacking Normally Trained Models
In this section, we compare ten FGSM-based attacks in-
cluding I-FGSM, MI-FGSM, DI2-FGSM, TI-FGSM, Po-
FGSM, M-DI2-FGSM, T-DI2-FGSM, T-Po-M-DI2-FGSM,
P-T-DI2-FGSM with our FGS2M variants. In this experi-
ment, four models including Inc-v3, Inc-v4, Res-152, and
IncRes-v2 are considered. We select one model as the hold-
out model to evaluate the transferability, and an ensemble
of the rest three with the weight of each model 1/3 serves
as the substitute model.
As indicated in Table 1, our proposed FGS2M variants
effectively boost both the white-box and black-box attacks.
On average, they increase the success rate in Ensemble,
AoE and Hold-out cases by 2.1%, 5.3% and 5.1%, respec-
tively. This demonstrates that our adversarial examples are
more close to the global optimal attack region.
From the results of Table 1, we also observe that several
methods, especially for these integrated with diversity input
patterns (DI2), suffer from SM which cannot well utilize the
gradient with respect to the random input transformation.
Speciﬁcally, DI2-FGSM only successfully attack 93.6% im-
ages against the substitute model (Ensemble). The average
success rate of each white-box model (AoE) is even reduced
to 79.1%, and merely 10.5% images transfer to the black-
box model (Hold-out) on average. With the help of our S2M
at each iteration, we dramatically alleviate the poor gradi-
ent estimation problem, that is, increasing the success rate
in Ensemble and AoE cases by 4.8% and 9.8%, respec-
tively. Furthermore, in the Hold-out case our DI2-FGS2M
remarkably improves the transferability by 10.9%.
Another observation from the results is that the staircase
sign perturbation seems to be less effective on vanilla MI
but more effective for other momentum-based methods in
the black-box manner, e.g., M-DI2. It may be because that
vanilla MI will impose a more signiﬁcant noise curing [22],
thus causing a lack of diversity and adaptability of update
direction derived by our FGS2M variants.
4.4. Attacking Black-box Robust Defenses
Defense models are shown to effectively withstand the
transferable adversarial examples in the black-box scenario.
Therefore, here we compare four stronger FGSM-based at-
tacks including T-DI2-FGSM, T-M-DI2-FGSM, T-Po-M-
DI2-FGSM, P-T-DI2-FGSM++ with our FGS2M variants,
7
Table 2. The success rates (%) of targeted FGSM-based/FGS2M-based attacks. We study three models—Inc-v3ens3, Inc-v3ens4 and
IncRes-v2ens, and adversarial examples are crafted via an ensemble of eight of {Inc-v3, Inc-v4, Res-152, Res-101, Res-50, IncRes-v2,
Inc-v3ens3, Inc-v3ens4 and IncRes-v2ens}. In each column, “-” denote the hold-out model.
Metrics Attacks -Inc-v3ens3 -Inc-v3ens4 -IncRes-v2ens AVG.
Ensemble
T-DI2 – (FGSM / FGS2M) 56.5 / 78.1 56.5 / 77.8 55.2 / 76.7 56.1 / 77.5
T-M-DI2 – (FGSM / FGS2M) 44.8 / 64.7 45.4 / 64.9 48.9 / 68.4 46.4 / 66.0
T-Po-M-DI2 – (FGSM / FGS2M) 58.9 / 74.3 58.3 / 75.3 60.6 / 76.9 59.3 / 75.5
P-T-DI2++ – (FGSM / FGS2M) 94.0 / 94.2 94.1 / 93.8 94.2 / 95.0 94.1 / 94.3
AoE
T-DI2 – (FGSM / FGS2M) 43.4 / 65.1 44.6 / 65.5 46.2 / 68.1 44.7 / 66.2
T-M-DI2 – (FGSM / FGS2M) 34.7 / 52.1 36.2 / 52.4 37.8 / 54.5 36.2 / 53.0
T-Po-M-DI2 – (FGSM / FGS2M) 48.5 / 63.8 48.9 / 63.8 50.1 / 65.5 49.2 / 64.4
P-T-DI2++ – (FGSM / FGS2M) 87.2 / 87.3 87.0 / 87.1 88.1 / 87.9 87.4 / 87.4
Hold-out
T-DI2 – (FGSM / FGS2M) 13.4 / 29.9 12.6 / 30.0 10.4 / 29.0 12.1 / 29.6
T-M-DI2 – (FGSM / FGS2M) 14.6 / 25.5 14.5 / 25.2 14.2 / 24.3 14.4 / 25.0
T-Po-M-DI2 – (FGSM / FGS2M) 20.4 / 33.9 20.0 / 32.5 19.2 / 30.8 19.9 / 32.4
P-T-DI2++ – (FGSM / FGS2M) 56.0 / 60.3 56.5 / 58.1 45.5 / 51.7 52.7 / 56.7
Table 3. The success rates (%) of targeted FGSM-based/FGS2M-based attacks. We study four models—HGD, NIPS-r3, R&P and NRP,
and adversarial examples are crafted via an ensemble of {Inc-v3, Inc-v4, Res-152, Res-101, Res-50, IncRes-v2, Inc-v3ens3, Inc-v3ens4
and IncRes-v2ens}.
Attacks HGD R&P NIPS-r3 NRP AVG.
T-DI2 – (FGSM / FGS2M) 23.2 / 50.3 26.8 / 52.9 24.8 / 47.0 0.9 / 3.9 18.9 / 38.5
T-M-DI2 – (FGSM / FGS2M) 23.3 / 41.5 23.6 / 41.0 22.4 / 38.6 7.8 / 13.4 19.3 / 33.6
T-Po-M-DI2 – (FGSM / FGS2M) 25.9 / 41.6 26.1 / 42.3 25.0 / 38.2 10.6 / 16.5 21.9 / 34.7
P-T-DI2++ – (FGSM / FGS2M) 76.3 / 78.4 82.3 / 84.1 77.9 / 80.1 28.8 / 31.2 66.3 / 68.5
and adversarial examples are crafted via an ensemble of
part or all of {Inc-v3, Inc-v4, Res-152, Res-101, Res-50,
IncRes-v2, Inc-v3ens3, Inc-v3ens4 and IncRes-v2ens}.
As demonstrated in Table 2, regardless of the attacks are
white-box or black-box, our methods generally surpass the
vanilla FGSM-based methods. Speciﬁcally, in the white-
box manner, FGS2M-based attacks, on average, outper-
form FGSM-based ones by 14.4% (Ensemble) and 13.4%
(AoE). This again demonstrates that our method can effec-
tively alleviate the poor gradient estimation problem caused
by SM. Besides, even under the more challenging black-
box attack manner (shown in Table 2 and Table 3), our pro-
posed attacks can signiﬁcantly improve the transferability
by 12.8% on average. Remarkably, compared with T-DI2-
FGSM, which only successfully transfers 23.2% adversarial
examples to HGD, our T-DI2-FGS2M can further enhance
the transferability by 27.1%. Besides, when crafting adver-
sarial perturbation by our proposed FGS2M implementation
of P-T-DI2++, resultant adversarial examples can fool R&P
with a high success rate of 84.1%.
4.5. Attacking White-box Robust Defenses
To further demonstrate the superiority of our pro-
posed method, we consider three feature denoising models
(Res152B, Res152D, ResNext101DA) [48] which are even
robust against white-box attacks. Since Gao et al. [10] have
shown that transferable techniques are less effective for at-
tacking these feature denoising model, here we do not con-
sider the combined version of these attacks and just report
white-box results of I, MI, DI, TI, Po and PI.
As shown in Table 4, our FGS2M variants consistently
outperform vanilla FGSM ones in this challenging white-
box scenario. Compared with vanilla FGSM implementa-
tion of I, MI, DI, TI, Po and PI, our FGS2M variants can
surpass them by 9.8%, 6.3%, 4.3%, 4.0%, 7.0% and 8.5%,
respectively. This result again demonstrates that our method
can yield better adversarial solution for attacking defense
models.
4.6. Experiments for Different ϵ
In Table 5, we discuss the attack success rates with re-
spective to maximum perturbation ϵ, i.e., 4, 8 and 12. Sim-
ilar with the result of ϵ = 16, our proposed methods con-
sistently outperform the vanilla FGSM-based methods. Be-
sides, as ϵ grows, the gap between our FGS2M variants and
FGSM baselines can be further enlarged.
4.7. Insight into Staircase Sign Method
To better understand the effect of our staircase sign de-
sign, in this section, we give an insight into it from a
perspective of resultant update direction. As described in
Sec. 3, the motivation behind S2M is to mitigate the prob-
lem of poor gradient estimation resulting from SM. To
prove our proposed method does have this advantage, here
we investigate the cosine similarity between raw gradient
on the victim model and update direction on the substi-
8
Table 4. The white-box success rate (%) of targeted FGSM-based/FGS2M-based attacks. We study three models—Res152B , Res152D
and ResNext101DA, and adversarial examples are crafted via each of them. Following [10], here we set β = 2.5 and γ = 0.25βα for PI.
Attacks Res152B Res152D ResNext101DA AVG.
I – (FGSM / FGS2M) 11.2 / 20.2 9.5 / 18.2 9.6 / 21.4 10.1 / 19.9
MI – (FGSM / FGS2M) 6.7 / 12.8 5.3 / 11.4 5.2 / 11.7 5.7 / 12.0
DI – (FGSM / FGS2M) 0.7 / 5.7 1.0 / 4.2 0.8 / 5.4 0.8 / 5.1
TI – (FGSM / FGS2M) 6.2 / 11.0 5.2 / 8.6 5.5 / 9.3 5.6 / 9.6
Po – (FGSM / FGS2M) 8.5 / 15.1 7.3 / 13.2 7.3 / 15.9 7.7 / 14.7
PI – (FGSM / FGS2M) 11.8 / 20.0 10.5 / 17.8 10.5 / 20.5 10.9 / 19.4
Table 5. The success rates (%) of targeted FGSM-based/FGS2M-based attacks under ϵ = 4, 8, 12. Adversarial examples are crafted via an
ensemble of {Inc-v3, Inc-v4, Res-152, Res-101, Res-50, IncRes-v2, Inc-v3ens4 and IncRes-v2ens} and the hold-out model is Inc-v3ens3.
Perturbations Attacks Ensemble AoE Hold-out
ϵ = 4
T-DI2 – (FGSM / FGS2M) 1.6 / 5.5 2.5 / 6.7 0.1 / 0.3
T-M-DI2 – (FGSM / FGS2M) 1.3 / 2.9 1.7 / 3.6 0.2 / 0.4
T-Po-M-DI2 – (FGSM / FGS2M) 1.9 / 4.3 3.3 / 6.7 0.2 / 0.4
P-T-DI2++ – (FGSM / FGS2M) 19.4 / 21.3 21.0 / 21.6 2.1 / 3.6
ϵ = 8
T-DI2 – (FGSM / FGS2M) 15.2 / 34.5 14.1 / 29.5 1.5 / 5.9
T-M-DI2 – (FGSM / FGS2M) 11.5 / 21.8 10.3 / 19.3 2.6 / 4.8
T-Po-M-DI2 – (FGSM / FGS2M) 15.5 / 28.1 17.1 / 27.5 3.0 / 6.6
P-T-DI2++ – (FGSM / FGS2M) 65.2 / 66.1 56.9 / 57.4 17.1 / 20.1
ϵ = 12
T-DI2 – (FGSM / FGS2M) 35.4 / 60.0 30.2 / 50.8 6.1 / 18.6
T-M-DI2 – (FGSM / FGS2M) 27.9 / 45.3 23.1 / 38.1 7.6 / 14.9
T-Po-M-DI2 – (FGSM / FGS2M) 34.9 / 52.1 32.0 / 46.8 10.1 / 17.5
P-T-DI2++ – (FGSM / FGS2M) 84.9 / 86.4 76.7 / 77.0 38.6 / 41.9
-Inc-v3 -Inc-v4 -Res-152 -IncRes-v2
Hold-out model
0.0
0.5
1.0
1.5
2.0
2.5Cosine similarity
1e 2
+38.1%
+38.6%
+38.1%
+36.2%
I-FGSM
I-FGS2M
Figure 6. We compared I-FGSM with our I-FGS2M in terms
of cosines similarity between update direction on the substitute
model and raw gradient on the victim model. Adversarial exam-
ples are crafted via an ensemble of three of {Inc-v3, Inc-v4, Res-
152 and IncRes-v2}, and “-” denotes the hold-out model.
tute model. The result is shown in Figure 6. Compared
with widely used SM, our proposed S2M can boost cosine
similarity by an additional 37.8% on average. This result
demonstrates that S2M can signiﬁcantly narrow the gap be-
tween the substitute model and the victim model.
```

<!-- pdf-extraction:end -->
