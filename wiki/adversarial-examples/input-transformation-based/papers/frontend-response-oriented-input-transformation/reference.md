---
type: Input transformation-based
title: Reference
description: Reference 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-06T06:08:12+00:00'
paper_title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
section: reference
resource: paper.pdf#page=16
sources:
- id: pdf
  resource: paper.pdf#page=16
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2511.17688v2
  title: Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks
related:
- conclusion.md
- appendix.md
---

# Reference

[查看原始 PDF](paper.pdf#page=16)

<!-- pdf-extraction:start -->

## 原文

```text
References
[1] Nicholas Carlini and David A. Wagner. Towards
evaluating the robustness of neural networks. 2017
IEEE Symposium on Security and Privacy (SP),
pages 39–57, 2016. 1
16
CNNs models avg ViTs models avg
0 10 20 30 40 50 60
96
97
98
Min distance between pointsCNNs avg attack success (%)
78
80
82
ViTs avg attack success (%)
(a) Min distance between
points
102030405060708090
96
97
98
Min Distance to Image EdgesCNNs avg attack success (%)
78
80
82
Vits avg attack success (%)
(b) Min distance to image
edges
0 0.4 0.8 1.2 1.6 2.0
96
97
98
Uniform range-to-center ratioCNNs avg attack success (%)
80
81
82
Vits avg attack success (%)
(c) Uniform range-to-
center ratio
1 2 3 4 5
95
96
97
98
Num segmentation pointsCNNs avg attack success (%)
82
83
84
85
Vits avg attack success (%)
(d) Num segmentation
points
Figure 5: Average attack success rates (%) on six CNNs and five ViTs models under different parameter
configurations, using ResNet-18 as the white-box model and setting the number scale to 30.
CNNs models avg ViTs models avg
0.5 1 1.5 2 2.5 3 3.5
94
95
96
Focal length
CNNs avg attack success (%)
68
70
72
74
ViTs avg attack success (%)
(a) Focal length
5 10 15 20 25 30 35
91
92
93
94
95
96
Max angle
CNNs avg attack success (%)
64
66
68
70
72
74
ViTs avg attack success (%)
(b) Max angle
5 10 15 20 25 30
94
95
96
97
98
Max angle
CNNs avg attack success (%)
72
74
76
78
80
82
84
ViTs avg attack success (%)
(c) Max angle in the combined set-
ting
Figure 6: Average attack success rates (%) on CNN and ViT models under different focal length and max
angle configurations. The combined setting evaluates Amax after integrating the Projection Operator with
the Local Scaling Operator.
[2] Jianqi Chen, Hao Chen, Keyan Chen, Yilan Zhang,
Zhengxia Zou, and Zhenwei Shi. Diffusion mod-
els for imperceptible and transferable adversarial at-
tack. IEEE Transactions on Pattern Analysis and
Machine Intelligence, 47(2):961–977, 2025. 2
[3] Zhaoyu Chen, Haijing Guo, Kaixun Jiang, Jiyuan
Fu, Xinyu Zhou, Dingkang Yang, Hao Tang, Bo Li,
and Wenqiang Zhang. Boosting adversarial trans-
ferability with spatial adversarial alignment. arXiv
preprint arXiv:2501.01015, 2025. 4
[4] Zhengsu Chen, Lingxi Xie, Jianwei Niu, Xuefeng Liu,
Longhui Wei, and Qi Tian. Visformer: The vision-
friendly transformer. 2021 IEEE/CVF International
Conference on Computer Vision (ICCV), pages 569–
578, 2021. 12
[5] Jeremy M. Cohen, Elan Rosenfeld, and J. Zico
Kolter. Certified adversarial robustness via random-
ized smoothing. ArXiv, abs/1902.02918, 2019. 4
[6] Xiaoyi Dong, Jianmin Bao, Dongdong Chen, Weim-
ing Zhang, Nenghai Yu, Lu Yuan, Dong Chen, and
Baining Guo. Cswin transformer: A general vision
transformer backbone with cross-shaped windows. In
Proceedings of the IEEE/CVF Conference on Com-
17
puter Vision and Pattern Recognition, pages 12124–
12134, 2022. 7
[7] Yinpeng Dong, Fangzhou Liao, Tianyu Pang, Xi-
aolin Hu, and Jun Zhu. Discovering adversarial ex-
amples with momentum. ArXiv, abs/1710.06081,
2017. 1, 3, 5
[8] Yinpeng Dong, Tianyu Pang, Hang Su, and Jun
Zhu. Evading defenses to transferable adver-
sarial examples by translation-invariant attacks.
2019 IEEE/CVF Conference on Computer Vision
and Pattern Recognition (CVPR), pages 4307–4316,
2019. 3, 4
[9] Alexey Dosovitskiy, Lucas Beyer, Alexander
Kolesnikov, Dirk Weissenborn, Xiaohua Zhai,
Thomas Unterthiner, Mostafa Dehghani, Matthias
Minderer, Georg Heigold, Sylvain Gelly, Jakob
Uszkoreit, and Neil Houlsby. An image is worth
16x16 words: Transformers for image recognition at
scale. ArXiv, abs/2010.11929, 2020. 12
[10] Alexey Dosovitskiy, Lucas Beyer, Alexander
Kolesnikov, Dirk Weissenborn, Xiaohua Zhai,
Thomas Unterthiner, Mostafa Dehghani, Matthias
Minderer, Georg Heigold, Sylvain Gelly, Jakob
Uszkoreit, and Neil Houlsby. An image is worth
16x16 words: Transformers for image recognition
at scale. In International Conference on Learning
Representations, 2021. 6
[11] Ian J. Goodfellow, Jonathon Shlens, and Christian
Szegedy. Explaining and harnessing adversarial ex-
amples. CoRR, abs/1412.6572, 2014. 1, 3
[12] Yu Guo, Weiquan Liu, Qingshan Xu, Shijun Zheng,
Shujun Huang, Yu Zang, Siqi Shen, Chenglu Wen,
and Cheng Wang. Boosting adversarial transfer-
ability through augmentation in hypothesis space.
In 2025 IEEE/CVF Conference on Computer Vi-
sion and Pattern Recognition (CVPR), pages 19175–
19185, 2025. 2, 3, 4
[13] Kaiming He, X. Zhang, Shaoqing Ren, and Jian Sun.
Deep residual learning for image recognition. 2016
IEEE Conference on Computer Vision and Pattern
Recognition (CVPR), pages 770–778, 2015. 12
[14] Byeongho Heo, Sangdoo Yun, Dongyoon Han,
Sanghyuk Chun, Junsuk Choe, and Seong Joon Oh.
Rethinking spatial dimensions of vision transform-
ers. 2021 IEEE/CVF International Conference on
Computer Vision (ICCV), pages 11916–11925, 2021.
12
[15] Jiaxin Hu, Jie Lin, Xiangyuan Yang, Hanlin Zhang,
and Peng Zhao. Enhancing adversarial transferabil-
ity via transformation inference. Neural Networks,
192:107896, 2025. 4
[16] Gao Huang, Zhuang Liu, and Kilian Q. Weinberger.
Densely connected convolutional networks. 2017
IEEE Conference on Computer Vision and Pattern
Recognition (CVPR), pages 2261–2269, 2016. 12
[17] Qian Huang, Isay Katsman, Horace He, Zeqi Gu,
Serge J. Belongie, and Ser-Nam Lim. Enhancing ad-
versarial example transferability with an intermedi-
ate level attack. arXiv preprint arXiv:1907.10823,
2019. 3
[18] Alex Krizhevsky, Ilya Sutskever, and Geoffrey E.
Hinton. Imagenet classification with deep convo-
lutional neural networks. Communications of the
ACM, 60:84 – 90, 2012. 1
[19] Alexey Kurakin, Ian J. Goodfellow, and Samy Ben-
gio. Adversarial examples in the physical world.
ArXiv, abs/1607.02533, 2016. 1, 3
[20] Zhankai Li, Weiping Wang, Jie Li, Kai Chen, and
Shigeng Zhang. Foolmix: Strengthen the transfer-
ability of adversarial examples by dual-blending and
direction update strategy. IEEE Transactions on
Information Forensics and Security, 19:5286–5300,
2024. 2
[21] Fangzhou Liao, Ming Liang, Yinpeng Dong, Tianyu
Pang, Jun Zhu, and Xiaolin Hu. Defense against
adversarial attacks using high-level representation
guided denoiser. 2018 IEEE/CVF Conference on
Computer Vision and Pattern Recognition, pages
1778–1787, 2017. 4, 12
[22] Jiadong Lin, Chuanbiao Song, Kun He, Liwei Wang,
and John E. Hopcroft. Nesterov accelerated gradient
and scale invariance for adversarial attacks. arXiv:
Learning, 2019. 3
[23] Qinliang Lin, Cheng Luo, Zenghao Niu, Xilin He,
Weicheng Xie, Yuanbo Hou, Linlin Shen, and Siyang
Song. Boosting adversarial transferability across
model genus by deformation-constrained warping. In
AAAI Conference on Artificial Intelligence, 2024. 2,
3, 4
[24] Hangyu Liu, Bo Peng, Can Cui, Pengxiang Ding,
and Donglin Wang. Enhancing adversarial transfer-
ability via component-wise transformation. 2025. 3,
4
18
[25] Jiani Liu, Zhiyuan Wang, Zeliang Zhang, Chao
Huang, Susan Liang, Yunlong Tang, and Chenliang
Xu. Harnessing the computation redundancy in vits
to boost adversarial transferability. 2025. 2
[26] Renpu Liu, Hao Wu, Jiawei Zhang, Xin Cheng,
Xiangyang Luo, Bin Ma, and Jinwei Wang.
Pixel2Feature attack (P2FA): Rethinking the per-
turbed space to enhance adversarial transferability.
In Aarti Singh, Maryam Fazel, Daniel Hsu, Simon
Lacoste-Julien, Felix Berkenkamp, Tegan Maharaj,
Kiri Wagstaff, and Jerry Zhu, editors, Proceedings
of the 42nd International Conference on Machine
Learning, volume 267 of Proceedings of Machine
Learning Research, pages 39853–39870. PMLR, 13–
19 Jul 2025. 2
[27] Yanpei Liu, Xinyun Chen, Chang Liu, and Dawn Xi-
aodong Song. Delving into transferable adver-
sarial examples and black-box attacks. ArXiv,
abs/1611.02770, 2016. 1, 3, 5
[28] Ze Liu, Yutong Lin, Yue Cao, Han Hu, Yixuan Wei,
Zheng Zhang, Stephen Lin, and Baining Guo. Swin
transformer: Hierarchical vision transformer using
shifted windows. In Proceedings of the IEEE/CVF
International Conference on Computer Vision, pages
10012–10022, 2021. 7
[29] Ze Liu, Yutong Lin, Yue Cao, Han Hu, Yixuan
Wei, Zheng Zhang, Stephen Lin, and Baining Guo.
Swin transformer: Hierarchical vision transformer
using shifted windows. 2021 IEEE/CVF Inter-
national Conference on Computer Vision (ICCV),
pages 9992–10002, 2021. 12
[30] Xingjun Ma, Yuhao Niu, Lin Gu, Yisen Wang, Yi-
tian Zhao, James Bailey, and Feng Lu. Understand-
ing adversarial attacks on deep learning based med-
ical image analysis systems. ArXiv, abs/1907.10456,
2019. 1
[31] Aleksander Madry, Aleksandar Makelov, Ludwig
Schmidt, Dimitris Tsipras, and Adrian Vladu. To-
wards deep learning models resistant to adversarial
attacks. ArXiv, abs/1706.06083, 2017. 1, 4, 12
[32] Muzammal Naseer, Salman Hameed Khan, Mu-
nawar Hayat, Fahad Shahbaz Khan, and Fatih Mu-
rat Porikli. A self-supervised approach for adver-
sarial robustness. 2020 IEEE/CVF Conference on
Computer Vision and Pattern Recognition (CVPR),
pages 259–268, 2020. 4, 12
[33] Weili Nie, Brandon Guo, Yujia Huang, Chaowei
Xiao, Arash Vahdat, and Anima Anandkumar. Dif-
fusion models for adversarial purification. In Pro-
ceedings of the 39th International Conference on
Machine Learning, volume 162 of Proceedings of
Machine Learning Research, pages 16805–16827.
PMLR, 2022. 4, 12
[34] Nicolas Papernot, Patrick Mcdaniel, Ian J. Goodfel-
low, Somesh Jha, Z. Berkay Celik, and Ananthram
Swami. Practical black-box attacks against machine
learning. Proceedings of the 2017 ACM on Asia Con-
ference on Computer and Communications Security,
2016. 2
[35] Nicolas Papernot, Patrick Mcdaniel, Somesh Jha,
Matt Fredrikson, Z. Berkay Celik, and Ananthram
Swami. The limitations of deep learning in adversar-
ial settings. 2016 IEEE European Symposium on Se-
curity and Privacy (EuroS&P), pages 372–387, 2015.
1
[36] Maithra Raghu, Thomas Unterthiner, Simon Korn-
blith, Chiyuan Zhang, and Alexey Dosovitskiy. Do
vision transformers see like convolutional neural net-
works? In Advances in Neural Information Process-
ing Systems, volume 34, pages 12116–12128, 2021.
6
[37] Joseph Redmon, Santosh Kumar Divvala, Ross B.
Girshick, and Ali Farhadi. You only look once: Uni-
fied, real-time object detection. 2016 IEEE Confer-
ence on Computer Vision and Pattern Recognition
(CVPR), pages 779–788, 2015. 1
[38] Mahmood Sharif, Sruti Bhagavatula, Lujo Bauer,
and Michael K. Reiter. Accessorize to a crime: Real
and stealthy attacks on state-of-the-art face recog-
nition. Proceedings of the 2016 ACM SIGSAC Con-
ference on Computer and Communications Security,
2016. 1
[39] Evan Shelhamer, Jonathan Long, and Trevor Dar-
rell. Fully convolutional networks for semantic seg-
mentation. 2015 IEEE Conference on Computer Vi-
sion and Pattern Recognition (CVPR), pages 3431–
3440, 2014. 1
[40] Christian Szegedy, Sergey Ioffe, Vincent Vanhoucke,
and Alexander A. Alemi. Inception-v4, inception-
resnet and the impact of residual connections on
learning. ArXiv, abs/1602.07261, 2016. 12
[41] Christian Szegedy, Vincent Vanhoucke, Sergey Ioffe,
Jonathon Shlens, and Zbigniew Wojna. Rethinking
the inception architecture for computer vision. 2016
IEEE Conference on Computer Vision and Pattern
Recognition (CVPR), pages 2818–2826, 2015. 12
19
[42] Christian Szegedy, Wojciech Zaremba, Ilya
Sutskever, Joan Bruna, D. Erhan, Ian J. Goodfellow,
and Rob Fergus. Intriguing properties of neural
networks. CoRR, abs/1312.6199, 2013. 3
[43] Bowen Tang, Zheng Wang, Yi Bin, Qi Dou, Yang
Yang, and Heng Tao Shen. Ensemble diversity facil-
itates adversarial transferability. In 2024 IEEE/CVF
Conference on Computer Vision and Pattern Recog-
nition (CVPR), pages 24377–24386, 2024. 2
[44] Hugo Touvron, Matthieu Cord, Alexandre Sablay-
rolles, Gabriel Synnaeve, and Herv’e J’egou.
Going deeper with image transformers. 2021
IEEE/CVF International Conference on Computer
Vision (ICCV), pages 32–42, 2021. 12
[45] Florian Tram`er, Alexey Kurakin, Nicolas Papernot,
Dan Boneh, and Patrick Mcdaniel. Ensemble ad-
versarial training: Attacks and defenses. ArXiv,
abs/1705.07204, 2017. 4, 12
[46] Qing Wan, Shilong Deng, and Xun Wang. Improving
the transferability of adversarial attacks by an input
transpose. arXiv preprint arXiv:2503.00932, 2025. 4
[47] Dantong Wang, Li Yao, Yuansheng Zhou, Xianglong
Zhang, and Yun Wu. Improving the transferability of
adversarial examples by feature augmentation. IEEE
Transactions on Information Forensics and Security,
2025. 4
[48] Kunyu Wang, Xu He, Wenxuan Wang, and Xiaosen
Wang. Boosting adversarial transferability by block
shuffle and rotation. 2024 IEEE/CVF Conference on
Computer Vision and Pattern Recognition (CVPR),
pages 24336–24346, 2023. 2, 3, 4
[49] Xiaosen Wang, Zhijin Ge, Bohan Liu, Zheng Fang,
Fengfan Zhou, Ruixuan Zhang, Shaokang Wang, and
Yuyang Luo. Devling into adversarial transferabil-
ity on image classification: Review, benchmark, and
evaluation. arXiv preprint arXiv:2602.23117, 2026.
2
[50] Xiaosen Wang, Xu He, Jingdong Wang, and Kun
He. Admix: Enhancing the transferability of adver-
sarial attacks. 2021 IEEE/CVF International Con-
ference on Computer Vision (ICCV), pages 16138–
16147, 2021. 3
[51] Xiaosen Wang, Zeyuan Yin, Zeliang Zhang,
Kunyu Wang, Zhijin Ge, and Yuyang Luo.
Transferattack https://github.com/trustworthy-ai-
group/transferattack, 2023. GitHub repository. 2
[52] Xiaosen Wang, Zeliang Zhang, and Jianping Zhang.
Structure invariant transformation for better ad-
versarial transferability. 2023 IEEE/CVF Inter-
national Conference on Computer Vision (ICCV),
pages 4584–4596, 2023. 3, 4
[53] Yixiang Wang, Jiqiang Liu, Xiaolin Chang, Jianhua
Wang, and Ricardo J. Rodr’iguez. Di-aa: An in-
terpretable white-box attack for fooling deep neural
networks. ArXiv, abs/2110.07305, 2021. 1
[54] Zhibo Wang, Hengchang Guo, Zhifei Zhang, Wenxin
Liu, Zhan Qin, and Kui Ren. Feature importance-
aware transferable adversarial attacks. In Proceed-
ings of the IEEE/CVF International Conference on
Computer Vision, pages 7639–7648, 2021. 3
[55] Eric Wong, Leslie Rice, and J. Zico Kolter. Fast
is better than free: Revisiting adversarial training.
ArXiv, abs/2001.03994, 2020. 4
[56] Cihang Xie, Zhishuai Zhang, Jianyu Wang, Yuyin
Zhou, Zhou Ren, and Alan Loddon Yuille. Im-
proving transferability of adversarial examples with
input diversity. 2019 IEEE/CVF Conference on
Computer Vision and Pattern Recognition (CVPR),
pages 2725–2734, 2018. 3, 4
[57] Weilin Xu, David Evans, and Yanjun Qi. Feature
squeezing: Detecting adversarial examples in deep
neural networks. ArXiv, abs/1704.01155, 2017. 4
[58] Jinghan Yang, Adith Boloor, Ayan Chakrabarti,
Xuan Zhang, and Yevgeniy Vorobeychik. Finding
physical adversarial examples for autonomous driv-
ing with fast and differentiable image compositing.
2020. 1
[59] Zheng Yuan, J. Zhang, and S. Shan. Adaptive im-
age transformations for transfer-based adversarial
attack. ArXiv, abs/2111.13844, 2021. 3
[60] Yayin Zheng, Chen Wan, Zihong Guo, Hailing
Kuang, and Xiaohai Lu. Boosting adversar-
ial transferability via high-frequency augmentation
and hierarchical-gradient fusion. arXiv preprint
arXiv:2505.21181, 2025. 4
[61] Zihan Zhou, Li Li, Yanli Ren, Chuan Qin, and
Guorui Feng. Leveraging spatial invariance to boost
adversarial transferability. In Proceedings of the
IEEE/CVF International Conference on Computer
Vision, pages 1423–1432, 2025. 3
[62] Rongyi Zhu, Zeliang Zhang, Susan Liang, Zhuo Liu,
and Chenliang Xu. Learning to transform dynam-
ically for better adversarial transferability. 2024
20
IEEE/CVF Conference on Computer Vision and
Pattern Recognition (CVPR), pages 24273–24283,
2024. 3, 4
[63] Junhua Zou, Zhisong Pan, Junyang Qiu, Xin Liu,
Ting Rui, and Wei Li. Improving the transfer-
ability of adversarial examples with resized-diverse-
inputs, diversity-ensemble and region fitting. In Eu-
ropean Conference on Computer Vision, pages 563–
579. Springer, 2020. 4
```

<!-- pdf-extraction:end -->
