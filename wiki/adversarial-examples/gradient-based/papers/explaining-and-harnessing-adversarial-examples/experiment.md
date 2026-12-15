---
type: Gradient-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: deepseek-v4.1-flash/agent
  at: '2026-12-07T13:28:44+00:00'
paper_title: Explaining and Harnessing Adversarial Examples
section: experiment
resource: paper.pdf#page=3
sources:
- id: pdf
  resource: paper.pdf#page=3
  title: 原始 PDF
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=3)

<!-- pdf-extraction:start -->

## 原文

```text
5 A DVERSARIAL TRAINING OF LINEAR MODELS VERSUS WEIGHT DECAY
Perhaps the simplest possible model we can consider is logistic regression. In this case, the fast
gradient sign method is exact. We can use this case to gain some intuition for how adversarial
examples are generated in a simple setting. See Fig. 2 for instructive images.
If we train a single model to recognize labels y∈{− 1, 1} withP (y = 1) = σ
(
w⊤x +b
)
where
σ(z) is the logistic sigmoid function, then training consists of gradient descent on
Ex,y∼pdataζ(−y(w⊤x +b))
whereζ(z) = log (1 + exp(z)) is the softplus function. We can derive a simple analytical form for
training on the worst-case adversarial perturbation of x rather thanx itself, based on gradient sign
1This is using MNIST pixel values in the interval [0, 1]. MNIST data does contain values other than 0 or
1, but the images are essentially binary. Each pixel roughly encodes “ink” or “no ink”. This justiﬁes expecting
the classiﬁer to be able to handle perturbations within a range of width 0.5, and indeed human observers can
read such images without difﬁculty.
2 See https://github.com/lisa-lab/pylearn2/tree/master/pylearn2/scripts/
papers/maxout. for the preprocessing code, which yields a standard deviation of roughly 0.5.
3
Published as a conference paper at ICLR 2015
(a) (b) (c) (d)
Figure 2: The fast gradient sign method applied to logistic regression (where it is not an approxi-
mation, but truly the most damaging adversarial example in the max norm box). a) The weights of
a logistic regression model trained on MNIST. b) The sign of the weights of a logistic regression
model trained on MNIST. This is the optimal perturbation. Even though the model has low capacity
and is ﬁt well, this perturbation is not readily recognizable to a human observer as having anything
to do with the relationship between 3s and 7s. c) MNIST 3s and 7s. The logistic regression model
has a 1.6% error rate on the 3 versus 7 discrimination task on these examples. d) Fast gradient sign
adversarial examples for the logistic regression model with ϵ = .25. The logistic regression model
has an error rate of 99% on these examples.
perturbation. Note that the sign of the gradient is just −sign(w), and that w⊤sign(w) = ||w||1.
The adversarial version of logistic regression is therefore to minimize
Ex,y∼pdataζ(y(ϵ||w||1−w⊤x−b)).
This is somewhat similar toL1 regularization. However, there are some important differences. Most
signiﬁcantly, the L1 penalty is subtracted off the model’s activation during training, rather than
added to the training cost. This means that the penalty can eventually start to disappear if the model
learns to make conﬁdent enough predictions that ζ saturates. This is not guaranteed to happen—in
the underﬁtting regime, adversarial training will simply worsen underﬁtting. We can thus view L1
weight decay as being more “worst case” than adversarial training, because it fails to deactivate in
the case of good margin.
If we move beyond logistic regression to multiclass softmax regression, L1 weight decay becomes
even more pessimistic, because it treats each of the softmax’s outputs as independently perturbable,
when in fact it is usually not possible to ﬁnd a single η that aligns with all of the class’s weight
vectors. Weight decay overestimates the damage achievable with perturbation even more in the case
of a deep network with multiple hidden units. Because L1 weight decay overestimates the amount
of damage an adversary can do, it is necessary to use a smaller L1 weight decay coefﬁcient than
theϵ associated with the precision of our features. When training maxout networks on MNIST, we
obtained good results using adversarial training with ϵ = .25. When applying L1 weight decay to
the ﬁrst layer, we found that even a coefﬁcient of .0025 was too large, and caused the model to get
stuck with over 5% error on the training set. Smaller weight decay coefﬁcients permitted succesful
training but conferred no regularization beneﬁt.
6 A DVERSARIAL TRAINING OF DEEP NETWORKS
The criticism of deep networks as vulnerable to adversarial examples is somewhat misguided, be-
cause unlike shallow linear models, deep networks are at least able to represent functions that resist
adversarial perturbation. The universal approximator theorem (Hornik et al., 1989) guarantees that
a neural network with at least one hidden layer can represent any function to an arbitary degree of
accuracy so long as its hidden layer is permitted to have enough units. Shallow linear models are
not able to become constant near training points while also assigning different outputs to different
training points.
Of course, the universal approximator theorem does not say anything about whether a training al-
gorithm will be able to discover a function with all of the desired properties. Obviously, standard
supervised training does not specify that the chosen function be resistant to adversarial examples.
This must be encoded in the training procedure somehow.
4
Published as a conference paper at ICLR 2015
Szegedy et al. (2014b) showed that by training on a mixture of adversarial and clean examples, a
neural network could be regularized somewhat. Training on adversarial examples is somewhat dif-
ferent from other data augmentation schemes; usually, one augments the data with transformations
such as translations that are expected to actually occur in the test set. This form of data augmenta-
tion instead uses inputs that are unlikely to occur naturally but that expose ﬂaws in the ways that the
model conceptualizes its decision function. At the time, this procedure was never demonstrated to
improve beyond dropout on a state of the art benchmark. However, this was partially because it was
difﬁcult to experiment extensively with expensive adversarial examples based on L-BFGS.
We found that training with an adversarial objective function based on the fast gradient sign method
was an effective regularizer:
˜J(θ,x,y ) = αJ (θ,x,y ) + (1−α)J(θ,x +ϵsign (∇xJ(θ,x,y )).
In all of our experiments, we used α = 0.5. Other values may work better; our initial guess of this
hyperparameter worked well enough that we did not feel the need to explore more. This approach
means that we continually update our supply of adversarial examples, to make them resist the current
version of the model. Using this approach to train a maxout network that was also regularized with
dropout, we were able to reduce the error rate from 0.94% without adversarial training to 0.84%
with adversarial training.
We observed that we were not reaching zero error rate on adversarial examples on the training set.
We ﬁxed this problem by making two changes. First, we made the model larger, using 1600 units per
layer rather than the 240 used by the original maxout network for this problem. Without adversarial
training, this causes the model to overﬁt slightly, and get an error rate of 1.14% on the test set.
With adversarial training, we found that the validation set error leveled off over time, and made
very slow progress. The original maxout result uses early stopping, and terminates learning after
the validation set error rate has not decreased for 100 epochs. We found that while the validation set
error was very ﬂat, the adversarial validation set error was not. We therefore used early stopping
on the adversarial validation set error. Using this criterion to choose the number of epochs to train
for, we then retrained on all 60,000 examples. Five different training runs using different seeds
for the random number generators used to select minibatches of training examples, initialize model
weights, and generate dropout masks result in four trials that each had an error rate of 0.77% on
the test set and one trial that had an error rate of 0.83%. The average of 0.782% is the best result
reported on the permutation invariant version of MNIST, though statistically indistinguishable from
the result obtained by ﬁne-tuning DBMs with dropout (Srivastava et al., 2014) at 0.79%.
The model also became somewhat resistant to adversarial examples. Recall that without adversarial
training, this same kind of model had an error rate of 89.4% on adversarial examples based on the fast
gradient sign method. With adversarial training, the error rate fell to 17.9%. Adversarial examples
are transferable between the two models but with the adversarially trained model showing greater
robustness. Adversarial examples generated via the original model yield an error rate of 19.6% on
the adversarially trained model, while adversarial examples generated via the new model yield an
error rate of 40.9% on the original model. When the adversarially trained model does misclassify an
adversarial example, its predictions are unfortunately still highly conﬁdent. The average conﬁdence
on a misclassiﬁed example was 81.4%. We also found that the weights of the learned model changed
signiﬁcantly, with the weights of the adversarially trained model being signiﬁcantly more localized
and interpretable (see Fig. 3).
The adversarial training procedure can be seen as minimizing the worst case error when the data is
perturbed by an adversary. That can be interpreted as learning to play an adversarial game, or as
minimizing an upper bound on the expected cost over noisy samples with noise fromU (−ϵ,ϵ ) added
to the inputs. Adversarial training can also be seen as a form of active learning, where the model
is able to request labels on new points. In this case the human labeler is replaced with a heuristic
labeler that copies labels from nearby points.
We could also regularize the model to be insensitive to changes in its features that are smaller than
theϵ precision simply by training on all points within theϵ max norm box, or sampling many points
within this box. This corresponds to adding noise with max normϵ during training. However, noise
with zero mean and zero covariance is very inefﬁcient at preventing adversarial examples. The
expected dot product between any reference vector and such a noise vector is zero. This means that
in many cases the noise will have essentially no effect rather than yielding a more difﬁcult input.
5
Published as a conference paper at ICLR 2015
Figure 3: Weight visualizations of maxout networks trained on MNIST. Each row shows the ﬁlters
for a single maxout unit. Left) Naively trained model. Right) Model with adversarial training.
In fact, in many cases the noise will actualy result in a lower objective function value. We can
think of adversarial training as doing hard example mining among the set of noisy inputs, in order
to train more efﬁciently by considering only those noisy points that strongly resist classiﬁcation. As
control experiments, we trained training a maxout network with noise based on randomly adding
±ϵ to each pixel, or adding noise in U (−ϵ,ϵ ) to each pixel. These obtained an error rate of 86.2%
with conﬁdence 97.3% and an error rate of 90.4% with a conﬁdence of 97.8% respectively on fast
gradient sign adversarial examples.
Because the derivative of the sign function is zero or undeﬁned everywhere, gradient descent on
the adversarial objective function based on the fast gradient sign method does not allow the model
to anticipate how the adversary will react to changes in the parameters. If we instead adversarial
examples based on small rotations or addition of the scaled gradient, then the perturbation process
is itself differentiable and the learning can take the reaction of the adversary into account. However,
we did not ﬁnd nearly as powerful of a regularizing result from this process, perhaps because these
kinds of adversarial examples are not as difﬁcult to solve.
One natural question is whether it is better to perturb the input or the hidden layers or both. Here
the results are inconsistent. Szegedy et al. (2014b) reported that adversarial perturbations yield the
best regularization when applied to the hidden layers. That result was obtained on a sigmoidal
network. In our experiments with the fast gradient sign method, we ﬁnd that networks with hidden
units whose activations are unbounded simply respond by making their hidden unit activations very
large, so it is usually better to just perturb the original input. On saturating models such as the Rust
model we found that perturbation of the input performed comparably to perturbation of the hidden
layers. Perturbations based on rotating the hidden layers solve the problem of unbounded activations
growing to make additive perturbations smaller by comparison. We were able to succesfully train
maxout networks with rotational perturbations of the hidden layers. However, this did not yield
nearly as strong of a regularizing effect as additive perturbation of the input layer. Our view of
adversarial training is that it is only clearly useful when the model has the capacity to learn to
resist adversarial examples. This is only clearly the case when a universal approximator theorem
applies. Because the last layer of a neural network, the linear-sigmoid or linear-softmax layer, is
not a universal approximator of functions of the ﬁnal hidden layer, this suggests that one is likely
to encounter problems with underﬁtting when applying adversarial perturbations to the ﬁnal hidden
layer. We indeed found this effect. Our best results with training using perturbations of hidden
layers never involved perturbations of the ﬁnal hidden layer.
7 D IFFERENT KINDS OF MODEL CAPACITY
One reason that the existence of adversarial examples can seem counter-intuitive is that most of us
have poor intuitions for high dimensional spaces. We live in three dimensions, so we are not used
to small effects in hundreds of dimensions adding up to create a large effect. There is another way
that our intuitions serve us poorly. Many people think of models with low capacity as being unable
to make many different conﬁdent predictions. This is not correct. Some models with low capacity
do exhibit this behavior. For example shallow RBF networks with
p(y = 1|x) = exp
(
(x−µ)⊤β(x−µ)
)
are only able to conﬁdently predict that the positive class is present in the vicinity of µ. Elsewhere,
they default to predicting the class is absent, or have low-conﬁdence predictions.
6
Published as a conference paper at ICLR 2015
RBF networks are naturally immune to adversarial examples, in the sense that they have low con-
ﬁdence when they are fooled. A shallow RBF network with no hidden layers gets an error rate
of 55.4% on MNIST using adversarial examples generated with the fast gradient sign method and
ϵ = .25. However, its conﬁdence on mistaken examples is only 1.2%. Its average conﬁdence on
clean test examples is 60.6%. We can’t expect a model with such low capacity to get the right an-
swer at all points of space, but it does correctly respond by reducing its conﬁdence considerably on
points it does not “understand.”
RBF units are unfortunately not invariant to any signiﬁcant transformations so they cannot generalize
very well. We can view linear units and RBF units as different points on a precision-recall tradeoff
curve. Linear units achieve high recall by responding to every input in a certain direction, but may
have low precision due to responding too strongly in unfamiliar situations. RBF units achieve high
precision by responding only to a speciﬁc point in space, but in doing so sacriﬁce recall. Motivated
by this idea, we decided to explore a variety of models involving quadratic units, including deep
RBF networks. We found this to be a difﬁcult task—very model with sufﬁcient quadratic inhibition
to resist adversarial perturbation obtained high training set error when trained with SGD.
8 W HY DO ADVERSARIAL EXAMPLES GENERALIZE ?
An intriguing aspect of adversarial examples is that an example generated for one model is often
misclassiﬁed by other models, even when they have different architecures or were trained on dis-
joint training sets. Moreover, when these different models misclassify an adversarial example, they
often agree with each other on its class. Explanations based on extreme non-linearity and over-
ﬁtting cannot readily account for this behavior—why should multiple extremely non-linear model
with excess capacity consistently label out-of-distribution points in the same way? This behavior is
especially surprising from the view of the hypothesis that adversarial examples ﬁnely tile space like
the rational numbers among the reals, because in this view adversarial examples are common but
occur only at very precise locations.
Under the linear view, adversarial examples occur in broad subspaces. The direction η need only
have positive dot product with the gradient of the cost function, and ϵ need only be large enough.
Fig. 4 demonstrates this phenomenon. By tracing out different values of ϵ we see that adversarial
examples occur in contiguous regions of the 1-D subspace deﬁned by the fast gradient sign method,
not in ﬁne pockets. This explains why adversarial examples are abundant and why an example
misclassiﬁed by one classiﬁer has a fairly high prior probability of being misclassiﬁed by another
classiﬁer.
To explain why mutiple classiﬁers assign the same class to adversarial examples, we hypothesize
that neural networks trained with current methodologies all resemble the linear classiﬁer learned on
the same training set. This reference classiﬁer is able to learn approximately the same classiﬁcation
weights when trained on different subsets of the training set, simply because machine learning algo-
rithms are able to generalize. The stability of the underlying classiﬁcation weights in turn results in
the stability of adversarial examples.
To test this hypothesis, we generated adversarial examples on a deep maxout network and classiﬁed
these examples using a shallow softmax network and a shallow RBF network. On examples that
were misclassiﬁed by the maxout network, the RBF network predicted the maxout network’s class
assignment only 16.0% of the time, while the softmax classiﬁer predict the maxout network’s class
correctly 54.6% of the time. These numbers are largely driven by the differing error rate of the
different models though. If we exclude our attention to cases where both models being compared
make a mistake, then softmax regression predict’s maxout’s class 84.6% of the time, while the RBF
network is able to predict maxout’s class only 54.3% of the time. For comparison, the RBF network
can predict softmax regression’s class 53.6% of the time, so it does have a strong linear component
to its own behavior. Our hypothesis does not explain all of the maxout network’s mistakes or all of
the mistakes that generalize across models, but clearly a signiﬁcant proportion of them are consistent
```

## 原文图表

![page-04-image-01.png · PDF 第 4 页](assets/page-04-image-01.png)
![page-04-image-02.png · PDF 第 4 页](assets/page-04-image-02.png)
![page-04-image-03.png · PDF 第 4 页](assets/page-04-image-03.png)
![page-04-image-04.png · PDF 第 4 页](assets/page-04-image-04.png)
![page-06-image-01.png · PDF 第 6 页](assets/page-06-image-01.png)
![page-06-image-02.png · PDF 第 6 页](assets/page-06-image-02.png)

<!-- pdf-extraction:end -->
