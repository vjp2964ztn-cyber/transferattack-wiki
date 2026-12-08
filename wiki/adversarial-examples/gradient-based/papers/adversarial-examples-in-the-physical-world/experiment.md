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
  at: '2026-12-07T13:28:56+00:00'
paper_title: Adversarial Examples in the Physical World
section: experiment
resource: paper.pdf#page=6
sources:
- id: pdf
  resource: paper.pdf#page=6
  title: 原始 PDF
related:
- method.md
- conclusion.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=6)

<!-- pdf-extraction:start -->

## 原文

```text
Workshop track - ICLR 2017
3 P HOTOS OF ADVERSARIAL EXAMPLES
3.1 D ESTRUCTION RATE OF ADVERSARIAL IMAGES
To study the inﬂuence of arbitrary transformations on adversarial images we introduce the notion
of destruction rate. It can be described as the fraction of adversarial images which are no longer
misclassiﬁed after the transformations. The formal deﬁnition is the following:
d =
∑n
k=1C(Xk,yk
true)C(Xk
adv,yk
true)C(T (Xk
adv),yk
true)
∑n
k=1C(Xk,yk
true)C(Xk
adv,yk
true)
(1)
where n is the number of images used to comput the destruction rate, Xk is an image from the
dataset,yk
true is the true class of this image, andXk
adv is the corresponding adversarial image. The
functionT (•) is an arbitrary image transformation—in this article, we study a variety of transfor-
mations, including printing the image and taking a photo of the result. The function C(X,y ) is an
indicator function which returns whether the image was classiﬁed correctly:
C(X,y ) =
{1, if imageX is classiﬁed asy;
0, otherwise.
We denote the binary negation of this indicator value asC(X,y ), which is computed asC(X,y ) =
1−C(X,y ).
3.2 E XPERIMENTAL SETUP
(a) Printout
 (b) Photo of printout
 (c) Cropped image
Figure 3: Experimental setup: (a) generated printout which contains pairs of clean and adversar-
ial images, as well as QR codes to help automatic cropping; (b) photo of the printout made by a
cellphone camera; (c) automatically cropped image from the photo.
To explore the possibility of physical adversarial examples we ran a series of experiments with
photos of adversarial examples. We printed clean and adversarial images, took photos of the printed
pages, and cropped the printed images from the photos of the full page. We can think of this as a
black box transformation that we refer to as “photo transformation”.
We computed the accuracy on clean and adversarial images before and after the photo transformation
as well as the destruction rate of adversarial images subjected to photo transformation.
The experimental procedure was as follows:
1. Print the image, see Figure 3a. In order to reduce the amount of manual work, we printed
multiple pairs of clean and adversarial examples on each sheet of paper. Also, QR codes
were put into corners of the printout to facilitate automatic cropping.
(a) All generated pictures of printouts (Figure 3a) were saved in lossless PNG format.
(b) Batches of PNG printouts were converted to multi-page PDF ﬁle using the con-
vert tool from the ImageMagick suite with the default settings: convert *.png
output.pdf
6
Workshop track - ICLR 2017
(c) Generated PDF ﬁles were printed using a Ricoh MP C5503 ofﬁce printer. Each page
of PDF ﬁle was automatically scaled to ﬁt the entire sheet of paper using the default
printer scaling. The printer resolution was set to 600dpi.
2. Take a photo of the printed image using a cell phone camera (Nexus 5x), see Figure 3b.
3. Automatically crop and warp validation examples from the photo, so they would become
squares of the same size as source images, see Figure 3c:
(a) Detect values and locations of four QR codes in the corners of the photo. The QR
codes encode which batch of validation examples is shown on the photo. If detection
of any of the corners failed, the entire photo was discarded and images from the photo
were not used to calculate accuracy. We observed that no more than10% of all images
were discarded in any experiment and typically the number of discarded images was
about 3% to 6%.
(b) Warp photo using perspective transform to move location of QR codes into pre-deﬁned
coordinates.
(c) After the image was warped, each example has known coordinates and can easily be
cropped from the image.
4. Run classiﬁcation on transformed and source images. Compute accuracy and destruction
rate of adversarial images.
This procedure involves manually taking photos of the printed pages, without careful control of
lighting, camera angle, distance to the page, etc. This is intentional; it introduces nuisance variability
that has the potential to destroy adversarial perturbations that depend on subtle, ﬁne co-adaptation
of exact pixel values. That being said, we did not intentionally seek out extreme camera angles
or lighting conditions. All photos were taken in normal indoor lighting with the camera pointed
approximately straight at the page.
For each combination of adversarial example generation method and ϵ we conducted two sets of
experiments:
• Average case. To measure the average case performance, we randomly selected 102 images
to use in one experiment with a givenϵ and adversarial method. This experiment estimates
how often an adversary would succeed on randomly chosen photos—the world chooses an
image randomly, and the adversary attempts to cause it to be misclassiﬁed.
• Preﬁltered case. To study a more aggressive attack, we performed experiments in which
the images are preﬁltered. Speciﬁcally, we selected 102 images such that all clean images
are classiﬁed correctly, and all adversarial images (before photo transformation) are clas-
siﬁed incorrectly (both top-1 and top-5 classiﬁcation). In addition we used a conﬁdence
threshold for the top prediction: p(ypredicted|X)≥ 0.8, whereypredicted is the class pre-
dicted by the network for image X. This experiment measures how often an adversary
would succeed when the adversary can choose the original image to attack. Under our
threat model, the adversary has access to the model parameters and architecture, so the
attacker can always run inference to determine whether an attack will succeed in the ab-
sence of photo transformation. The attacker might expect to do the best by choosing to
make attacks that succeed in this initial condition. The victim then takes a new photo of the
physical object that the attacker chooses to display, and the photo transformation can either
preserve the attack or destroy it.
3.3 E XPERIMENTAL RESULTS ON PHOTOS OF ADVERSARIAL IMAGES
Results of the photo transformation experiment are summarized in Tables 1, 2 and 3.
We found that “fast” adversarial images are more robust to photo transformation compared to itera-
tive methods. This could be explained by the fact that iterative methods exploit more subtle kind of
perturbations, and these subtle perturbations are more likely to be destroyed by photo transforma-
tion.
One unexpected result is that in some cases the adversarial destruction rate in the “preﬁltered case”
was higher compared to the “average case”. In the case of the iterative methods, even the total
7
Workshop track - ICLR 2017
Table 1: Accuracy on photos of adversarial images in the average case (randomly chosen images).
Photos Source images
Adversarial Clean images Adv. images Clean images Adv. images
method top-1 top-5 top-1 top-5 top-1 top-5 top-1 top-5
fastϵ = 16 79.8% 91.9% 36.4% 67.7% 85.3% 94.1% 36.3% 58.8%
fastϵ = 8 70.6% 93.1% 49.0% 73.5% 77.5% 97.1% 30.4% 57.8%
fastϵ = 4 72.5% 90.2% 52.9% 79.4% 77.5% 94.1% 33.3% 51.0%
fastϵ = 2 65.7% 85.9% 54.5% 78.8% 71.6% 93.1% 35.3% 53.9%
iter. basicϵ = 16 72.9% 89.6% 49.0% 75.0% 81.4% 95.1% 28.4% 31.4%
iter. basicϵ = 8 72.5% 93.1% 51.0% 87.3% 73.5% 93.1% 26.5% 31.4%
iter. basicϵ = 4 63.7% 87.3% 48.0% 80.4% 74.5% 92.2% 12.7% 24.5%
iter. basicϵ = 2 70.7% 87.9% 62.6% 86.9% 74.5% 96.1% 28.4% 41.2%
l.l. classϵ = 16 71.1% 90.0% 60.0% 83.3% 79.4% 96.1% 1.0% 1.0%
l.l. classϵ = 8 76.5% 94.1% 69.6% 92.2% 78.4% 98.0% 0.0% 6.9%
l.l. classϵ = 4 76.8% 86.9% 75.8% 85.9% 80.4% 90.2% 9.8% 24.5%
l.l. classϵ = 2 71.6% 87.3% 68.6% 89.2% 75.5% 92.2% 20.6% 44.1%
Table 2: Accuracy on photos of adversarial images in the preﬁltered case (clean image correctly
classiﬁed, adversarial image conﬁdently incorrectly classiﬁed in digital form being being printed
and photographed ).
Photos Source images
Adversarial Clean images Adv. images Clean images Adv. images
method top-1 top-5 top-1 top-5 top-1 top-5 top-1 top-5
fastϵ = 16 81.8% 97.0% 5.1% 39.4% 100.0% 100.0% 0.0% 0.0%
fastϵ = 8 77.1% 95.8% 14.6% 70.8% 100.0% 100.0% 0.0% 0.0%
fastϵ = 4 81.4% 100.0% 32.4% 91.2% 100.0% 100.0% 0.0% 0.0%
fastϵ = 2 88.9% 99.0% 49.5% 91.9% 100.0% 100.0% 0.0% 0.0%
iter. basicϵ = 16 93.3% 97.8% 60.0% 87.8% 100.0% 100.0% 0.0% 0.0%
iter. basicϵ = 8 89.2% 98.0% 64.7% 91.2% 100.0% 100.0% 0.0% 0.0%
iter. basicϵ = 4 92.2% 97.1% 77.5% 94.1% 100.0% 100.0% 0.0% 0.0%
iter. basicϵ = 2 93.9% 97.0% 80.8% 97.0% 100.0% 100.0% 0.0% 1.0%
l.l. classϵ = 16 95.8% 100.0% 87.5% 97.9% 100.0% 100.0% 0.0% 0.0%
l.l. classϵ = 8 96.0% 100.0% 88.9% 97.0% 100.0% 100.0% 0.0% 0.0%
l.l. classϵ = 4 93.9% 100.0% 91.9% 98.0% 100.0% 100.0% 0.0% 0.0%
l.l. classϵ = 2 92.2% 99.0% 93.1% 98.0% 100.0% 100.0% 0.0% 0.0%
Table 3: Adversarial image destruction rate with photos.
Adversarial Average case Preﬁltered case
method top-1 top-5 top-1 top-5
fastϵ = 16 12.5% 40.0% 5.1% 39.4%
fastϵ = 8 33.3% 40.0% 14.6% 70.8%
fastϵ = 4 46.7% 65.9% 32.4% 91.2%
fastϵ = 2 61.1% 63.2% 49.5% 91.9%
iter. basicϵ = 16 40.4% 69.4% 60.0% 87.8%
iter. basicϵ = 8 52.1% 90.5% 64.7% 91.2%
iter. basicϵ = 4 52.4% 82.6% 77.5% 94.1%
iter. basicϵ = 2 71.7% 81.5% 80.8% 96.9%
l.l. classϵ = 16 72.2% 85.1% 87.5% 97.9%
l.l. classϵ = 8 86.3% 94.6% 88.9% 97.0%
l.l. classϵ = 4 90.3% 93.9% 91.9% 98.0%
l.l. classϵ = 2 82.1% 93.9% 93.1% 98.0%
8
Workshop track - ICLR 2017
success rate was lower for preﬁltered images rather than randomly selected images. This suggests
that, to obtain very high conﬁdence, iterative methods often make subtle co-adaptations that are not
able to survive photo transformation.
Overall, the results show that some fraction of adversarial examples stays misclassiﬁed even after a
non-trivial transformation: the photo transformation. This demonstrates the possibility of physical
adversarial examples. For example, an adversary using the fast method with ϵ = 16 could expect
that about 2/3 of the images would be top-1 misclassiﬁed and about 1/3 of the images would be
top-5 misclassiﬁed. Thus by generating enough adversarial images, the adversary could expect to
cause far more misclassiﬁcation than would occur on natural inputs.
3.4 D EMONSTRATION OF BLACK BOX ADVERSARIAL ATTACK IN THE PHYSICAL WORLD
The experiments described above study physical adversarial examples under the assumption that
adversary has full access to the model (i.e. the adversary knows the architecture, model weights, etc
. . . ). However, the black box scenario, in which the attacker does not have access to the model, is
a more realistic model of many security threats. Because adversarial examples often transfer from
one model to another, they may be used for black box attacks Szegedy et al. (2014); Papernot et al.
(2016a). As our own black box attack, we demonstrated that our physical adversarial examples fool a
different model than the one that was used to construct them. Speciﬁcally, we showed that they fool
the open source TensorFlow camera demo 2 — an app for mobile phones which performs image
classiﬁcation on-device. We showed several printed clean and adversarial images to this app and
observed change of classiﬁcation from true label to incorrect label. Video with the demo available
at https://youtu.be/zQ_uMenoBCk. We also demonstrated this effect live at GeekPwn
2016.
4 A RTIFICIAL IMAGE TRANSFORMATIONS
The transformations applied to images by the process of printing them, photographing them, and
cropping them could be considered as some combination of much simpler image transformations.
Thus to better understand what is going on we conducted a series of experiments to measure the
adversarial destruction rate on artiﬁcial image transformations. We explored the following set of
transformations: change of contrast and brightness, Gaussian blur, Gaussian noise, and JPEG en-
coding.
For this set of experiments we used a subset of 1, 000 images randomly selected from the validation
set. This subset of 1, 000 images was selected once, thus all experiments from this section used
the same subset of images. We performed experiments for multiple pairs of adversarial method
and transformation. For each given pair of transformation and adversarial method we computed
adversarial examples, applied the transformation to the adversarial examples, and then computed
the destruction rate according to Equation (1).
Detailed results for various transformations and adversarial methods withϵ = 16 could be found in
Appendix in Figure 6. The following general observations can be drawn from these experiments:
• Adversarial examples generated by the fast method are the most robust to transformations,
and adversarial examples generated by the iterative least-likely class method are the least
robust. This coincides with our results on photo transformation.
• The top-5 destruction rate is typically higher than top-1 destruction rate. This can be ex-
plained by the fact that in order to “destroy” top-5 adversarial examples, a transformation
has to push the correct class labels into one of the top-5 predictions. However in order to
destroy top-1 adversarial examples we have to push the correct label to be top-1 prediction,
which is a strictly stronger requirement.
• Changing brightness and contrast does not affect adversarial examples much. The destruc-
tion rate on fast and basic iterative adversarial examples is less than5%, and for the iterative
least-likely class method it is less than 20%.
2 As of October 25, 2016 TensorFlow camera demo was available at https://github.com/
tensorflow/tensorflow/tree/master/tensorflow/examples/android
9
Workshop track - ICLR 2017
• Blur, noise and JPEG encoding have a higher destruction rate than changes of brightness
and contrast. In particular, the destruction rate for iterative methods could reach 80%−
90%. However none of these transformations destroy100% of adversarial examples, which
```

## 原文图表

![page-06-image-01.png · PDF 第 6 页](assets/page-06-image-01.png)
![page-06-image-02.png · PDF 第 6 页](assets/page-06-image-02.png)
![page-06-image-03.png · PDF 第 6 页](assets/page-06-image-03.png)

<!-- pdf-extraction:end -->
