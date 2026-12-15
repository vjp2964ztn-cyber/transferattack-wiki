---
type: Gradient-based
title: Experiment
description: Experiment 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-09T13:09:46+00:00'
paper_title: Improving Adversarial Transferability with Local Perturbation Augmentation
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
4.1. Experimental Settings
4.1.1. Dataset.
We randomly selected 1,000 images from different cate-
gories in the ILSVRC 2012 validation dataset [31]. These
images are correctly classified by nearly all models dis-
cussed in this paper and have been widely used in prior work
[30, 41, 52].
4.1.2. Baseline.
We adopted state-of-the-art gradient-based attack methods
including GRA [52], PGN [13], ANDA [10], and Mu-
MoDiG [30], as well as input transformation-based meth-
ods such as DIM [46], TIM [8], SIM [22], Admix [40], and
SIA [41], as baselines for comparison.
4.1.3. Models and Defenses.
To extensively evaluate our proposed method, we conducted
experiments on a diverse set of architectures. Specifically,
we adopted five CNNs: RN-50 [16], DN-121 [18], RNX-
50 [47], CNX-T [24], and Inc-v3 [34], as well as six ViTs:
ViT-B [9], PiT-B [17], Visformer-S (Vis-S) [6], CaiT-S [36],
Swin-T [23], and DeiT-S [35]. We also considered three
adversarially trained models (ATMs), including Inc-v3ens3,
Inc-v3ens4, and IncRes-v2ens [37]. Three defense methods,
namely NRP [28], HGD [21], and Bit-Red (Bit) [49], were
also incorporated for comprehensive performance evalua-
tion.
20643
Model Method RN-50 DN-121 RNX-50 CNX-T Inc-v3 ViT-B PiT-B Vis-S CaiT-S Swin-T DeiT-S Avg.
GRA 91.5* 82.1 80.2 74.0 75.2 49.4 62.6 69.1 60.4 70.5 60.2 70.5
PGN 96.9* 89.4 87.9 80.9 82.4 54.2 68.8 76.6 67.1 76.6 65.6 76.9
RN-50 SIA 95.9* 89.1 87.3 77.5 76.7 41.8 64.5 76.2 54.3 73.1 56.2 72.1
ANDA 94.6* 72.6 72.2 59.5 62.1 33.1 49.2 57.6 42.2 56.2 41.6 58.3
MuMoDIG 94.0* 85.0 82.5 75.1 78.9 49.7 65.4 73.2 61.1 71.5 58.3 72.2
LPAA 94.9* 90.4 88.7 84.6 85.0 58.3 74.7 80.4 72.0 80.1 70.5 80.0
GRA 85.3 85.7 93.6* 79.0 79.4 58.1 70.0 74.9 68.0 75.8 67.7 76.1
PGN 91.6 90.8 97.1* 85.7 86.0 64.1 77.2 81.7 73.9 81.8 74.2 82.2
RNX-50 SIA 91.7 89.5 96.8* 81.6 80.7 48.2 72.8 80.3 62.9 76.5 61.6 76.6
ANDA 83.0 81.9 97.7* 68.7 67.7 37.2 57.0 66.7 49.7 63.4 48.6 65.6
MuMoDIG 89.1 90.0 96.4* 80.8 84.1 55.6 72.2 80.5 69.1 77.7 65.0 78.2
LPAA 93.8 93.6 96.9* 90.6 89.6 70.0 82.3 86.5 80.9 87.2 80.2 86.5
GRA 72.1 78.7 71.7 77.4 73.7 97.8* 78.2 79.3 88.2 83.9 88.0 80.8
PGN 74.2 81.2 75.5 80.4 75.7 98.1* 82.1 82.7 91.3 87.2 90.8 83.6
ViT-B SIA 80.5 85.3 80.2 82.1 78.0 97.9* 85.5 85.6 89.2 89.1 90.0 85.8
ANDA 66.7 76.5 65.7 69.5 70.0 98.0* 73.2 75.1 83.6 78.5 82.2 76.3
MuMoDIG 76.9 81.9 77.5 79.1 77.7 95.4* 83.1 84.1 88.1 86.0 88.0 83.4
LPAA 85.2 89.5 85.0 89.6 86.2 99.4* 90.3 90.4 97.5 95.6 97.6 91.5
Table 1. The attack success rates (%) of LPAA and state-of-the-art methods on CNNs and ViTs. * indicates white-box attack success rates,
and bold values denote the best results. See more results in Appendix C.1.
RN-50 ViT-B
Method Inc-v3ens4 IncRes-v2ens NRP HGD Bit Method Inc-v3ens4 IncRes-v2ens NRP HGD Bit
GRA 71.1 64.8 64.3 69.4 62.7 GRA 67.8 63.8 58.2 67.2 57.2
PGN 76.3 70.1 67.6 75.1 65.6 PGN 71.0 67.1 62.1 70.9 60.8
SIA 60.5 54.8 41.5 65.8 42.8 SIA 69.1 64.1 47.4 72.3 53.8
ANDA 48 43.2 35.5 52.4 37.9 ANDA 56.9 51.7 40.7 57.1 48.1
MuMoDIG 67.5 64.5 49.0 71.4 50.8 MuMoDIG 71.8 69.5 53.6 72.1 58.3
LPAA 80.4 77.4 73.5 81.3 70.5 LPAA 79.9 75.5 64.6 80.2 65.5
Table 2. The attack success rates (%) of LPAA and state-of-the-art methods using RN-50 and ViT-B as surrogate models on defense models
and methods. Best results are shown in bold. See more results Appendix C.2.
4.1.4. Parameter Setting.
Following prior works [7, 13, 41, 52], we set the number
of iterations T to 10, the perturbation budget ϵ to 16/255,
the step size α to 1.6/255 and the momentum decay factor
µ to 1.0. To ensure a fair comparison, we set NT = 20 in
MuMoDIG [30], which achieves higher attack success rates
than the original configuration. Regarding LPAA, in the PI
strategy, the GMIPI follow the default settings in GMI [38].
For LPAPI, we set TLPAPI = 5 and αLPAPI = 3.2/255, η = 3.
In contrast, in the LPA strategy, the parameters are set as
follows: N = 20, p = 0.95, and β = 35.
4.2. Evaluation on Normally Trained Models
To evaluate the transfer-based attack capability of the gen-
erated adversarial examples, we employed CNN and ViT
as surrogate models to generate adversarial examples and
tested their attack success rates on various target models.
As shown in Table 1, the adversarial examples generated
by LPAA under both surrogate model architectures achieve
higher attack success rates than the state-of-the-art meth-
ods in most cases. Specifically, when using RNX-50 as the
surrogate model, LPAA achieves an average attack success
rate of 86.5%, outperforming the second-best method PGN
by 4.3%. When using ViT-B as the surrogate model, LPAA
attains an average attack success rate of 91.5%, surpassing
the second-best method SIA by 5.7%. These results demon-
strate the superior performance of LPAA in cross-model
transfer attack tasks.
4.3. Evaluation on Defense Models and Methods
We further compared LPAA with other state-of-the-art
methods on two ensemble adversarially trained models
(Inc-v3ens4 and IncRes-v2ens) and three defense methods
(NRP, HGD, and Bit). As shown in Table 2, LPAA achieves
higher attack success rates. Specifically, with RN-50 as sur-
rogate, LPAA achieves a 76.6% average attack success rate,
20644
Method DN-121 RNX-50 CNX-T ViT-B PiT-B Vis-S Inc-v3ens3 Inc-v3ens4 IncRes-v2ens Avg.
DIM 59.3 54.2 43.4 22.1 32.7 41.2 38.7 37.3 31.6 40.1
LPAA+DIM 92.0 90.5 88.1 72.8 82.1 86.0 87.5 85.8 84.4 85.5
TIM 45.9 37.2 29.6 13.6 19.7 24.1 28.4 27.8 24.2 27.8
LPAA+TIM 92.0 89.2 84.0 61.8 71.1 79.9 83.7 83.4 80.9 80.7
SIM 57.4 54.2 39.3 18.8 30.2 39.2 33.0 31.8 26 36.7
LPAA+SIM 94.9 93.9 92.1 71.9 83.2 89.5 91.1 90.4 87.7 88.3
Admix 65.4 61.2 45.9 20.7 34.6 43.3 38.1 37.2 30.1 41.8
LPAA+Admix 96.8 95.6 94.0 72.7 85.4 91.3 93.0 91.7 89.7 90.0
Table 3. The attack success rates (%) of LPAA when combined with DIM, TIM, SIM, and Admix on CNNs, ViTs, and ATMs. The
surrogate model is RN-50. The best results are highlighted in bold.
Method DN-121 RNX-50 CNX-T ViT-B PiT-B Vis-S Inc-v3ens3 Inc-v3ens4 IncRes-v2ens Avg.
VMI-FGSM 59.9 58.5 48.6 27.2 40.0 45.3 43.8 42.2 37.2 44.7
VMI-FGSM + PI 73.6 72.3 63.4 37.6 52.1 59.7 58.4 56.0 49.7 58.1
VMI-FGSM + PI + LPA 78.7 76.2 66.7 35.1 50.9 60.6 61.3 59.0 52.4 60.1
GRA 82.1 80.2 74.4 49.5 62.2 68.4 70.5 70.7 65.5 69.3
GRA + PI 87.2 86.9 81.6 55.9 68.1 75.1 78.0 78.1 74.0 76.1
GRA + PI + LPA 90.7 88.9 84.9 59.9 74.0 79.9 82.4 80.3 76.0 79.7
PGN 88.5 87.9 80.6 54.6 68.3 75.6 76.7 75.9 70.3 75.4
PGN + PI 90.4 90.1 84.0 59.2 72.8 80.9 80.5 80.4 76.7 79.4
PGN + PI + LPA 92.6 90.7 87.2 62.7 77.1 82.8 83.6 83.3 79.6 82.2
GAA 81.4 79.3 73.2 49.6 62.2 67.4 70.1 70.1 64.4 68.6
GAA + PI 87.5 86.0 80.6 54.4 67.6 74.0 78.2 77.6 73.1 75.4
GAA + PI + LPA 90.3 89.0 84.7 59.7 73.6 80.7 81.7 81.3 75.9 79.7
Table 4. The attack success rates (%) of existing state-of-the-art methods based on neighborhood sampling combined with PI and LPA.
RN-50 is used as the surrogate model, and the best results are highlighted in bold.
outperforming the second-best method PGN’s 70.9%. With
ViT-B as surrogate, LPAA attains 73.1%, surpassing PGN’s
66.4%. These results further validate the strong transfer-
ability and effectiveness of LPAA, even against robust de-
fenses.
4.4. Combined with Other Attacks
4.4.1. Combined with Input Transformation-based At-
tack.
To verify the compatibility of the proposed method while
further enhancing its attack capability, we combined LPAA
with various input transformation-based attack methods (in-
cluding DIM, TIM, SIM, and Admix) to generate adver-
sarial samples on the RN-50 model. As shown in Ta-
ble 3, when applied to existing input transformation-based
methods, LPAA significantly enhances their transferability,
achieving an average improvement of nearly 50%. Simulta-
neously, the performance of LPAA itself is further improved
compared to its performance reported in Table 1 and Table
2. These results fully demonstrate the strong compatibility
of the LPAA attack method.
4.4.2. Combined with Neighborhood-based Sampling At-
tack.
To demonstrate the superior performance of LPAA as a
neighborhood sampling strategy, we replaced the neigh-
borhood sampling mechanism in existing state-of-the-art
neighborhood-based methods with the LPAA strategy. Fur-
thermore, to more clearly highlight the advantages of
LPAA, we combined each method with both the PI and
LPAA (LPA + PI) strategies separately. As shown in Ta-
ble 4, the PI strategy significantly enhanced the transfer-
ability of existing state-of-the-art methods, with an overall
improvement of approximately 7.75%. This indicates that
the proposed PI strategy is not only compatible with LPA
but also applicable to a broader range of methods (further
results and discussion on the PI strategy are provided in
Appendix C.3). When combined with LPA, the transfer-
ability was further improved in most cases, with an average
increase of about 3.2%. It is worth noting that we did not
fine-tune the hyperparameters of LPAA for each method.
Even so, except for VMI-FGSM with ViT-B and PiT-B as
target models, all other methods showed significant per-
formance gains when integrated with LPAA. This further
20645
Noise GMIPI LPAPI CNNs ViTs ATMs
64.6 50.1 53.3
✓ 64.5 49.2 52.9
✓ 82.2 66.4 73.4
✓ 82.6 68.6 74.8
✓ ✓ 78.2 63.9 69.0
✓ ✓ 87.2 72.7 79.7
Table 5. The average attack success rates (%) of LPAA using dif-
ferent initialization strategies. Noise denotes initialization using
random noise. GMIPI is defined as initializing perturbations with
Eq. (7), and LPAPI as initializing with the LPA strategy. The nota-
tion GMIPI + LPAPI indicates initialization based on Eq. (8).
demonstrates the effectiveness of LPAA’s sampling mecha-
nism, which accounts for both the direction and magnitude
of perturbations.
4.5. Ablation Study
In this subsection, we examined how different parameters
and initialization strategies affected LPAA. Adversarial ex-
amples were generated on RN-50, and their average attack
success rates were evaluated against other CNNs, ViTs, and
ATMs. Additionally, ablation studies on the number of sub-
spaces N, the upper bound factor of the projection range
η, and the number of iterations of LPAPI are presented in
Appendix D.
4.5.1. Initialization Strategies.
To explore the impact of initialization perturbations on
attack performance, we introduced multiple initialization
strategies into the LPAA method, with the corresponding
results shown in Table 5. The experiments demonstrated
that different initialization methods significantly influenced
the transferability of LPAA, indicating that LPAA exhibits
sensitivity to perturbation directions. Specifically, initial-
izing with random noise alone failed to introduce new in-
formation, resulting in transfer attack performance that was
even slightly lower than that without initialization. More-
over, when random noise was combined with LPAPI for ini-
tialization, it undermined the improvement in transferability
brought by LPAPI initialization. In contrast, GMIPI demon-
strated a degree of foresight, and initializing with GMIPI
could moderately improve the transferability of LPAA.
However, due to the differences in foresight strategies be-
tween GMIPI and our method, the overall performance gain
remained limited. Notably, when we integrated GMIPI with
LPAPI, the transferability of adversarial examples was en-
hanced, achieving the best attack performance.
4.5.2. Enhancement Coefficient β and Masking Ratio p.
Masking ratio p controls the degree to which the mask is
applied, and thereby indirectly controls the size of the aug-
mented subspace. The enhancement coefficient β governs
                 
 
 
 
 


0 DVNLQJ5 DWLRp










$ XJP HQWDWLRQ& RHIILFLHQW
  
       
     
      
 
    
  
               

    
       
        
  
  
           
        
 
   
   

          
   
 

           
   
       
    
           
      

    
     
   
 
        
 
  
    
     
  
       

   
    
           
   
Figure 4. The average attack success rates (%) of LPAA on CNNs
with different masking ratios and augmentation coefficients. More
results on ViTs are shown in our Appendix D.1.
the range that each subspace can explore. Figure 4 re-
ports the combined effect of p and β on the average at-
tack success rate across CNNs. From the figure, we ob-
served that, when the augmented subspace was relatively
small (roughly p = 0.75 to p = 0.97), LPAA achieved
a high attack success rate by appropriately limiting the sub-
space exploration range. However, when p became too large
(e.g., p = 0.99), the constructed subspace was excessively
small, in other words, the iterative perturbation information
became too sparse, preventing effective exploitation of the
surrogate model’s information and consequently reducing
transferability. Considering the transferability on ViT mod-
els, we ultimately chose p = 0.95 and β = 35.
```

<!-- pdf-extraction:end -->
