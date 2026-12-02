---
type: Template
title: 模板 · 感悟
description: /notes/ 下的思考记录结构：论断、依据、确信度、什么会推翻它。
tags: [template, reflection]
generated:
  by: workbuddy/agent
  at: 2026-12-02T11:18:00+08:00
status: stable
stale_after: 2028-12-02T00:00:00+08:00
---

# 模板 · 感悟

`/notes/` 是草稿区，允许没依据、允许后来被推翻。但结构还是要固定——不然三个月后自己都看不懂当初在想什么。

文件名用 `<主题>.md`，不要带日期（日期在 `generated.at` 里）。

```yaml
---
type: Reflection
title: <一句话论断，本身就是标题>
description: <同上，或更具体的补充>
tags: [note, <主题>]
generated:
  by: human:<你的标识>
  at: <写下它的时间>
status: draft
stale_after: <1 年后>
sources:            # 有就写，没有就省略整个字段
  - id: <来源标识>
    resource: <URL 或 /papers/xxx.md>
---
```

**感悟不需要 `verified`**。它不是待核验的事实，是待讨论的判断。加了 `verified` 反而会让 agent 误以为这是一个结论。

## 论断

一句话。写成可被反驳的形式。

- 好：「MI-FGSM 在 ViT 上的增益主要来自 DIM 的隐式数据增强，而非动量本身。」
- 差：「MI-FGSM 对 ViT 挺有效的。」——这句没法反驳，也就没法验证。

## 依据

支撑这个论断的观察。可以是论文某个表、某次跑实验的印象、或代码里的某个细节。有几条写几条，一条都没有也可以写"纯直觉"，但要标明。

## 我有多确定

高 / 中 / 低，加一句理由。

- 高：有直接证据，且没有反例
- 中：有间接证据，或只在单一设置下观察到
- 低：直觉，或从别处类比来的

## 什么会推翻它

写下至少一条。这一节决定这条感悟有没有资格升级成假设——说不清怎么被证伪的，就永远只能是感悟。

## 下一步

三个选项，选一个：

- **升级为假设** → 新建 `/hypotheses/H-xxxx-*.md`，把「什么会推翻它」改写成实验设计
- **留在这里** → 说明为什么暂时不值得验证
- **归档** → 已确认错了，`status: deprecated`，正文保留并加一段"为什么错了"
