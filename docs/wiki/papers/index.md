# papers — 读过的论文

一个方向一个文件夹，文件夹里**按论文名字命名文件**。方向由文件夹决定，论文页里不再标方向。

<!-- auto:dirs -->
| 方向 | 文件夹 | 篇数 | 问的问题 |
|---|---|---|---|
| 梯度与更新规则 | [`gradient/`](/papers/gradient/index.md) | 1 | 梯度怎么算、迭代方向怎么定 |
| 输入变换与数据增强 | [`transform/`](/papers/transform/index.md) | 0 | 送进模型的那张图长什么样 |
| 目标函数与损失设计 | [`objective/`](/papers/objective/index.md) | 0 | 优化什么 |
| 代理模型与集成 | [`model/`](/papers/model/index.md) | 0 | 用哪个（哪些）模型做代理 |
| 生成式攻击 | [`generation/`](/papers/generation/index.md) | 0 | 扰动由另一个网络生成 |
| 迁移性机理 | [`mechanism/`](/papers/mechanism/index.md) | 0 | 为什么能迁移 |
| 评测与综述 | [`evaluation/`](/papers/evaluation/index.md) | 0 | 怎么比才算数 |
<!-- auto:dirs:end -->

## 加一篇论文

```bash
# 用模板生成一页，文件名自动取论文标题的 slug
python3 scripts/papers_index.py new gradient "Boosting Adversarial Attacks with Momentum"

# 生成 papers/gradient/boosting-adversarial-attacks-with-momentum.md，frontmatter 已填好
```

也可以手抄 [模板](/meta/templates/paper.md)，但文件名必须是论文名字——`boosting-adversarial-attacks-with-momentum.md` 合格，`dong-2018-momentum.md`、`paper1.md`、`笔记.md` 都不合格。看文件名认不出是哪篇，这个库对 agent 就没用。

加完跑一次刷新，方向页的表格会自动更新：

```bash
python3 scripts/papers_index.py && python3 scripts/wiki_check.py
```

## 一篇论文只进一个文件夹

不设跨方向标注。一篇论文只回答一个问题，硬给它挂两个方向，等于承认这个分类法没分清问题。真拿不准时选最接近的一个——归错了 `mv` 一下就行，成本远低于维护两套重复记录。

## 一篇笔记值不值钱，看这一节

`## 我的判断` 里的「哪一步没说服我」。复述论文谁都会，指出论证缺口才是你独有的产出。这一节写得出来，这条笔记就对 agent 有价值；写不出来，它和摘要没区别。

## 与其他层的关系

- 论文里的**事实性结论**（"它在 Table 3 报告了 X%"）可以被 `/methods/` 引用。
- 论文里的**判断**（"我觉得这个增益是 DIM 带来的"）应该进 `/notes/`，或者直接写成 `/hypotheses/`。
- 一篇论文可能对应多个方法页，方法页也可能引用多篇论文——用 `sources` 的 `id` 交叉引用，不要复制粘贴。
