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
  at: '2026-12-06T07:21:47+00:00'
paper_title: 'DANAA: Towards transferable attacks with double adversarial neuron attribution'
section: experiment
resource: paper.pdf#page=7
sources:
- id: pdf
  resource: paper.pdf#page=7
  title: 原始 PDF
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=7)

<!-- pdf-extraction:start -->

## 原文

```text
4 Experiments
Extensive experiments have been conducted to demonstrate the efficiency of our
method. Following sections cover the topic of leveraged datasets, benchmarking
models and incorporated metrics. We also provide the experimental settings. We
performed five rounds of benchmarking experiments to compare our algorithm
with other methods, demonstrating the superiority of our approach to the base-
lines in terms of transferability for adversarial attacks. Moreover, we conducted
the ablation study to investigate our approach, focusing on the impact of various
learning rates and noise deviation on attack transferability.
4.1 Dataset
Followingotherliteraturemethods,thewidely-useddatasetsfromNAAwork[36]
are considered in this paper. The datasets consist 1000 images of different cat-
egories randomly selected from the ILSVRC 2012 validation set [23], which we
called a multiple random sampling(MRS) dataset.
8 Z. Jin et al.
4.2 Model
Weincludefourwidely-usedmodelsforimageclassificationtasks,namelyInception-
v3(Inc-v3)[27],Inception-v4(Inc-v4)[26],Inception-ResNet-v2(IncRes-v2)[26],
and ResNet-v2-152 (Res152-v2) [13], as source models for assessing the attack-
ing performance of our algorithm. We start with four pretrained models without
adversarial learning, which include Inc-v3, Inc-v4, IncRes-v2, and Res152-v2.
Later on, we construct more robust models for a in-depth comparison, such
as including adversarial training for the pretrained models. This results in two
adversarial trained models, including Inception-v3(Inc-v3-adv) and Inception-
Resnet-v2 (IncRes-v2-adv) [16]. The remaining three models are based on the
ensemble models: the ensemble of three adversarial trained Inception-v3(Inc-v3-
adv-3), the ensemble of four adversarial trained Inception-v3 (Inc-v3-adv-4), and
the ensemble of three adversarial trained Inception-Resnet-v2 (IncRes-v2-adv-
3), following the work from [29]. In [29], the models are combined by training the
sub-models of the corresponding model independently and finally weighting the
results of each sub-model to increase the accuracy and robustness of the model.
4.3 Evaluation Metrics
The attack success rate is selected as the metric to evaluate the performance.
It measures the proportion of the dataset where our method produces incorrect
label predictions after attacking. Hence, a higher success rate indicates improved
performance of the attack method.
4.4 Baseline methods
For comparison in our experiment, we selected five state-of-the-art attack meth-
ods as the baseline, including MIM [7], NRDM [21], FDA [10], FIA [32], and
NAA [36]. Furthermore, to test the effect of each model after combining in-
put transformation methods and to verify the superiority of our algorithm, we
apply both DIM and PIM to the attack methods. The implementation details
can be found in the open source repository. Consequently, we extend the model
comparison set with MIM-PD, NRDM-PD, FDA-PD, FIA-PD, NAA-PD and
DANAA-PD, respectively.
4.5 Parameter Setting
In the experiment, we set the parameters as following: the learning rate (lr) is
0.0025; the noise deviation is 0.25; and the maximum perturbation rate is 16,
which is derived from the number of iterations (15) and the step size (1.07). The
batch size is 10, and the momentum of the optimization process is 1. Since we
introduced the DIM and PIM algorithms to verify the superiority of our model
when combining input transformation methods, we set the transformation prob-
ability of DIM to 0.7, and the amplification factor and kernel size of PIM are 2.5
and 3, respectively. For the target layer of the attack, we choose the same layer
Towards transferable attacks with double adversarial neuron attribution 9
as in NAA. Specifically, we attack InceptionV3/InceptionV3/Mixed_5b/concat
layer for Inc-v3; InceptionV4/InceptionV4/Mixed_5e/concat layer for Inc-v4;
InceptionResnetV2/Ince-ptionResnetV2/Conv2d_4a_3x3/RelulayerforIncRes-
v2;theResNet-v2-152/blo-ck2/unit_8/bottleneck_v2/addlayerofRes152-v2[36].
4.6 Result
All the experiments are carried out with the hardware of RTX 2080Ti card.
A detailed replication package can be found in the open source repository at
https://github.com/Davidjinzb/DANAA. We subsequently compile the results
of all the attack methods without and with the input transformation methods
(ending with PD) in Table. 1.
In Table. 1, we can see that, DANAA has retained a strong and robust
performance across all the models, in comparison with other attack methods.
Especially, DANAA demonstrated notable improvements on five models that
are adversarial trained. We can observe a largest improvement of the attacking
performance is between our method and NAA method [36], which is the gen-
erally second best attacking method in the comparison experiments. The ratio
of improvement is 9.0%. Across all local models, our approach demonstrated an
overall average improvement of 7.1% as compared to NAA on the adversarial
trained models. By introducing the PD concept, our method achieves a maxi-
mum improvement of 9.8% over NAA-PD and an overall average improvement
of 7.3% on the adversarial trained models.
4.7 Ablation Study
In this section, we investigate the impact of the learning rate and Gaussian noise
deviations on the performance of the proposed method.
The Impact of Learning Rates. Experiments are conducted using different
scales of learning rates, which are 0.25, 0.025, 0.0025 and 0.00025. In Fig. 2, the
DANAA method exhibits the highest attack success rate for nearly all models
when the selected learning rate was 0.0025. In Fig. 3, the highest attack success
rates are achieved on most models for DANAA-PD method.
Notably, when using Inception-ResNet-v2 as the source model, although at
a learning rate of 0.0025 DANAA-PD ranked second best in attack success rate
on the models without adversarial training, its effectiveness on the model with
adversarial training is still much higher than those at other learning rates.
The Impact of Gaussian Noise Deviation (Scale). To verify the effect of
adding Gaussian noise to the gradient update on model transferability in this
paper, we selected different noise deviations for testing in this subsection. As
shown in Fig. 4 and Fig. 5, five different scales of the Gaussian noise deviation
ranging from 0.2 to 0.4 are used in this experiment. In general, higher value of
scale tends to have more superior results for the normal training model while
10 Z. Jin et al.
Table 1. Attack success rate of multiple methods on different models
Model Attack method Inc-v3 Inc-v4 IncRes -v2 Res152 -v2 Inc-v3 -adv IncRes -v2-adv Inc-v3 -adv-3 Inc-v3 -adv-4 IncRes-v2 -adv-3
Inc-v3
MIM 100 41.9 39.7 32.8 22.1 18.4 14.9 15.7 8.2
NRDM 90.4 61.4 52.5 49.9 26.1 19.2 9.5 12.9 4.7
FDA 81.7 42.9 37.1 35.1 19.4 12.6 9.3 12.2 5.0
FIA 96.5 79.1 77.8 71.8 54.8 53.9 43.1 44.2 23.2
NAA 97.0 83.0 80.6 74.7 56.2 59.4 49.5 50.4 31.5
DANAA 98.1 86.8 84.8 80.3 64.4 68.4 55.4 56.5 33.1
Inc-v4
MIM 58.2 99.9 45 40.4 23.5 20.4 17.7 20.3 9.7
NRDM 78.0 96.4 62.8 62.3 26.1 25 17.3 16.6 6.8
FDA 84.6 99.6 71.8 68.8 28.2 26.1 17.4 17.1 7.0
FIA 74.6 91.0 69.6 65.7 43.5 47.3 39.3 39.9 23.5
NAA 83.3 95.8 77.9 73.3 49.5 53.2 48.0 46.5 31.4
DANAA 86.8 97.2 82.4 76.9 54.9 61 53.8 53.5 35
IncRes-v2
MIM 60 51.9 99.2 42.2 25.9 30.5 21.7 23.3 12.3
NRDM 72.8 67.9 77.9 59.7 35.7 30.8 16.4 17.1 7.3
FDA 69.0 68.0 78.2 56.2 34.5 29.7 16.2 15.4 7.7
FIA 71.0 68.2 78.8 63.9 53.8 56.4 47.4 45.8 37.6
NAA 79.5 76.4 89.3 71.1 60.3 64.8 56.9 55.0 47.3
DANAA 82.7 80.4 91.5 77.7 66.3 72.2 64.7 60.8 56
Res152-v2
MIM 52.9 47.3 44.9 99.4 26.6 25.1 24.3 24.4 13.3
NRDM 72.7 68.8 59.5 89.9 39.1 31.0 20.3 18.1 9.3
FDA 15.7 9.2 8.3 26.2 13.1 6.8 9.3 9.7 4.0
FIA 80.7 78.2 77.5 98.0 58.5 58.2 53.0 48.4 34.4
NAA 84.7 83.5 82.3 97.6 61.8 67.0 59.1 58.1 46.1
DANAA 86.4 86.8 85.9 98.8 68.1 71.7 65.1 62.0 48.4
Inc-v3
MIM-PD 99.7 72.8 66.9 54.1 31.7 29.1 20.2 21.7 9.7
NRDM-PD 86.3 68.6 64.3 58.0 31.1 22.6 10.6 13.8 5.9
FDA-PD 74.7 49.3 46.5 40.9 23.7 15.4 10.5 13.1 6.2
FIA-PD 96.9 83.5 82.7 79.8 61.4 62.1 47.0 48.2 27.5
NAA-PD 97.2 87.0 85.6 81.1 64.9 65.8 53.4 51.6 33.6
DANAA-PD 97.9 89.4 89.4 84.8 70.6 72.3 61.7 60.9 40.1
Inc-v4
MIM-PD 81.3 99.4 71.0 59.7 31.6 28.0 22.9 23.3 12.7
NRDM-PD 90.3 97.0 79.5 76.8 34.1 34.4 21.1 19.7 8.6
FDA-PD 93.2 99.2 86.4 82.4 36.7 37.4 20.3 21.1 10.0
FIA-PD 84.0 92.4 81.2 77.1 55.2 58.6 48.9 47.5 29.3
NAA-PD 90.5 96.9 87.6 83.9 58.4 64.3 54.0 53.4 34.6
DANAA-PD 90.4 96.5 87.9 84.9 63.9 71.0 61.9 60.1 42.7
IncRes-v2
MIM-PD 80.7 76.5 98.0 65.8 36.9 42.7 29.4 28.6 17.1
NRDM-PD 76.4 74.1 78.7 64.1 40.7 32.4 17.5 18.8 6.7
FDA-PD 78.1 76.2 80.7 66.5 41.3 35.6 18.4 17.0 7.6
FIA-PD 76.5 73.4 81.7 71.1 60.0 62.5 50.3 47.0 36.4
NAA-PD 81.4 78.2 89.9 76.4 65.2 67.7 59.9 57.1 46.0
DANAA-PD 83.7 80.4 89.8 80.6 70.3 73 65.8 63.1 55.8
Res152-v2
MIM-PD 81.5 77.5 76.2 99.4 41.5 44.5 34.8 33.6 18.4
NRDM-PD 84.1 82.1 73.1 90.1 51.6 43.5 28.3 22.5 11.2
FDA-PD 22.1 12.7 11.4 23.4 19.6 10.4 9.9 11.7 5.4
FIA-PD 88.6 86.1 87.0 98.3 70.9 71.0 63.6 58.6 43.4
NAA-PD 90.2 88.5 89.0 98.0 73.5 76.1 70.3 66.3 52.2
DANAA-PD 92.0 91.7 91.8 98.7 79.3 82.1 76.1 73.4 60.8
Towards transferable attacks with double adversarial neuron attribution 11
,QFY,QFY,QF5HVY5HVY,QFYDGY,QF5HVYDGY,QFYDGY,QFYDGY,QF5HVYDGY





$WWDFN6XFFHVV5DWH


,QFHSWLRQY
,QFY,QFY,QF5HVY5HVY,QFYDGY,QF5HVYDGY,QFYDGY,QFYDGY,QF5HVYDGY





$WWDFN6XFFHVV5DWH


,QFHSWLRQY
OU 
OU 
OU 
OU 
,QFY,QFY,QF5HVY5HVY,QFYDGY,QF5HVYDGY,QFYDGY,QFYDGY,QF5HVYDGY





$WWDFN6XFFHVV5DWH


,QFHSWLRQ5HV1HWY
,QFY,QFY,QF5HVY5HVY,QFYDGY,QF5HVYDGY,QFYDGY,QFYDGY,QF5HVYDGY





$WWDFN6XFFHVV5DWH


5HV1HWY
Fig. 2. DANAA attack success rate performance at different learning rates
,QFY,QFY,QF5HVY5HVY,QFYDGY,QF5HVYDGY,QFYDGY,QFYDGY,QF5HVYDGY





$WWDFN6XFFHVV5DWH


,QFHSWLRQY
,QFY,QFY,QF5HVY5HVY,QFYDGY,QF5HVYDGY,QFYDGY,QFYDGY,QF5HVYDGY





$WWDFN6XFFHVV5DWH


,QFHSWLRQY
OU 
OU 
OU 
OU 
,QFY,QFY,QF5HVY5HVY,QFYDGY,QF5HVYDGY,QFYDGY,QFYDGY,QF5HVYDGY





$WWDFN6XFFHVV5DWH


,QFHSWLRQ5HV1HWY
,QFY,QFY,QF5HVY5HVY,QFYDGY,QF5HVYDGY,QFYDGY,QFYDGY,QF5HVYDGY





$WWDFN6XFFHVV5DWH


5HV1HWY
Fig. 3. DANAA-PD attack success rate performance at different learning rates
12 Z. Jin et al.
sacrificingperformanceforthemorerobustone.Conversely,alowervalueofscale
resultsinlessimprovementsforthenormaltrainedmodelbutbetterperformance
for the adversarial trained model. Accordingly, the scale value of 0.25 is selected
for the optimal performance in this paper.
,QFY,QFY,QF5HVY5HVY,QFYDGY,QF5HVYDGY,QFYDGY,QFYDGY,QF5HVYDGY



$WWDFN6XFFHVV5DWH


,QFHSWLRQY
,QFY,QFY,QF5HVY5HVY,QFYDGY,QF5HVYDGY,QFYDGY,QFYDGY,QF5HVYDGY



$WWDFN6XFFHVV5DWH


,QFHSWLRQY
6FDOH 
6FDOH 
6FDOH 
6FDOH 
6FDOH 
,QFY,QFY,QF5HVY5HVY,QFYDGY,QF5HVYDGY,QFYDGY,QFYDGY,QF5HVYDGY






$WWDFN6XFFHVV5DWH


,QFHSWLRQ5HV1HWY
,QFY,QFY,QF5HVY5HVY,QFYDGY,QF5HVYDGY,QFYDGY,QFYDGY,QF5HVYDGY



$WWDFN6XFFHVV5DWH


5HV1HWY
Fig. 4. DANAA attack success rate performance at different noise deviation
```

