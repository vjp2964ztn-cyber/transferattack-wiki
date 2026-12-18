---
type: Spec
title: boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization · 本层规则
description: GI 论文的速览与章节在本库里怎样算证据；重点是「梯度消除」的理论推导偷换了符号向量点积与余弦相似度、P=5/S=10 在评测集上调出、95.4% 只在集成设定、α=1 偏离标准口径、以及表 8 是唯一真正做了同迭代数对照的证据。
status: draft
extends: ../spec.md
generated:
  by: human:vjp2964ztn-cyber
  at: 2026-12-08T22:20:00+08:00
review_after: 2027-06-01
---

# boosting-the-transferability-of-adversarial-attacks-with-global-momentum-initialization · 本层规则

全库通用规则见 [spec](../spec.md)，方向与论文层规则见 [papers/spec.md](../spec.md)。本层只写这篇论文特有的判据。

## R4 归属

进本层的是 GI 的原文分节、图表与速览——可被引用的一手对象及其入口。GI 改的是**动量历史状态**：正式攻击前先跑 P=5 步 MI 更新（步长放大 S=10 倍），把得到的 $g_P$ 赋给正式攻击的 $g_0$（[算法 1，PDF 第 5 页](method.md)）。损失项、投影规则、sign 更新都没改。按方向 R4「如果把这个改动拿掉后，梯度仍是原来那个梯度，它就不属于本方向」的判据，GI 进 gradient-based 无争议——拿掉预收敛，$g_0$ 回到 0，其余完全不变。

不进本层的是「GI + CT / SSA / Admix / SIA / TT」这些组合各自属于哪个方向。它们只是 GI 的挂载验证，按方向 R4 最后一条，组合进其**主要改动**所属的方向（input transformation / advanced objective 等），本层只在速览的差异段提一句并链接过去。视频侧同理：UCF-101 上的 TT 组合只作迁移性证据，不把本篇归入 generation/video 类。

## R2 不算证据

1. **无预算标注的 +X 点**。GI 比对应基线多跑 P=5 步：按 `BP = T × N`，MI-FGSM=10、GI-MI-FGSM=**15**；CT 里 SIM 的尺度数为 5，每步的反传数未交代，GI-MI-CT 的 BP 无法核算（[算法 1，PDF 第 5 页](method.md)；[§4.1，PDF 第 6 页](experiment.md)）。表 1–6 的所有差值都必须带「GI 多 5 步」这个限定；直接写成「+15.2 点证明动量初始化更有效」违反方向 R2.2。
2. **表 8 是唯一做了同迭代数对照的证据**。作者让 MI-CT-FGSM 也跑 P+T=15 步（前 5 步大步长），得到 68.1%，GI-MI-CT 是 81.3%，差 13.2 点——这是唯一能把收益从「多跑几步」里分离出来的对照（[表 8，PDF 第 11 页](experiment.md)）。引用 GI 的有效性时应优先引这一条，而不是表 1–2 的大数字。注意表 8 的基线 68.1 与表 2 的 73.2 不同，二者不是同一条攻击曲线。
3. **「梯度一致性」的理论式与图用不是同一个量**。式 (6) 写 $\Delta J_1=\alpha\cdot\mathrm{sign}(g_1)\cdot g_1\approx\mathrm{sign}(g_1)\cdot\mathrm{sign}(g_1)>0$，既丢了 $\alpha$，又把 $g_1$ 换成符号向量；随后写 $\Delta J_n\approx\mathrm{sign}(g_1)\cdot\mathrm{sign}(g_n)$，这是未归一化的符号点积，随维度线性放大。而图 4 的纵轴明确是 **Gradient Cosine Similarity**（[式 (3)–(6)，PDF 第 5 页](method.md)；[图 4，PDF 第 4 页](method.md)）。按方向 R2.3，不得把「图 4 余弦相似度上升」写成「式 (6) 从理论上保证了」，两者的对象不同。
4. **图 4 的关键数字只在图里**。「第 1 步与第 3 步的一致性比第 10 步与第 8 步低近 0.3，GI 后小于 0.1」是作者据图读数，PDF 文本层没有逐点数值；图 2、图 3、图 5 同理。引用只能写「图读数（PDF 第 N 页）」，不能写成「表 N 报」。
5. **P=5、S=10 是在被测模型上扫出来的**。§4.7 用 Inc-v3 代理在六个黑盒模型上扫 P 与 S，取稳定点，随后 §4.2–4.6 用同一批模型报成绩；图 5 的曲线没有误差条（[§4.7 与图 5，PDF 第 9–10 页](experiment.md)）。表 1–6 的数字因此带一点调参重合的乐观偏差。
6. **95.4% 是集成设定**。摘要写「when attacking advanced defense methods in the image domain, it achieves an average attack success rate of 95.4%」，实际是表 6 的**四模型集成 + 九个防御**均值（GI-VNI-CT-FGSM）；单代理设定不在表 6 里。同表 RS 列只有 87.2，九列并不齐平（[表 6，PDF 第 9 页](experiment.md)）。
7. **对抗训练模型上的增益可能为零或负**。表 1 中 Inc-v3 代理打 Inc-v3ens3：MI 14.5→14.3、NI 13.7→13.4；打 Inc-v3ens4 的 NI 13.9→12.0。作者承认「improvement for the adversarial-trained models is not as significant」，但正文给出的解释（原攻击方向探索不到全局最优）无法解释这几格的**下降**（[表 1 与 §4.2 末段，PDF 第 7 页](experiment.md)）。
8. **视频实验的预算口径未交代**。§4.6 设 T=1，却没说预收敛 P 是否仍取 5；若仍取 5，则 GI-FGSM 每样本 6 次反传对 FGSM 的 1 次，「平均 +15%」不能直接归给动量初始化（[§4.6 与表 7，PDF 第 9–10 页](experiment.md)）。
9. **单次运行、无种子数**。表 1–8 与图 2–5 全无方差；按 [sample-size-noise](../../../thoughts/notes/sample-size-noise.md)，1000 张单次 ASR 的约 ±3 点带内差异不能判稳。表 3 的 SSA 档 +3.3 点、表 4 的 Swin-bᵃᵈᵛ +1.2 点都在此列。
10. **防御侧未报 clean accuracy**，按领域 R2.1 不能把 ASR 上升单独归因到攻击增强（[表 6，PDF 第 9 页](experiment.md)）。

