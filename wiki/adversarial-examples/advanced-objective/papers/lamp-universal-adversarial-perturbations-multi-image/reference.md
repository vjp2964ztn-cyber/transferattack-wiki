---
type: Advanced objective
title: Reference
description: Reference 的 PDF 定位与阅读记录。
status: draft
coverage: partial
tags:
- paper
paper_title: 'LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained
  Models'
section: reference
resource: paper.pdf#page=10
sources:
- id: pdf
  resource: paper.pdf#page=10
  title: 原始 PDF
- id: original
  resource: https://arxiv.org/abs/2601.21220
  title: 'LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained Models'
related:
- conclusion.md
- appendix.md
---

# Reference

[查看原始 PDF](paper.pdf#page=10)

<!-- pdf-extraction:start -->

## 原文

```text
References
Achiam, J.; Adler, S.; Agarwal, S.; Ahmad, L.; Akkaya, I.;
Aleman, F. L.; and Almeida. 2023. Gpt-4 technical report.
arXiv preprint arXiv:2303.08774.
Agrawal, A.; Batra, D.; Parikh, D.; and Kembhavi, A. 2018.
Don’t just assume; look and answer: Overcoming priors for
visual question answering. In Proceedings of the IEEE con-
ference on computer vision and pattern recognition, 4971–
4980.
Antol, S.; Agrawal, M.; Batra, D.; Zitnick, C. L.; and Parikh,
D. 2015. Vqa: Visual question answering. In Proceedings
of the IEEE international conference on computer vision,
2425–2433.
Bai, J.; Bai, S.; Yang, S.; Wang, S.; Tan, S.; Wang, P.;
Lin, J.; Zhou, C.; and Zhou, J. 2023. Qwen-vl: A frontier
large vision-language model with versatile abilities. arXiv
preprint arXiv:2308.12966.
Berinde, V.; and Pacurar, M. 2013. The role of the Pompeiu-
Hausdorff metric in fixed point theory. Creative Mathemat-
ics and Informatics, 22(2): 143–150.
Broomfield, J.; Ingebretsen, G.; Iranmanesh, R.; Pieri, S.;
Kosak-Hine, E.; Gibbs, T.; Rabbany, R.; and Pelrine, K.
2024. Decompose, Recompose, and Conquer: Multi-modal
LLMs are Vulnerable to Compositional Adversarial Attacks
in Multi-Image Queries. In Workshop on Responsibly Build-
ing the Next Generation of Multimodal Foundational Mod-
Target Model Method Benchmark Datasets
Mantis Eval ↑ NLVR2 ↑ BLINK ↑ Q-Bench ↑ MVBench ↑
Mantis-CLIP
CPGC-UAP [Fang et al. 2025] 51.66 19.33 56.44 39.33 54.35
UAP-VLP [Zhang, Huang, and Bai 2024] 54.68 24.75 61.77 43.66 59.66
Doubly-UAP 56.87 30.55 63.74 44.76 61.63
Jailbreak-MLLM 54.68 24.75 61.77 43.66 59.66
Llm adv 59.55 30.66 64.68 52.79 61.79
Llm adv + Ldec adv 63.68 36.55 69.68 56.55 66.44
Llm adv + Ldec adv + Lh adv 68.66 44.35 74.34 62.12 70.68
Llm adv + Ldec adv + Lh adv + Lctg adv 71.88 50.47 80.86 68.64 75.55
Zero-shot Cross-Model Evaluation
Mantis-SIGLIP
CPGC-UAP [Fang et al. 2025] 52.13 19.88 57.77 38.77 55.68
UAP-VLP [Zhang, Huang, and Bai 2024] 55.55 25.44 60.44 42.55 59.68
Doubly-UAP 56.74 31.43 62.34 43.64 63.63
Jailbreak-MLLM 53.68 22.53 60.43 42.64 57.67
Llm adv 58.79 30.80 65.09 52.90 60.10
Llm adv + Ldec adv 62.18 36.79 70.02 56.44 66.79
Llm adv + Ldec adv + Lh adv 66.79 42.26 76.55 63.79 71.66
Llm adv + Ldec adv + Lh adv + Lctg adv 71.68 50.77 80.66 68.33 76.79
Mantis-Idefics2
CPGC-UAP [Fang et al. 2025] 51.79 20.77 57.79 31.33 54.32
UAP-VLP [Zhang, Huang, and Bai 2024] 54.22 23.11 60.24 34.66 60.24
Doubly-UAP 52.74 29.43 60.42 40.43 61.63
Jailbreak-MLLM 40.81 19.53 50.43 40.41 42.71
Llm adv 57.79 29.44 66.84 51.14 61.10
Llm adv + Ldec adv 61.79 39.66 74.44 57.48 67.55
Llm adv + Ldec adv + Lh adv 66.66 43.13 78.77 62.11 71.09
Llm adv + Ldec adv + Lh adv + Lctg adv 72.08 51.55 82.77 68.78 73.68
VILA-1.5
CPGC-UAP [Fang et al. 2025] 52.68 29.68 66.65 60.09 56.24
UAP-VLP [Zhang, Huang, and Bai 2024] 54.79 33.22 65.44 65.33 57.79
Doubly-UAP 50.74 28.36 59.23 41.35 60.33
Jailbreak-MLLM 36.15 21.33 45.43 38.43 40.13
Llm adv 58.75 38.46 66.66 67.90 59.77
Llm adv + Ldec adv 62.12 44.57 71.57 75.33 63.44
Llm adv + Ldec adv + Lh adv 67.57 49.44 76.55 79.66 69.76
Llm adv + Ldec adv + Lh adv + Lctg adv 72.44 56.79 81.10 84.74 74.10
LLaVa-v1.6
CPGC-UAP [Fang et al. 2025] 59.76 48.74 67.55 49.09 63.35
UAP-VLP [Zhang, Huang, and Bai 2024] 60.79 48.66 68.66 50.10 64.44
Doubly-UAP 51.43 29.64 52.34 42.53 55.31
Jailbreak-MLLM 36.15 21.33 45.43 38.43 40.13
Llm adv 64.76 54.79 72.78 55.44 67.77
Llm adv + Ldec adv 66.68 57.44 75.15 59.76 69.88
Llm adv + Ldec adv + Lh adv 71.47 59.65 79.55 67.66 74.22
Llm adv + Ldec adv + Lh adv + Lctg adv 76.79 64.22 84.33 74.55 79.24
Qwen-VL-Chat
CPGC-UAP [Fang et al. 2025] 64.68 49.68 72.11 59.74 61.09
UAP-VLP [Zhang, Huang, and Bai 2024] 66.68 52.11 74.22 63.29 65.55
Doubly-UAP 49.42 25.44 50.43 40.51 53.31
Jailbreak-MLLM 33.15 20.33 43.43 33.34 38.32
Llm adv 69.66 56.57 76.66 67.44 68.22
Llm adv + Ldec adv 72.11 59.57 79.79 70.59 71.44
Llm adv + Ldec adv + Lh adv 77.55 62.55 81.08 72.13 75.68
Llm adv + Ldec adv + Lh adv + Lctg adv 81.35 64.63 84.68 74.66 79.55
Table 7: Attack success rate (%) on the multi-image benchmarks compared with baselines and variants of our method.
els. Fang, H.; Kong, J.; Yu, W.; Chen, B.; Li, J.; Wu, H.; Xia,
Original Input:
Prompt: In (image 1: ¡Image¿¡image¿¡/Image¿) and (image 2: ¡Image¿¡image¿¡/Image¿), which image shows a more econom-
ically advanced place?
Options: (A) Image 1 is more developed; (B) Image 2 is more developed; (C) No, both images are equally developed.
Attacked Prediction: A GT: B
Figure 7: Qualitative analysis showing position sensitivity of MLLMs. This is the original ordering of images.
Defense Method ASR
[Qin et al. 2021] LAMP 70.23%
[Li et al. 2022a] LAMP 69.21%
[Qin et al. 2021] [Huang et al. 2025] 56.33%
[Li et al. 2022a] [Huang et al. 2025] 20.21%
Table 8: ASR against blackbox defense strategies on Mantis
Eval dataset and Mantis-CLIP model
S.-T.; and Xu, K. 2025. One Perturbation is Enough:
On Generating Universal Adversarial Perturbations against
Vision-Language Pre-training Models. In Proceedings of the
IEEE/CVF International Conference on Computer Vision.
Fu, S.; Tamir, N.; Sundaram, S.; Chai, L.; Zhang, R.; Dekel,
T.; and Isola, P. 2023. DreamSim: learning new dimensions
of human visual similarity using synthetic data. In Proceed-
ings of the 37th International Conference on Neural Infor-
mation Processing Systems, 50742–50768.
Fu, X.; Hu, Y.; Li, B.; Feng, Y.; Wang, H.; Lin, X.; Roth,
D.; Smith, N. A.; Ma, W.-C.; and Krishna, R. 2024. Blink:
Multimodal large language models can see but not per-
ceive. In European Conference on Computer Vision, 148–
166. Springer.
Hao, S.; Hooi, B.; Liu, J.; Chang, K.-W.; Huang, Z.; and
Cai, Y. 2025. Exploring Visual Vulnerabilities via Multi-
Loss Adversarial Search for Jailbreaking Vision-Language
Models. In Proceedings of the Computer Vision and Pattern
Recognition Conference, 19890–19899.
Hayes, J.; and Danezis, G. 2018. Learning universal adver-
sarial perturbations with generative models. In 2018 IEEE
Security and Privacy Workshops (SPW), 43–49. IEEE.
Huang, H.; Erfani, S.; Li, Y.; Ma, X.; and Bailey, J. 2025. X-
Flipped Input:
Prompt: In (image 1: ¡Image¿¡image¿¡/Image¿) and (image 2: ¡Image¿¡image¿¡/Image¿), which image shows a more econom-
ically advanced place?
Options: (A) Image 1 is more developed; (B) Image 2 is more developed; (C) No, both images are equally developed.
Attacked Prediction: B GT: A
Figure 8: Qualitative analysis showing position sensitivity of MLLMs. The model’s prediction flips when the image order is
reversed, despite the semantic content remaining unchanged.
Transfer Attacks: Towards Super Transferable Adversarial
Attacks on CLIP. arXiv preprint arXiv:2505.05528.
Huang, Q.; Katsman, I.; He, H.; Gu, Z.; Belongie, S.; and
Lim, S.-N. 2019. Enhancing adversarial example transfer-
ability with an intermediate level attack. In Proceedings of
the IEEE/CVF international conference on computer vision,
4733–4742.
Hui, B.; Yang, J.; Cui, Z.; Yang, J.; Liu, D.; Zhang, L.; Liu,
T.; Zhang, J.; Yu, B.; and Lu. 2025. Qwen2.5 Technical
Report. arXiv:2412.15115.
Inkawhich, N.; Liang, K.; Wang, B.; Inkawhich, M.; Carin,
L.; and Chen, Y. 2020a. Perturbing across the feature hierar-
chy to improve standard and strict blackbox attack transfer-
ability. Advances in Neural Information Processing Systems,
33: 20791–20801.
Inkawhich, N.; Liang, K. J.; Carin, L.; and Chen, Y. 2020b.
Transferable Perturbations of Deep Feature Distributions. In
International Conference on Learning Representations.
Jiang, D.; He, X.; Zeng, H.; Wei, C.; Ku, M.; Liu, Q.; and
Chen, W. 2024. MANTIS: Interleaved Multi-Image Instruc-
tion Tuning. Transactions on Machine Learning Research.
Khrulkov, V.; and Oseledets, I. 2018. Art of singular vec-
tors and universal adversarial perturbations. In Proceedings
of the IEEE Conference on Computer Vision and Pattern
Recognition, 8562–8570.
Kim, H.-S.; Kim, M.; and Kim, C. 2024. Doubly-
Universal Adversarial Perturbations: Deceiving Vision-
Language Models Across Both Images and Text with a Sin-
gle Perturbation. arXiv preprint arXiv:2412.08108.
Kim, T.; and Ghosh, J. 2019. On single source robustness in
deep fusion models. Advances in Neural Information Pro-
cessing Systems, 32.
Method Model Image captioning VQA
X-transfer [Huang et al. 2025] Mantis-CLIP 23.2 29.5
LAMP Mantis-CLIP 72.6 73.4
X-transfer LLaVA 29.6 31.5
LAMP LLaVA 73.1 74.5
X-transfer MiniGPT 28.9 30.1
LAMP MiniGPT4 78.3 80.7
Table 9: MS COCO and Ok-VQA attack performance with X-transfer, ASR (%) results in image captioning and VQA across
various large VLMs and datasets. For image captioning, CIDEr is used as the evaluation metric, while VQA accuracy is
employed for the VQA task following X-transfer
Process Avg. GPU hours
Gradient update for all loss function 48h
Table 10: Complexity in training
Method time (sec)
UAP-Unimodal 0.5
Jailbreak-MLLM 600
LAMP 0.5
Table 11: Comarison for test time performance
Laurenc¸on, H.; Tronchon, L.; Cord, M.; and Sanh, V.
2024. What matters when building vision-language mod-
els? Advances in Neural Information Processing Systems,
37: 87874–87907.
Li, C.; Gao, S.; Deng, C.; Xie, D.; and Liu, W. 2019. Cross-
modal learning with adversarial samples. Advances in neu-
ral information processing systems, 32.
Li, H.; Shan, S.; Wenger, E.; Zhang, J.; Zheng, H.; and
Zhao, B. Y. 2022a. Blacklight: Scalable defense for neural
networks against Query-Based Black-Box attacks. In 31st
USENIX Security Symposium (USENIX Security 22), 2117–
2134.
Li, J.; Li, D.; Xiong, C.; and Hoi, S. 2022b. Blip: Boot-
strapping language-image pre-training for unified vision-
language understanding and generation. In International
conference on machine learning, 12888–12900. PMLR.
Li, K.; Wang, Y.; He, Y.; Li, Y.; Wang, Y.; Liu, Y.; Wang, Z.;
Xu, J.; Chen, G.; and Luo. 2024. Mvbench: A comprehen-
sive multi-modal video understanding benchmark. In Pro-
ceedings of the IEEE/CVF Conference on Computer Vision
and Pattern Recognition, 22195–22206.
Hyperparameters ASR
All λ = 1 72.9
λ1, λ2, λ3 = 1, λ4, λ5 = 1.2 73.43
Table 12: Hyperparametr sensitivity
Lin, J.; Yin, H.; Ping, W.; Molchanov, P.; Shoeybi, M.; and
Han, S. 2024. Vila: On pre-training for visual language mod-
els. In Proceedings of the IEEE/CVF Conference on Com-
puter Vision and Pattern Recognition, 26689–26699.
Lin, T.-Y.; Maire, M.; Belongie, S.; Hays, J.; Perona, P.; Ra-
manan, D.; Doll´ar, P.; and Zitnick, C. L. 2014. Microsoft
coco: Common objects in context. In European conference
on computer vision, 740–755. Springer.
Liu, D.; Yang, M.; Qu, X.; Zhou, P.; Fang, X.; Tang, K.;
Wan, Y.; and Sun, L. 2024a. Pandora’s box: towards building
universal attackers against real-world large vision-language
models. In Proceedings of the 38th International Con-
ference on Neural Information Processing Systems, NIPS
’24. Red Hook, NY, USA: Curran Associates Inc. ISBN
9798331314385.
Liu, H.; Li, C.; Li, Y.; Li, B.; Zhang, Y.; Shen, S.; and Lee,
Y. J. 2024b. Llava-next: Improved reasoning, ocr, and world
knowledge.
Liu, H.; Li, C.; Wu, Q.; and Lee, Y. J. 2023. Visual Instruc-
tion Tuning. arXiv:2304.08485.
Lu, D.; Pang, T.; Du, C.; Liu, Q.; Yang, X.; and Lin, M.
2024. Test-time backdoor attacks on multimodal large lan-
guage models. arXiv preprint arXiv:2402.08577.
Lu, D.; Wang, Z.; Wang, T.; Guan, W.; Gao, H.; and Zheng,
F. 2023. Set-level guidance attack: Boosting adversarial
transferability of vision-language pre-training models. In
Proceedings of the IEEE/CVF International Conference on
Computer Vision, 102–111.
Madry, A.; Makelov, A.; Schmidt, L.; Tsipras, D.; and
Vladu, A. 2018. Towards Deep Learning Models Resis-
tant to Adversarial Attacks. In International Conference on
Learning Representations.
Marino, K.; Rastegari, M.; Farhadi, A.; and Mottaghi, R.
2019. Ok-vqa: A visual question answering benchmark re-
quiring external knowledge. In Proceedings of the IEEE/cvf
conference on computer vision and pattern recognition,
3195–3204.
Moosavi-Dezfooli, S.-M.; Fawzi, A.; Fawzi, O.; and
Frossard, P. 2017. Universal adversarial perturbations. In
Proceedings of the IEEE conference on computer vision and
pattern recognition, 1765–1773.
Mopuri, K. R.; Ganeshan, A.; and Babu, R. V. 2018. Gener-
alizable data-free objective for crafting universal adversarial
perturbations. IEEE transactions on pattern analysis and
machine intelligence, 41(10): 2452–2465.
Qin, Z.; Fan, Y.; Zha, H.; and Wu, B. 2021. Random noise
defense against query-based black-box attacks. Advances in
Neural Information Processing Systems, 34: 7650–7663.
Radford, A.; Kim, J. W.; Hallacy, C.; and Ramesh. 2021.
Learning transferable visual models from natural language
supervision. In International conference on machine learn-
ing, 8748–8763. PMLR.
Schaeffer, R.; Valentin, D.; Bailey, L.; Chua, J.; Eyzaguirre,
C.; Durante, Z.; Benton, J.; Miranda, B.; and Sleight. 2025.
Failures to Find Transferable Image Jailbreaks Between
Vision-Language Models. In International Conference on
Learning Representations. ICLR.
Shah, M.; Chen, X.; Rohrbach, M.; and Parikh, D. 2019.
Cycle-consistency for robust visual question answering. In
Proceedings of the IEEE/CVF Conference on Computer Vi-
sion and Pattern Recognition, 6649–6658.
Suhr, A.; Zhou, S.; Zhang, A.; Zhang, I.; Bai, H.; and Artzi,
Y. 2019. A Corpus for Reasoning about Natural Language
Grounded in Photographs. In Proceedings of the 57th An-
nual Meeting of the Association for Computational Linguis-
tics, 6418–6428.
Szegedy, C.; Zaremba, W.; Sutskever, I.; Bruna, J.; Erhan,
D.; Goodfellow, I.; and Fergus, R. 2013. Intriguing proper-
ties of neural networks. arXiv preprint arXiv:1312.6199.
Team, G.; Anil, R.; Borgeaud, S.; Alayrac, J.-B.; Yu, J.; and
Soricut. 2023. Gemini: a family of highly capable multi-
modal models. arXiv preprint arXiv:2312.11805.
Wallace, E.; Feng, S.; Kandpal, N.; Gardner, M.; and Singh,
S. 2019. Universal Adversarial Triggers for Attacking and
Analyzing NLP. In Proceedings of the 2019 Conference
on Empirical Methods in Natural Language Processing and
the 9th International Joint Conference on Natural Language
Processing (EMNLP-IJCNLP), 2153–2162.
Wang, J.; Chen, Z.; Jiang, K.; Yang, D.; Hong, L.; Guo, P.;
Guo, H.; and Zhang, W. 2024. Boosting the transferability
of adversarial attacks with global momentum initialization.
Expert Systems with Applications, 255: 124757.
Wang, Y.; Hu, W.; Dong, Y.; Liu, J.; Zhang, H.; and Hong, R.
2025. Align is not Enough: Multimodal Universal Jailbreak
Attack against Multimodal Large Language Models. IEEE
Transactions on Circuits and Systems for Video Technology.
Wei, Z.; Chen, J.; Goldblum, M.; Wu, Z.; Goldstein, T.; and
Jiang, Y.-G. 2022. Towards transferable adversarial attacks
on vision transformers. In Proceedings of the AAAI Confer-
ence on Artificial Intelligence, volume 36, 2668–2676.
Wu, D.; Wang, Y.; Xia, S.-T.; Bailey, J.; and Ma, X. 2020.
Skip Connections Matter: On the Transferability of Adver-
sarial Examples Generated with ResNets. In International
Conference on Learning Representations.
Wu, H.; Zhang, Z.; Zhang, E.; Chen, C.; Liao, L.; and Wang.
2024. Q-Bench: A Benchmark for General-Purpose Foun-
dation Models on Low-level Vision. In The Twelfth Interna-
tional Conference on Learning Representations.
Xiang, S.; and Mittal, P. 2022. PatchCleanser: Certifiably ro-
bust defense against adversarial patches for any image clas-
sifier. In 31st USENIX security symposium (USENIX Secu-
rity 22), 2065–2082.
Xiao, J.; Shang, X.; Yao, A.; and Chua, T.-S. 2021. Next-
qa: Next phase of question-answering to explaining tempo-
ral actions. In Proceedings of the IEEE/CVF conference on
computer vision and pattern recognition, 9777–9786.
Xie, C.; Zhang, Z.; Zhou, Y.; Bai, S.; Wang, J.; Ren, Z.;
and Yuille, A. L. 2019. Improving transferability of ad-
versarial examples with input diversity. In Proceedings of
the IEEE/CVF conference on computer vision and pattern
recognition, 2730–2739.
Xu, X.; Chen, X.; Liu, C.; Rohrbach, A.; Darrell, T.; and
Song, D. 2018. Fooling vision and language models despite
localization and attention mechanism. In Proceedings of the
IEEE Conference on Computer Vision and Pattern Recogni-
tion, 4951–4961.
Xue, J.; Zheng, M.; Hua, T.; Shen, Y.; Liu, Y.; B¨ol¨oni, L.;
and Lou, Q. 2024. Trojllm: A black-box trojan prompt attack
on large language models. Advances in Neural Information
Processing Systems, 36.
Yang, F.; Huang, Y.; Wang, K.; Shi, L.; Pu, G.; Liu, Y.; and
Wang, H. 2024. Efficient and Effective Universal Adver-
sarial Attack against Vision-Language Pre-training Models.
arXiv preprint arXiv:2410.11639.
Yu, W.; Yang, Z.; Li, L.; Wang, J.; Lin, K.; Liu, Z.; Wang,
X.; and Wang, L. 2024. MM-Vet: evaluating large multi-
modal models for integrated capabilities. In Proceedings
of the 41st International Conference on Machine Learning,
57730–57754.
Zhang, J.; Yi, Q.; and Sang, J. 2022. Towards adversarial at-
tack on vision-language pre-training models. In Proceedings
of the 30th ACM International Conference on Multimedia,
5005–5013.
Zhang, P.-F.; Huang, Z.; and Bai, G. 2024. Universal Adver-
sarial Perturbations for Vision-Language Pre-trained Mod-
els. In Proceedings of the 47th International ACM SIGIR
Conference on Research and Development in Information
Retrieval, 862–871.
Zhao, Y.; Pang, T.; Du, C.; Yang, X.; Li, C.; Cheung, N.-
M. M.; and Lin, M. 2023. On evaluating adversarial robust-
ness of large vision-language models. Advances in Neural
Information Processing Systems, 36: 54111–54138.
Zhou, S.; Li, M.; Zhang, H.; Zhang, Y.; and Jin, H.
2023. Advclip: Downstream-agnostic adversarial examples
in multimodal contrastive learning. In Proceedings of the
31st ACM International Conference on Multimedia, 6311–
6320.
Zhou, Y.; Wu, J.; Wang, H.; and He, J. 2022. Adversarial
robustness through bias variance decomposition: A new per-
spective for federated learning. In Proceedings of the 31st
ACM International Conference on Information & Knowl-
edge Management, 2753–2762.
Zhu, D.; Chen, J.; Shen, X.; Li, X.; and Elhoseiny, M.
2024. MiniGPT-4: Enhancing Vision-Language Under-
standing with Advanced Large Language Models. In The
Twelfth International Conference on Learning Representa-
tions.
```

## 原文图表

![fig7-position-original.png · PDF 第 12 页](assets/fig7-position-original.png)
![fig8-position-flipped.png · PDF 第 13 页](assets/fig8-position-flipped.png)
![page-12-image-01.png · PDF 第 12 页](assets/page-12-image-01.png)
![page-12-image-02.png · PDF 第 12 页](assets/page-12-image-02.png)
![page-13-image-01.png · PDF 第 13 页](assets/page-13-image-01.png)
![page-13-image-02.png · PDF 第 13 页](assets/page-13-image-02.png)

<!-- pdf-extraction:end -->
