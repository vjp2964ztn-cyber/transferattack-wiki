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
  at: '2026-12-07T13:28:56+00:00'
paper_title: Adversarial Examples in the Physical World
section: method
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
related:
- introduction.md
- experiment.md
---

# Method

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
versarial examples.
2 M ETHODS OF GENERATING ADVERSARIAL IMAGES
This section describes different methods to generate adversarial examples which we have used in the
experiments. It is important to note that none of the described methods guarantees that generated
image will be misclassiﬁed. Nevertheless we call all of the generated images “adversarial images”.
In the remaining of the paper we use the following notation:
• X - an image, which is typically 3-D tensor (width × height× depth). In this paper, we
assume that the values of the pixels are integer numbers in the range [0, 255].
• ytrue - true class for the imageX.
• J(X,y ) - cross-entropy cost function of the neural network, given image X and class
y. We intentionally omit network weights (and other parameters) θ in the cost func-
tion because we assume they are ﬁxed (to the value resulting from training the machine
learning model) in the context of the paper. For neural networks with a softmax output
layer, the cross-entropy cost function applied to integer class labels equals the negative
1 Dileep George noticed that another kind of adversarially constructed input, designed to have no true
class yet be categorized as belonging to a speciﬁc class, fooled convolutional networks when photographed,
in a less systematic experiments. As of August 19, 2016 it was mentioned in Figure 6 at http://www.
evolvingai.org/fooling
3
Workshop track - ICLR 2017
log-probability of the true class given the image: J(X,y ) =− logp(y|X), this relation-
ship will be used below.
• ClipX,ϵ{X ′} - function which performs per-pixel clipping of the imageX ′, so the result
will be in L∞ ϵ-neighbourhood of the source image X. The exact clipping equation is as
follows:
ClipX,ϵ{X ′} (x,y,z ) = min
{
255,X(x,y,z )+ϵ, max
{
0,X(x,y,z )−ϵ,X ′(x,y,z )
}}
whereX(x,y,z ) is the value of channelz of the imageX at coordinates (x,y ).
2.1 F AST METHOD
One of the simplest methods to generate adversarial images, described in (Goodfellow et al., 2014),
is motivated by linearizing the cost function and solving for the perturbation that maximizes the cost
subject to an L∞ constraint. This may be accomplished in closed form, for the cost of one call to
back-propagation:
Xadv =X +ϵ sign
(
∇XJ(X,ytrue)
)
whereϵ is a hyper-parameter to be chosen.
In this paper we refer to this method as “fast” because it does not require an iterative procedure to
compute adversarial examples, and thus is much faster than other considered methods.
2.2 B ASIC ITERATIVE METHOD
We introduce a straightforward way to extend the “fast” method—we apply it multiple times with
small step size, and clip pixel values of intermediate results after each step to ensure that they are in
anϵ-neighbourhood of the original image:
Xadv
0 =X, Xadv
N +1 =ClipX,ϵ
{
Xadv
N +α sign
(
∇XJ(Xadv
N ,ytrue)
)}
In our experiments we used α = 1, i.e. we changed the value of each pixel only by 1 on each step.
We selected the number of iterations to be min(ϵ + 4, 1.25ϵ). This amount of iterations was chosen
heuristically; it is sufﬁcient for the adversarial example to reach the edge of theϵ max-norm ball but
restricted enough to keep the computational cost of experiments manageable.
Below we refer to this method as “basic iterative” method.
2.3 I TERATIVE LEAST -LIKELY CLASS METHOD
Both methods we have described so far simply try to increase the cost of the correct class, without
specifying which of the incorrect classes the model should select. Such methods are sufﬁcient for
application to datasets such as MNIST and CIFAR-10, where the number of classes is small and all
classes are highly distinct from each other. On ImageNet, with a much larger number of classes and
the varying degrees of signiﬁcance in the difference between classes, these methods can result in
uninteresting misclassiﬁcations, such as mistaking one breed of sled dog for another breed of sled
dog. In order to create more interesting mistakes, we introduce theiterative least-likely class method.
This iterative method tries to make an adversarial image which will be classiﬁed as a speciﬁc desired
target class. For desired class we chose the least-likely class according to the prediction of the trained
network on imageX:
yLL = arg min
y
{
p(y|X)
}
.
For a well-trained classiﬁer, the least-likely class is usually highly dissimilar from the true class, so
this attack method results in more interesting mistakes, such as mistaking a dog for an airplane.
To make an adversarial image which is classiﬁed as yLL we maximize logp(yLL|X) by mak-
ing iterative steps in the direction of sign
{
∇X logp(yLL|X)
}
. This last expression equals
sign
{
−∇XJ(X,yLL)
)
for neural networks with cross-entropy loss. Thus we have the following
procedure:
4
Workshop track - ICLR 2017
Xadv
0 =X, Xadv
N +1 =ClipX,ϵ
{
Xadv
N −α sign
(
∇XJ(Xadv
N ,yLL)
)}
For this iterative procedure we used the same α and same number of iterations as for the basic
iterative method.
Below we refer to this method as the “least likely class” method or shortly “l.l. class”.
2.4 C OMPARISON OF METHODS OF GENERATING ADVERSARIAL EXAMPLES
0 16 32 48 64 80 96 112 128
epsilon
0.0
0.2
0.4
0.6
0.8
1.0
top-1 accuracy
clean images
fast adv.
basic iter. adv.
least likely class adv.
0 16 32 48 64 80 96 112 128
epsilon
0.0
0.2
0.4
0.6
0.8
1.0
top-5 accuracy
clean images
fast adv.
basic iter. adv.
least likely class adv.
Figure 2: Top-1 and top-5 accuracy of Inception v3 under attack by different adversarial methods
and differentϵ compared to “clean images” — unmodiﬁed images from the dataset. The accuracy
was computed on all 50, 000 validation images from the ImageNet dataset. In these experiments ϵ
varies from 2 to 128.
As mentioned above, it is not guaranteed that an adversarial image will actually be misclassiﬁed—
sometimes the attacker wins, and sometimes the machine learning model wins. We did an exper-
imental comparison of adversarial methods to understand the actual classiﬁcation accuracy on the
generated images as well as the types of perturbations exploited by each of the methods.
The experiments were performed on all 50, 000 validation samples from the ImageNet dataset (Rus-
sakovsky et al., 2014) using a pre-trained Inception v3 classiﬁer (Szegedy et al., 2015). For each
validation image, we generated adversarial examples using different methods and different values
ofϵ. For each pair of method and ϵ, we computed the classiﬁcation accuracy on all 50, 000 images.
Also, we computed the accuracy on all clean images, which we used as a baseline.
Top-1 and top-5 classiﬁcation accuracy on clean and adversarial images for various adversarial
methods are summarized in Figure 2. Examples of generated adversarial images could be found
in Appendix in Figures 5 and 4.
As shown in Figure 2, the fast method decreases top-1 accuracy by a factor of two and top-5 accuracy
by about 40% even with the smallest values ofϵ. As we increase ϵ, accuracy on adversarial images
generated by the fast method stays on approximately the same level until ϵ = 32 and then slowly
decreases to almost 0 asϵ grows to 128. This could be explained by the fact that the fast method
adds ϵ-scaled noise to each image, thus higher values of ϵ essentially destroys the content of the
image and makes it unrecognisable even by humans, see Figure 5.
On the other hand iterative methods exploit much ﬁner perturbations which do not destroy the image
even with higher ϵ and at the same time confuse the classiﬁer with higher rate. The basic iterative
method is able to produce better adversarial images when ϵ < 48, however as we increase ϵ it is
unable to improve. The “least likely class” method destroys the correct classiﬁcation of most images
even whenϵ is relatively small.
We limit all further experiments to ϵ ≤ 16 because such perturbations are only perceived as a
small noise (if perceived at all), and adversarial methods are able to produce a signiﬁcant number of
misclassiﬁed examples in thisϵ-neighbourhood of clean images.
5
```

<!-- pdf-extraction:end -->