## R5 禁止

1. 禁止把本地文件名 **GMI** 写进术语或方法名。PDF 中方法缩写是 **GI**（Global Momentum Initialization）；GMI 只是外部文件名，本库一律写 GI / GI-MI-FGSM / GI-CT-FGSM。
2. 禁止把「ε=16、α=1」改写成「ε=16/255、α=1.6」。原文只写 ε=16、α=1，并称沿用 Wang & He (2021) / Xie et al. (2019) 的设置，但本库通行口径是 ε/T=1.6，差异未解释；速览按原文写并在「待核」标注（[§4.1，PDF 第 6 页](experiment.md)）。
3. 禁止把 "global optimum" 写成已证明的全局最优。论文没有任何最优性证明或目标值对比，S=10 只是「放大探索步长」的经验设置；作者自己在结论里把「降低预收敛时间成本」列为未来工作（[§3.2，PDF 第 5 页](method.md)；[§5，PDF 第 10 页](conclusion.md)）。
4. 禁止把「梯度消除」写成一种被独立测量的物理量。它是作者对「早期动量未收敛」这一观察的命名，测量工具是图 4 的余弦相似度曲线；没有单独的干预实验证明「消除」与成功率下降之间的因果。
5. 禁止把 GI 的耗时优势写成「计算量更少」。§4.3 的「less than one-tenth of the time」是相对 VT 的**墙钟**比较（VT 有额外时间与空间开销），而 GI 自身比对应基线多 P=5 步；两种口径不能互相替代。
6. 禁止引用本 PDF 不存在的附录或补充材料。全篇 10 页，第 10 页是参考文献，没有 appendix。
7. 禁止把「跨架构也有效」当成全谱系成立。表 4 的非对抗架构 +6.5 点出噪声带，但两个对抗训练列只 +2.9/+1.2 点，且作者在结论的局限段明确承认跨模型结构仍显著下降（[表 4，PDF 第 8 页](experiment.md)；[§5，PDF 第 10 页](conclusion.md)）。
