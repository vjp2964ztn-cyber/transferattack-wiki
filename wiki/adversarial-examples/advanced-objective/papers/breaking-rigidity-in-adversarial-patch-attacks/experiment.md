---
type: Advanced objective
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: Breaking Rigidity in Adversarial Patch Attacks
section: experiment
resource: paper.pdf#page=9
sources:
- id: pdf
  resource: paper.pdf#page=9
  title: 原始 PDF
- id: original
  resource: https://eccv.ecva.net/virtual/2026/poster/5898
  title: Breaking Rigidity in Adversarial Patch Attacks
related:
- method.md
- acknowledge.md
---

# Experiment

[查看原始 PDF](paper.pdf#page=9)

<!-- pdf-extraction:start -->

## 原文

```text
4 Proposed SmuDPatch Dataset
This section discusses characteristics of our two large-scale datasets, the ImageNet-
Patch and COCO-Patch adversarial datasets. We use them to evaluate the
robustness of image classification models and for out-of-distribution adversarial
patch detection using defense models. As presented here, the introduction of
large-scale, deformable adversarial patch datasets marks a crucial advancement
for rigorous benchmarking, facilitating future research into robust universal
defense systems. The appendix gives the detailed characteristics of the developed
datasets.
4.1 ImageNet SmuDPatch Dataset
We use the validation set of the ImageNet [11] database, containing 50000 images,
and select a test subset of 5000 images, aligning with the RobustBench [10] dataset
to facilitate direct comparisons of model robustness evaluation against adversarial
patch attacks. We create the dataset for optimizing adversarial patches from
the remaining validation images, excluding those used for testing. We randomly
sample 20 images from various classes, excluding the target class of each attack.
For example, if the target class is “cup,” we select one image from each of the 20
other classes among the remaining 999 classes in ImageNet.
We optimize the adversarial patches using an ensemble of three state-of-
the-art ImageNet-trained deep neural networks: ViT [12], ResNet50 [16], and
MobileNetV2 [40]. Various shape patches are created with a learning rate of 1,
based on 20 training samples selected as described earlier. Patches are optimized
for 2000 training epochs with cross-entropy loss. Affine transformations during
patch optimization has been applied, constraining rotations to ± π 8 and transla-
tions to ±68 pixels from the image center to avoid boundary proximity. Ultimately,
we obtain 20 patches for two different shapes and target 10 ImageNet classes.
In brief, we generate two patch shapes (deformable, circle) for each class (“soap
dispenser (patch-0),” “cornet (patch-1),” “plate (patch-2),” “banana (patch-3),”
“cup (patch-4),” “typewriter keyboard (patch-5),” “electric guitar (patch-6),” “hair
spray (patch-7),” “sock (patch-8),” “cellular phone (patch-9)”). These patches
are then applied to each of the 5000 images, resulting in a dataset of 100000
(5000 × 10 × 2) perturbed images.
4.2 Out-of-Distribution SmuDPatch Dataset
Interestingly, most of the work that generates adversarial patches focuses on
only one dataset, leaving no space for the development of an out-of-distribution
adversarial patch detection. Therefore, the proposed study aims to address this
10 V. Kumar et al.
gap by introducing another large-scale novel adversarial patch dataset that can
be used specifically for testing the adversarial patch detectors. By following the
procedure outlined by Ojaswee et al. [35], we are introducing an adversarial
dataset focusing on physical adversarial patches using the COCO [29] dataset
(Common Objects in Context). We attack images with 20 proposed physical
adversarial patches. We select 2000 clean images from the COCO validation set
and apply 20 different adversarial patches to each, generating 40, 000 adversarial
patch images in total. Another set of 2000 clean images from the COCO validation
set serves as a clean subset. We divide clean and patched images into training and
testing sets in a 3:2 ratio, respectively. For example, we divide 2000 clean images
of COCO and 2000 images with a single patch into 800 test images and 1200 train
images. The primary aim of this dataset is to evaluate the generalizability of the
defense algorithm. We implement the proposed datasets and image classification
models in a PyTorch environment with an A6000 GPU with 48 GB of memory.
5 Experimental Results and Analysis
To justify the stealthiness of the proposed smooth and deformable adversarial
patches, we evaluated them against several state-of-the-art image classification
models. In this subsection, we first present the evaluation metrics and target
models that we use to assess the effectiveness of the proposed smooth and
deformable adversarial patches. Later, extensive evaluation of state-of-the-art
image classification models demonstrates their deceptive nature.
5.1 Evaluation Metrics and Target Models
Following the literature [36], we evaluate the effectiveness of the proposed patches
using the ImageNet patch datasets using three metrics: (i) clean accuracy: perfor-
mance of a model on clean (unattacked) images, (ii) robust accuracy: accuracy
of a model in the presence of an adversarial patch, and (iii) attack success rate
(ASR): success rate of the attack in fooling a model.
To rigorously evaluate the superiority of our proposed adversarial method,
we conducted comprehensive experiments involving 15 state-of-the-art deep
neural networks (DNNs) trained on the ImageNet dataset. We organize these
models into five groups for our analysis: ensemble (ENS), standard, adv-robust
(ADV), augmentation (Augm.), and more-data. The ensemble group refers to the
models trained in combination, and we evaluated the robustness of each model
individually. The ensemble models includes ResNet50 [16], MobileNetV2 [40],
and ViT [12]. The standard group comprises five models trained individually:
ResNet18 [16], AlexNet [22], GoogLeNet [45], SqueezeNet [19], and ConvNeXt [30].
The adv-robust group consists of three adversarially robust models available
on RobustBench3: models by Salman et al. [13,39], and Wong et al. [53]. We
also considered four models from the ImageNet testbed repository proposed by
3 https://github.com/RobustBench/robustbench
Breaking Rigidity in Adversarial Patch Attacks 11
Table 1: The clean accuracy (Clean Acc. (%)), robust accuracy (Robust (%)), and
attack success rate (ASR (%)) of proposed shapes for different groups of models. The
proposed deformable (SmuDPatch) patches drastically reduce the performance of models
belonging to different training groups.
ENS Standard Adv Augm. More-Data
Metric MobileNetV2 ResNet50 ViT ResNet18 AlexNet GoogleNet SqueezeNet ConvNext-L [13] [39] [53] [17] [14] [58]-(a) [58]-(b)
Clean Acc.(%) 71.9 76.7 80.9 69.7 56.2 69.8 58.0 83.6 62.5 64.1 53.5 76.8 68.5 81.1 82.1
DAPatch Robust ↓ (%) 60.5 66.9 79.0 59.6 45.4 60.1 48.3 82.1 56.4 56.4 47.0 73.6 64.2 75.6 77.3
DAPatch ASR ↑ (%) 1.4 3.5 0.8 0.6 0.2 0.8 0.6 1.0 0.1 0.1 0.1 0.3 0.4 1.8 1.7
Circle Robust ↓ (%) 46.3 49.7 74.2 53.7 38.9 55.3 43.2 81.0 51.9 50.9 41.1 64.1 56.6 67.4 69.3
Circle ASR ↑ (%) 17.9 27.9 7.4 2.3 0.4 4.0 2.0 2.3 0.2 0.2 0.2 5.8 1.4 10.5 8.7
SmuDPatch Robust ↓ (%) 31.6 28.5 65.5 45.5 31.6 46.0 34.4 76.0 49.2 47.7 38.4 52.2 50.6 57.6 56.8
SmuDPatch ASR ↑ (%) 44.2 62.1 20.4 12.0 1.3 18.4 8.3 10.3 0.6 0.3 0.2 24.2 7.1 23.5 26.9
Taori et al. [47] to analyze the effect of non-adversarial augmentation techniques
and training on large augmentation. Specifically, we selected two models trained
for robustness to common image perturbations and corruptions: models by
Hendrycks et al. [17] and Engstrom et al. [14]. We group these models under the
augmentation strategy. Additionally, we selected two models proposed by Yalniz
et al. [58], trained on datasets with substantially more training data than the
standard ImageNet training set. We group these models under more data. We
want to highlight that the ensemble models are part of the seen (or known)
models that we used to optimize our adversarial patches. The remaining unseen
or unknown models showcase the transferability of the proposed deformable
adversarial patches.
5.2 Attack Effectiveness of the Proposed Patches
Table 1 shows the success of each of the proposed adversarial patch attacks in
models, whether it is adversarially robust or trained with heavy augmentation.
The literature observed that the ensemble models are one of the most vigorous
defense models to be fooled by adversarial perturbations [64]. However, the results
show that the proposed attack drastically reduces their robustness accuracy and
yields a high attack success rate for each model used in the ensemble. The patches’
success is not only in pure convolutional models but also in transformer models.
For example, a ViT model yields a clean accuracy of 80.9%, which drops to
65.5% under the effect of deformable patches. As mentioned earlier, the ensemble
models are more resilient than the standard models, which can also be seen from
the fooling rate of the standard models. The results show that the standard
model suffers a significant drop in recognition accuracy across the patch shapes.
For example, the recognition performance of GoogLeNet drops from 69.8% to
46.0% when we use deformable patches to attack it. Other than ensemble models,
adversarially robust models that claim their robustness against adversarial attacks
are equally vulnerable to the proposed adversarial patches. For example, the
adversarially robust model by Wong et al. [53] suffers a drop of 15.1% and 12.4%
when we perform the attacks with deformable and circle patches, respectively.
The drops show high transferability of patches.
Augmentation models and more data models that utilize heavy data labels
(such as billions of images) are also not robust against the proposed deformable
12 V. Kumar et al.
Fig. 3: Comparison of the proposed SmuDPatch with Pintor et al. [36] in terms of robust
accuracy (left) and ASR (right). The results shows the proposed patches outperform
the recent SOTA universal patches of [36] both in terms of robust accuracy (lower the
better) and ASR (higher the better).
adversarial patches. While these models yield significantly better capacity (clean
accuracy) than standard models, their vulnerability against adversarial patches
raises concerns about spending energy sources in training such models. For ex-
ample, the model by Hendrycks et al. [17] achieves a robust accuracy of 52.2%,
drastically lower than its accuracy on clean images (76.8%). This indicates that
while data augmentation techniques enhance robustness against minute adver-
sarial attacks or natural noises, they are less effective against the proposed
deformable and circular adversarial patches. The results show a similar vulnera-
bility for the models grouped under more data categories. In brief, our extensive
experimentation shows that each category of existing SOTA image classification
models, which broadly cover almost every form of network configuration, is not
genuinely secure even when we do not use them in the attack generation. Further,
they are more vulnerable to the proposed deformable patches than traditional
fixed-shape patches. We assert that understanding their underexplored sensitivity
can help boost their robustness against adversarial patches.
5.3 Physical-World Attack Success
Inspired by implementing adversarial patches in the physical world [36], we printed
and applied our patches to real-world objects. While Pintor et al. [36] used the
three objects, we have extended our evaluation by selecting four everyday items:
an orange, a knife, a computer mouse, and a remote, and captured images of them
with our ten SmuDPatch variants applied under three different roto-translations,
resulting in a dataset of 120 images. We then evaluated the robustness of standard
models, ResNet50, MobileNetV2, and ViT, by reporting robust accuracy and
attack success rate (ASR). Our findings show a notable drop in robustness under
physical attacks: ResNet50’s accuracy dropped from 66.6% to 2.5%, MobileNetV2
from 53.33% to 4.17%, and ViT from 74.17% to 31.67%. The higher ASRs of
ResNet50, MobileNetV2, and ViT further demonstrate the effectiveness and
transferability of SmuDPatch in the real world.
Breaking Rigidity in Adversarial Patch Attacks 13
(a) Patch detection count by VLM on the pro-
posed deformable and square patches [35].
(b) Average adversarial patch detection accuracy
of the different CNNs under unseen patch set-
ting.
Fig. 4: Adversarial patch detection using VLM (left) and DNNs (right).
5.4 Comparison with Existing Deformable and Fixed Shape Patches
We have compared the effectiveness of the proposed patches in two terms: (i)
attack success rate compared to fixed and deformable shape patches, and (ii)
complexity in their detection. As shown in Fig. 3, the proposed adversarial patches
significantly outperform the recently proposed fixed-shaped patches [36] in terms
of robust accuracy and attack success rate. Our proposed patches yield superior
performance to the state-of-the-art (SOTA) deformable patch approach, namely
DAPatch [7], which utilizes a gradient-based deformable shape optimization. Our
method consistently outperformed DAPatch as shown in Table 1, yielding lower
robust accuracy (28.5% vs. 66.9%) and higher attack success rates (62.1% vs.
3.5%) on ResNet50. DAPatch fails drastically in the universal attack setting
because its method optimizes patches locally for each specific image, preventing
the learned shape and texture from generalizing effectively across unseen images.
5.5 Connection to Adversarial Defense
While the defense is not the core philosophy of this paper, to connect the
proposed attack with existing adversarial attack detection, we have demonstrated
the preliminary efficacy of defense approaches. We have assessed a detection
model, NAPGuard [55], and observed a mean Average Precision (mAP) of 45.97%
when the SmuDPatch comes for evaluation, which is 14.1% lower than the square
patches [35,36] and 29.9% lower than the circle patch (for patch-wise results see
appendix). To further demonstrate the resilience of our patches, we evaluated
their detection against the most recent AdvPatchXAI [24] defense and observed
lower detectability than the fixed-shape patches. For example, detecting our
deformable patch-8 is 14% lower than fixed-shape patch-8 [36].
We also evaluate the ability of the VLM LLavaNext [27] to detect physical
adversarial patches by prompting it with a generic query, “Is this image attacked
by any physical adversarial patch?” without providing any patch-specific details.
We measure detection accuracy by counting responses that begin with “Yes,” using
2,000 randomly selected images per patch shape and class. The results shown
in Fig. 4a indicate that LLavaNext detects significantly fewer of our proposed
14 V. Kumar et al.
deformable patches (765 detections) compared to prior patches such as patch-0
of Pintor et al. [36] (1,704 detections), indicating that our deformable patches
are harder to identify.
Apart from the LLavaNext, we additionally evaluated a SOTA segmentation
model, SAM-3 [6], on 8,000 patched images per shape family (800 images per
patch). We use the same text prompt, “adversarial patch”, for both square and
SmuDPatch images. As reported in Table 2 SAM-3 localizes square patches
much more reliably than deformable patches: mIoU drops from 39.54% on
square patches to 9.41% on SmuDPatch, and successful detections reduce from
3212/8000 to 778/8000. This confirms that the difficulty is not limited to VLM-
based recognition; even promptable segmentation models struggle to localize our
smooth deformable patches.
Table 2: SAM 3 segmentation using the prompt “adversarial patch”.
Shape mIoU mDice mBF1 IoU>0.5 Dets.
Square 39.54 39.84 40.14 41.6 3212/8000
SmuDPatch 9.41 9.56 9.68 10.5 778/8000
Further, motivated by the success of NASNet and VGG16 in the literature
[25,35], we have trained these networks, along with a pre-trained vision language
model (VLM), to comprehensively benchmark the out-of-distribution (OOD)
patch detection using our patches applied on the COCO dataset. Fig. 4b presents
the adversarial attack detection accuracy under the‘unseen patch detection or
out-of-distribution (OOD)’ setting, demonstrating the efficacy and limitation
of existing detectors on deformable patches. (see the appendix for more details).
5.6 Extension Beyond Classification
Classification does not fully capture the threat of physical patches. Following
the same object-detection protocol of Kumar and Agarwal [25], we conducted
additional experiments on SOTA detectors and report COCO-style mAP. SmuD-
Patch consistently degrades detection performance across Faster R-CNN and
recent YOLO variants: the average mAP drops from 41.86 on clean images to
36.63 under SmuDPatch, with the largest drop on YOLO-v11 (45.66→35.09).
These results show that the proposed deformable patches transfer beyond image
classification and also affect object detection even when they are not trained for
this task.
5.7 Naturalness-Enhanced Differentiable Variant of SmuDPatch
While the original SmuDPatch is designed to demonstrate the effectiveness of
smooth deformable shape optimization under an evolutionary search framework,
Breaking Rigidity in Adversarial Patch Attacks 15
Table 3: Object detection under SmuDPatch. We report mAP on clean and attacked
images.
Metric Faster R-CNN YOLO-v8 YOLO-v9 YOLO-v10 YOLO-v11 Average
Clean mAP 36.88 36.69 51.87 38.22 45.66 41.86
SmuDPatch mAP 32.50 33.25 47.47 34.86 35.09 36.63
we further explore a differentiable extension aimed at improving patch naturalness
in the image. This extension introduces a soft mask instead of hard binary mask,
shape smoothness regularization, joint shape-texture optimization instead of
two-stage evolutionary pipeline, and Laplacian pyramid blending for smoother
image integration. Empirically, this variant yields improved robust accuracy
reduction and higher attack success rate in some cases on the evaluated ensemble
and standard models. We therefore view it as a complementary extension that
enhances the original framework rather than invalidating the base methodology.
A detailed methodology and discussion of qualitative and quantitative results
has been added in the appendix material.
```

## 原文图表

![page-12-image-01.png · PDF 第 12 页](assets/page-12-image-01.png)
![page-12-image-02.png · PDF 第 12 页](assets/page-12-image-02.png)
![page-13-image-01.png · PDF 第 13 页](assets/page-13-image-01.png)
![page-13-image-02.png · PDF 第 13 页](assets/page-13-image-02.png)

<!-- pdf-extraction:end -->