<!-- pdf-extraction:end -->

## 分项消融索引（本方向 R9 必录）

§4.7 的两项消融是本篇归因归属的主要证据。**曲线数值只在 PDF 图 2–5 里，文本层拿不到**，这里只记作者结论与方向：

| 消融项 | 图 | 原文结论 | 本库读法 |
|---|---|---|---|
| 学习率 lr | Fig 2–3，PDF 第 9 页 | 扫 0.25 / 0.025 / 0.0025 / 0.00025；0.0025 在几乎所有正常模型上最优，-PD 版在多数模型上也最优 | `[我的]` 有单变量对照，符合方向 R2.1；但 IncRes-v2 代理时 0.0025 的 -PD 版在正常模型上只排第二，作者用对抗训练模型上的优势辩护，属分列讨论 |
| 高斯噪声尺度 σ | Fig 4–5，PDF 第 9–10 页 | 扫 0.2–0.4；大 σ 对正常训练模型更好，小 σ 对对抗训练模型更好，取 0.25 | `[我的]` 0.25 是两类模型的折中，不是普适最优；引用须带条件 |
| 目标层 | 未做消融 | §4.5 明说「choose the same layer as in NAA」 | `[我的]` 层相同是好事（排除了换层=换代理的混淆），但也意味着本篇没有回答「归因路径换层是否更优」 |

Table 1 的 12 个方法列（6 个基础 + 6 个 -PD 组合）在原文块内；本页只做索引，不复制表格。注意表内白盒格（代理自身）与黑盒格混排且未标 `*`，自行计算平均时须先剔除白盒列。
