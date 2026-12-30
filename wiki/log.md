# 变更历史

按日期倒序。`@` 后为操作者，与 frontmatter 里 `generated.by` / `verified[].by` 使用同一套 Actor 约定。

## 2026-12-30

* @workbuddy/agent 生成中文译本「通过集成渐近正态分布学习实现强迁移对抗攻击（ANDA / MultiANDA）」（`human/zh-CN/adversarial-examples/gradient-based/multianda/index.md`），8 章齐全（摘要、引言、相关工作、方法、实验、结论、致谢、参考文献），含第 1 页 Fig 1 的 12 张归档嵌入图（2 行 × 6 列，按 PDF 坐标还原行列），已过 translation_check 与 links/spec/translation 校验；译注标出附录缺失致 ε/T/n/K 未给、表 2 的 Avg 对 ANDA/MultiANDA 行算术不可能、表 1 的 TIM 行 Avg 与白盒值异常、δ 在式 (5) 与式 (6) 所指不一、σ 奇异未说明采样、§4.3 的 28.3% 对不上表 2。
* @workbuddy/agent 投喂论文 [Strong Transferable Adversarial Attacks via Ensembled Asymptotically Normal Distribution Learning](adversarial-examples/gradient-based/papers/multianda/index.md)（ANDA / MultiANDA，CVPR 2024，北京交通大学）：gradient-based 第 14 篇，归属判据「改动落在每步更新方向怎么从梯度算出——把单步 sign(∇L) 换成 n 个平移增广样本随机梯度的历史累积均值 δ̄，并从 N(δ̄, σ=DDᵀ/(nT−1)) 采样最后一步；把增广样本平均拿掉后梯度仍是原 BIM 的 sign(∇L)，AUG 只是随机化手段（非 input-transformation），MultiANDA 的 K 次是同一模型不同随机初始化（非多代理集成），损失仍是交叉熵（非 advanced-objective）」。速览 coverage: partial，指出：本 PDF 是 10 页主文、附录不在文件内，ε/T/α/n/K/AUG 范围/基线超参全无（§3.1「T often =10」不是实验设置，§4.4 只给 M=20）；表 1 四个源模型黑盒 Avg：ANDA 77.1/94.5/86.5/64.1、MultiANDA 79.6/95.2/87.7/65.9，最强基线 FIA 79.6/87.4/77.7/47.9；表 2 的 Avg 对 ANDA/MultiANDA 8 行中 7 行与所印五列算术不相容（如 Inc-v3 源五列和 167.0 > 7×20.3），VGG-19 源印值 3.7/7.9 远低于 TAIG 28.2 与 §4.3 的「in most cases 提升」矛盾；表 1 的 TIM 行 Avg 与四列均值差 +4.7/−5.9/−1.7/+13.5 且白盒 64.3*/77.0*/36.0* 异常；δ 在式 (2)(3) 是扰动、式 (5) 是受约束扰动、式 (6)/算法 1 是梯度，摘要的 posterior over perturbations 实为梯度分布，采样式只随机化最后一步；渐近正态性只有 3 张图 300 步的 t-SNE 目测，σ 为 d×d 必奇异且采样方式未说明；算力不可比；单次无种子/方差；只测 CNN、只做无目标；§4.3 的 28.3% 对不上表 2（印刷最大 TAIG 28.2）；Fig 3 的 840/863/517（/1000）只有柱状图，Fig 4 的 Suc.{δ_m} 是条件子集。
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · N attack](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · SWAG](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · ADT](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · NIPS-r3](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · RS](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · NRP](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · HGD](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · VNI-FGSM](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · VMI-FGSM](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · FIA](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · SGA](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · MultiANDA](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · ANDA](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 随机重启](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 增广感知扰动](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 偏差矩阵](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 协方差矩阵](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 累积平均](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 多模态边缘化](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 贝叶斯边缘化](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 混合高斯](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 深度集成](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 随机增广](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 梯度噪声](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 后验分布](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 平稳分布](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 渐近正态性](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 随机梯度上升](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 投喂论文 [Strong Transferable Adversarial Attacks via Ensembled Asymptotically Normal Distribution Learning](adversarial-examples/gradient-based/papers/multianda/index.md)

## 2026-12-29

* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · AoE](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · I-FGS2M](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · FGS2M](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · S2M](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · SM](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 差的梯度估计](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 百分位间隔](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 阶梯数](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 阶梯权重](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 阶梯符号法](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 符号法](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 投喂论文 [Staircase Sign Method for Boosting Adversarial Attacks](adversarial-examples/gradient-based/papers/staircase-sign-method/index.md)
* @workbuddy/agent 投喂论文 [Staircase Sign Method for Boosting Adversarial Attacks](adversarial-examples/gradient-based/papers/staircase-sign-method/index.md)（S2M，arXiv:2104.09722v2，电子科技大学，13 页）：gradient-based 第 13 篇，归属判据「改动只落在 sign 归一化这一步——把 sign(G_t) 换成 sign(G_t)⊙W_t，W_t 由 |G_t| 的百分位分 K=64 段决定；把 W_t 拿掉后梯度仍是原来的梯度 G_t，更新点、迭代与集成都没动，所以是梯度处理而非目标函数（advanced-objective）、输入变换或集成（ensemble-based）」。速览 coverage: partial，指出：主实验是目标攻击（ε=16、T=20、α=0.8，1000 张 ImageNet-compatible，非目标在附录、T=10、α=1.6、单模型代理）；表 1 四个正常模型四选三的 Hold-out 均值 12.85→17.91（+5.06）、Ensemble 96.84→98.93、AoE 86.28→91.54，表 2（8 模型集成→3 个对抗训练模型留出）24.78→35.93（+11.15），表 3（9 模型集成→4 个防御）31.61→43.81（+12.21），表 4（白盒鲁棒特征去噪，单模型）I 10.1→19.9，表 5（ε=4/8/12）；摘要与结论的「12.8%」复算不出（表 2 为 11.15、表 3 为 12.21、两表合并 11.76；12.8 恰等于表 3 的 T-Po-M-DI2 行 21.9→34.7），§4.2 的「17.1%」与表 2 的 56.5→78.1（+21.6）不符；全部表格单次运行无种子与方差；未直接测梯度估计偏差或梯度方差，机制只有 Fig 3 首次迭代余弦相似度（SM 0.64 vs S2M 0.84）与 Fig 6 的 +37.8% 相关性证据；Proposition 1 证明不严谨（式 (6) 忽略同一像素跨步符号翻转抵消、max 与期望交换，W_t 由百分位确定并非 i.i.d. 均匀）；「not more visible」与「computational overhead negligible」均未测；算法 1 的 `for t←0 to T`、`for k←0 to K` off-by-one，p 只在循环外初始化一次、内层 p=p+τ 不重置；§4.3 说 ten FGSM-based attacks 但只列 9 个（漏 PI-FGSM）；DI2 上标未解释；表 1 与表 2/3 不可横比；表 1 AVG 舍入不一致（T-DI2 11.65 记 11.6、T-Po-M-DI2 33.65 记 33.7）；附录表 9 行标签写「IncRes-v2」（题注为 Res-152）、表 8 的 DI 行有「54.38」两位小数且 MI 在 Inc-v3 上 76.1→75.8（−0.3）。
* @workbuddy/agent 生成中文译本「用于提升对抗攻击的阶梯符号法（S2M）」（`human/zh-CN/adversarial-examples/gradient-based/staircase-sign-method/index.md`），8 章齐全（摘要、引言、相关工作、方法、实验、结论、参考文献、附录），含 5 张归档嵌入图（Fig 1 两条示例图带、Fig 3 三张扰动热力图），已过 translation_check 与 links/spec/translation 校验；译注标出 12.8%/17.1% 复算不符、单次无种子、命题 1 证明问题、未测感知与耗时、算法 1 off-by-one、表 9 行标签错与表 8 的 54.38/−0.3、8.2% 含白盒列。
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 损失集成](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · logits 集成](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 预测集成](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 内层步长](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 内层更新频率](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 集成梯度](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 方差缩减](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 梯度方差](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 投喂论文 [Stochastic Variance Reduced Ensemble Adversarial Attack for Boosting the Adversarial Transferability](adversarial-examples/ensemble-based/papers/svre/index.md)（SVRE，CVPR 2022，arXiv:2111.10752v2）：ensemble-based 第 3 篇，归属判据「把集成模型数降到 1，SVRE 的内层随机抽样、g^ens 与校正项 (∇J_k(x_t)−g^ens_t) 及全部 Ens 对照消失」。速览 coverage: partial，指出：主表 SVRE 每外层迭代需 2M+K 次模型梯度（M=16、K=4 时 36 vs Ens 的 4，约 9 倍，附录 A 的 (2M+n)/n），只有 Fig 5 在 MI-FGSM、3 个对抗训练目标上按总梯度计算次数对齐（360 次时约 64% vs 45%）；只有 SVRE 做 5 种子平均且无标准差，表 1–3 的 Ens 列全是 0.1 的整数倍（单次）；全文未测 SVRE 的梯度方差，「方差→迁移」机制只有单张图的 Fig 1（7 模型 sign 梯度余弦相似度，色条 −0.0050~0.0150）；g̃_m 的无偏性要求 g^ens_t=(1/K)Σ∇J_k(x_t)，但基线 Ens 用式 (2) logits 集成、算法第 6 行的 1/K 与式 (3) 的 w_k=1/K 重复、实验未说明 SVRE 用哪个 J；代理命名不一致（§4.1 只列 Res-152，表 1/2 用 Res-101，§4.3 写 Res-15，§4.5 与 Fig 6 题注写 Res-152）；表 1 是 3 模型留出集成、表 2/3 是 4 模型全体集成，不可横比；表 2 白盒 I-FGSM 四列 SVRE 均略低于 Ens；表 4 的 Admix-TI-DIM 是单模型 Inc-v3 而 Ens/SVRE-Admix 是 4 模型集成；附录 C 写 six 张而 Fig 6 只有 4 列；正文笔误 §4.2「DIM」、§4.5 两处「SI-MI-DIM」与「Section 4.2」、附录 B「Admix-TIM-DIM」。
* @workbuddy/agent 生成中文译本「通过随机方差缩减集成对抗攻击提升对抗迁移性（SVRE）」（`human/zh-CN/adversarial-examples/ensemble-based/svre/index.md`），9 章齐全（含致谢与附录），已过 translation_check 与链接校验；译注标出算力 9 倍、种子只报均值、无偏性条件与算法/实验不一致、Res-101/Res-152 命名不一致、表 2 白盒 I-FGSM 下降、Fig 6 4 列 vs 正文 six 张、表 4 不同算力。
* @workbuddy/agent 更新术语 [方向术语 · Ensemble-based · SVRE / SVRG](adversarial-examples/ensemble-based/glossary.md)：备注与出处改引 SVRE 原文 §3.3，并保留 SMER 的基线说明。

## 2026-12-28

* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · SVRG](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · Ens](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · AdaEA](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · SVRE](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · SMER](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 顺序/随机选择模式](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 内层循环](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 扰动差异](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 异构攻击](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 异构集成](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 同构集成](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 集成重加权](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 随机小批量扰动](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 投喂论文 [Ensemble Diversity Facilitates Adversarial Transferability](adversarial-examples/ensemble-based/papers/ensemble-diversity-smer/index.md)：ensemble-based 第 2 篇，归属判据「把集成模型数降到 1，SMER 的权重优化与全部对照消失」。速览 coverage: partial，指出 SMER 每个外层迭代有 K=4×模型数 个内层步（M=4 时 16 步），算力约为基线 4 倍而原文未报；主表单次运行无种子；数据集只写「ImageNet-compatible datasets [30]」未给张数且 [30] 是 ILSVRC2015 论文；AdaEA 在表 1 的 MI-FGSM 对抗训练组 37.0 低于 Ens 44.0、SVRE 在表 2 I-FGSM 的 ViT 均值 49.3 低于 Ens 55.8（基线复现偏弱）；正文 16.1 vs 表 1 的 16.2、13.9 vs 表 4 的 14.0；表 3 题注写四种基线但只有 TIM/TI-DIM；Fig 1(b) 数字与表 2 对不上。
* @workbuddy/agent 生成中文译本「集成多样性促进对抗迁移性（SMER）」（`human/zh-CN/adversarial-examples/ensemble-based/ensemble-diversity-smer/index.md`），7 章齐全，已过 translation_check 与链接校验。译注标出算力未对齐、公式 (4) 用 α 与算法 1 用 β 的不一致、J_R=−ln(R) 符号歧义、「强化学习」实为奖励驱动 SGD、表 4 的 13.9 vs 14.0。
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · JSD](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · Skip Connection Erosion](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · Dropout Erosion](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · Longitudinal Ensemble](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · Ghost Networks](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 相对算力](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 留出模型](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 标准集成](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 内在模型数](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 侵蚀幅度](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 基模型](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 幽灵网络](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Ensemble-based · 网络侵蚀](adversarial-examples/ensemble-based/glossary.md)
* @workbuddy/agent 投喂论文 [Learning Transferable Adversarial Examples via Ghost Networks](adversarial-examples/ensemble-based/papers/ghost-networks/index.md)：ensemble-based 方向首篇，归属判据为「把集成的模型数降到 1，主要结论消失」。速览 coverage: partial，指出表 1 Res-152 列 S5 为 60.1/64.9 而同列 S4 仅 25.6/41.9（增量远超其余列 1.5–10.1 点，疑排印）、正文「M5 beats M2 by 6.70」与表 2 的 52.5−46.8=5.70 不符、表 4 白盒 Inc-v3 97.30→95.48 未在正文说明、评测集为 9 模型全对的 5000 张筛选集且主结果单次运行无种子；Lambda 在整 ILSVRC2012 验证集上选择而评测图为其子集。
* @workbuddy/agent 生成中文译本「通过幽灵网络学习可迁移对抗样本（Ghost Networks）」（`human/zh-CN/adversarial-examples/ensemble-based/ghost-networks/index.md`），7 章齐全，已过 translation_check 与链接校验。译注标出表 1/表 2 数字问题、表 4 不可与表 1–3 横比、Fig 2/3/4/6 为矢量图未提取。

## 2026-12-24

