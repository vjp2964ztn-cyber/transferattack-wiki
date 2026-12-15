---
type: Gradient-based
title: Conclusion
description: Conclusion 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: deepseek-v4.1-flash/agent
  at: '2026-12-07T13:28:44+00:00'
paper_title: Explaining and Harnessing Adversarial Examples
section: conclusion
resource: paper.pdf#page=7
sources:
- id: pdf
  resource: paper.pdf#page=7
  title: 原始 PDF
related:
- acknowledge.md
- reference.md
---

# Conclusion

[查看原始 PDF](paper.pdf#page=7)

<!-- pdf-extraction:start -->

## 原文

```text
with linear behavior being a major cause of cross-model generalization.
9 A LTERNATIVE HYPOTHESES
We now consider and refute some alternative hypotheses for the existence of adversarial examples.
First, one hypothesis is that generative training could provide more constraint on the training pro-
7
Published as a conference paper at ICLR 2015
15
 10
 5
 0 5 10 15
ϵ
2000
1500
1000
500
0
500
1000
argument to softmax
0
1
2
3
4
5
6
7
8
9
Figure 4: By tracing out different values of ϵ, we can see that adversarial examples occur reliably
for almost any sufﬁciently large value of ϵ provided that we move in the correct direction. Correct
classiﬁcations occur only on a thin manifold where x occurs in the data. Most of Rn consists of
adversarial examples and rubbish class examples (see the appendix). This plot was made from a
naively trained maxout network. Left) A plot showing the argument to the softmax layer for each of
the 10 MNIST classes as we varyϵ on a single input example. The correct class is 4. We see that the
unnormalized log probabilities for each class are conspicuously piecewise linear withϵ and that the
wrong classiﬁcations are stable across a wide region of ϵ values. Moreover, the predictions become
very extreme as we increaseϵ enough to move into the regime of rubbish inputs. Right) The inputs
used to generate the curve (upper left = negative ϵ, lower right = positive ϵ, yellow boxes indicate
correctly classiﬁed inputs).
cess, or cause the model to learn what to distinguish “real” from “fake” data and be conﬁdent only
on “real” data. The MP-DBM (Goodfellow et al., 2013a) provides a good model to test this hy-
pothesis. Its inference procedure gets good classiﬁcation accuracy (an 0.88% error rate) on MNIST.
This inference procedure is differentiable. Other generative models either have non-differentiable
inference procedures, making it harder to compute adversarial examples, or require an additional
non-generative discriminator model to get good classiﬁcation accuracy on MNIST. In the case of
the MP-DBM, we can be sure that the generative model itself is responding to adversarial exam-
ples, rather than the non-generative classiﬁer model on top. We ﬁnd that the model is vulnerable
to adversarial examples. With an ϵ of 0.25, we ﬁnd an error rate of 97.5% on adversarial examples
generated from the MNIST test set. It remains possible that some other form of generative training
could confer resistance, but clearly the mere fact of being generative is not alone sufﬁcient.
Another hypothesis about why adversarial examples exist is that individual models have strange
quirks but averaging over many models can cause adversarial examples to wash out. To test this hy-
pothesis, we trained an ensemble of twelve maxout networks on MNIST. Each network was trained
using a different seed for the random number generator used to initialize the weights, generate
dropout masks, and select minibatches of data for stochastic gradient descent. The ensemble gets an
error rate of 91.1% on adversarial examples designed to perturb the entire ensemble with ϵ = .25.
If we instead use adversarial examples designed to perturb only one member of the ensemble, the
error rate falls to 87.9%. Ensembling provides only limited resistance to adversarial perturbation.
10 S UMMARY AND DISCUSSION
As a summary, this paper has made the following observations:
• Adversarial examples can be explained as a property of high-dimensional dot products.
They are a result of models being too linear, rather than too nonlinear.
• The generalization of adversarial examples across different models can be explained as a
result of adversarial perturbations being highly aligned with the weight vectors of a model,
and different models learning similar functions when trained to perform the same task.
• The direction of perturbation, rather than the speciﬁc point in space, matters most. Space is
not full of pockets of adversarial examples that ﬁnely tile the reals like the rational numbers.
• Because it is the direction that matters most, adversarial perturbations generalize across
different clean examples.
8
Published as a conference paper at ICLR 2015
• We have introduced a family of fast methods for generating adversarial examples.
• We have demonstrated that adversarial training can result in regularization; even further
regularization than dropout.
• We have run control experiments that failed to reproduce this effect with simpler but less
efﬁcient regularizers includingL1 weight decay and adding noise.
• Models that are easy to optimize are easy to perturb.
• Linear models lack the capacity to resist adversarial perturbation; only structures with a
hidden layer (where the universal approximator theorem applies) should be trained to resist
adversarial perturbation.
• RBF networks are resistant to adversarial examples.
• Models trained to model the input distribution are not resistant to adversarial examples.
• Ensembles are not resistant to adversarial examples.
Some further observations concerning rubbish class examples are presented in the appendix:
• Rubbish class examples are ubiquitous and easily generated.
• Shallow linear models are not resistant to rubbish class examples.
• RBF networks are resistant to rubbish class examples.
Gradient-based optimization is the workhorse of modern AI. Using a network that has been designed
to be sufﬁciently linear–whether it is a ReLU or maxout network, an LSTM, or a sigmoid network
that has been carefully conﬁgured not to saturate too much– we are able to ﬁt most problems we care
about, at least on the training set. The existence of adversarial examples suggests that being able to
explain the training data or even being able to correctly label the test data does not imply that our
models truly understand the tasks we have asked them to perform. Instead, their linear responses are
overly conﬁdent at points that do not occur in the data distribution, and these conﬁdent predictions
are often highly incorrect. This work has shown we can partially correct for this problem by explic-
itly identifying problematic points and correcting the model at each of these points. However, one
may also conclude that the model families we use are intrinsically ﬂawed. Ease of optimization has
come at the cost of models that are easily misled. This motivates the development of optimization
```

## 原文图表

![page-08-image-01.png · PDF 第 8 页](assets/page-08-image-01.png)

<!-- pdf-extraction:end -->
