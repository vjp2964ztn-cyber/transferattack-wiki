---
type: Gradient-based
title: Method
description: Method 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: deepseek-v4.1-flash/agent
  at: '2026-12-07T13:28:44+00:00'
paper_title: Explaining and Harnessing Adversarial Examples
section: method
resource: paper.pdf#page=2
sources:
- id: pdf
  resource: paper.pdf#page=2
  title: 原始 PDF
related:
- related-work.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=2)

<!-- pdf-extraction:start -->

## 原文

```text
3 T HE LINEAR EXPLANATION OF ADVERSARIAL EXAMPLES
We start with explaining the existence of adversarial examples for linear models.
In many problems, the precision of an individual input feature is limited. For example, digital
images often use only 8 bits per pixel so they discard all information below 1/255 of the dynamic
range. Because the precision of the features is limited, it is not rational for the classiﬁer to respond
differently to an inputx than to an adversarial input ˜x =x +η if every element of the perturbation
η is smaller than the precision of the features. Formally, for problems with well-separated classes,
we expect the classiﬁer to assign the same class to x and ˜x so long as||η||∞ <ϵ , whereϵ is small
enough to be discarded by the sensor or data storage apparatus associated with our problem.
Consider the dot product between a weight vectorw and an adversarial example ˜x:
w⊤ ˜x =w⊤x +w⊤η.
The adversarial perturbation causes the activation to grow by w⊤η.We can maximize this increase
subject to the max norm constraint onη by assigningη = sign(w). Ifw hasn dimensions and the
average magnitude of an element of the weight vector is m, then the activation will grow by ϵmn.
Since||η||∞ does not grow with the dimensionality of the problem but the change in activation
caused by perturbation by η can grow linearly with n, then for high dimensional problems, we can
make many inﬁnitesimal changes to the input that add up to one large change to the output. We
can think of this as a sort of “accidental steganography,” where a linear model is forced to attend
exclusively to the signal that aligns most closely with its weights, even if multiple signals are present
and other signals have much greater amplitude.
This explanation shows that a simple linear model can have adversarial examples if its input has suf-
ﬁcient dimensionality. Previous explanations for adversarial examples invoked hypothesized prop-
erties of neural networks, such as their supposed highly non-linear nature. Our hypothesis based
on linearity is simpler, and can also explain why softmax regression is vulnerable to adversarial
examples.
4 L INEAR PERTURBATION OF NON -LINEAR MODELS
The linear view of adversarial examples suggests a fast way of generating them. We hypothesize
that neural networks are too linear to resist linear adversarial perturbation. LSTMs (Hochreiter &
Schmidhuber, 1997), ReLUs (Jarrett et al., 2009; Glorot et al., 2011), and maxout networks (Good-
fellow et al., 2013c) are all intentionally designed to behave in very linear ways, so that they are
easier to optimize. More nonlinear models such as sigmoid networks are carefully tuned to spend
most of their time in the non-saturating, more linear regime for the same reason. This linear behavior
suggests that cheap, analytical perturbations of a linear model should also damage neural networks.
2
Published as a conference paper at ICLR 2015
+.007×
 =
x sign(∇xJ(θ,x,y )) x +
ϵsign(∇xJ(θ,x,y ))
“panda” “nematode” “gibbon”
57.7% conﬁdence 8.2% conﬁdence 99.3 % conﬁdence
Figure 1: A demonstration of fast adversarial example generation applied to GoogLeNet (Szegedy
et al., 2014a) on ImageNet. By adding an imperceptibly small vector whose elements are equal to
the sign of the elements of the gradient of the cost function with respect to the input, we can change
GoogLeNet’s classiﬁcation of the image. Here our ϵ of .007 corresponds to the magnitude of the
smallest bit of an 8 bit image encoding after GoogLeNet’s conversion to real numbers.
Letθ be the parameters of a model, x the input to the model, y the targets associated with x (for
machine learning tasks that have targets) andJ(θ,x,y ) be the cost used to train the neural network.
We can linearize the cost function around the current value of θ, obtaining an optimal max-norm
constrained pertubation of
η =ϵsign (∇xJ(θ,x,y )).
We refer to this as the “fast gradient sign method” of generating adversarial examples. Note that the
required gradient can be computed efﬁciently using backpropagation.
We ﬁnd that this method reliably causes a wide variety of models to misclassify their input. See
Fig. 1 for a demonstration on ImageNet. We ﬁnd that using ϵ = .25, we cause a shallow softmax
classiﬁer to have an error rate of 99.9% with an average conﬁdence of 79.3% on the MNIST (?) test
set1. In the same setting, a maxout network misclassiﬁes 89.4% of our adversarial examples with
an average conﬁdence of 97.6%. Similarly, using ϵ = .1, we obtain an error rate of 87.15% and
an average probability of 96.6% assigned to the incorrect labels when using a convolutional maxout
network on a preprocessed version of the CIFAR-10 (Krizhevsky & Hinton, 2009) test set 2. Other
simple methods of generating adversarial examples are possible. For example, we also found that
rotatingx by a small angle in the direction of the gradient reliably produces adversarial examples.
The fact that these simple, cheap algorithms are able to generate misclassiﬁed examples serves as
evidence in favor of our interpretation of adversarial examples as a result of linearity. The algorithms
are also useful as a way of speeding up adversarial training or even just analysis of trained networks.
```

<!-- pdf-extraction:end -->
