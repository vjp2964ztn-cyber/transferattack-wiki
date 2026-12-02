---
type: Template
title: 模板 · 论文笔记
description: /papers/ 下每篇论文一页的结构：核心主张、关键证据、我的判断、没读懂的地方。
tags: [template, paper]
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:16:00+08:00
status: stable
stale_after: 2028-12-02T00:00:00+08:00
---

# 模板 · 论文笔记

**不要手抄这个文件。** 用命令生成，frontmatter 会自动填好：

```bash
python3 scripts/papers_index.py new gradient "Boosting Adversarial Attacks with Momentum"
```

生成 `papers/gradient/boosting-adversarial-attacks-with-momentum.md`。方向从 [`directions.yaml`](/papers/directions.yaml) 的 `admit` / `reject` 里选，选最接近的一个即可——没有「待归类」这种中间态。

**文件名就是论文名**（小写、连字符）。`boosting-adversarial-attacks-with-momentum.md` 合格；`dong-2018-momentum.md`（作者+年份）、`paper1.md`、`笔记.md` 都不合格。

下面是从 `## 元信息` 开始的段落骨架，`new` 命令直接取用——改这里就是改所有新页的结构。

```yaml
---
type: Paper
title: <论文标题>
description: <一句话：这篇的核心主张是什么>
resource: https://arxiv.org/abs/<id>
tags: [paper, <主题>, <方法族>]
generated:
  by: human:<你的标识>
  at: <读完的日期>
coverage: stub
status: draft
stale_after: <2 年后>
sources:
  - id: <第一作者+年份>
    resource: https://arxiv.org/abs/<id>
    title: <论文全名>
    author: <作者>
    last_modified: <出版日期>
---
```

论文页**不写方向字段**。方向由它所在的文件夹唯一决定，检查器会拒绝 `also_relevant_to` 这类键（E22）。

## 元信息

| 项 | 值 |
|---|---|
| 会议 / 期刊 / 年份 | |
| 代码 | |
| 我读到哪 | 全文 / 只读了方法 + 实验 / 只看摘要 |

「我读到哪」必须诚实填。只看了摘要的笔记，`coverage` 就该是 `stub`。

## 核心主张

用**自己的话**复述，三到五句。抄摘要是没用的——摘要不会告诉你这个方法什么时候失效。

判断标准：读完这段，没看过原文的人应该能说出"它和之前的方法差在哪"。

## 关键证据

指到具体表号和数字，不要写"实验充分"。

| 主张 | 证据位置 | 数字 | 我信吗 |
|---|---|---|---|
| | Table 3 | | 信 / 存疑 / 不信 |

「我信吗」这一列是本页最有价值的部分。存疑要写为什么。

## 我的判断

- 哪一步说服了我：
- 哪一步没说服我，为什么：
- 如果这个方法被高估了，最可能的原因：

允许写成主观判断——这是 `/papers/` 而不是 `/findings/` 的意义。但结论要能落到具体环节上，不能只写"感觉一般"。

## 可迁移到本仓库的点

这个方法在当前 `TransferAttack` 实现里对应什么、有没有对应实现、如果要复现缺什么。

没有可迁移的点就直说，不必硬凑。

## 与其他论文的关系

- 它改进了谁：
- 它被谁改进了：
- 和谁结论冲突：

## 没读懂 / 存疑处

明确列出。这一节不是减分项，是给未来的自己和 agent 留的入口——已经知道哪里有洞，比假装读懂了有用得多。

- [ ] 公式 (3) 的推导跳了哪一步
- [ ] Table 4 的基线设置没交代 ε
