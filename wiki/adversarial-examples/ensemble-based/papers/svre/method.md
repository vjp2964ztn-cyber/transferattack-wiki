---
type: Ensemble-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability
section: method
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2111.10752v2
  title: Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
3. Methodology
We focus on addressing the adversarial transferability
through the lens of reducing the gradient variance of the
ensemble models used for crafting the adversarial exam-
ple. Since our method is based on the model ensemble at-
tack, we first introduce the existing ensemble attack meth-
ods, then present our motivation and elaborate the proposed
SVRE in detail.
3.1. Ensemble Attack Methods
The ensemble attack [3, 17] is an effective strategy to
enhance the adversarial transferability. Its basic idea is to
generate the adversarial examples using multiple models.
Ensemble on predictions. Liu et al. [17] first propose
to achieve an ensemble attack by averaging the predictions
(predicted probability) of the models. For an ensemble of
K models, the loss function of the ensemble model is:
J(x, y) = −1y · log(∑K k=1 wkpk(x)), (1)
where 1y is the one-hot encoding of the ground-truth label
y of x, pk is the prediction of the k-th model, and wk ≥ 0
is the ensemble weight constrained by ∑K k=1 wk = 1.
Figure 1. The cosine similarity between the gradients (processed
by sign function) of a sampled image on different models.
Ensemble on logits. Dong et al. [3] propose to fuse the
logits (output before softmax) of models. For the ensemble
of K models, the loss function ensembled on logits is:
J(x, y) = −1y · log(softmax(∑K k=1 wklk(x))), (2)
where lk is the logits of the k-th model.
Ensemble on losses. Dong et al. [3] also introduce an
alternative ensemble attack by averaging the loss of K mod-
els as follows:
J(x, y) = ∑K k=1 wkJk(x, y), (3)
where Jk is the loss of the k-th model.
For the weight parameters, the three methods simply
choose the average weight in experiments, i.e. wk = 1/K.
3.2. Rethinking the Ensemble Attack
The ensemble attack method has been broadly adopted
in enhancing the performance of black-box attacks [3,5,16,
17, 31, 35]. However, to our knowledge, researchers only
utilize the existing ensemble attack strategy as a plug-and-
play module to enhance their own attack methods, but did
not delve into the ensemble attack method itself.
Intuitively, existing ensemble attack methods [3, 17] are
helpful in improving the adversarial transferability because
attacking an ensemble model can help to find better local
maxima and makes it easier to generalize to other black-box
models. However, merely averaging the outputs (logits, pre-
dictions or loss) of the models to build an ensemble model
for the adversarial attack may limit the attack performance,
as the individual optimization path of different model may
vary diversely, but the variance is not considered, leading to
an overfit to the ensemble model.
As demonstrated in Figure 1, the cosine similarity be-
tween the update direction of a sampled image on different
models is extremely low, indicating there exists a consider-
able gap in the optimization direction among these models
(See model details in Section 4.1). We argue that simply
fusing the predictions/logits/losses of the models but ignor-
ing the variance of the gradients on different models would
lead to a suboptimal result, and limit the performance of
ensemble attacks.
3.3. Stochastic Variance Reduced Ensemble Attack
In previous works, Lin et al. and Wang et al. [16, 31]
analogize the process of the adversarial example genera-
tion to the process of neural network training, of which the
white-box model is analogized to the training data and the
black-box model is analogized to the test data. Hence, the
iterative optimization on crafting the adversarial example
using the input image can be regarded as the parameter up-
date of neural networks, and the transferability of the adver-
sarial example is analogized to the generalization of models.
In this work, we treat the iterative ensemble attack as a
stochastic gradient descent optimization process, in which
at each iteration, the attacker always chooses the batch of
the ensemble models for update. During the course of the
adversarial example generation, the gradient variance on
different models may lead to poor local optima. Hence, we
aim to reduce the gradient variance so as to stabilize the
gradient update direction, making the induced gradient be
generalized better to other possible models.
Inspired by the stochastic variance reduced gradient
(SVRG) method [12] designed for stochastic optimization,
we propose a stochastic variance reduced ensemble attack
method to address the gradient variance of the models so
as to take full advantage of the ensemble attack. The basic
idea of SVRG is to reduce the inherent variance of Stochas-
tic Gradient Descent (SGD) using predictive variance re-
duction, while we aim to reduce the inherent gradient vari-
ance of multiple models. The integration of SVRE with
MI-FGSM [3], SVRE-MI-FGSM, is summarized in Algo-
rithm 1.
Denote the traditional model ensemble attack method as
Ens. The main difference of our method to Ens is that SVRE
has an inner update loop, where SVRE obtains a variance
reduced stochastic gradient by M updates. Specifically, we
first obtain the gradient of the multiple models, gens, by
one pass over the models and maintain this value during M
inner iterations. Then, we randomly pick a model from the
ensemble models, obtain the stochastic inner gradient after
variance reduction ˜gm, and update the inner adversarial ex-
ample using the accumulate gradients of ˜gm. In the end, we
update the outer gradient using the accumulate gradient of
the last inner loop. As ˜gm is the unbiased estimate of the
gradient of gens m , (∇xJk(xadv t , y) − gens t ) helps to reduce
the gradient on different models.
In a nutshell, the existing Ens method directly uses the
average gradient of the ensemble models gens to update the
adversarial example, while SVRE uses the stochastic vari-
ance reduced gradient ˜g to update the adversarial example.
Algorithm 1 The SVRE-MI-FGSM attack algorithm
Input: A benign example x and its label y, a set of
K surrogate models and the corresponding losses
{J1, . . . , JK }, an ensemble loss J chosen from
{Eq.(1), Eq.(2), Eq.(3)}
Input: The perturbation bound ϵ, number of iterations T ,
internal update frequency M , internal step size β, decay
factor µ1, internal decay factor µ2
Output: An adversarial example xadv that fulfills ∥xadv −
x∥∞ ≤ ϵ
1: α = ϵ/T ; G0 = 0;
2: Initialize xadv 0 = x;
3: for t = 0 to T − 1 do
4: # Calculate the gradient of the ensemble model
5: Get the loss of the ensemble model J(xadv t , y);
6: Calculate the gradient of the ensemble model gens t :
gens t = 1 K ∇xJ(xadv t , y);
7: # Stochastic variance reduction via M updates
8: Initialize ˜x0 = xadv t ; ˜G0 = 0
9: for m = 0 to M − 1 do
10: Randomly pick a model index k ∈ {1, . . . , K}
11: Get the corresponding loss Jk ∈ {J1, . . . , JK }
12: ˜gm = ∇xJk(˜xm, y) − (∇xJk(xadv t , y) − gens t )
13: # Update the inner gradient by momentum
14: ˜Gm+1 = µ2 · ˜Gm + ˜gm
15: # Update the inner adversarial example
16: Update ˜xm+1 = Clipϵ x{˜xm + β · sign( ˜Gm+1)}
17: end for
18: # Update the outer gradient by momentum
19: Gt+1 = µ1 · Gt + ˜GM
20: # Update the outer adversarial example
21: xadv t+1 = Clipϵ x{xadv t + α · sign(Gt+1)}
22: end for
23: return xadv = xadv T
Theoretically, SVRE can be easily integrated with other it-
erative gradient-based attack methods. E.g. I-FGSM [7],
MI [3], DI [4], TI [4], SI [16] can be integrated with SVRE
using the same technique in inner loop and outer loop. But
in SVRE-I-FGSM, we accumulate gradients in inner loop
to have a better transferbility.
Compared with existing optimization-based methods of
enhancing the attack transferability, our method is from a
different perspective. Existing works mainly focus on the
optimization along the iterative process. For instance, MI-
FGSM [3] and NI-FGSM [16] aim to accelerate the con-
vergence, while VT [31] aims to tune the current gradient
using the variance of the gradient at the previous iteration
for a single model. In contrast, our method seeks to reduce
the variance of the gradient caused by various models in the
ensemble attack.
```

<!-- pdf-extraction:end -->
