---
name: wiki-read
description: 读取用技能。按本库 spec.md 与证据链检索、引用、核验 wiki 既有内容；不得加载 paper-read / idea-forge / anti-defensive-writing 等构建用技能。
role: read
---

# Wiki 读取

回答「库里某页写了什么」、检索、引用或核验既有内容时使用本技能。**本技能只读，不写。**

## 读取顺序

1. 从 `wiki/index.md` 进入，按目录逐层由外向内读完路径上的 `spec.md`，再读具体页面。
2. 读一篇论文先读 `digest.md`，需要原文细节时再沿 `related` 翻章节页。
3. 摘要、博客、他人笔记都不是一手证据；引用时必须标明是转述。

## 引用规则

结论性表述必须给全三项，缺一降级为「待核」：

- 页面路径
- 信任等级（`human-reviewed` / `machine-confirmed` / `unverified`）
- 原文位置（PDF 页码，或章节名加页内位置）

`coverage: stub`、`status: draft` 或无 `verified` 的页面不得当结论引用。`deprecated` 只用于历史。

## 禁止

- 不要加载 `role: build` 的技能来回答读取问题：那等于绕开本库证据链重读一遍。
- 不要修改 `pdf-extraction` 原文区块。
- 不要静默修复两页矛盾；按 R5 记入 `thoughts/problems/`，原页降 `status`。
- 不要把 WikiSkill 演化区 `wiki/agent/` 当领域知识引用；它是 agent 失败模式与技能审计记录。