* @workbuddy/agent 登记术语 [方向术语 · Model-related · DN121](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · TAIG-R](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · MUP-TAIG-R](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · MUP-SIM](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · MUP-MIM](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · GN](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · MUP](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 二值掩码](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 掩码率](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 参数重要度](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 投喂论文 [Generating Adversarial Examples with Better Transferability via Masking Unimportant Parameters of Surrogate Model](adversarial-examples/model-related/papers/mup-masking-unimportant-parameters-of-surrogate-model/index.md)

## 2026-12-23

* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · EOT](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · AI-MI-FGSM](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · DG-ILA](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · AIM](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · DGM](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · TRAP](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 破坏率](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 增强阶段](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 基线攻击阶段](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 多形式仿射变换](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 动态引导](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 投喂论文 [Exploring Transferable and Robust Adversarial Perturbation Generation from the Perspective of Network Hierarchy](adversarial-examples/advanced-objective/papers/trap-transferable-and-robust-adversarial-perturbation/index.md)

## 2026-12-21

* @workbuddy/agent 登记术语 [方向术语 · Model-related · PNA](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · GNS](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · TGR](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · PNAPO](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · MTE](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · AMD](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · FPR](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 隐式梯度消失](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 索引集](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 动量 token 嵌入](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 多样性矩阵](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 注意力图多样化](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 前向传播精修](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 核验猜想 [H-0001](adversarial-examples/thoughts/hypotheses/H-0001-dim-confound.md)：读 FPR 表 4 确认它是「基础方法 vs 基础方法+FPR」的兼容性对照，没有 MIM+输入增广单独档，也没有 DIM × 动量四格；原 CAUTION 前提不成立，查新状态改为 PROCEED，判定标准不变。
* @workbuddy/agent 生成中文译本「通过前向传播精修提升视觉 Transformer 上的对抗迁移性（FPR）」（`human/zh-CN/adversarial-examples/model-related/fpr-forward-propagation-refinement/index.md`），9 章齐全，已过 translation_check 与链接校验。译注标出表 2 正文 84.3% 的口径冲突、表 6 梯度消失与 ASR 非单调、附录表 8 题注误抄。
* @workbuddy/agent 投喂论文 [Improving Adversarial Transferability on Vision Transformers via Forward Propagation Refinement](adversarial-examples/model-related/papers/fpr-forward-propagation-refinement/index.md)
* @workbuddy/agent 投喂论文 [Harnessing the Computation Redundancy in ViTs to Boost Adversarial Transferability](adversarial-examples/model-related/papers/harnessing-computation-redundancy-vits/index.md)
* @workbuddy/agent **归属判据**：六种操作（注意力权重丢弃、头置换、干净 token、ghost MoE、测试时 robust token、REINFORCE 逐层选操作）全在代理 ViT 的内部计算上，外层攻击更新仍是式 (3) 的标准 sign/projection 梯度上升、目标未改；核心发现是 ViT 架构自带冗余有利于迁移，归 [model-related](adversarial-examples/model-related/spec.md)——该方向首篇。VLLM 是跨架构评测不是多代理集成，不进 ensemble；逐样本优化不进 generation。
* @workbuddy/agent **表 2 的 Avg 列三种代理混用两种口径**。ViT-B 档 Avg（86.9/77.8）等于含白盒列的 8 列逐格均值；PiT-B（87.4/75.1）与 Swin-T（88.9/85.3）档 Avg 等于黑盒 7 列均值。按黑盒 7 列统一复算，Ours 对 PGN 的差距为 +10.11 / +12.24 / +5.66 点，增益随代理架构变化很大。正文的「+12 点」归给轻量化 CNN，但黑盒 7 列里 CNN 只占 4 列。
* @workbuddy/agent **表 1 的 14%/4% 是百分点不是相对百分比**（Dynamic 400 个 68.33 对 MI-FGSM 54.09 = +14.24 点）。Global robust token 在 1/10/20/50/100 个时为 28.45/21.88/22.09/27.03/50.58，**全部低于**基线，最多低 32.21 点，正文只写「200 才起效」未给此前退化。
* @workbuddy/agent 速览 `coverage: partial`；论文层 `spec.md` 写清归属边界、Avg 口径、robust token 收益结构，`assets/spec.md` 标注 13 个图里 6 个是装饰图标、只有 6 张数据曲线（含 `--figure` 从 PDF 第 9 页裁出的 Fig 6 矢量图）。登记 7 条术语与 7 个缩写。全文未报种子数、权重来源与预处理链，算力未量化。校验：索引 0 需刷新，wiki_check 全库 18 错均为既有问题，译本 / 术语 / 速览各 0 错。
* @workbuddy/agent 登记术语 [方向术语 · Model-related · PGN](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · REINFORCE](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · LN](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · MoE](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · CLS](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · FFN](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · MHA](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 幽灵专家混合](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 冗余化学习](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 鲁棒化 token](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 干净 token 正则](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 注意力头置换](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 注意力稀疏化](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Model-related · 计算冗余](adversarial-examples/model-related/glossary.md)
* @workbuddy/agent 用户投喂 arXiv:2608.11815v1《Learning with Bilevel-Minimax Optimization for Efficient and Reliable Transfer Attacks》（BMAT，ECCV 2026，Liu/Guo/Gao），新论文，归 [gradient-based](adversarial-examples/gradient-based/papers/learning-with-bilevel-minimax-optimization/index.md)。手工标定 7 节（LNCS 式编号无点，自动只认出 2 节），用 `--min-image-area 10000` 过滤掉 100 张公式/色块碎片，归档 83 张图。中文译本 7 章 + 中文总目录已建，`translation_check.py` 通过。
* @workbuddy/agent **BMAT 归属判据**：最终 transfer（算法 1 第 14–15 行）是标准 sign/projection 梯度上升、目标函数未变，不进 advanced-objective；SWM 的 ω 每 batch 从 ω₀ 恢复、不是换预训练模型，伪代理 P 复用同一代理，不进 model-related / ensemble-based。改的是初始化 δ、IGA 超梯度近似与迭代中的代理权重动态，拿掉后梯度退回普通 I-FGSM——与库内 GI 先例一致。
* @workbuddy/agent **「平均增益 23.28%」是相对增益不是百分点**。表 1 的 24 组合逐格复算：绝对增量仅 **+5.07 点**、相对增益 **22.92%**（与 23.28% 吻合）、全局相对 21.61%。引用必须写「相对增益 23%」或「绝对 +5 点」，写「+23 个百分点」是 4.6 倍高估。Fig 1 的「26.2%、16 base attackers」与正文「23.28%、24 组合」冲突，组合集未给，标待核。
* @workbuddy/agent **SWM 的收益结构被正文只说了一半**。表 5 逐格核对：加 SWM 后 8 个 CNN victim 的 mIoU 在两组代理下 8/8 全部升高（迁移变差，+0.14~+0.68），只有 2 个 Transformer victim 改善（−0.58~−1.81）；IGA 本身则 8/8 CNN 改善。正文仅写「SWM brings complementary gains on transformer victims」，未提 CNN 退化。摘要的「2× mIoU」只在 Segformer 代理一档成立。
* @workbuddy/agent BMAT 速览 `coverage: partial`（ε/α/K 具体值、主表 Fast/Full 归属、Fig 1 口径、种子数均未确认）；论文层 `spec.md` 写清归属边界、相对增益口径、SWM 两侧收益；`assets/spec.md` 标注 183→83 过滤后仍以表格配色块为主、3D 景观图色标不可跨图比较；登记 11 条术语（BMAT/SWM/IGA/IP/VTA/超梯度/伪代理/相对增益等）。校验：okf / links / spec / translation 各 0 错，schema 16 个错误均为三篇旧论文的既有问题。
## 2026-12-20

* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · MS-SSIM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · MSA](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · TR](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · SE](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · SAPR](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 全局 patch](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 兴趣区](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 概率阈值](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 注意力连接](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 嵌入块重排](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [Improving the Transferability of Adversarial Examples with Restructure Embedded Patches](adversarial-examples/input-transformation-based/papers/sapr-self-attention-patches-restructure/index.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · TI](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · DI](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · MI](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · SGM](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 构建块](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 低层信息](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 残差梯度衰减](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 跳连梯度](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 梯度分解](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 残差模块](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 跳连](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 投喂论文 [Skip Connections Matter: On the Transferability of Adversarial Examples Generated with ResNets](adversarial-examples/gradient-based/papers/skip-gradient-method/index.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · RIG](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · TAIG-R](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · TAIG-S](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · TAIG](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 关键特征](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 转折点](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 强度增广](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 同号率](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 向后差分](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 随机分段线性路径](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 完整性公理](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 投喂论文 [Transferable Adversarial Attack based on Integrated Gradients](adversarial-examples/gradient-based/papers/transferable-attack-based-on-integrated-gradients/index.md)

## 2026-12-19

* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · TI](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · TAP](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · ATA](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 兼容性](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 注意力加权特征组合](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 支持特征](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 空间池化梯度](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 关键特征破坏](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 注意力图](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 注意力权重](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 注意力提取](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 投喂论文 [Boosting the Transferability of Adversarial Samples via Attention](adversarial-examples/advanced-objective/papers/boosting-transferability-via-attention/index.md)

## 2026-12-18

* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · NR](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · NT](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · NB](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · NI](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · AF](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · RP](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · LBQ](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · MuMoDIG](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · MuMoDIGall](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · MuMoIG](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · MuIG](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · MIG](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · IG](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 模型归因](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 符号冲突](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 对代理模型过拟合](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 仿射变换](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 缩放与填充](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 复合输入变换](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 区域数](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 位置因子](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 辅助输入](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 梯度余弦相似度](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 插值点](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 基线（IG 起点）](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 下界量化](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 单调积分路径](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 积分路径](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 投喂论文 [Improving Integrated Gradient-based Transferable Adversarial Examples by Refining the Integration Path](adversarial-examples/gradient-based/papers/refining-integration-path-for-integrated-gradient-attacks/index.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · ODIM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · Foolmix-TIDIM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · AFmix](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · Foolmix13 / Foolmix31](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · Foolmix](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 像素块边长](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 同错](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 随机其他类标签](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 全局最短距离方向](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 前向方向更新](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 混合图](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 梯度混合](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 输入混合](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 随机像素块](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 双混合策略](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [Foolmix: Strengthen the Transferability of Adversarial Examples by Dual-Blending and Direction Update Strategy](adversarial-examples/input-transformation-based/papers/foolmix-dual-blending-and-direction-update-strategy/index.md)

## 2026-12-17

* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · NRP](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · TAIG-R](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · LinBP](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · ILA++](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · ILA](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · ILPD](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 鲁棒模型](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 输入梯度](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 激活掩码](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 标量投影](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 梯度对齐](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 单阶段优化](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 扰动衰减](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 方向导引](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 中间层攻击](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 中间层扰动](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 投喂论文 [Improving Adversarial Transferability via Intermediate-level Perturbation Decay](adversarial-examples/advanced-objective/papers/improving-adversarial-transferability-via-intermediate-level-perturbation-decay/index.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · NRDM](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · FDA](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · VIM](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · PITIM](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · PITIDIM](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · TIDIM](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · PIDIM](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · FMAA](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 特征扰动](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 随机像素掩码](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 类别无关特征](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 类别相关特征](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 动态导引图](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 特征动量](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 投喂论文 [Enhancing the Transferability via Feature-Momentum Adversarial Attack](adversarial-examples/advanced-objective/papers/fmaa-feature-momentum-adversarial-attack/index.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · TI-RDIM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · DE-TIM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · RF-DE-TIM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · RF](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · DEM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · RDIM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 内部关系](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 梯度条纹](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 值拟合](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 区域拟合](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 重缩放多样性输入](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 多样性尺度](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [Improving the Transferability of Adversarial Examples with Resized-Diverse-Inputs, Diversity-Ensemble and Region Fitting](adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-rdim-dem-rf/index.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · DT](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · SP](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · PAM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 增强路径数](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 开发集](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 语义比例](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 候选增强路径池](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 纯色图像](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 基线图像](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 增强路径](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [Improving the Transferability of Adversarial Samples by Path-Augmented Method](adversarial-examples/input-transformation-based/papers/path-augmented-method-pam/index.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · SIM-MM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · MM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · USM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · US](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 双向变换](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 混合范围](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 混合掩码](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 均匀尺度副本](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 尺度上界](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 尺度下界](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [Boost Adversarial Transferability by Uniform Scale and Mix Mask Method](adversarial-examples/input-transformation-based/papers/boost-adversarial-transferability-uniform-scale-mix-mask/index.md)

## 2026-12-16

* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · DTS](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · DE](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · LPM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 引导反馈](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 聚类系数](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 掩码数](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 模拟模型](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 丢弃率](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 补丁大小](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 判别区域](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 模型通用判别区域](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 模型特定判别区域](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [Boosting Adversarial Transferability with Learnable Patch-wise Masks](adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-with-learnable-patch-wise-masks/index.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · MLE](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · PI](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · BayAtk](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 反常度](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 模型特有特征](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 跨模型特征](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 棋盘布局](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 自适应动态加权](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 区域软删除先验](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 像素级删除先验](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 迁移性促进先验](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [Transferable Adversarial Examples with Bayesian Approach](adversarial-examples/input-transformation-based/papers/transferable-adversarial-examples-with-bayesian-approach/index.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · S2IM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · STM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 随机噪声](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 语义一致性](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 领域泛化](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 领域偏差](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 噪声上界](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 混合比例](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 风格化图像](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 风格嵌入](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 任意风格迁移](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 风格迁移网络](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [Improving the Transferability of Adversarial Examples with Arbitrary Style Transfer](adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-arbitrary-style-transfer/index.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · DAPatch](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · SmuDPatch](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [术语表 · VLM](adversarial-examples/glossary.md)
* @workbuddy/agent 登记术语 [术语表 · 目标类](adversarial-examples/glossary.md)
* @workbuddy/agent 登记术语 [术语表 · 干净精度](adversarial-examples/glossary.md)
* @workbuddy/agent 登记术语 [术语表 · 鲁棒精度](adversarial-examples/glossary.md)
* @workbuddy/agent 登记术语 [术语表 · 补丁检测器](adversarial-examples/glossary.md)
* @workbuddy/agent 登记术语 [术语表 · 对抗补丁](adversarial-examples/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 形状表示](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 补丁纹理优化](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 进化形状搜索](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 面积归一化](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 径向参数化](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 向心 Catmull-Rom 样条](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 通用对抗补丁](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 可变形对抗补丁](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 投喂论文 [Breaking Rigidity in Adversarial Patch Attacks](adversarial-examples/advanced-objective/papers/breaking-rigidity-in-adversarial-patch-attacks/index.md)
* @workbuddy/agent 登记术语 [术语表 · PGD](adversarial-examples/glossary.md)
* @workbuddy/agent 登记术语 [术语表 · SSIM](adversarial-examples/glossary.md)
* @workbuddy/agent 登记术语 [术语表 · ASR](adversarial-examples/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · SF](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · F-PGD](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · DGF-PGD](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · DGF](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 帧](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 过完备变换](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 体积匹配](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 最速上升方向](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 椭球投影](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 分析算子](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 平均相干性](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 对角加权矩阵](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 加权 Gabor 范数](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 加权 Gabor 帧椭球](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 离散 Gabor 帧](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 投喂论文 [Frame the adversary: a structure-aware attack methodology](adversarial-examples/advanced-objective/papers/frame-the-adversary-structure-aware-attack-methodology/index.md)

## 2026-12-15

* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · LI](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · IR](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · TR](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · ITR](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · LVLM](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · VLP](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · DRA](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · SA-AET](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · SGA](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · SADCA](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 语义一致性](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 语义中心](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 语义增强模块](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 动态交互](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 对比交互](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 跨模态对齐](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 视觉-语言预训练模型](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 投喂论文 [Towards Highly Transferable Vision-Language Attack via Semantic-Augmented Dynamic Contrastive Interaction](adversarial-examples/advanced-objective/papers/sadca-semantic-augmented-dynamic-contrastive-attack/index.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · Jailbreak-MLLM](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · Doubly-UAP](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · UAP-VLP](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · CPGC-UAP](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · LAMP](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 污染指数](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 扰动个数](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 位置无关攻击](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 图像索引词元](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 索引注意力抑制损失](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 传染损失](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 多图大模型](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 通用对抗扰动](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 投喂论文 [LAMP: Learning Universal Adversarial Perturbations for Multi-Image Tasks via Pre-trained Models](adversarial-examples/advanced-objective/papers/lamp-universal-adversarial-perturbations-multi-image/index.md)

## 2026-12-13

* @workbuddy/agent 用户投喂 `Liu 等 - 2026 - Enhancing Adversarial Transferability through Block Stretch and Shrink.pdf`（桌面导出件），**查重命中、未重复归档**：MD5 `0492f6e51fb3bb82773949e58575bf4f` 与库内 [FRO](adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/index.md) 的 `paper.pdf` 逐字节相同（同为 25 页）。文件名用的是 v1 标题，正文第 1 页仍是 v2 标题，见 [P-0005](adversarial-examples/thoughts/problems/P-0005-fro-two-titles.md)。按用户选择升级速览到 full。
* @workbuddy/agent **「31 个最优格」结案，改用字体层判定**。原先靠渲染页目视数出 38 格；本次用 `visitor_text` 取 `/BaseFont`（`CMBX10` 为粗体、`CMR10` 为常规体），再按「每行必须 11 个数」的约束解析每格加粗，得到表 1 的加粗与「块内逐列最大」在 **55/55 列**上完全吻合（含平局全部加粗）。FRO 占 **38 格**：独占 37，另 1 格与 SID 并列于 ViT 代理块 Inc-v4（同为 86.3）。正文的 31 差 7 格，只算独占得 37、只算 6 个 CNN 列得 20、只算 5 个 Transformer 列得 18，任何口径都还原不出。
* @workbuddy/agent **新问题 [P-0008](adversarial-examples/thoughts/problems/P-0008-fro-cwt-sid-row-conflict.md)：表 1 与表 3 对 CWT、SID 两行互斥**。同为 ResNet-18 代理、N=21，SIA / DeCoWA / OPS / FRO 四行在 10 个共有列上逐格相同（证明同源同一次运行），但 CWT 行 8/10 不同、SID 行 9/10 不同，且**表 3 的 SID 行逐格等于表 1 的 CWT 行**。旁证同向：表 3 的加粗有 3/72 与列最大不符，3 处全落在 CWT 上（N=10 的 VGG-16 与 Inc-v3、N=26 的 VGG-16），都是「印出来的 CWT 值 ≥ FRO 却标了 FRO」。后果：「FRO 比 CWT 高 3.83 点」须限定为「比表 1 中名为 CWT 的那一行」；换表 3 的 CWT 行，9 个共有黑箱列上差 4.82 点（FRO 87.46 对 CWT 82.63），方向不变、幅度变；SID 在两表间差 8.49 点（74.76 对 83.24）。
* @workbuddy/agent **表 3 的 432 格全表核对**（36 行 × 12 列，逐行解析无歧义）。FRO 的 11 个黑箱列均值随 N 单调升：85.25 / 88.16 / 89.00 / 89.68 / 90.71 / 92.67，11 列里 10 列严格单调，只有 Inc-v3 在 N=21 回落 0.4（96.7→96.3→97.0）。表 3 的列集与表 1 不同（多 RN-101、VGG-16，少 DN-121），两表均值分母不同，不可互比。
* @workbuddy/agent 另两表核对一致：表 4 的 12 个标量（6 方法 × Gap/Corr）与正文全部吻合，FRO 的 Gap 0.0550 最低、比 SID 的 0.1020 低 46.1%，Corr 0.9173 排第 3；表 2 的 54 格与「9 列中 8 列最优」一致，标题的「eight image classifiers」与表体 9 列冲突，正文「eight of the nine」才是对的。
* @workbuddy/agent 速览 `coverage` 由 `partial` 升为 `full`，`description` 换成实质摘要（三处表格转录问题的入口）；论文层 `spec.md` 的 R2.6 改写成已结案的表述，新增 R2.7（CWT/SID 跨表冲突）与 R3 引用陷阱 5 条；[P-0006](adversarial-examples/thoughts/problems/P-0006-fro-table-text-mismatch.md) 补字体层证据与到 P-0008 的交叉引用。
* @workbuddy/agent 中译本补 4 条译注（表 1 图注处的 CWT/SID 冲突、§4.3 的「31」、§4.3 的「Swin 0.8%」、表 2 标题的「八个」），表值与正文一律照原文保留，不改写原文。
* @workbuddy/agent 用户投喂 `Liu 等 - 2025 - Enhancing Adversarial Transferability via Component-Wise Transformation.pdf`（桌面导出件），**查重命中、未重复归档**：MD5 `2ba77c7be94ccf9e195a722518024fd2` 与库内 [CWT](adversarial-examples/input-transformation-based/papers/component-wise-transformation/index.md) 的 `paper.pdf` 逐字节相同（同为 15 页）。CWT 速览早已是 `coverage: full`，本次只结掉昨日 FRO 升级留下的跨篇待核。
* @workbuddy/agent **CWT 速览的「FRO 跨篇尚未核对」结案**（原待核第 3 条）：改为 `[已结]` 并指向 [P-0008](adversarial-examples/thoughts/problems/P-0008-fro-cwt-sid-row-conflict.md)——FRO 表 1/表 3 的 CWT 行在 10 个共有列上 8 列不同，且表 3 的 SID 行逐格等于表 1 的 CWT 行；SIA/DeCoWA/OPS/FRO 四行逐格相同排除「不同实验」解释。「FRO 比 CWT 高 3.83」只对应 FRO 表 1 口径，换表 3 为 +4.82。另拆出一条仍待核：N（20 对 21）与受害模型集（8 对 11/12）仍不对等。
* @workbuddy/agent CWT 论文层 `spec.md` 新增 R2.6：FRO 声称「超过 CWT」的幅度不算对 CWT 的有效外部验证，跨篇引用须写明取自哪张表、不得当作同设定复现；[P-0004](adversarial-examples/thoughts/problems/P-0004-cwt-table-conflicts.md) 与 P-0008 互相加 `related`。中译本未动（原文数值照旧，本次增量全在英文层的引用规则）。

## 2026-12-12

* @workbuddy/agent 补齐 [FPA 归档](adversarial-examples/gradient-based/papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/index.md) 的剩余步骤：`assets/spec.md` 从 TODO 骨架换成实质条款（9 个位图的归属、Fig 2 两幅共用同一输入网格、Fig 3 按 `03/04/05`、`06/07/08` 两行展开且每行都是 `Original → FP-R → FP-N`）；中文译本 7 章写完（`human/zh-CN/adversarial-examples/gradient-based/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/`）并加入中文总目录，`translation_check.py` 通过；`abstract.md` 的占位 `description` 换成实质摘要后 `wiki.py index` 刷新 2 个索引。
* @workbuddy/agent **Average 列复算定案**：Table 1 的 10 行**全部**对不上 14 列均值（偏差 −1.10 到 +3.99），Table 2 的 9 行有 4 行不符（+1.35/+2.85/+2.18/+4.39），合计 14/19。关键在**错误的传播路径**：表 2 里对不上的三行基线是从表 1 原样照抄的，偏差一起抄了过来；表 2 中 `+FPA-R` / `+FPA-N` 的行除 `Admix+FPA-N` 外都算对了。因此不是「作者不会算平均」，更像表 1 的 Average 用了另一组模型列表，之后被表 2 继承。
* @workbuddy/agent **「FPA-R 也超过所有 SOTA」结论翻转**：正文依据 37.70 对 LinBP 37.53；按 14 列实算 FPA-R 为 33.71、LinBP 为 34.05，次序相反。FPA-N 的领先仍成立但幅度是 +10.01 而非 +8.06；表 2 的「+20.04%」实算为 21.39（47.87 − 26.48）。
* @workbuddy/agent **摘要的 +14.48% 张冠李戴**：14.48 恰等于 Mixer-B 的 30.16 − 15.68（DIM），不属 Res-MLP；Res-MLP 上 FPA-N 为 31.43，对 LinBP 是 16.58、对 SGM 是 15.95。同一段里「相对第二好的方法」也不是同一个基线：Swin-B 用 LinBP（11.23），Mixer-B 用 DIM（15.68），PNASNet 的 7.68 用 LinBP（32.06）而非该列最强的 DIM（35.46，此时只有 +4.28）。贡献列表的「异质 8–26、同质 2–30 个百分点」两种口径都落不进。
* @workbuddy/agent **`p` 有两处互斥读法，据此修正了三处旧稿**：§3.1 写「with a probability p and a channel ratio γ」像逐像素概率，§4.3 明写「p controls the likelihood that a feature map undergoes the FP operation」是逐特征图的伯努利门；按 §4.1 的「6% of channels = γ·p」判断后者才对，`π` 作用时是整幅置换。原先我把 `p` 读成「每个通道里换多少像素」，并据此在 `assets/spec.md` 里写「Fig 2/3 画的是 p=1 的极端情形、与默认 p=0.2 不相容」——这是错的，整幅重排本就是常态。已改 `assets/spec.md` R2 第 3/5 条、`glossary.md` 的「通道比例」条目，并在论文层 `spec.md` R3 新增第 4 条记下这两处读法。
* @workbuddy/agent 另记两条图表约束：Fig 1 的六个柱值与 Table 1 的 DenseNet121 / Mixer-B / ViT-B 逐位相同，是表 1 的柱状复刻而非独立动机实验；Fig 3 取自 ResNet-50 **第二个**卷积层前，而 FPA-R 的默认位置是**第五个**卷积块后，看图不能推断 FPA-R 的实际作用层。全文没有防御实验（`defense` 只在结论一句与 TIM 标题里出现），GPU 型号在 §4.1（V100）与 §4.4（RTX 3080）两处矛盾。
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 零 FLOP](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 虚拟层](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 隐式集成](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 感受野](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 异质迁移性](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 长程依赖](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 通道比例](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 置换矩阵](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 特征置换](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · FP](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · FPA-N](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · FPA-R](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · FPA](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 投喂论文 [Enabling Heterogeneous Adversarial Transferability via Feature Permutation Attacks](adversarial-examples/gradient-based/papers/enabling-heterogeneous-adversarial-transferability-via-feature-permutation-attacks/index.md)
* @workbuddy/agent 用户投喂 `Luo 等 - 2025 - Disrupting Semantic and Abstract Features for Better Adversarial Transferability.pdf`，**查重命中、未重复归档**：MD5 `ac9d077a…` 与库内 [SAFER](adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/index.md) 的 `paper.pdf` 逐字节相同，英文归档（49 个文件）与中文译本（9 篇）都已在 `origin/main`。按用户选择**只升级速览、不重抽取**：`coverage` 从 `partial` 补到 `full`。这篇与前几篇不同，**表格全在文本层**（Table 1–8 都可直接取），所以本轮做的是逐格复算而不是渲染读表；只有 Fig. 3/4 的柱状图无法取数。补记出处：ACM MM '25（2025-10-27~31，Dublin），PDF 内无 DOI 与卷号页码。
* @workbuddy/agent [SAFER 速览](adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/digest.md) 结掉五条待核，核心是**平均口径定案**：论文正文所有「average margin」都是**含白箱那一格的 8 列平均**，Table 1 的 3.1 复算为 3.08，只算 7 个黑箱才是 3.4——原速览把这 0.3 的差记成「作者算错」，实际是口径不同。同一口径下 Table 4 的 3.2/2.5/3.4、Table 6 的 2.5/3.5/3.7、Table 7 的 2.6/2.8 全部复现（误差 <0.05）。
* @workbuddy/agent 记下两条新发现的不一致：**①Table 8 的「best baseline」实为 RPA**——正文称 4.7/3.5/3.1 是超过最佳基线的幅度，这三个数恰好等于对 RPA 的 8 列平均差（4.69/3.53/3.12），但 EMI 与 GMI 两个分块上 NAA 都比 RPA 高（69.76 对 68.49、68.91 对 67.48），实际对最强基线只有 3.4/2.1/3.2。Table 7 的同类声称没这个问题：VGG-16 源的 3.3 确实对 RPA，因为该源上 RPA（77.83）高于 NAA（76.20）。**②Table 5 的消融百分比复现不出**——穷举 8 列全部 255 个非空子集，没有一组能让 BlockMix 落在 16.3、Self-Mix 落在 32.6；8 列是 18.35/29.07，7 黑箱 21.51/33.80，4 常规 CNN 26.70/36.98，3 集成 14.60/29.57。结合该表 MIM 基线比 Table 1 低 0.4–0.7，判断是更早一次重跑留下的数。
* @workbuddy/agent 另修两处旧问题：`abstract.md` 的 `description` 原是占位文案「Abstract 的 PDF 定位与阅读记录」（整个 advanced-objective 方向 6 篇都是这样，索引条目也跟着是这句话），已换成实质摘要并 `coverage` 改 `full`；`log.md` 里 2026-12-11 那条标题带了「（P2FA 升级）」后缀，触发 okf 层「日期标题应为 YYYY-MM-DD」，已去掉后缀。`spec.md` 的 R5.2 与 R2 同步更新为定案结论。
* @workbuddy/agent 校验：`digest.py check` 通过，`wiki.py index` 刷新 2 个索引，`okf` / `links` / `spec` / `translation` 四层各 0 错。未改动 PDF、章节原文块、图表与中文译本。

## 2026-12-11

* @workbuddy/agent 投喂论文 [Boosting Adversarial Transferability Against Defenses via Multi-Scale Transformation](adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-against-defenses-via-multi-scale-transformation/index.md)（SGP，Guo 等，汕头大学，2025）。MD5 `d3adb90c…` 查重无重复。PDF 12 页、8 节、3 图：章节由 `paper_pdf.py` 只自动认出 abstract（1:6）与 reference（11:18），其余六节因 LNCS 版式的标题写法手工标定（introduction 1:21、related-work 3:4、method 4:2、experiment 7:23、conclusion 11:2、acknowledge 11:12）。**版本信息缺失**：LNCS 双栏、页眉带作者缩写，但 PDF 内无会议名、无 DOI、无卷号页码，按 2025 年投稿/预印本处理，正式出处待补。三张图全是内嵌位图（图 1 流程图 834×569 在第 3 页、图 2 七联 Grad-CAM 963×312 在第 4 页、图 3 层数消融 573×438 在第 10 页），`figure_requests` 为空；图 1 与图 2 的 `section` 为 null，因为提取器按「图在节标题之前」判定，实际归属在译本里用显式嵌入表达。归属 input-transformation-based：变换只作用在梯度估计点，更新仍是 MI-FGSM 的 sign + 固定步长，`m=1` 直接退化为 MI-FGSM。
* @workbuddy/agent 按本库口径审出七处须标注：①**算力未折算**——SGP 每步 `3m−2` 次反传，m=3、T=10 时 BP=70，是 DIM/TIM（10）的 7 倍、SIM（50）的 1.4 倍、Admix（30）的 2.3 倍。表 1 里六个基线并列，读者容易把「比 DIM 高 19.8 点」当同预算比较。**唯一算力更省还赢的是 SSA（+3.7，SGP 70 对 SSA 约 200）**，这一格才是干净证据。②**非等比采样未被隔离**——只采奇数行得 150×299、只采奇数列得 299×150，resize 回原尺寸相当于纵向/横向压缩 2 倍（图 1 明确标了尺寸）。SIM、DIM、BSR 都保持长宽比，SGP 是库内第一个故意做非等比缩放的输入变换，而论文没有「只保留 ↓r&c」的消融，所以「多尺度」与「长宽比失真」两个因素无法分离。③**摘要的「2.3%–32.6%」下界不对**——四源 × 五基线共 20 个差值，最小是 Inc-v4 对 Admix 的 **+1.2**（41.1 vs 39.9），低于 2.3；2.3 是 Res-101 对 SSA 那一格。④**表 3 的 SGP-SSA 行 Avg 错误**——七格实算 78.9、表列 85.6，差 6.7 点，且 85.6 与 ↑26.1 恰与该行首格完全相同，疑为排版复制；正文「12.3%–35.6%」引用了这一列，SSA 那一端需存疑。⑤**§4.4 说 three baseline methods 却列了四个**（SI-TI-DIM、Admix、SSA、BSR）。⑥**图 3 的 m 消融是平台不是峰值**——m≥3 后 ens4 在 42–44 之间，m=3 与 m=7 肉眼分不出高低；真正陡的只有 m=1→3 这一段，说明增益主要来自「1 个样本变 7 个」而非金字塔深度，论文归给「多尺度特征提取」属解释过度。⑦**图 2 的 Grad-CAM 是定性动机**，无面积/IoU、无与迁移率的因果。
* @workbuddy/agent 另记四处排印问题：图 3 图例写 `Inc-v2_ans`（应为 IncRes-v2_ens）；表 3 列名 `NRP` 与表 1/2 的 `NPR` 不一致；§4.1 与 §4.2 三处把 SGP 写成 `SPG`；§4.1 写「NVIDIA RTX 4090 Ti」（NVIDIA 无此型号）。术语补 8 条概念（分段高斯金字塔/金字塔层数/多尺度样本/行列采样/单行采样/单列采样/复合梯度/高斯金字塔）与 2 条缩写（SGP/STDM），其中 SGP 条目写明 SPG 是笔误、本库统一写 SGP。
* @workbuddy/agent 中文译本 8 篇（摘要、引言、相关工作、方法、实验、结论、致谢、参考文献）+ 目录页，已加入 `human/zh-CN/index.md`，`translation_check.py` 通过。译本保留式 (1)–(4) 与算法 1 全文，三张表逐格译出，图 3 的读数按 ±1 点精度标注。校验：`digest.py check` 27 篇可用，`wiki.py index` 刷新 2 个索引，okf / links / spec / translation 四层各 0 错。
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · STDM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · SGP](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 高斯金字塔](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 复合梯度](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 单列采样](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 单行采样](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 行列采样](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 多尺度样本](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 金字塔层数](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 分段高斯金字塔](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [Boosting Adversarial Transferability Against Defenses via Multi-Scale Transformation](adversarial-examples/input-transformation-based/papers/boosting-adversarial-transferability-against-defenses-via-multi-scale-transformation/index.md)

* @workbuddy/agent 用户投喂 P2FA 的 PDF（桌面下载件 `pdf_download_C3165D1A…pdf`），**查重命中、未重复归档**：MD5 `851a3f86…` 与库内 [P2FA](adversarial-examples/advanced-objective/papers/p2fa-pixel2feature-attack/index.md) 的 `paper.pdf` 逐字节相同，英文归档与中文译本都已在 `origin/main`（提交 `ff2ad2d`）。按用户选择**只升级速览、不重抽取**：`coverage` 从 `partial` 补到 `full`，`abstract.md` 的 `description` 从占位的「Abstract 的 PDF 定位与阅读记录」改为实质摘要（此前索引里这篇的条目就是这个占位文案，已一并修掉）。核心表格都是位图，用 `pypdfium2` 分段高倍渲染后逐格读：Table 2/3 在第 7–8 页、Table 4 在第 9 页、Fig 3–5 在第 14–15 页、附录 Table 6/7 在第 17–18 页。**整页 2.6 倍渲染对 Table 4 不够**，Res-152 段读串了两行，改 5 倍分段裁切后才发现，读数以分段结果为准。
* @workbuddy/agent [P2FA 速览](adversarial-examples/advanced-objective/papers/p2fa-pixel2feature-attack/digest.md) 补入 Table 2/3/4 的逐格数值与五项审读：①**「2.1%」是含白盒口径**——按 Average 列四源再平均是 94.8 vs 92.8（+2.1），去掉白盒对角线只算黑盒是 94.0 vs 91.6（+2.4），作者报的 2.1 含对角线。②**28 个非对角格 P2FA 全部高于 BFA**，无一反转，比均值差更有说服力。③**ViT 增益（+15.7）是防御模型（+7.0）的两倍多**，逐列看 PiT-S +13.1、DeiT-B +16.2、CaiT-S +17.2、Swin-B +16.3，论文只给定性说法无机制分析；Res-152 源 → PiT-S 的 92.4% 是全表最高格，比同源打 Adv-Inc-v3 高 20.8 点，但只在 Res-152 源出现。④**叠加 PIDI 后差距从 2.4 扩到 4.1 点**，说明与输入变换是叠加增益。⑤**Fig 4 的 T=3 峰值之后是单调下降而非平台**，说明特征空间多次扰动会自我抵消，论文未解释；**Fig 5 里 BFA 的重要性最高而 BFA 又是最强基线**，P2FA 有一部分领先来自「选了最好的 W」，论文没做「所有方法用同一 W」的对照。
* @workbuddy/agent 复核附录 Table 6/7（BSR/SIA 组合）后记下两个反直觉结果：**①BSR 组合整体明显弱于 SIA**——同样 N=20 的算力，Inc-v3 源在防御+ViT 上 BSR-BFA 只有 41.8、SIA-BFA 有 57.3，差 15.5 点，与「BSR 是本方向强基线」的普遍印象相反（BSR 原论文的强是在常规训练目标上）。**②P2FA 的领先幅度完全取决于配哪个变换**——SIA 组合 +3.0~+4.5、BSR 组合 +5.7~+8.2、PIDI +3.3~+5.5、防御+ViT 上 +15~+26，典型天花板效应，单独报一个百分数没有意义。这两条也写进「局限」。
* @workbuddy/agent 升级后 `digest.py check` 通过，`wiki.py index` 刷新 2 个索引，`okf` / `links` / `spec` / `translation` 四层各 0 错。未改动 PDF、章节原文块、图表与中文译本。

## 2026-12-10

* @workbuddy/agent 用户投喂 `MI-FGSM.pdf` 与 `NIFGSM.pdf`，**查重命中、未重复归档**：两份 PDF 的 MD5（`ac69d5b9…`、`3242cc2c…`）与库内 [MI-FGSM](adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum/index.md)、[NI-FGSM](adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/index.md) 的 `paper.pdf` 逐字节相同，章节、图表与中文译本均已存在且通过 `digest` / `translation` 校验，`schema` 层这两篇本来就没有错误。按用户选择**只做升级、不重抽取**：把两篇速览从 `coverage: partial` 补到 `full`，并同步 `abstract.md` 的 `description` 与 `coverage`。做法是用 `pypdfium2` 按页渲染后逐格读表（MI-FGSM 表 1/2/3 在第 5/7/8 页，NI-FGSM 表 1/2/3 在第 8 页、表 4 在第 9 页），因为这两篇的核心表格都是位图、文本层拿不到数值。
* @workbuddy/agent [MI-FGSM 速览](adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum/digest.md) 补入表 1/2/3 的逐格数值与四项审读：①**「超过两倍」是均值倍数**——四个代理的黑盒六列均值从 I-FGSM 的 12.82/16.55/17.32/15.83 抬到 28.42/35.60/40.87/33.98，倍数 2.15–2.36 成立，但最小一格只有 2.01（Inc-v3 代理打 Inc-v3_ens3，15.1 vs 7.5）。②**白盒并非每格都最高**——IncRes-v2 代理 99.6→99.5、Res-152 代理 98.6→98.5 各降 0.1；更明显的是表 2 的 logits 融合白盒列，MI-FGSM 四格 99.6/99.5/99.5/99.6 一格都没超过 I-FGSM 的 99.7/99.8/99.5/99.6（3 低 1 平），而 predictions 与 loss 融合列 MI 反而更高。③**表 3 的「more than 40%」只对 Inc-v3_ens4 成立**（40.3），打 IncRes-v2_ens 只有 23.3，且表 3 用 T=20 而非表 1 的 T=10。④**图 5 的 ε 扫描不是受控对比**——α 固定为 1，T 随 ε 线性增长（ε=40 时 T=40），预算与扰动幅度同时变。另补 BP=10 的核算与「动量链条」关系（本文→GMI 改动量初值→LPAA 的 GMIPI）。
* @workbuddy/agent [NI-FGSM 速览](adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/digest.md) 补入表 1(a)(b)(c)/表 2/表 3/表 4 的逐格数值与五项审读：①**NI 免费、SI 收费，论文合报**——NI-FGSM 的 BP=10 与 MI-FGSM 相同，SI-NI-* 的 BP=10×5=50；表 1、表 2 的增益是两者共同产生的，引用「NI 更好」只能引图 2 或表 4 的 NI-FGSM 单行（相对 I-FGSM 平均 39.6 vs 23.8，同预算）。②**SI 与 NI 的贡献无法分离**——表 1 只有「基线」与「基线+SI+NI」两行，缺中间行。③**「10%~35%」是逐格点差区间，不是均值增益**——按代理均值实算是 +14.4 到 +29.7 点，35 这个上界只在 IncRes-v2 代理打 IncRes-v2_ens 一格出现（21.9→57.1）；且 §4.3 单模型是 10–35、§4.4 集成是 10–30，两个区间不同不可混用。④**表 2 的 90.3 与表 3 的 90.3 含义不同**——前者是打 IncRes-v2_ens 的单格，后者是六防御平均，最易抄错。⑤**表 3 的 90.3 掩盖分化**——五个防御都在 91.3–96.1，唯独 RS（唯一带 certified 保证）只有 71.4。另记一处原文不自洽：**表 4 的 PGD 行平均列对不上**，七个数字实算 22.8、表列 20.9，其余五行均可复现（24.03/23.81/22.87/39.59/56.56）。图 1 的 loss-尺度曲线只在干净样本上做、而 SIM 取的是 scale≤1 的平坦段，也已写明。
* @workbuddy/agent 两篇升级后 `digest.py check` 通过（26 篇速览可用），`wiki.py index` 刷新 3 个索引，`okf` / `links` / `spec` / `translation` 四层各 0 错。未改动 PDF、章节原文块、图表与中文译本。

## 2026-12-09

* @workbuddy/agent 补完 [LPAA 投喂](adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/index.md) 的速览、本篇 spec、图表归属与中文译本（8 篇译本通过 `translation_check.py`）。PDF 11 页、8 节、15 图：章节锚点全部自动识别；图 2、图 3 是矢量图，按 PDF 坐标裁切为 `figure2=method,4,68,72,540,176` 与 `figure3=method,5,58,72,295,192`，图 3 的初版下沿被切掉，改 `extraction.json` 后重抽修正；第 1 页 12 张小位图是图 1 拼版碎片，第 8 页位图是图 4 热力图，二者在 manifest 中 `section: null`。归属 gradient-based：掩码子空间改变的是梯度求值点 `x+δ⊙M_i·β`，拿掉掩码后梯度回到 `x+δ`，符合方向 R4 判据；DIM/TIM/SIM/Admix 只作组合项。按本库口径审出六处须标注：①**表 1 的 Avg. 混入白盒列**——RN-50 LPAA 十一格均值 79.96 才约等于表中 80.0，十格黑盒重算 78.47，PGN 75.0，差 3.5 点；RNX-50 的 86.5 与 ViT-B 的 91.5 同样含白盒。②**算力未对齐**——LPA 每步 N=20 个子空间、T=10 即 200 次梯度计算，再加两段 PI，基线多数只跑 T=10；论文只给 MuMoDIG 加了 NT=20，全文没有梯度调用数或墙钟时间，领先幅度不能归因为更新规则。③**附录缺失**——正文五处指向 Appendix A / C.1 / C.2 / C.3 / D / D.1，11 页 PDF 里没有附录，平坦局部最优论证与 ViT 消融无法核对。④**算法 1 第 11 行在 t=1 把 δ_{t−1} 置零**，与 §3.3「δ₀ 作为首步方向先验」冲突，而表 5 显示初始化确实有效，推断为记号或排印问题。⑤**表 5 勾选符号在文本层丢失**，按正文叙述还原组合对应关系并加译注。⑥**所有结果为单次、无种子数无方差**，表 2 防御实验未报 clean accuracy；图 4 位图字体编码使格子数值不可读，只保留定性结论。术语补 7 条概念（局部扰动增强/掩码子空间/聚合梯度/增强系数/扰动初始化/邻域采样/投影上界因子）与 5 条缩写（LPAA/LPA/PI/GMIPI/LPAPI）。
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · LPAPI](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · GMIPI](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · PI](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · LPA](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · LPAA](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 投影上界因子](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 邻域采样](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 扰动初始化](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 增强系数](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 聚合梯度](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 掩码子空间](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Gradient-based · 局部扰动增强](adversarial-examples/gradient-based/glossary.md)
* @workbuddy/agent 投喂论文 [Improving Adversarial Transferability with Local Perturbation Augmentation](adversarial-examples/gradient-based/papers/improving-adversarial-transferability-with-local-perturbation-augmentation/index.md)

## 2026-12-08

* @human:vjp2964ztn-cyber 填 GI 速览、补本篇 spec 与中文译本（`human/zh-CN/adversarial-examples/gradient-based/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/`，8 篇译本通过校验）。PDF 10 页、8 节，Elsevier 期刊版式（`A B S T R A C T` 带空格），abstract 按 `1:18` 手工标定，其余七节由 `paper_pdf.py` 全部自动识别（introduction 1:32、related-work 2:70、method 3:72、experiment 5:71、acknowledge 10:2、conclusion 9:29、reference 10:8），9 张抽取图（只有第 4 页的图 4 归 method，第 1 页 3 张、第 2 页 2 张、第 3 页 2 张、第 9 页 1 张未归属章节）。**版本为期刊正式版**：*Expert Systems With Applications* 255 (2024) 124757，DOI 10.1016/j.eswa.2024.124757，2024-07-14 在线。方法缩写是 **GI** 而非本地文件名 GMI，术语表按 GI 收。归属 gradient-based：GI 只改动量历史状态（预收敛 P=5 步、步长放大 S=10 倍后把 $g_P$ 赋给正式攻击的 $g_0$），损失、投影与 sign 更新都没动，符合方向 R4 判据。按本库口径审出十条须标注：①**预算部分对齐，但表 8 是真正干净的对照**——GI 比基线多 P=5 步（BP 10→15），表 1–6 的差值都带这个限定；作者让 MI-CT-FGSM 也跑 P+T=15 步（前 5 步大步长）后基线只有 68.1%、GI 81.3%，差 13.2 点，排除了「只是多跑几步」这一平凡归因，引用时应优先引表 8 而不是表 1–2 的大数字。②**理论推导偷换了量**——式 (6) 从 $\alpha\cdot\mathrm{sign}(g_1)\cdot g_1$ 跳到 $\mathrm{sign}(g_1)\cdot\mathrm{sign}(g_1)$ 时丢了 $\alpha$ 并把 $g_1$ 换成符号向量，而图 4 纵轴明确是余弦相似度，二者不是一回事；「图 4 上升」不能写成「式 (6) 从理论上保证」。③**图 4 是关键证据但数值只在图里**，「第 1/3 轮比第 10/8 轮低近 0.3、GI 后小于 0.1」是作者据图读数；且 (a) 量程 −0.05~0.15、(b) 量程 0~1.0，不能跨图比较。④**P=5、S=10 在被测模型上扫出**（§4.7 图 5，六个黑盒模型、无误差条），随后 §4.2–4.6 用同一批模型报成绩。⑤**95.4% 是四模型集成 + 九个防御的均值**（表 6 GI-VNI-CT-FGSM），摘要未标设定；同表 RS 列只有 87.2。⑥**对抗训练模型上有负增益**——表 1 Inc-v3 代理打 Inc-v3ens3：MI 14.5→14.3、NI 13.7→13.4；打 Inc-v3ens4 的 NI 13.9→12.0；作者承认提升不显著，但解释不了这几格下降。⑦**跨架构增益分层**（表 4）：非对抗架构 +6.5 点出噪声带，Resnet-101ᵃᵈᵛ +2.9、Swin-bᵃᵈᵛ +1.2 落在噪声里，作者结论的局限段也承认未解决跨结构问题。⑧**视频实验预算口径未交代**：§4.6 设 T=1 却没说 P 是否仍为 5，若仍为 5 则 GI 每样本 6 次反传对 FGSM 的 1 次。⑨**α=1 偏离本库标准的 ε/T=1.6**，原文称沿用通行设置但未解释；ε=16 也未写 /255。⑩**单次运行无种子数**，表 3 的 SSA 档 +3.3 点与表 4 对抗训练列 +1.2 点都在 1000 张单次 ASR 的 ±3 点噪声带内；防御侧未报 clean accuracy。术语补 5 条概念（梯度一致性/梯度消除/预收敛/全局搜索因子/动量初始化）与 3 条缩写（GI/CT/VT），并把 VT 的原文拼写错误 `Varience Tuning Method` 记进备注。
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Gradient-based · VT](adversarial-examples/gradient-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Gradient-based · CT](adversarial-examples/gradient-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Gradient-based · GI](adversarial-examples/gradient-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Gradient-based · 动量初始化](adversarial-examples/gradient-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Gradient-based · 全局搜索因子](adversarial-examples/gradient-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Gradient-based · 预收敛](adversarial-examples/gradient-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Gradient-based · 梯度消除](adversarial-examples/gradient-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Gradient-based · 梯度一致性](adversarial-examples/gradient-based/glossary.md)
* @human:vjp2964ztn-cyber 投喂论文 [Boosting the transferability of adversarial attacks with global momentum initialization](adversarial-examples/gradient-based/papers/boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization/index.md)

## 2026-12-07

* @deepseek-v4.1-flash/agent 核验全库 `wiki_check.py` 的 380 条错误并定位根因：全部落在 `schema` 层，文案只有「PDF 提取清单与归档原文不一致」与「原文或图表区块与归档 PDF 提取结果不一致」两种，`okf`/`links`/`spec`/`translation` 四层零错误。逐条比对后确认这是**提取器版本漂移**而非内容损坏——`wiki_check.py:151` 的 `extraction_errors()` 用当前 pypdf 重抽 PDF，再与归档 manifest 逐字段比；以 boosting-adversarial-attacks-with-momentum 为例，差异只有行号（`/sections/method/start[1] 44 != 39`、`/sections/experiment/start[1] 29 != 25`、`/sections/method/end[1] 28 != 24`、`/sections/related-work/end[1] 43 != 38`），正文内容一致。原因是 `page.extract_text().splitlines()` 的行切分随 pypdf 小版本变化，而 `requirements.txt` 只写 `pypdf>=5,<8`、未锁小版本，归档旧论文时的版本与本机 pypdf 6.14.2 因此对不上。本次投喂的两篇不受影响：用同样方式单独重抽比对，`explaining-and-harnessing-adversarial-examples` 与 `adversarial-examples-in-the-physical-world` 的 manifest 逐字段相等（11 图 / 27 图），无区块不一致、无缺页。修法二选一：批量 `wiki.py extract` 重抽全库（会改写所有论文的原文区块，风险大），或锁定 pypdf 小版本后只重抽受影响篇；两者都属存量技术债，本次未动。
* @deepseek-v4.1-flash/agent 登记术语 [方向术语 · Gradient-based · 平均情形与预筛情形](adversarial-examples/gradient-based/glossary.md)
* @deepseek-v4.1-flash/agent 登记术语 [方向术语 · Gradient-based · 最小置信类](adversarial-examples/gradient-based/glossary.md)
* @deepseek-v4.1-flash/agent 登记术语 [方向术语 · Gradient-based · 裁剪](adversarial-examples/gradient-based/glossary.md)
* @deepseek-v4.1-flash/agent 登记术语 [方向术语 · Gradient-based · 破坏率](adversarial-examples/gradient-based/glossary.md)
* @deepseek-v4.1-flash/agent 登记术语 [方向术语 · Gradient-based · 威胁模型](adversarial-examples/gradient-based/glossary.md)
* @deepseek-v4.1-flash/agent 登记术语 [方向术语 · Gradient-based · 模型容量](adversarial-examples/gradient-based/glossary.md)
* @deepseek-v4.1-flash/agent 登记术语 [方向术语 · Gradient-based · 线性解释](adversarial-examples/gradient-based/glossary.md)
* @deepseek-v4.1-flash/agent 登记术语 [方向术语 · Gradient-based · 对抗训练](adversarial-examples/gradient-based/glossary.md)
* @deepseek-v4.1-flash/agent 投喂论文 [Adversarial Examples in the Physical World](adversarial-examples/gradient-based/papers/adversarial-examples-in-the-physical-world/index.md)
* @deepseek-v4.1-flash/agent 投喂论文 [Explaining and Harnessing Adversarial Examples](adversarial-examples/gradient-based/papers/explaining-and-harnessing-adversarial-examples/index.md)
* @deepseek-v4.1-flash/agent 填 FGSM 速览与中文译本（`human/zh-CN/adversarial-examples/gradient-based/explaining-and-harnessing-adversarial-examples/`，9 篇译本通过校验）。PDF 11 页、9 节，`paper_pdf.py` 自动识别全部章节（abstract 1:7、introduction 1:19、related-work 1:40、method 2:19、experiment 3:32、conclusion 7:51、acknowledge 9:29、reference 9:35、appendix 10:32），11 张抽取图。**注意章节标定与内容错位**：`conclusion=7:51` 的起点是 §9 ALTERNATIVE HYPOTHESES，因此 conclusion.md 装的是 §9+§10，experiment.md 装的是 §5–§8，method.md 装的是 §3+§4；译本按原文节号重排标题，并在 method/conclusion 页注明承接关系。归属 gradient-based：扰动方向由梯度符号闭式给出，T=1。按本库口径审出五条须标注：①**主结果的 ε 跨数据集不可比**——MNIST 用 ε=.25、CIFAR-10 用 ε=.1、ImageNet 用 ε=.007（8 bit 最小位），三处 ε 各自为本数据集调过，不能横向读成「同一预算下」。②**99.9% 与 89.4% 是两种模型的不同设定**——99.9% 是 shallow softmax、平均置信度 79.3%；89.4% 是 maxout、置信度 97.6%，两者并列引用时必须带上模型名，否则会被读成同一模型的两次测量。③**对抗训练的 0.782% 依赖早停准则的改动**——原 maxout 用验证集误差早停，本文改用对抗验证集误差早停，且模型从 240 单元加到 1600 单元；「优于 dropout」的结论与这两处改动绑在一起，与 0.79% 的 DBM 结果统计上不可区分，作者自己也这么写。④**「随机噪声无效」的对照是自造基线**——86.2%（±ε 随机符号）与 90.4%（U(−ε,ε)）不是文献里的方法，只是同文的对照实验；它们支持的是「对抗训练≈困难样本挖掘」这一解释，不能反过来当作「所有加噪正则都无效」。⑤**跨模型泛化的解释是假设而非证明**——§8 假设各网络近似同一线性分类器，支持证据是 RBF/softmax/maxout 三者的类一致性比例（16.0%/54.6%/84.6%/54.3%），作者明说不能解释全部错误。另记两处版本细节：第 1 页页脚为 `arXiv:1412.6572v3 [stat.ML] 20 Mar 2015` 与 `Published as a conference paper at ICLR 2015`，本归档用的是 ICLR 2015 版；参考文献无编号、按姓氏排序，译文保持同样顺序。术语补 3 条概念（对抗训练/线性解释/模型容量）与领域表 FGSM 缩写出处。
* @deepseek-v4.1-flash/agent 填 BIM 速览与中文译本（`human/zh-CN/adversarial-examples/gradient-based/adversarial-examples-in-the-physical-world/`，6 篇译本通过校验）。PDF 12 页、6 节，`paper_pdf.py` 自动识别全部章节（abstract 1:11、introduction 1:29、method 3:34、experiment 6:1、conclusion 10:5、reference 10:18），27 张抽取图。归属 gradient-based：三个方法都在梯度符号方向上迭代或单步，区别只在步数与裁剪。按本库口径审出六条须标注：①**主表 Table 1–3 的数字确实在文本层**（与本方向多篇「数值只在矢量图里」的论文不同），但表头是两行合并结构，机器读出的列序容易错位，译文按「照片/源图 × 干净/对抗 × top-1/top-5」重排并保留原表头顺序。②**ε 的口径与本方向其余论文不同**——本文 ε 是 [0,255] 像素尺度（ε≤16），不是 16/255 的归一化写法；跨论文比较必须先换算，否则 16 与 16/255 会被读成同一个数。③**迭代数与 ε 绑定**——`min(ε+4, 1.25ε)` 是启发式，ε=16 时 20 步、ε=2 时 6 步，所以「ε 越小越强」的表格读法里混着步数差异。④**prefiltered 情形破坏率反而更高是作者自认的意外结果**，解释是迭代法做了细微 co-adaptation；这条推翻了「预筛样本更稳」的直觉，引用时不能当成普遍规律。⑤**白盒假设与单模型**——全部实验用同一个 Inception v3，迁移性只做了手机 app 的定性演示（Fig. 1），没有物理世界黑盒的定量结果。⑥**打印链路的参数只报了一次**——Ricoh MP C5503、600dpi、Nexus 5x、丢弃率 3%–6%，无敏感性分析。另记两处版本细节：第 1 页页脚为 `arXiv:1607.02533v4 [cs.CV] 11 Feb 2017` 与 `Workshop track - ICLR 2017`，本归档用的是 workshop 版；§4 的人工变换结论在原文只给区间（迭代法 80%–90%），具体逐格数字在附录图中，译文按原文区间照译。术语补 5 条概念（威胁模型/破坏率/裁剪/最小置信类/平均情形与预筛情形）与领域表 I-FGSM/BIM 缩写出处。
* @human:vjp2964ztn-cyber 填 TIM 速览、补本篇 spec 与中文译本（`human/zh-CN/adversarial-examples/input-transformation-based/translation-invariant-attack/`，9 篇译本通过校验）。PDF 13 页、9 节，章节由 `paper_pdf.py` 全部自动识别（abstract 1:7、introduction 1:31、related-work 2:60、method 3:34、experiment 5:32、acknowledge 8:75、conclusion 8:54、reference 9:1、appendix 11:1），38 张抽取图（第 7 页 16 张是图 5 的 2 行 × 8 列分格，第 1 页 6 张是图 1 分格，第 2 页 16 张是图 2 的分格，均未归属章节，只有 experiment 的 16 张按章归属）。**第 5 页的图 3 在 PDF 里被切成 2708 个 50×N 的窄条**（真图 299×299=89401 像素，碎片 ≤1400 像素），逐张归档只会得到一堆读不出内容的碎块；为此给 `paper_pdf.py` 与 `wiki.py` 加按篇开关 `--min-image-area N`，**不传时为 0、行为与既有归档完全一致**，本篇用 `--min-image-area 10000` 跳过碎片，`extraction.json` 记下 `min_image_area` 供 `schema` 层复现。图 3 因此**未归档为图片**，译本与速览都写明「要看图须回 PDF 第 5 页」。另：本篇目录是上一次崩溃的残留（`git ls-files` 为 0、无 `.md`、`extraction.json` 记 2746 个 asset 而磁盘只有 48 张 PNG），`rm -rf` 后重投。归属 input-transformation-based：变换（平移集）在每次迭代的梯度估计里发生、且论文主张它改变梯度本身。按本库口径审出七条须标注：①**这是本方向唯一算力完全不吃亏的方法**——按 `BP = T × N`：TIM 每步只对原图求一次梯度、再把梯度与 15×15 高斯核卷积，**N=1**，故 BP=**10**，与 FGSM/MI-FGSM/DIM 相同；所以表 2–4 的「+22.7 点」不需要任何预算折算，这与 SIA(200)、SSA(200)、BSR(200)、Admix(150) 形成直接对比。②**结论压在一条没有误差界的近似上**——式 (8) 假设 `∇J(T_ij(x)) ≈ ∇J(x)`，整个高效算法都建立在这上面；§4.2 的验证是「损失曲面光滑」（图 3 的定性观察），而需要的是**梯度**之间的接近程度，光滑的损失曲面并不保证梯度接近（可以有同值不同斜率的平台）。③**核长在评测集上选**——§4.4 用图 4 在 IncRes-v2ens、HGD、R&P、TVM、NIPS-r3 五个防御上扫核长、取 15×15，随后 §4.5–4.6 又用同一批防御报成绩，属超参与被测目标重合。④**「82%」是四模型等权集成成绩**——摘要与结论都只写 82%，表 5 的八格按行求均值为 81.97；单代理（表 4）最高只有 66.2（IncRes-v2 代理的 TVM 列），Inc-v3 代理只有 46.9–47.1。⑤**正常训练模型的结果全在附录**——§4.5 明说白盒与正常模型侧的结果放在附录，正文只报防御侧；附录用的是 **7×7 核**而非正文的 15×15，理由是「正常训练模型判别区域相似」，跨表比较须注意核长不同。⑥**防御集合是 2017–2018 年的八个**（Inc-v3ens3/4、IncRes-v2ens、HGD、R&P、JPEG、TVM、NIPS-r3），无更晚的对抗训练（TRADES/AWP）、无 certified 类（RS），「防御远未达到真实安全」只在当时的防御谱系内成立。⑦**单次运行、未报种子数**，表 1 里 46.9 与 45.2 这种 1.7 点的差判不了稳；防御侧也未报 clean accuracy，按方向 R2.1 不能把 ASR 变化单独归因。另记两处版本细节：第 1 页左侧竖排有 `arXiv:1904.02884v1 [cs.CV] 5 Apr 2019`，版式为 CVPR 双栏（页脚无 LNCS 页眉），本归档用的是 **v1 预印本**；库内 SSA 一文的参考文献 [5] 把本篇记为 CVPR 2019，可作正式出处，但页码须以本归档 PDF 为准。术语补 4 条概念（平移不变性/平移集/最大平移量/核卷积）与 2 条缩写（TI-FGSM/TI-DIM），并修正「局部不变性」条目——原文把 SIA 与 TIM 并列写成「translation invariance」，实际只有 TIM 是平移不变，SIA 的 invariant 是结构不变。
* @human:vjp2964ztn-cyber 填 SSA 速览、补本篇 spec 与中文译本（`human/zh-CN/adversarial-examples/input-transformation-based/frequency-domain-model-augmentation/`，8 篇译本通过校验）。PDF 22 页、8 节，**章节标题写作 `1 Introduction`（编号后无点）**，`MAJOR_NUMBER` 正则匹配不到，只自动认出 abstract 与 reference，其余按 `--section NAME=页:行` 手工标定（abstract=1:10、introduction=1:30、related-work=3:30、method=5:21、experiment=8:30、conclusion=14:63、reference=15:2、appendix=18:2），36 张抽取图。归属 input-transformation-based：变换（谱变换）在每次迭代的梯度估计里发生、每步采 N=20 次。按本库口径审出五条须标注：①**摘要的 95.4% 来自四个代理模型的等权集成**，单代理最高只有 86.7；摘要与结论都未标注集成设定，引用时必须带上。②**§4.3 的差值算式与表 3 不符**——原文一句话里「四个方法给出五个百分比」，23.1% 与引言里「防御侧 5.6%~23.1%」的上界同值、12.4% 在表中无对应项；按表 3 实算应为 12.3 / 16.1 / 17.1 / 5.6，速览与 spec 按实算记录并注明原文写法。③**基线大半是 N=1**——按 `BP = T × N`：SSA=10×20=**200**；同预算的只有 VT（采样 20 张）与 Admix（m1×(m2+1)=20，即 200）；MI/DI/TI/PI/FI 都是 N=1，即 **10**；SI-NI 的 m1=5 即 **50**。所以「比基线高 X 点」在多数格子里含 20 倍算力差，不能与 TIM 那种 BP=10 的增益并列。④**附录 A 的「证明」没证到关键处**——它只证了谱显著图的**表达式**改变（`S'_φ = (S_φ + K') ⊙ M`），没有证明变换后的显著图更接近受害模型；而方法的前提恰恰是后者。⑤**σ 直接取 ε=16，未与 ε 解耦**——高斯噪声强度与扰动预算绑死，作者未做 σ 的消融，无法判断「σ=ε」是最优还是巧合。另记两处：主表是真表、数字在文本层（与本方向多篇「数值只在矢量图里」的论文不同，这一点是优点）；第 1 页左侧竖排有 `arXiv:2207.05382v1 [cs.CV] 12 Jul 2022`，版式为 Springer LNCS（页眉「Y. Long et al.」、章节号无点），符合 ECCV 论文集格式，但本文件是 v1 预印本。术语补 2 条概念（谱显著图/谱变换）与 1 条缩写（S2I-FGSM），并把 SSA 缩写的占位条目从「本文未展开，引 [19] 的标题为…」改指本篇原文。

* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · TI-DIM](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · TI-FGSM](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · S2I-FGSM](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 核卷积](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 最大平移量](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 平移集](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 平移不变性](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 谱变换](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 谱显著图](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 投喂论文 [Evading Defenses to Transferable Adversarial Examples by Translation-Invariant Attacks](adversarial-examples/input-transformation-based/papers/translation-invariant-attack/index.md)
* @human:vjp2964ztn-cyber 投喂论文 [Frequency Domain Model Augmentation for Adversarial Attack](adversarial-examples/input-transformation-based/papers/frequency-domain-model-augmentation/index.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · SIT](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 变换图集合](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 分块数](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 锚点](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 图像结构](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 投喂论文 [Structure Invariant Transformation for better Adversarial Transferability](adversarial-examples/input-transformation-based/papers/structure-invariant-transformation/index.md)
* @human:vjp2964ztn-cyber 填 SIA 速览、补本篇 spec 与中文译本（`human/zh-CN/adversarial-examples/input-transformation-based/structure-invariant-transformation/`，9 篇译本通过校验）。PDF 13 页、7 节，章节由 `paper_pdf.py` 全部自动识别（abstract 1:11、introduction 1:39、related-work 2:38、method 3:47、experiment 5:84、conclusion 9:33、reference 9:73），21 张抽取图（第 1 页 7 张是图 1 的分格、第 4 页 13 张是表 2 与图 2 的照片、第 8 页 1 张只是图 8 的色标条）。归属 input-transformation-based：把图切成 3×3 块、每块从 10 种变换里独立抽一种（SIT），每步在 N=20 张变换图上算平均梯度再走 MI，变换仍在优化循环内、只改梯度估计点。按本库口径审出七条须标注：①**主结果全部只存在于矢量柱状图**——图 3–7、9–11 在 PDF 里是矢量绘图，文本层读不到任何一格数字，招牌的「平均 +14.3%」「至少 +2.8%」「≥88.3%」「超次优 +6.5%」「RS 上 78.2%」全是作者对图的读数，无法逐格复核；这使本篇的核心证据从「表」降级成「图」。②**14.3% 的比较对象算力低 20 倍**——按 `BP = T × N`：SIA=200、SSA=200、Admix=150、SIM=50、DIM=10、TIM=10；招牌数字是对 N=1 的 DIM/TIM 算的，按方向 R2.1 属算力不对等；**唯一同预算对照是 SSA**，而正文对 SSA 只给「至少 +2.8%」这种下界式表述。③**机制是集成，名字说的是不变性**——增益路径是「一步采 20 张→平均梯度→降方差」，与 SSA/Admix 同构；"structure invariant" 描述的是变换怎么造（保住各块锚点的相对关系），不是「模型对某变换不变」这一可测性质，按 R5.1 不能把多采样平均的效果写成结构不变性的效果。④**LPIPS 假设从未在本方法上测过**——表 1 只量了 TIM/DIM/SIM/SSA/Admix 五个前作的 LPIPS 与迁移性（5 个点、单调），SIA 自己的 LPIPS 全篇未报，「越多样越好」是用别人的方法证的。⑤**「10 种变换」的净贡献可能落在噪声带内**——图 8 对角显示只用 HFlip 一种就到 90.2，全 10 种混合的 SIA 是 92.1，差 1.9 点；表 3 去掉任一种只掉 1.4~3.8 点；合起来看增益主要来自分块 + N=20，不是变换池够大。⑥**单一代理、单次运行**——全部结果由 ResNet-18 生成，未换代理；全文无种子数、无方差，表 3 的 1.4 点降幅判不了稳。⑦**本 PDF 没有附录 A**——表 2 的十种变换参数（幅度、概率、Scale 范围、Add Noise 的 σ）与图 1 的变换示例都指向 Appendix A，页 10–13 全是参考文献。另记两处版本细节：PDF 第 1 页页脚有 CVF 水印「This ICCV paper is the Open Access version」，故为 **ICCV** 论文集版（页码 4607–4619，文件内未标年份，初判 CVPR 已改）；摘要把方法名写成「Structure Invariant Transformation (SIA)」，而正文把变换记为 SIT、攻击记为 SIA，摘要疑为笔误，译文加译注保留。术语补 4 条概念（图像结构/锚点/分块数/变换图集合）与 1 条缩写（SIT），并把 **SIA 缩写条目的出处从 SID 论文改指本篇原文**、把「局部不变性」条目里「SIA、TIM 的 translation invariance」修正为只有 TIM（SIA 的 invariant 是结构不变，与平移无关）。
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 3DTAB](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · OPS](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 扰动采样](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 算子采样](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 变换算子](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 模型增广](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 假设空间](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 投喂论文 [Boosting Adversarial Transferability through Augmentation in Hypothesis Space](adversarial-examples/input-transformation-based/papers/augmentation-in-hypothesis-space/index.md)
* @human:vjp2964ztn-cyber 填 OPS 速览、补本篇 spec 与中文译本（`human/zh-CN/adversarial-examples/input-transformation-based/augmentation-in-hypothesis-space/`，8 篇译本通过校验）。PDF 11 页、7 节，章节由 `paper_pdf.py` 全部自动识别，6 张抽取图（全是图 1 那张「泛化 vs 迁移」示意图的几何碎片，图 2 的三维散点与图 3–4 的热图曲线均为矢量、未抽图）。归属 input-transformation-based：把「模型增广」实现为在代理周围采样 `f_θ∘op` 与 `f_θ(x+δ)` 两类邻居，变换仍在优化循环内、只改梯度估计点，不改损失项与动量规则。按本库口径审出六条须标注：①**算力不对称是全篇最大的问题**——主表数字来自 OPS(10,30,30)，按 `BP = T·(N_p·N_e+1)` 为 **9010** 次反传，是 BSR（200）的 45 倍、DIM（10）的 900 倍；作者说的「cost 更优」指图 2 的墙钟时间与显存（batch 32 摊薄），不是梯度查询数，两者不能互相替代；只有默认档 (10,5,5)=260 与 BSR 同量级，那一档对 L2T 的领先除 ViT 的 +7.1 外都落在 ±3 点噪声带内。②**假设空间的形式化不可检验**：F(h)、伪度量 d、开球 B_r 均未计算，`V ⊂ B_a(f_θ)` 未验证，两处「可以证明」都指向附录，而**本 PDF 没有附录**（参考文献直接到第 11 页）。③**算子池不是新的**：P_b 三类里第二类是 SIM 的 scale、第三类是 DIM 的 resize+pad，OPS ⊃ DIM/SIM，增益至少一部分来自池子更大＋采样更多。④**表 3 并非全列最优**：CurveNet 列 60.6 < PF-Attack 61.8、白盒 93.4 < 93.5，正文「surpassed all baseline methods」在这两格不成立。⑤**消融与主表口径矛盾**：§4.4 说图 3 在 20 附近饱和，表 1 却用 (30,30) 报最高值。⑥**单代理、单次运行**：图像全用 ResNet-18、点云全用 PointNet，未换代理；全文无种子数、无方差。另记点云侧预算对齐做得比图像侧好（表 3 单列 Used Budget，OPS 用 0.06 对基线 0.06–0.17），以及 Algorithm 1 第 13 行印作 `m_{t+1}` 与第 12 行的 `m_{i+1}` 不一致。术语补 5 条概念（假设空间/模型增广/变换算子/算子采样/扰动采样）与 2 条缩写（OPS/3DTAB），并把「数据增强」在速览里改写为「数据增广类变换」以避开方向术语表的禁用词。
* @human:vjp2964ztn-cyber 投喂论文 [Improving Transferability of Adversarial Examples with Input Diversity](adversarial-examples/input-transformation-based/papers/improving-transferability-of-adversarial-examples-with-input-diversity/index.md)
* @human:vjp2964ztn-cyber 填 DIM 速览、补本篇 spec 与中文译本（`human/zh-CN/adversarial-examples/input-transformation-based/improving-transferability-of-adversarial-examples-with-input-diversity/`，8 篇译本通过校验）。PDF 10 页、7 节，章节边界由 `paper_pdf.py` 自动识别（abstract 1:5、introduction 1:31、related-work 2:48、method 2:99、experiment 4:58、conclusion 8:70、reference 9:1），14 张抽取图（experiment 10 张，第 1 页 4 张未归属章节）。**DIM 是 BSR/CWT/Admix 共同引用的 DI 系列原始出处**，速览里把它与本方向后续工作按机制分开。归属 input-transformation-based：变换只作用在梯度估计点、不改更新规则与损失项，与 BSR/CWT 的区别是变换保内容（只改尺度与位置）。按本库口径审出须标注：①**预算完全对齐**——每次迭代只求一次梯度，BP≈18.75 与 I-FGSM/MI-FGSM 相同，是本方向少见的干净对照（不同于 BSR 的 BP=200 对 DIM 的 10）；②p 是手调超参，默认 0.5、NIPS 实验按图 4 改 0.4，部署时需要目标模型信息；③白盒有代价，集成设置下表 3 上半 DI2/M-DI2 的白盒成功率反而低于 I-FGSM/MI-FGSM，「白盒几乎不掉」只在单模型设置成立；④表 4 中 MI-FGSM=66.4 与 MI-FGSM*=64.2（图注称官方成绩）并存，「超 top-1 6.6 点」到底以哪一行为基准，原文没说清；⑤单次结果、未报种子数，5000 张把抽样区间压到约 ±1.4 点（比 [sample-size-noise](adversarial-examples/thoughts/notes/sample-size-noise.md) 的 ±3 点更窄），但变换随机性自身的方差未量化；⑥ε=15 未写 /255，N=min(ε+4,1.25ε) 在 ε=15 时等于 18.75、非整数，取整方式未说明。术语补 4 条概念（输入多样性/变换概率/随机缩放与填充/难样本）与 2 条方法名（DI2-FGSM/M-DI2-FGSM）。
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · M-DI2-FGSM](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · DI2-FGSM](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 难样本](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 随机缩放与填充](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 变换概率](adversarial-examples/input-transformation-based/glossary.md)
* @human:vjp2964ztn-cyber 登记术语 [方向术语 · Input transformation-based · 输入多样性](adversarial-examples/input-transformation-based/glossary.md)

## 2026-12-06

* @workbuddy/agent 填 BSR 速览、补本篇 spec 与中文译本（`human/zh-CN/adversarial-examples/input-transformation-based/block-shuffle-and-rotation/`，8 篇译本通过校验）。PDF 14 页、8 节，章节由 `paper_pdf.py` 全部自动识别，75 张图表归档。**BSR 是库内 CWT、FRO 两篇共同的最强基线，本篇是它的原始出处**，速览末节专门记了这三篇的关系。按本库口径审出四条须标注：①算力高于全部基线且论文未折算——§4.1 的 "For fairness" 仅指共用同一 MI-FGSM 框架，按 `BP = T×N` 算 BSR（N=20）=200、PAM≈120、SIM/Admix=50、DIM/TIM=10，「比 Admix 高 6.5 点」含约 4 倍算力差。②增益本身扎实：Inc-v3 代理对三个标准模型 +14/+13.6/+16.7 点、Res-101 代理对三个对抗训练模型 +27.5/+28.4/+23.4 点，远超 [sample-size-noise](adversarial-examples/thoughts/notes/sample-size-noise.md) 的 ±3 点噪声带。③注意力热图一致性是动机不是机制：只有 Grad-CAM 定性展示（Fig 1–2），没有热图一致性与迁移率的量化对照。④NRP 防御上只 +0.4 点，正文「揭示现有防御低效」在该列不成立。另记 [P-0007](adversarial-examples/thoughts/problems/P-0007-bsr-internal-inconsistencies.md)：原文四处内部不一致（§4.1 `IncRes-v3` vs 表列 `IncRes-v2`、Table 4 图注点名 SSA 而表体无 SSA、附录 `BSR-SI-DI-TIM` vs 表 `BSR-SI-TI-DIM`、Table 2/5–7 图注说七模型而表体六列），均未改原文。术语补 3 条概念（块打乱/内在关系/注意力热图一致性），并把 BSR 方法名条目的出处从 SID 论文改指本篇原文。另修 `digest.py _yaml_scalar`：改用显式转义的双引号串，此前的 `yaml.safe_dump` 对长标题会折行并追加 `...`，导致 BSR 这种长标题直接破坏 frontmatter（DANAA 因标题短未暴露）。
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 注意力热图一致性](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 内在关系](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 块打乱](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [Boosting Adversarial Transferability by Block Shuffle and Rotation](adversarial-examples/input-transformation-based/papers/block-shuffle-and-rotation/index.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · Mixup\_wlm / Admix\_lm](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 采样图像数](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 掺混强度](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 掺混图像](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 掺混操作](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [Admix: Enhancing the Transferability of Adversarial Attacks](adversarial-examples/input-transformation-based/papers/admix-enhancing-transferability-adversarial-attacks/index.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · P2FA](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 扰动次数](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 动态特征重要性](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 特征反演](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 扰动空间](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 投喂论文 [Pixel2Feature Attack \(P2FA\): Rethinking the Perturbed Space to Enhance Adversarial Transferability](adversarial-examples/advanced-objective/papers/p2fa-pixel2feature-attack/index.md)
* @workbuddy/agent 投喂 [Improving Adversarial Transferability via Neuron Attribution-based Attacks](adversarial-examples/advanced-objective/papers/naa-neuron-attribution-based-attack/index.md) 并审读：PDF 10 页、8 节，章节探测完整；11 张抽取图（Fig. 1 在第 1 页拆成 6 格，Fig. 2 在第 7 页，Fig. 3–5 在第 8 页）。归属 advanced-objective：NAA 改的是目标层加权归因 `W^A_y`，优化器 MIM 与 FIA 相同，PD 组合只记在实验。按本库口径审出须标注：①核心近似依赖前后层梯度零协方差，论文没有单独消融该假设，按方向 R2.1 不能把收益归给近似本身；②白盒 93.0–98.2% 被写成「nearly 100%」，且四列都低于 MIM，与 FIA 的 88.7% 也不总是「相近」；③作者称 PD 叠加后黑盒「10.7%」，按 Table 2 防御列均值复算为 +12.2 点、黑盒全目标为 +8.3 点，口径复算不出来；④Table 2 中 Inc-v4→IncRes-v2_adv 的 87.9% 异常高，按原文照录并记待核。另记消融只有 Fig. 2–5 图读数、没有损失轨迹或梯度范数；γ=1/线性函数/n=30 只在 Inc-v3 上扫；加权归因式在消融中被称为 Eq.(3) 但抽取稿无编号；ε=16、α=1.6 原文无 /255，本库按 16/255、1.6/255 记录。术语补 4 条概念（积分注意力/相对激活/加权归因/归因变换函数）、1 条方法名（NAA），并给神经元归因、目标层、归因路径步数补 NAA 出处。中文译本 8 篇通过校验。
* @workbuddy/agent 投喂 MFAA 并审读：PDF 13 页、罗马数字章节 I–VI，`paper_pdf.py` 漏识别 VI 结论节，手工标定 `--section conclusion=12:27`；7 章、248 张抽取图（method 独占 241 张，多为公式/字符碎片，已在 assets spec 说明）。归属 advanced-objective：随机像素消除只进导引图的梯度平均、不进每步输入变换，换成朴素梯度上升 LAG-EA 目标仍成立。按本库口径审出四条须标注：①正文用整段论证 Vgg-16 全面优于 Inc-v3/Res-152 是因其 3×3 同构卷积更利于 LAG 融合，实质是代理结构决定效果，触方向 R2.2「特征目标与代理耦合」，98.4% 等须带代理名；②消融 L1–L4 只有 Fig. 8 柱读数、未入文本层；③防御侧 +2.9/+3.3 点落在 [sample-size-noise](adversarial-examples/thoughts/notes/sample-size-noise.md) 的 ±3 点噪声带内；④摘要集成基线 86.6% 与正文 Table 4 的 89.6% 不一致，未替作者选定。另记公式编号错位（算法第 4 步引式(9)、式(5) 未掩码而式(10) 掩码）、Future Works 自承 LAG 只从深到浅融合、不能融合浅层；64 条参考文献全部从文本层提取。术语补 5 条概念与 1 条方法名（层聚合梯度/导引图/集成注意力/随机像素消除/物体特有特征/MFAA），避开了与 FIA「聚合梯度」的混称。
* @workbuddy/agent 修 `digest.py` 的 `_yaml_scalar`：`yaml.safe_dump(..., default_flow_style=True)` 对长标题会追加一行 `...`（YAML 文档结束符），拼进 frontmatter 后解析器报 `expected '<document start>', but found '<block mapping start>'`；MFAA 这种长标题稳定触发（DANAA 短标题未触发）。改为取 `...` 之前的内容，长标题与含冒号标题均可正确往返。向后兼容。
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · MFAA](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 物体特有特征](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 随机像素消除](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 集成注意力](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 导引图](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 层聚合梯度](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 投喂论文 [Enhancing the Transferability of Adversarial Attacks via Multi-Feature Attention](adversarial-examples/advanced-objective/papers/mfaa-multi-feature-attention-attack/index.md)
* @workbuddy/agent 填 DANAA 速览、补本篇 spec 与中文译本（`human/zh-CN/adversarial-examples/advanced-objective/danaa-double-adversarial-neuron-attribution/`，7 篇译本通过校验）。PDF 15 页、7 节，章节标题无统一格式（§3–§5 用数字编号），按 `--section NAME=页:行` 手工标定；正文有 Fig 1–5 但只抽到 Fig 1 一张嵌入图，其余按页码引用。本次同时修 `wiki.py ingest`：本地 `--file` 时不再创建 `TemporaryDirectory`（绕开本工作区新建目录无法清理的 Windows 沙箱限制），URL 下载路径不变；修 `digest.py stub`：标题用 `yaml.safe_dump` 写成安全标量，含冒号的论文标题（本篇 `DANAA: ...`）不再破坏 frontmatter。两处均为向后兼容的脚本修复。按本库口径审出四条须标注：①对抗训练列对 NAA 领先 +5.9~+9.0 点、多数出 [sample-size-noise](adversarial-examples/thoughts/notes/sample-size-noise.md) 的 ±3 点噪声带，正常模型列 +3.8/+4.2/+5.6 中两个贴噪声带，正文「全模型稳健领先」须分列。②**归因路径步数 τ 未报**：Algorithm 1 第 2 步 `for t=0←τ` 明确需要，§4.5 参数清单完全没有，算力无法与 NAA 核对。③目标层与 NAA 完全相同（Mixed_5b/concat 等），排除「换层=换代理」混淆，但本篇也答不了「换层是否更优」。④σ=0.25 作者自述是大 σ 利正常模型、小 σ 利对抗训练模型的折中，非普适最优。ε=16、步长 1.07 原文无 `/255`，本库记 16/255、1.07/255 并注明原文写法。全文只有式 (1)–(8)，Algorithm 1 的更新式未编号。术语补 3 条概念与 1 条方法名（神经元归因/非线性路径归因/归因路径步数/DANAA）。
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · DANAA](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 归因路径步数](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 非线性路径归因](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 神经元归因](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 投喂论文 [DANAA: Towards transferable attacks with double adversarial neuron attribution](adversarial-examples/advanced-objective/papers/danaa-double-adversarial-neuron-attribution/index.md)
* @workbuddy/agent 填 BFA 速览、补本篇 spec 与中文译本（`human/zh-CN/adversarial-examples/advanced-objective/black-box-feature-attacks/`，8 篇译本通过校验）。PDF 11 页、8 节，Elsevier 双栏，摘要标题 `A B S T R A C T` 带空格需手工标定 `abstract=1:22`，其余由 `paper_pdf.py` 识别；24 张图表归档。按 advanced-objective 论文层 R9 在 method.md 补目标函数完整形式（$F=f_k(x)\cdot I+I^2$、$L=\sum_{F\ge0}F-\omega\sum_{F<0}(-F)$）、权重 ω=1.2、目标层（Inc-v3 Mixed 5b 等）、约束与六项分项消融索引。按本库口径审出四条须标注：①Inc-v3 代理对 Inc-v4/IncRes-v2/Res-152 的 +11.0/+12.6/+13.9 点远超 [sample-size-noise](adversarial-examples/thoughts/notes/sample-size-noise.md) 的 ±3 点噪声带，是本库目前增益最扎实的目标函数类论文；但对抗训练 IncRes-v2ᵉⁿˢ 上对 NAA 只 +0.2 点落在噪声内，「对对抗训练模型也有显著优势」须按列拆开。②算力名义对齐（拟合步数 30 对 FIA/NAA 聚合 30）实不对等：1000 张耗时 BFA 387.6 s vs FIA 260.3 s、NAA 298.7 s，BFA 最慢，引用「同预算超越」须附墙钟。③拟合迭代 30 是为与基线一致而非最优点，Fig 8 显示 0→100 仍在上升；I² 正则项与 ω=1.2 的作用作者自己说「差别不大/影响较小」，不能当主要归因。④防御实验未报 clean accuracy、Fig 5–10 曲线值不在文本层，均记入待核。ε/α 原文写 16/1.6（0–255 尺度），本库统一记 16/255、1.6/255 并注明原文写法。术语补 5 条概念与 1 条方法名（BFA/白盒特征/黑盒特征/拟合图像/拟合梯度/损失因子）。
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · BFA](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 损失因子](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 拟合梯度](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 拟合图像](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 黑盒特征](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 白盒特征](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 投喂论文 [Improving the transferability of adversarial examples through black-box feature attacks](adversarial-examples/advanced-objective/papers/black-box-feature-attacks/index.md)
* @workbuddy/agent 填 FRO 速览、补本篇 spec 与中文译本（`human/zh-CN/adversarial-examples/input-transformation-based/frontend-response-oriented-input-transformation/`，8 篇译本通过校验）。PDF 25 页、8 章，章节标题无编号格式，按 `--section NAME=页:行` 手工标定 8 节（abstract=1:6、introduction=1:36、related-work=3:13、method=4:57、experiment=12:29、conclusion=16:44、reference=16:68、appendix=21:10），72 张图表归档。**标题不一致**：文件名与 PDF `/Title` 元数据是 v1 的 `Enhancing Adversarial Transferability through Block Stretch and Shrink`，正文第 1 页印的是 v2 的 `Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks`（图 2 内仍留 7 处 v1 标签）；本库按正文标题建目录与引用，详见 [P-0005](adversarial-examples/thoughts/problems/P-0005-fro-two-titles.md)。按本库口径审出四条须标注：①增益是分层的——RN-18 代理 CNN 侧逐格 −0.1 到 +2.4 点（在噪声带内），Transformer 侧 +6.2 到 +8.2 点（出界）；ViT-B/16 代理块 FRO 平均 85.89% 反低于 SID 86.68%，「对代理稳健」不成立。②缺无变换基线，N=21 的收益与算子设计无法分离。③表 4 的 frontend response 是诊断量而非机制：6 方法各一个标量的秩相关，排序与迁移率不一致（SIA Gap 优于 OPS 但迁移率更低），且只取 RN-18 `layer1.0.conv2` 与 ViT `blocks.0` 一层一对，无层位置消融。④表 5 同 N 下耗时差 21 倍（N=101 时 FRO 1.85 s/图 vs SID 39.52 s/图），「统一 N」只对齐按 N 计的反传数，不对齐每视图开销；表 3 是 N 扫描而非等 BP 的 T×N 分配对照，不能作 H-0002 的证据。另记 [P-0006](adversarial-examples/thoughts/problems/P-0006-fro-table-text-mismatch.md)：§4.3「31 个最佳黑盒结果」与渲染页数到的 38 格不符、「Swin 只低 0.8%」与表算出的 0.2 不符、表 2 标题「eight classifiers」与表体 9 列不符，均未改原文。术语补 11 条概念与 8 条方法名（FRO/T-FRDM/Local Scaling Operator/Projection Operator 等），`lint` 清到 0 英文错误。
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · Projection Operator](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · Local Scaling Operator](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · T-FRDM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · FRO](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 变换诱导响应差异矩阵](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 前端响应关系差距](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 相干透视形变](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 分块拉伸-收缩](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 隐式集成规模](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 隐式集成](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 前端响应](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 填 CWT 速览、补本篇 spec 与中文译本（`human/zh-CN/adversarial-examples/input-transformation-based/component-wise-transformation/`，8 篇译本通过校验）。PDF 15 页、8 章，按 `--section NAME=页:行` 标定，7 张嵌入图归档。按本库口径审出三条须标注：①表 1 的 Mean 列 CWT 84.5 vs 最强基线 BSR 81.1 只高 3.4 点（四 CNN 代理为 +3.4/+3.4/+3.2/+2.3），落在 [sample-size-noise](adversarial-examples/thoughts/notes/sample-size-noise.md) 的 ±3 点噪声带内，不能当「方法有效」的证据；出界的是另外两处——标准差系统性更低（14.3/8.3/11.2/14.0 对 16.7/10.9/14.1/15.3）与 Transformer 受害模型上的逐格领先（RN-18 代理 ViT-B 55.9 vs 49.1、PiT-B 68.8 vs 62.3）。②按 `BP = T×N` 算 CWT = 10×20 = 200，与 BSR 同为 200 对齐，但 DIM/SIM/Admix/US-MM/MaskBlock 不设 N（BP=10），§4.2 那句「at least 17.4%」是这一档的差距，不能与对 BSR 的 +3.4 点并列。③全文缺无变换对照（图 5 的 with/without pre-interpolation 只拆 CWT 内部一步）。另记 P-0004：表 4 图注把代理写成 classifier、表 A2 的 RN-101 组 US-MM 行与 RN-18 组逐格相同、Mean 列含代理自身白盒格而口径未说明；三处均未改原文。术语补 4 条概念与 4 条方法名（CWT/US-MM/MaskBlock/Admix），`lint` 清到 0 英文错误。
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · Admix](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · MaskBlock](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · US-MM](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · CWT](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 缩放因子](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 选择性旋转](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 预插值](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 分块变换](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [Frontend Response-Oriented Input Transformation for Transferable Adversarial Attacks](adversarial-examples/input-transformation-based/papers/frontend-response-oriented-input-transformation/index.md)
* @workbuddy/agent 投喂论文 [Enhancing Adversarial Transferability via Component-Wise Transformation](adversarial-examples/input-transformation-based/papers/component-wise-transformation/index.md)
* @workbuddy/agent 投喂 FIA 的中文译本与速览审读：PDF 10 页，编号章节 1–6，`paper_pdf.py` 漏识别第 4 节方法，用 `--section method=3:57` 手工标定，把第 3 页预备知识并入 related-work。译本 8 篇全部通过 translation_check；52 张抽取图里多数是公式/字符碎片，只有 method 的 5 张（图 4 聚合梯度示意）被分配，已在 assets spec 说明。审读发现几处需按本库口径标注：**目标函数两处形式不一致**——4.2 节式 (4) 写 `Σ(Δ⊙f_k(x_adv))`，5.4 消融式 (10) 写 `Σ(Δ⊙(f_k(x)−f_k(x_adv)))`，论文称 L3 等价于式 (4) 但字面上差一个 f_k(x) 项，未替作者选定，记入待核与 spec R2/R5；防御侧 +12.8% 是 FIA 与 FIA+PITIDIM 混算，单 FIA 在 Table 2 部分目标上输给 PITIDIM（Inc-v3 代理打 Ens-IncRes-v2：23.5 vs 31.4），组合收益不能归到单方法；消融 Fig. 5/6/7 只有图读数、不入文本层，spec 规定只能标「图读数」引用。均写进速览，未改原文。

* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · FIA](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 丢弃概率](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 模型特有特征](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 物体感知特征](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 特征重要性](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 聚合梯度](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 投喂论文 [Feature Importance-aware Attack](adversarial-examples/advanced-objective/papers/fia-feature-importance-aware-attack/index.md)

## 2026-12-05

* @workbuddy/agent 投喂 PIA 的中文译本与速览审读：PDF 14 页，罗马数字章节 I–VI（V 消融研究在 p11），但 `paper_pdf.py` 只识别到 I–IV 与 VI，用 `--section NAME=页:行` 手工标定 7 章，V 消融归入 experiment。译本 8 篇全部通过 translation_check。审读发现几处需按本库口径标注：主表 II 中单一 PIA 对最强基线 SID 的领先只有 0.7/0.7/1.0/0.1 点（四代理），而表 IX 的 5 次运行标准差为 0.35–0.50 点，差值与波动同量级，真正的 +3.3 点来自 PIA-Mix（PIA+SID 组池），不能单独归功于透视变换；表 VI 的净化防御（NRP/DiffPure）与对抗训练集成未报 clean accuracy，按领域 R2 其 ASR 变化不能单独归给攻击；威胁模型明说 viewpoint 类比只是几何动机、变换是纯数字图像操作，「视角不变」不等于对物理视角鲁棒。三点均写进速览局限与本篇 spec 的 R2/R5，未改原文。图 3(b)、图 5 的曲线值只在图里、不入文本层，spec 规定只能标「图读数」引用。

* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · TPS](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · PIA-Mix](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · PIA](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 形变预算](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 互补变换池](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 多自由度顶点采样](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 自由度](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 透视变换](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [Perspective-Invariant Attack with Enhanced Transferability of Adversarial Examples](adversarial-examples/input-transformation-based/papers/perspective-invariant-attack/index.md)
* @workbuddy/agent 填速览并生成中文译本（`human/zh-CN/adversarial-examples/input-transformation-based/optiencode-vit-blackbox-transfer/`，6 篇译本全部通过校验）：OptiEncode 是中文期刊论文（西电学报 2026，15 页），英文标题未被自动识别，用 `--section NAME=页:行` 手工标定 7 章；7 张嵌入图已归档，图 7 是矢量折线图未抽成 PNG，译本中指向 PDF 第 12 页。审读发现两处需核：正文称「MI-FGSM 在 T2T-ViT-24 上生成、攻击 ViT-B/16 仅 15.70%」，但表 1 抽取值是 11.30（15.70 对应 ViT-B/16 代理攻击 T2T-ViT-24），疑代理／目标写反或文本层列错位；表 4 的差集（−）平均 82.0% 几乎等于交集 82.3%、VGG16 上还反超，与「交集同时满足决策敏感与架构共享」的理论叙事不完全一致。两处均记入速览「待核」，未改原文。术语反查报 4 处：3 处真错（「源模型」→ 代理模型、2 处「目标模型」→ 受害模型）已改；1 处「变换次数」是跨方向误报（本方向统一叫法，却 SAFER 表列为集成次数的禁用别名），登记进白名单。
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · OptiEncode](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 输入侧扰动编码](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 高频区域](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 共识区域](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [基于 ViT 的高迁移性黑盒对抗样本生成](adversarial-examples/input-transformation-based/papers/optiencode-vit-blackbox-transfer/index.md)
* @workbuddy/agent 创意层加跨篇设定矩阵（`idea_forge.py matrix`），并把投喂与创意明确切开。起因是一个判断被证实：上一轮 17 条候选死 14 条，活下来的 3 条全部来自跨篇观察（`T` 五篇都等于 10），死掉的 10 条里有 5 条是「再加一个组件」——单篇材料只能产出这一类，而这一类在门 1 就死。原因在材料层：`scan` 汇总的全是单篇内部的东西（待核、笔记标题、问题标题），跨篇模式一条都看不见。矩阵从各篇速览的「## 设定」抽 `项 → 值` 并排对齐，键由模板固定，所以能直接比。当前五篇跑出：`步数 T` 全同（T=10）、`ε` 与 `衰减 μ` 有少数侧（P1 写成 `16` 与 `decay μ=1.0`）、`数据集`与`步长 α` 说不到一起、`代理模型`/`评测模型`/`基线`/`计算预算是否对齐` 四维是自由文本。信号分五档，因为下一步动作不同：`全同` 去挪、`二分` 查少数侧那篇是不是笔误、`n 种写法` 先统一再比、`自由文本` 只能人读、`单篇` 看是不是该篇引入的新维度。合并了 ε/T/α/μ 的那个键按子项拆开比——不拆的话整行只能得到「五篇写法都不同」，看不出 T 是全同的。比较前先做归一化（NFKC 把 `µ` 与 `μ` 认成一个字，数字去掉多余小数位，`1.0` 与 `1` 是同一个值），否则写法差异会冒充实质分歧。

* @workbuddy/agent 候选格式从六项加到七项，新增「影响」：若成立，谁的什么做法要改，必须点名方法缩写或链到库内一页。`check` 相应加两条（缺段或没有指向算 ERROR，有指向但没写改什么算 WARN），总数从十项到十二项，八硬四软。H-0001 与 H-0002 已补：前者说清 ViT 上报告 MIM 增益的结论要重做归因，点名 MI-FGSM 速览与 FPR；后者说清报 ASR 时必须 T 与 N 一起报，点名四篇冻结 T=10 的论文与评测口径。四篇笔记也补了影响章（不强制，纯档案页可缺）。新增这一栏不是为了格式整齐，是为了在门 1 之前拦掉 D-06 那类——它们说不出来会改谁的做法。

* @workbuddy/agent 投喂脚本加交接点：本方向速览满 3 篇时，`ingest` 与 `extract` 结束会提示跑 `matrix`/`scan`，不满则明说本次不生成创意。原有五项投喂完成判据不变——投喂不产感悟，这是设计决定不是缺失。

* @workbuddy/agent 猜想模板补「成本全景」与「影响」两节。模板此前只有五节，新建的猜想页会直接缺这两项，之后靠 `check` 报错才发现。

* @workbuddy/agent 术语表加「可用」一档，领域表从四列改五列：`概念 | 首选 | 可用 | 不要写成 | 依据`。原设计只有「统一叫法 / 不要写成」两档，把 `benign image` 这类文献通行写法一刀切成禁止并不诚实，也放不下「`clean image` 更好、但 `benign` 不算错」这个判断。新增[干净图](adversarial-examples/glossary.md)一条作样板：首选 `clean image`，可用 `benign image` 与 `original image`（仅"与变换后的图相对"时），不要写成 `raw image`——库内 SAFER 图 1 的 raw 指未变换的图，与"未加扰动"不同义。方向表仍是四列，它的第四列是出处，不是依据。

* @workbuddy/agent 收录判据从一条扩到三条，新增「词义精度」与「领域惯例」两类。原来只收"混用造成实质错误"的词，结果是表里全是防误读的硬约定，没有"该怎么写"的正面答案——写作者查完表仍然不知道该用 clean 还是 benign，而那正是查术语表最常见的动机。第三类要求写出"为什么不是另一个词"，说不出理由的算口味，不进表；依据优先引库内章节或页码。

* @workbuddy/agent `glossary.py` 支持五列登记（`--ok`），`check` 加两条判据：首选列不得为空；同一写法不能在甲行是首选或可用、在乙行又被列为"不要写成"。新增 `lint` 子命令，反查 `thoughts/` 与 `digest.md` 里踩到"不要写成"的说法；只查英文词，因为中文同义词用子串匹配会把「白盒成功率」判成「成功率」。当前全库 0 处命中。

* @workbuddy/agent 术语表一分为二，解决"方法名和用词规范混在一张表"的问题。每张表里现在有「术语表」与「方法名与缩写」两节：前者说一个概念该怎么写，后者说一个方法叫什么。判据只有一条——术语列是纯 ASCII 的缩写（`SID`、`SAFER`、`SI-NI-FGSM`）归后者，含中文的概念（`变换次数`、`局部不变性`）归前者，`check` 按这条硬判。据此把 11 行搬了家：input-transformation-based 的 SID/SIA/SSA/BSR/LI-Boost、advanced-objective 的 SAFER、gradient-based 的 NI-FGSM/SIM/SI-NI-FGSM/SI-NI-TI-DIM。搬家时保留各自的行文约定（SID 不写「多位置攻击」、LI-Boost 是插件不是攻击），只是挪进备注列。领域表的「缩写」节同步改成四列 `缩写 | 全称 | 备注 | 出处`，与方向表同构。

* @workbuddy/agent 顺手改正领域表一处事实错误：`AA` 原写作 `Administrative Attack（RobustBench 引入）`，RobustBench 的默认评测套件是 **AutoAttack**，没有叫 Administrative Attack 的东西。备注改为"是评测工具，不是一种新的攻击原理"。同表其余九条全称未动。

* @workbuddy/agent 上一条说 `lint` 只查英文——那是当时的能力边界，现在两档都查，但退出码不同。英文命中算失败；中文命中只提醒，因为中文没有词边界：`白盒成功率` 会被子串匹配判成 `成功率`，`闭源模型` 会被判成 `源模型`。误报靠新增的 [glossary-allow.yaml](schema/glossary-allow.yaml) 白名单压掉，只登记"更长写法里包含该词但含义不同"的搭配，白名单键若已不在任何「不要写成」列则由 `lint` 提示过期。中文词少于 3 字不查（两个字在中文里几乎没有边界，查了全是噪音）；中西混排（`不 work`）走整句子串匹配。同时修了拆词的两个 bug：括号里的逗号会把一句说明切成「是插件」这种假词，`简称"成功率"` 前缀会污染词形。首轮扫出 11 处中文疑似，逐条看下来 6 处是真错（4 处裸用「成功率」代指迁移率、1 处「源模型」、1 处「块替换」当动词），已改；另 5 处是白名单该管的正当搭配。现在全库英文 0、中文 0。

* @workbuddy/agent `glossary.py add` 支持 `--kind abbrev` 登记方法名（`--canonical` 全称、`--memo` 行文约定、`--note` 出处），按目标表列数写入；表里没有「方法名与缩写」节时直接报错，不自动建节。`check` 相应加三条判据：术语表出现纯 ASCII 术语、方法名表缩写重复、方法名表全称列为空；有「缩写」标题却没有表也报错。四条新判据都用合成输入验过会触发。

## 2026-12-04

* @workbuddy/agent 在 Tesla T4 上跑通标定，实测 139–158 BP/秒（6.3–7.2 ms/BP），推翻此前「单 BP 30–100 ms」的先验——高估了 4 至 14 倍。新增 [T4 标定记录](adversarial-examples/thoughts/notes/calibration-t4-2026-12-04.md)，记原始表、环境与「这是最乐观下界」的理由（脚本不含数据加载与落盘、模型用随机权重）。三条读数：变换开销只占 12% 且与 N 无关（N=3/10/30 全落在 139–140，因为每多一个副本就多一次反传、也多恰好一次 warp）；等 BP 的四格墙钟极差 1.4%，这条是 H-0002 对照成立的前提，不是先验；[H-0001](adversarial-examples/thoughts/hypotheses/H-0001-dim-confound.md) 全成本 4 个标准实验、约 5 分钟，是全库最便宜的一条，却与 H-0002 卡在同一个 P-0002。据此补上 H-0001 缺失的「成本全景」段，并把 H-0002 与评测协议第 2、5 条的假设值换成实测值。

* @workbuddy/agent `idea_forge.py check` 从四件字面判据扩到十项（七硬三软）。新增「成本全景四件套齐全」（ERROR）、「空白主张所在段落能指到表/图/节/页码/论文」（WARN）、「单日归档超过 15 条」（WARN）。加完立刻抓到两处真问题：H-0001 建页时没写成本段，靠人眼看才漏过去；`dead-ends.md` 首轮把 17 条候选记成 14 条——10 条编号归档加 4 条合并说明共 14 条死，再加 3 条成页，总数是 17，原句把「死的」当成了「总数」。口径改为「17 = 3 条成页 + 10 条编号 + 4 条合并」，并写明成页的三条不进本表，它们没被排除。

* @workbuddy/agent 新增 `wiki/scripts/calibrate.py`，把「标定」从口头约定变成一条命令。此前墙钟只能按经验假设折算，因为没有脚本能在这台机器上量吞吐；现在脚本独立于本库其他模块与 TransferAttack 代码，按 `(T, N)` 组合各标一次，输出每图秒、BP/秒、图/秒（整条攻击）与 1000 图折算时长，用随机权重模型省掉预训练下载，变换部分用亚像素平移模拟每步开销。评测协议的「成本」节与 `AGENTS.md` 的创意技能节记下命令与换算方式（取「图/秒（整条攻击）」那一列，不用 BP/秒除 BP）。

* @workbuddy/agent 把成本从「预设上限」改为「每次给全景」。原设计要求先定一个全局 BP 上限才能判门 2，等于让人替库做一次前置决策；现在改为每个候选必写四件套（BP 数、图数、折合标准实验、墙钟区间）加一句量级建议，贵不贵由看表的人定。新增参照单位「1 个标准实验 = `T=10, N=1`, 1000 图 = 10⁴ BP」，成本一律折成标准实验倍数，比裸写反传次数直观且不依赖硬件。门 2 相应改名为「成本说清没有」，判的是写全没写全，不是够不够便宜。墙钟要求给区间并标明是否假设值——假精确比区间更容易误导。

* @workbuddy/agent 把 [H-0002](adversarial-examples/thoughts/hypotheses/H-0002-budget-split.md) 的「不成立」下限从 2 点抬到 3 点。原下限落在噪声带以内：1000 张下单次 ASR 的 95% 区间半宽就是 3 点，真实效应为 0 时观测极差也会越过 2 点，结果是该给否定结论的地方被判成「测不出」。同时在页里写明残余风险——`R` 是四格极差而非单点差值，纯噪声下的极差更宽，故断言「分配重要」仍需 ≥3 个种子。
* @workbuddy/agent 修正成本口径。[评测协议](adversarial-examples/thoughts/evaluation-protocol.md) 新增「成本：哪些进库，哪些现场测」一节，把成本拆成硬件无关的计量层（`BP = T × N × 图数`）与随环境失效的标定层（该配置下的吞吐 `q`），规定猜想页只写 BP、不写小时，标定绑配置而非绑机器，且标吞吐不标单次反传耗时——后者漏掉数据加载与变换，恰好在 `N` 大的格里低估成本。`skills/idea-forge` 的成本项与门 2 同步收紧，`dead-ends.md` 补一句「成本约束变了」指 BP 上限变，不是机器变快。

* @workbuddy/agent 把创意环节固化成 `skills/idea-forge/`：五镜头问法、查新判定上限、已排除清单三份参考文件，加 `wiki/scripts/idea_forge.py` 的 `scan` 与 `check`。上一轮只出过一次结果，换会话就重来，原因是判据留在会话里没留在库里。查新门抄的是上游 `novelty-check` 的核心约束：ABANDON 只有一条资格——点名一篇已发表的论文包含该结果，说不出论文名就只能判 PROCEED；两档之间犹豫时选更宽松的那一档，因为被杀掉的想法不会回来。
* @workbuddy/agent 补两条猜想的查新记录。[H-0001](adversarial-examples/thoughts/hypotheses/H-0001-dim-confound.md) 判 PROCEED WITH CAUTION：库内 0 命中，库外最接近 arXiv:2503.15404（FPR，CVPR 2025），它把 MIM 与输入增广只作兼容性实验，未做 DIM × 动量的四格归因；薄在「若其兼容性表已含 MIM+输入增广，则四格只剩一格未测」，须读其实验表确认。[H-0002](adversarial-examples/thoughts/hypotheses/H-0002-budget-split.md) 判 PROCEED：库外未找到等 BP 四格分配的工作，最接近 arXiv:2301.12968 只动 T 的调度不动 T×N 的分配。同页修掉重复的表格头。
* @workbuddy/agent 把首轮淘汰的 10 条候选写入 `skills/idea-forge/references/dead-ends.md`，带编号与依据条款。此前只存在于会话里，下一轮会重新提出。

* @workbuddy/agent 用五个结构空白镜头扫了现有五篇，产出 14 条候选，10 条淘汰、4 条落成 3 页（两条并入同一条笔记）：新增 [预算法与副本的联合分配](adversarial-examples/thoughts/notes/budget-split.md)、[1000 张下的抽样噪声](adversarial-examples/thoughts/notes/sample-size-noise.md) 两篇笔记与猜想 [H-0002](adversarial-examples/thoughts/hypotheses/H-0002-budget-split.md)；[评测协议](adversarial-examples/thoughts/evaluation-protocol.md) 增加「计算预算口径」一节，把「算力对齐」在五篇里的四种用法摊开，并定下 `BP = T × N` 的计数口径。淘汰的 10 条：4 条属转述原文结论（R2.3）、3 条无判定阈值（R2.1）、2 条是单篇内部矛盾只够进速览待核（R2.4）、1 条算不出成本（R4 第 4 项）。此次不新增页面类型、不新增 spec 条款，全部写入既有层级。

## 2026-12-03

* @workbuddy/agent 修 `wiki.py` 的两处 `by=None`：`ingest` 不传 `--by` 时，spec 与速览骨架的 `generated.by` 会写成字符串 `None`，投喂日志也会写成 `@None`。根因是 `scaffold_specs` / `scaffold_digest` 收到显式 None 覆盖了函数默认值，现统一兜底为 `workbuddy/agent`，`digest.scaffold` 也加了同名默认。
* @workbuddy/agent 投喂论文 [Disrupting Semantic and Abstract Features for Better Adversarial Transferability](adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/index.md)（SAFER，MM '25）。归 `advanced-objective` 而非 `input-transformation-based`：BlockMix 与 Self-Mix 只用于估 FIA 式权重矩阵，不参与梯度平均，真正改变的是 `L=Σ(Δ⊙f_k)` 里的 Δ；把变换改成 DIM 那种用法即退化为另一篇论文。这是该方向第一篇，方向 spec 的空缺由此填补。速览记了三个可核的问题：正文称对 NAA 平均领先 3.1%，按 Table 1 七个黑箱相减为 3.4%；Table 1 与 Table 5 的 MIM 基线不同（VGG-16 39.6 对 38.9）；Algorithm 1 中 μ 同时指 MIM 衰减因子与 Self-Mix 混合强度。摘要与 64 条参考文献已译，附录 25 张整页碎片按归档顺序列出、不臆造图号。
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 目标层](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 集成次数](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 混合强度](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · SAFER](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 频谱自混合](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 块混合](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 高频成分](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 抽象特征](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 语义特征](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 权重矩阵](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Advanced objective · 特征级攻击](adversarial-examples/advanced-objective/glossary.md)
* @workbuddy/agent 投喂论文 [Disrupting Semantic and Abstract Features for Better Adversarial Transferability](adversarial-examples/advanced-objective/papers/disrupting-semantic-and-abstract-features/index.md)
* @workbuddy/agent `wiki_check.py` 新增第五层 `translation`，把漏译本从「要人记得跑」改成「默认报错」。此前 `wiki_check.py` 只扫 `wiki/`，`translation_check.py` 又是独立命令，投喂只做提取不产译文时整条链路全绿——SID 与 LI-Boost 就是这样漏的。现按论文逐篇核对：缺整个目录只报一条（不再逐章刷屏）、缺章节与多出章节各报一条、总目录对每篇重复校验后归并到 `human/zh-CN/index.md` 报一次、页码与图片链接缺失照旧报。实测三场景：全绿 0 错误、缺目录 2 错误（总目录断链 + 缺目录）、缺单章 2 错误（缺页 + 首页断链），还原后回到 0。`translation_check.py` 保留独立入口，逻辑改为调用同一函数，不再有两份实现。
* @workbuddy/agent 把 `paper-read` 从 `.workbuddy/reference/`（本地参考，不入库）移入 `skills/paper-read/`，与 `anti-defensive-writing` 并列。`AGENTS.md` 规定其唯一用途是对照 PDF 原文拆解：通读用 `read` 档、判断结论是否站得住用 `deep` 档，`skim` 档不得写入速览；产出英文分析，落库仍按六节写中文。禁令同时收紧——回答「库里某页写了什么」不得用它的分析顶替既有页面，否则等于绕过证据链把原文重读一遍。上游 agents/ 的自动激活配置未带入，避免它在读库场景被触发。
* @process:codex 将 `anti-defensive-writing` 放入与 `wiki/` 同级的 `skills/`，并在 `AGENTS.md` 规定技能仅用于对照原文拆解论文及撰写入库内容。
* @workbuddy/agent 补齐两篇缺失的中文译本：[SID](adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md) 与 [LI-Boost](adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/index.md)，各 8–9 个章节，均通过 `translation_check.py`。此前投喂只做了原文与速览，漏了 AGENTS.md 第 66–70 行要求的译本步骤，而 `wiki_check.py` 只扫 `wiki/`、`translation_check.py` 又只在手动指定论文时执行，缺译本不会报错——这是静默缺口。
* @workbuddy/agent 记录一处结构性妥协：LI-Boost 的 `experiment.md` 与 `appendix.md` 因 PDF 整页位图，抽取产物是 93 个位图碎片而非独立插图，无法按图号逐张对应。译文在这两页末尾按归档顺序列出全部碎片（标注「位图碎片」），以满足 `translation_check.py` 的图片可回看要求，同时不臆造图号。正文表格同样不转录数值，只保留表注并注明须回看原页。
* @process:codex 从 NI-FGSM／SIM 原文补录 27 个术语与写作搭配，补齐现有词条的原文位置。[Gradient-based 术语表](adversarial-examples/gradient-based/glossary.md)
* @process:codex 将写作用语登记纳入 agent 的论文归档、重抽和阅读流程。投喂与重抽输出本方向术语表、原文页码链接示例及校验命令。[收录判据](adversarial-examples/glossary.md#收录判据)
* @workbuddy/agent 修 `paper_pdf.py` 的解压上限：pypdf 7 默认把单条流的解压输出限制在 75 MB，TIFS 这类把整页做成位图的论文会报「Limit reached while decompressing」并中止投喂，且中止时已在 `assets/` 留下 51 个半成品文件。现放宽到 400 MB，仍是防御性上限。
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · 局部不变性](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · LI-Boost](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 投喂论文 [Boosting the Local Invariance for Better Adversarial Transferability](adversarial-examples/input-transformation-based/papers/boosting-the-local-invariance-for-better-adversarial-transferability/index.md)：按方向 R4 归 `input-transformation-based`——平移邻域内的变换发生在每次迭代，且变换本身是主改动。本篇与同方向 SID 的关键差异是自带 300 次等算力对照（MI 加到 300 迭代反而下降），SID 没有。提取缺陷已记入论文层 spec：Table II/III 跨页被切到 `method.md`。
* @human:Lianxu 确认全库 41 份 `spec.md`：`status` 由 `draft` 升 `stable`，写入 `confirmed.by: human:Lianxu`。此前 41 份均由 `workbuddy/agent` 起草且未经人核——宪法约束的是 agent 自身，agent 起草兼确认等于自判，所以确认动作由人完成，`spec.py --confirm` 对非 `human:` 前缀直接拒绝（退出码 2）。
* @workbuddy/agent 新增论文速览页 `digest.md` 与 `Digest` 类型：六节固定为「一句话 / 设定 / 方法 / 结果 / 局限 / 待核」，由 `schema/entities.yaml` 按字面强制，缺一节校验即失败。三篇论文的速览已填（[MI-FGSM](adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum/digest.md)、[NI-FGSM](adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/digest.md)、[SID](adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/digest.md)），均在论文首页「速览」组置顶。
* @workbuddy/agent 新增 `wiki/scripts/digest.py`：`scaffold` 按 `extraction.json` 生成骨架（章节、页码、图表数由脚本数，判断留空）、`check` 报 TODO 与空单元格、`prompt` 输出填写指令。`wiki.py ingest` 现在同时自动补 `spec.md` 与速览骨架——此前每投喂一次都会在论文首页留一个 `spec.md` 断链。
* @workbuddy/agent 为 SID 补齐论文层与 `assets/` 两份 `spec.md`：`ingest` 不自动生成它们，缺了会让索引顶部的 `spec.md` 链接断掉。核对参考文献后有两处与常见写法不同——SIA 是 Structure Invariant Attack，非 Smooth Input；SSA 在本文引的是 [19]「Frequency domain model augmentation」，全称标为待核，术语表按此登记。
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · BSR](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · SSA](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · SIA](adversarial-examples/input-transformation-based/glossary.md)
* @workbuddy/agent 登记术语 [方向术语 · Input transformation-based · SID](adversarial-examples/input-transformation-based/glossary.md)
* 投喂论文 [Leveraging Spatial Invariance to Boost Adversarial Transferability](adversarial-examples/input-transformation-based/papers/leveraging-spatial-invariance-to-boost-adversarial-transferability/index.md)
* @workbuddy/agent 补上术语增量：投喂流程此前完全不碰 glossary，`wiki.py` 里没有一处相关代码。六份方向术语表由散文小节改为四列表（术语 / 统一叫法 / 不要写成 / 出处）并补齐 `generated`、`status`、`stale_after`；领域表新增[收录判据](adversarial-examples/glossary.md)，写明跨方向词与本方向词的准入差异。新增 `wiki/scripts/glossary.py`：`add` 查重后追加到表尾并只改 `generated.at` 一行（不重排 frontmatter）、记 log；`check` 校验列数与重复条目，并按「出处」列找出本方向尚未覆盖的论文。`wiki.py ingest` 结束时打印三层表都没有的缩写候选，不自动写入。
* @workbuddy/agent 宪法补两条、修正一处编号归属：`R9` 升为根定义——证据、定位、边界三项齐全才升 `stable`，下层只写本层三项是什么；`R10` 新增「入站与索引」——`index.md` 全是 `wiki.py index` 的生成物，进索引无需审批，门槛因此必须卡在**建页**（一手对象 / 可推翻判断 / 结构性页面三者之一），退出用 `status: deprecated` 原位降级、不搬 `archive/`。六份 `papers/spec.md` 的 `R9` 统一改称「完成度」并回链根定义；`R5.5` 的 `stub` 更正为 `coverage: stub`。
* @workbuddy/agent 重写 39 份 spec 的正文：根宪法改为**槽位制编号**（同一编号全库同义，`R9「完成度」`由 `<方向>/papers/spec.md` 引入），六个方向补上各自的归属边界与三类「不算本方向证据」，论文层补上按方向的必录设置，两篇已收录论文补上本篇的定位陷阱。此前的 26 份规则由模板批量生成，六方向同文，尚无判断力。
* 确认状态成为可查事实：`spec.py --confirm <path> --by human:<标识>` 写入 `confirmed` 并升 `stable`；`spec` 层新增两条校验——`status` 只能是 `draft`/`stable`，`stable` 必须带 `human:` 确认记录。`spec.py` 不再生成规则正文，只保留 `--check`/`--status`/`--confirm`/`--scaffold`。
* @workbuddy/agent 加入分层宪法：每个目录一份 `spec.md`，由外向内继承，根为 [知识库宪法](spec.md)。`spec.md` 与 `index.md`、`log.md` 同属保留文件名，不作为导航条目；各层 `index.md` 顶部增加一行指向本层 spec。
* 校验器新增 `spec` 层（`--layer spec`），检查继承链是否抵达根宪法、`extends` 是否成环、`overrides` 引用的编号是否存在、覆盖是否写了理由、编号是否重复、`review_after` 是否过期、是否缺禁止段。新增 `wiki/scripts/spec.py`，为缺少 spec 的目录生成骨架。
* 修正两处 Windows 兼容问题：`wiki.py` 的写入锁在无 `fcntl` 平台改用 `msvcrt`，锁文件移出 bundle；图表比对由逐字节改为像素级，避免 PNG 编码差异被误报为图片损坏。

## 2026-12-02

* @process:codex 归档 [Nesterov Accelerated Gradient and Scale Invariance for Adversarial Attacks](adversarial-examples/gradient-based/papers/nesterov-accelerated-gradient-and-scale-invariance-for-adversarial-attacks/index.md) 的 ICLR 2020 论文（arXiv v5），补齐简体中文译本，记录 [P-0003](adversarial-examples/thoughts/problems/P-0003-ni-fgsm-paper-parameters.md) 的参数差异。
* 为供人阅读的中文译本加入投喂提示词、公共模板和独立校验，译本入口位于仓库 README。
* 投喂开始从 PDF 提取章节原文和图表。新增独立校验，重读原始 PDF 核对原文区块和生成图片。
* 补充索引与页面描述，将跨方向研究资料并入领域 `thoughts/`，为笔记、假设和问题增加模板。
* Wiki 首页增加按领域分组的论文 `type` 导航，直达论文与思考索引。
* 将共用 schema 和操作脚本移入 Wiki bundle。
* 清理重复的范围说明、已关闭的旧方法目录覆盖率记录，以及未用于现有论文和思考流程的实验模板。
* 思考模板增加优点、缺点、不足与边界、新颖性和改进方向，按当前问题选用。
* 论文目录增加 `assets/`，各子方向改用 `thoughts/` 存放用户和 agent 的个人思考。
* 论文改用原始 PDF 与按章读取的目录，章节通过 `related` 互链。迁移了 MI-FGSM 的 arXiv 原文与章节定位。
* 投喂论文 [Boosting Adversarial Attacks with Momentum](adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum/index.md)
* 为六个子方向各加一份论文 schema，投喂和巡检按论文所在方向校验。
* 论文页用 `type` 记录所属子方向，生成器和校验器据此核对论文分类。
* 用 frontmatter 的 `related` 记录概念之间的关系。公共阅读约定位于 bundle 根，跨方向研究记录归入 `research/`。
* 重建为按领域和子方向组织的 OKF 0.2 论文知识库。迁移论文、实体及研究记录，并增加投喂、模板生成和分层校验。

- @human:owner 评审意见：加模板、按方向分文件夹、文件夹里按论文名区分、论文不再标方向。@workbuddy/agent 据此改造论文层——删除 `also_relevant_to`（目录即方向，E22 拒绝该字段）、删除 `inbox/`、文件名改为论文名（`dong-2018-momentum.md` → `boosting-adversarial-attacks-with-momentum.md`，W7 拦「作者-年份」式命名）、`papers_index.py` 新增 `new` 子命令按模板生成页面、删除总目录里的全量论文表以去重。
- @workbuddy/agent `/papers/` 改为按研究方向分二级目录，方向集合注册在 `papers/directions.yaml`；新增 `also_relevant_to` 表达跨方向，禁止一稿两份；索引表改由 `scripts/papers_index.py` 生成。检查器新增 E19（保留页断链）、E20（论文路径/未注册方向）、E21（方向缺 index.md）、E22（跨方向字段非法）、W6（inbox 积压）、W7（文件名不合规）。
- @workbuddy/agent 按 OKF v0.2 重建 bundle。frontmatter 从自拟字段迁移到 `generated` / `verified` / `sources` / `stale_after`；每个目录补 `index.md`（渐进式披露）；新增 `/papers/`、`/notes/`、`/hypotheses/` 三棵子树承载论文与感悟。
- @workbuddy/agent 写入方法页 4 篇（FGSM / I-FGSM / MI-FGSM / TIM），模型页 1 篇（ResNet-50），其余为占位页。
- @workbuddy/agent 建立问题台账，开 P-0001（覆盖不足）、P-0002（方法↔代码未映射）。
- @human:owner 提出改用 OKF v0.2 规范，并要求支持个人论文笔记与感悟。
