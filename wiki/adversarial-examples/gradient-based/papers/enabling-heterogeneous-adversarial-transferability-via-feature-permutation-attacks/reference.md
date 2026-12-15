---
type: Gradient-based
title: Reference
description: 39 条参考文献，覆盖被攻击的 CNN/ViT/MLP 架构、8 个基线攻击与 ViT 迁移攻击；第 4、5 条是同一篇 MI-FGSM 的重复条目。
status: draft
coverage: partial
tags:
- paper
generated:
  by: workbuddy/agent
  at: '2026-12-12T13:35:52+00:00'
paper_title: Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks
section: reference
resource: paper.pdf#page=10
sources:
- id: pdf
  resource: paper.pdf#page=10
  title: 原始 PDF
related:
- conclusion.md
---

# Reference

[查看原始 PDF](paper.pdf#page=10)

<!-- pdf-extraction:start -->

## 原文

```text
References
1. Bao, H., Dong, L., Piao, S., Wei, F.: Beit: Bert pre-training of image transformers. arXiv
preprint arXiv:2106.08254 (2021)
2. Bertoin, D., Rachelson, E.: Local feature swapping for generalization in reinforcement
learning. arXiv preprint arXiv:2204.06355 (2022)
3. Chen, S., He, Z., Sun, C., Yang, J., Huang, X.: Universal adversarial attack on attention
andtheresultingdatasetdamagenet.IEEETransactionsonPatternAnalysisandMachine
Intelligence 44(4), 2188–2197 (2020)
4. Dong, Y., Liao, F., Pang, T., Su, H., Zhu, J., Hu, X., Li, J.: Boosting adversarial attacks
with momentum. In: Proceedings of the IEEE conference on computer vision and pattern
recognition. pp. 9185–9193 (2018)
5. Dong, Y., Liao, F., Pang, T., Su, H., Zhu, J., Hu, X., Li, J.: Boosting adversarial attacks
with momentum. In: CVPR (2018)
6. Dong, Y., Pang, T., Su, H., Zhu, J.: Evading defenses to transferable adversarial exam-
ples by translation-invariant attacks. In: Proceedings of the IEEE/CVF Conference on
Computer Vision and Pattern Recognition. pp. 4312–4321 (2019)
Transferring Adversarial Attacks Across Heterogeneous Architectures using FPA 11
7. Dosovitskiy, A., Beyer, L., Kolesnikov, A., Weissenborn, D., Zhai, X., Unterthiner, T.,
Dehghani, M., Minderer, M., Heigold, G., Gelly, S., Uszkoreit, J., Houlsby, N.: An im-
age is worth 16x16 words: Transformers for image recognition at scale. In: International
Conference on Learning Representations (2021)
8. Gubri, M., Cordy, M., Papadakis, M., Traon, Y.L., Sen, K.: Lgv: Boosting adversarial
example transferability from large geometric vicinity. In: Computer Vision–ECCV 2022:
17th European Conference, Tel Aviv, Israel, October 23–27, 2022, Proceedings, Part IV.
pp. 603–618. Springer (2022)
9. Guo, Y., Li, Q., Chen, H.: Backpropagating linearly improves transferability of adversarial
examples. In: NeurIPS (2020)
10. He, K., Zhang, X., Ren, S., Sun, J.: Deep residual learning for image recognition. In:
Proceedings of the IEEE conference on computer vision and pattern recognition. pp. 770–
778 (2016)
11. Huang, G., Liu, Z., Van Der Maaten, L., Weinberger, K.Q.: Densely connected convolu-
tional networks. In: Proceedings of the IEEE conference on computer vision and pattern
recognition. pp. 4700–4708 (2017)
12. Inkawhich, N., Wen, W., Li, H.H., Chen, Y.: Feature space perturbations yield more trans-
ferable adversarial examples. In: Proceedings of the IEEE/CVF Conference on Computer
Vision and Pattern Recognition. pp. 7066–7074 (2019)
13. Li, P., Li, D., Li, W., Gong, S., Fu, Y., Hospedales, T.M.: A simple feature augmentation
for domain generalization. In: Proceedings of the IEEE/CVF international conference on
computer vision. pp. 8886–8895 (2021)
14. Lin, J., Song, C., He, K., Wang, L., Hopcroft, J.E.: Nesterov accelerated gradient and
scale invariance for adversarial attacks. In: International Conference on Learning Repre-
sentations (2020)
15. Liu, C., Zoph, B., Neumann, M., Shlens, J., Hua, W., Li, L.J., Fei-Fei, L., Yuille, A.,
Huang, J., Murphy, K.: Progressive neural architecture search. In: ECCV (2018)
16. Liu, H., Dai, Z., So, D., Le, Q.V.: Pay attention to mlps. Advances in neural information
processing systems 34, 9204–9215 (2021)
17. Liu, Z., Lin, Y., Cao, Y., Hu, H., Wei, Y., Zhang, Z., Lin, S., Guo, B.: Swin transformer:
Hierarchical vision transformer using shifted windows. In: Proceedings of the IEEE/CVF
international conference on computer vision. pp. 10012–10022 (2021)
18. Ma, W., Li, Y., Jia, X., Xu, W.: Transferable adversarial attack for both vision trans-
formers and convolutional networks via momentum integrated gradients. In: Proceedings
of the IEEE/CVF International Conference on Computer Vision. pp. 4630–4639 (2023)
19. Naseer, M., Ranasinghe, K., Khan, S., Khan, F.S., Porikli, F.: On improving adversarial
transferability of vision transformers. arXiv preprint arXiv:2106.04169 (2021)
20. Qin, Z., Fan, Y., Liu, Y., Shen, L., Zhang, Y., Wang, J., Wu, B.: Boosting the transferabil-
ity of adversarial attacks with reverse adversarial perturbation. In: Advances in Neural
Information Processing Systems (2022)
21. Sandler, M., Howard, A., Zhu, M., Zhmoginov, A., Chen, L.C.: Mobilenetv2: Inverted
residuals and linear bottlenecks. In: CVPR (2018)
22. Simonyan, K., Zisserman, A.: Very deep convolutional networks for large-scale image
recognition. In: ICLR (2015)
23. Szegedy, C., Vanhoucke, V., Ioffe, S., Shlens, J., Wojna, Z.: Rethinking the inception
architecture for computer vision. In: CVPR (2016)
24. Szegedy, C., Zaremba, W., Sutskever, I., Bruna, J., Erhan, D., Goodfellow, I., Fergus, R.:
Intriguing properties of neural networks. International Conference on Learning Represen-
tations (2014)
25. Tolstikhin, I.O., Houlsby, N., Kolesnikov, A., Beyer, L., Zhai, X., Unterthiner, T., Yung,
J., Steiner, A., Keysers, D., Uszkoreit, J., et al.: Mlp-mixer: An all-mlp architecture for
vision. Advances in Neural Information Processing Systems 34, 24261–24272 (2021)
12 T. Wu and T. Luo
26. Touvron, H., Bojanowski, P., Caron, M., Cord, M., El-Nouby, A., Grave, E., Izacard, G.,
Joulin, A., Synnaeve, G., Verbeek, J., et al.: Resmlp: Feedforward networks for image
classification with data-efficient training. IEEE Transactions on Pattern Analysis and
Machine Intelligence 45(4), 5314–5321 (2022)
27. Touvron, H., Cord, M., Douze, M., Massa, F., Sablayrolles, A., Jégou, H.: Training data-
efficient image transformers & distillation through attention. In: International conference
on machine learning. pp. 10347–10357. PMLR (2021)
28. Wang, X., He, X., Wang, J., He, K.: Admix: Enhancing the transferability of adversarial
attacks. arXiv preprint arXiv:2102.00436 (2021)
29. Wang, Y., Wang, J., Yin, Z., Gong, R., Wang, J., Liu, A., Liu, X.: Generating transfer-
able adversarial examples against vision transformers. In: Proceedings of the 30th ACM
International Conference on Multimedia. pp. 5181–5190 (2022)
30. Wei, Z., Chen, J., Goldblum, M., Wu, Z., Goldstein, T., Jiang, Y.G.: Towards transferable
adversarial attacks on vision transformers. In: Proceedings of the AAAI Conference on
Artificial Intelligence. vol. 36, pp. 2668–2676 (2022)
31. Wu, D., Wang, Y., Xia, S.T., Bailey, J., Ma, X.: Skip connections matter: On the trans-
ferability of adversarial examples generated with resnets. In: International Conference on
Learning Representations (2019)
32. Wu, T., Luo, T., Wunsch, D.C.: Black-box attack using adversarial examples: A new
method of improving transferability. World Scientific Annual Review of Artificial Intelli-
gence 01, 2250005 (2023)
33. Wu, T., Luo, T., Wunsch, D.C.: GNP attack: Transferable adversarial examples via gra-
dient norm penalty. In: IEEE International Conference on Image Processing (ICIP). pp.
3110–3114 (2023)
34. Wu, T., Luo, T., Wunsch II, D.C.: LRS: Enhancing adversarial transferability through
lipschitz regularized surrogate. In: Proceedings of the AAAI Conference on Artificial In-
telligence (AAAI). vol. 38, pp. 6135–6143 (2024)
35. Wu, W., Su, Y., Chen, X., Zhao, S., King, I., Lyu, M.R., Tai, Y.W.: Boosting the transfer-
ability of adversarial samples via attention. In: Proceedings of the IEEE/CVF Conference
on Computer Vision and Pattern Recognition. pp. 1161–1170 (2020)
36. Xie, C., Zhang, Z., Zhou, Y., Bai, S., Wang, J., Ren, Z., Yuille, A.L.: Improving trans-
ferability of adversarial examples with input diversity. In: Proceedings of the IEEE/CVF
Conference on Computer Vision and Pattern Recognition. pp. 2730–2739 (2019)
37. Zagoruyko, S., Komodakis, N.: Wide residual networks. In: BMVC (2016)
38. Zhang,J.,Huang,Y.,Wu,W.,Lyu,M.R.:Transferableadversarialattacksonvisiontrans-
formers with token gradient regularization. In: Proceedings of the IEEE/CVF Conference
on Computer Vision and Pattern Recognition. pp. 16415–16424 (2023)
39. Zhou, H., Tan, Y.a., Wang, Y., Lyu, H., Wu, S., Li, Y.: Improving the transferability of
adversarial examples with restructure embedded patches. arXiv:2204.12680 (2022)
```

<!-- pdf-extraction:end -->
