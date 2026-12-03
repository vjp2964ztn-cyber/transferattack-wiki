---
type: Spec
title: 模板目录 · 本层规则
description: 模板与 schema 的同步约束；本目录不含判断规则。
status: stable
extends: ../spec.md
generated:
  by: workbuddy/agent
  at: 2026-12-03T16:50:00+08:00
review_after: 2027-06-01
confirmed:
  by: human:Lianxu
  at: 2026-12-03T20:23:29+08:00
---

# 模板目录

本目录只放模板与格式说明，**不含判断规则**。判断规则见上层 `spec.md`。

模板章节名以 [`schema/entities.yaml`](../../../schema/entities.yaml) 为准。

## R5 禁止

1. **只改模板标题、不改 schema**。章节名是校验依据，两边不同步会让所有按新模板建立的新页当场校验失败。
2. **在模板里写入具体论文内容或结论**。模板一旦带上真内容，用它的人是抄还是改就说不清，而两种做法得到的结果不同。
3. **新增模板而不更新 `template/index.md`**。索引与实际文件必须一致，否则 agent 找不到创建入口，只能绕过模板手写——手写出来的页面必然缺段。
