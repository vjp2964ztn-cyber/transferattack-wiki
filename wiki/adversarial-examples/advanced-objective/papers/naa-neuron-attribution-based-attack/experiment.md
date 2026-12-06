---
type: Advanced objective
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Improving Adversarial Transferability via Neuron Attribution-based Attacks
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
4. Experiments
In this section, we launch extensive experiments to eval-
uate the effectiveness of our proposed methods. We first
clarify the setup of the experiments. After that, we illus-
trate the attacking results of our methods against compet-
itive baseline methods under various experimental settings
and state the attack effectiveness on advanced defense mod-
els. The experiment results demonstrate the effectiveness of
our methods that further improve the transferability of ad-
versarial examples compared with baseline methods. Fur-
thermore, we analyze the positive and negative attribution
transformation functions as well as the hyperparameter γ to
understand the significance of neuron attributions with dif-
ferent polarities and values. Finally, we present the ablation
study on the target feature map layers and the hyperparam-
eter n in the Integrated Attention equation.
4.1. Experiment Setup
We follow the protocol of the baseline method [33] to
set up the experiments for a fair comparison to attack image
classification models trained on ImageNet [23]. ImageNet
is also the most widely utilized benchmark task for transfer-
based adversarial attacks [2, 16, 36]. Here are the details of
the experiment setup.
Dataset. We follow the dataset of the baseline method
[33] by randomly sampling 1000 images of different cat-
egories from the ILSVRC 2012 validation set [23]. We
check that all of the attacking models are almost approach-
ing 100% classification success rate in this paper.
Models. We choose four representative models contain-
ing Inception-v3 (Inc-v3) [29], Inception-v4 (Inc-v4) [28],
Inception-Resnet-v2 (IncRes-v2) [28] and Resnet-v2-152
(Res-v2) [11,12] as the source model to craft adversarial ex-
amples. We consider undefended (normally trained) mod-
els and defended (adversarial training and advanced defense
technique) models as the target models. For undefended
models, we use the four source models as the target mod-
els. For defended models, we consider adversarial training
and advanced defense models because adversarial training
is a simple but effective technique [21] and advanced de-
fense models are robust against black-box adversarial at-
tacks. We select five adversarially trained models: adver-
sarially trained Inception-v3 (Inc-v3adv), ensemble of three
adversarially trained Inception-v3 models (Inc-v3ens3), en-
semble of four adversarially trained Inception-v3 mod-
els (Inc-v3ens4), adversarially trained Inception-Resnet-v2
(IncRes-v2adv) and ensemble of three adversarially trained
Inception-Resnet-v2 models (IncRes-v2ens3). We also select
seven advanced defense methods covering random resizing
14997
Model Attack Inc-v3 Inc-v4 IncRes-v2 Res-v2 Inc-v3 adv IncRes-v2 adv Inc-v3 ens3 Inc-v3 ens4 IncRes-v2 ens3
Inc-v3
MIM-PD 99.8 70.0 67.6 53.6 31.0 28.0 21.3 22.0 9.3
NRDM-PD 87.3 66.7 62.8 59.5 29.7 22.9 12.2 18.6 13.6
FDA-PD 76.0 50.4 46.5 39.2 23.0 16.0 10.8 12.1 8.0
FIA-PD 98.7 87.2 86.1 80.1 59.8 57.1 38.5 37.3 21.5
NAA-PD 98.8 89.4 88.4 83.6 67.9 68.6 55.4 55.6 33.8
Inc-v4
MIM-PD 81.4 99.3 72.0 59.4 30.6 28.8 23.9 24.5 12.5
NRDM-PD 88.8 97.0 80.2 78.4 34.2 35.0 21.3 19.2 8.6
FDA-PD 91.4 99.2 87.1 82.2 36.6 38.0 21.9 20.9 9.1
FIA-PD 90.6 97.1 88.8 84.9 55.3 60.7 45.5 42.1 23.5
NAA-PD 91.5 97.7 89.7 86.5 61.3 87.9 55.4 53.6 34.4
IncRes-v2
MIM-PD 80.6 76.5 98.1 64.0 36.7 41.7 28.8 26.7 16.3
NRDM-PD 76.5 75.4 79.6 66.3 40.8 32.3 18.6 30.6 26.0
FDA-PD 78.6 76.0 80.3 66.3 41.2 35.6 17.4 29.9 25.3
FIA-PD 85.1 79.9 90.9 76.5 66.9 66.7 49.7 44.9 31.9
NAA-PD 85.5 82.5 93.9 79.3 69.4 71.3 61.9 59.0 48.3
Res-v2
MIM-PD 81.8 76.7 75.7 99.4 42.0 44.5 36.3 34.3 18.1
NRDM-PD 60.6 55.9 50.0 87.2 26.2 18.2 13.8 14.5 5.9
FDA-PD 64.7 60.1 56.5 92.1 28.7 21.5 13.6 15.5 7.1
FIA-PD 90.0 88.4 87.9 98.7 71.0 69.7 58.3 53.9 34.6
NAA-PD 92.0 90.7 90.3 98.7 76.0 78.9 72.4 68.0 52.8
Table 2. The attack success rates (%) on four undefended models and five adversarially trained models by various momentum optimization
based attacks with input transformations (PIM and DIM). The adversarial examples are crafted on Inc-v3, Inc-v4, IncRes-v2, and Res-v2,
respectively. The best result is in bold.
and padding (R&P) [37], NIPS-r31, feature distillation (FD)
[20], compression defense (ComDefend) [15], and random-
ized smoothing (RS) [4], PGD-based adversarial training
(PGD) [24], and Fast adversarial training (Fast) [34].
Baseline Methods. We choose the advanced gradient-
based iterative adversarial attacks: MIM [6] as our baseline,
which we also utilize as an optimization method. Addition-
ally, we select three feature-level adversarial attack meth-
ods: NRDM [22], FDA [8] and FIA [33] as our compet-
itive baselines, where FIA is state-of-the-art. NRDM di-
rectly increases the difference between the original exam-
ple and adversarial example on the target feature map. FDA
utilizes mean activation to split the feature map into posi-
tive and negative activation then they suppress the positive
activation and enhance the negative activation. FIA com-
putes the average gradient of the input with random drop
transformation [26] as the attention and reduces the multi-
plication of the attention and activation on the target layer.
We compare our approach with them in various settings to
validate the effectiveness of our method. In addition, we in-
tegrate all the methods with two well-known input transfor-
mation methods: DIM [38] and PIM [9] to further validate
the superiority of our method. We denote our method com-
bined with input transformation methods as NAA-PD. The
basic baseline method MIM combined with input transfor-
1https://github.com/anlthms/nips-2017/tree/master/mmd
mation methods as MIM-PD. Furthermore, we denote other
feature-level adversarial attacks combined with input trans-
formation methods as NRDM-PD, FDA-PD, and FIA-PD.
Evaluation. The attack success rate is the ratio of
the adversarial examples that successfully mislead the tar-
get model among all the generated adversarial examples.
Therefore, we utilize the attack success rate on the target
model by the crafted adversarial examples to evaluate the
attacking performance.
Parameter. For a fair comparison, we follow the pa-
rameter setting in [33] to set the maximum perturbation of
ϵ = 16 and the number of iteration T = 10, so the step
length α = ϵ T = 1.6. Furthermore, We set the decay factor
µ = 1.0 for all the baselines because all the baselines uti-
lize the momentum method as the optimizer. For the input
transformation methods, we set transformation probability
to be 0.7 for DIM. we take the amplification factor to be
2.5 and kernel size to be 3 for PIM. For our own method,
we follow [25] to implement the Integrated Attention and
we choose the middle layer to be the target layer. Specifi-
cally, we select to attack Mixed 5b for Inception-v3 (Inc-
v3), Mixed 5e for Inception-v4 (Inc-v4), Conv2d 4a 3x3
for Inception-Resnet-v2 (IncRes-v2) and the last layer of
block2 for Resnet-v2-152 (Res-v2). To compare with the
state-of-the-art baselines, we treat neuron attributions with
different polarities and values equally. Therefore, we let
14998
Attack R&P NIPS-r3 FD ComDefend RS PGD Fast Average
MIM-PD 22.4 28.8 62.5 59.5 31.4 42.6 33.6 40.1
NRDM-PD 16.9 23.9 43.2 43.8 28.0 41.8 34.0 33.1
FDA-PD 16.3 23.1 37.0 37.7 27.8 41.5 30.5 30.6
FIA-PD 36.4 51.2 76.7 74.3 38.4 44.9 42.3 52.0
NAA-PD 46.8 62.9 83.2 80.9 40.4 46.8 43.9 57.9
Table 3. The attack success rates (%) of the adversarial examples on seven advanced defense mechanisms. The adversarial examples are
generated on the Inc-v3 model. The best result is in bold.
Figure 2. The attack success rates (%) of NAA under different
target layer settings.
γ = 1 and the transformation functions degrade to the lin-
ear functions.
4.2. Attack Results
In this section, we analyze the performance of our ap-
proach against the undefended models, adversarially trained
models and models with advanced defenses respectively.
Specifically, we attack a given source model and directly
test the other different models by crafted adversarial exam-
ples, which is the black-box setting. We also test the adver-
sarial examples on the source model itself in a white-box
setting.
We can see from Table 1, our approach achieves nearly
100 percent attack accuracy under the white-box setting.
Our method outperforms all the baselines in the black-
box setting which illustrates the high transferability of our
method. Although our method has a similar white-box at-
tacking success rate with FIA and a little bit worse white-
box attacking success rate than MIM, our method is more
transferable with a high attack success rate under the black-
box setting.
Then, we study the performance of our proposed attack-
ing method against the adversarially trained models. As
also shown in Table 1, NAA outperforms all of the baselines
under all the settings with a large margin of 10.5 %, which
validates our method has a strong attacking ability against
adversarially trained models. Especially, our method has a
similar white-box attack success rate with FIA and a worse
white-box attack success rate than MIM, but our approach
is more transferable.
Furthermore, we compose all the attacking methods with
input transformation methods: PIM and DIM to further im-
prove the transferability as shown in Table 2. Our approach
combined with input transformation methods also outper-
forms all the baseline methods by a considerable margin of
10.7% on average under the black-box setting, which fur-
ther demonstrates the superiority of our method.
In addition, we assess the performance of our proposed
NAA and other baseline attacks against the models with ad-
vanced defense mechanisms. We first take inc-v3 as the
source model and generate adversarial examples for all the
baseline methods with transformation inputs methods: PIM
and DIM. Then we test the prediction accuracy of adver-
sarial examples on advanced defended models as shown in
Table 3. Our proposed method achieves 57.9 % attack suc-
cess rate on average and surpasses all of the baselines more
than a margin of 5.9%, which shows a strong threat to state-
of-the-art defense methods.
From the above experiments, our proposed method has
more transferability compared with all of the baselines. We
conclude the reasons why NAA has strong transferability
are two-folded. First of all, the neuron attribution provides
a simple but effective way to model the importance of neu-
rons, which reflects the real attribution to the output. Fur-
thermore, the independent assumption simplifies the repre-
sentation of neuron attribution and improves the transfer-
ability of generated adversarial examples at the same time.
To illustrate, we consider a simple scenario when we attack
the target models that only change the later networks of the
source model. If we assume the former networks and later
networks of source models are related, the generated ad-
versarial examples will overfit the source model. Transfer
attack between the source model (Inc-v3) and source model
variants (Inc-v4) as the target model can partially validate
the reasons.
4.3. Ablation Study
In this section, we do ablation studies to analyze the three
factors in our proposed NAA. The first factor is the target
feature map layer to figure out which layer (shallow layer,
middle layer or deep layer) is prone to craft transferable ad-
versarial examples. The second factor is the integrated steps
number n to find its relationship with transferability. The
last factor is the weighted attribution including γ, fp(·) and
14999
Figure 3. The attack success rates (%) of NAA with different n
values.
fn(·) to examine the importance of neuron attributions with
different polarities and values.
Target Layer. We utilize NAA on different target lay-
ers to craft adversarial examples and observe the transfer-
ability. We choose Inc-v3 as the source model and differ-
ent target layers based on the network structure stages. As
shown in Figure 2, attacking the deep layers (Mix6a/Mix7a)
achieves the best white-box attack performance. However,
attacking middle layers (Mix4a/Mix5b) achieves the higher
transferable performance compared with the shallow lay-
ers (Conv1a/Conv2b) and deep layers (Mix6a/Mix7a). We
believe the shallow layers contain low-level features which
exert less influence on the output. Similarly, the deep layers
contain high-level features but the attack on the deep lay-
ers overfits the source model failing to craft transferable ad-
versarial examples. As a result, attacking the middle-level
features achieves the best performance.
Integrated Steps. We measure the transferability of ad-
versarial examples generated from the Inc-v3 model by al-
tering integrated steps. We observe from Figure 3 that with
the increase of integrated step, the transferability boosts.
Although the performance is improved, the computation
cost increases with n. In order to balance the performance
and computation cost, we choose n = 30 to achieve ade-
quate performance.
Weighted Attribution. We study the neuron attribution
from two sides: the polarity of neuron attribution and the
value of neuron attribution to figure out the significance.
We first analyze the importance between the positive attri-
bution and negative attribution by altering the value of γ in
Equation 3. As shown in Figure 4, the attack success rate
rises when we increase γ and it decreases when γ is greater
than 1. Therefore, γ = 1 achieves the best performance,
which implies the negative attributions are as significant as
positive attributions. Hence, positive attributions and nega-
tive attributions are equally important.
After that, we try different transformation functions to
measure the neuron attributions with different values, like
the exponential function that focuses more on the high value
and the logarithm function which focuses more on the low
value. We attack the Inc-v3 model to generate adversar-
Figure 4. The attack success rates (%) of NAA with different γ
values.
Undefended Models
 Adversarially Trained Models
Figure 5. Heat map of the average attack success rate on unde-
fended models and adversarially trained models under different
combinations of transformation functions.
ial examples based on different combinations of fp(·) and
fn(·) in Equation 3. We choose five transformation func-
tions: logarithm function, square root function, linear func-
tion, square function and exponential function. As shown
in Figure 5, the combination of linear functions has the best
performance, which implies the attributions with different
values have the same importance. All in all, we should treat
all attributions with different polarities or values equally.
```

## 原文图表

![page-07-image-01.png · PDF 第 7 页](assets/page-07-image-01.png)

<!-- pdf-extraction:end -->
