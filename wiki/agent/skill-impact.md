# 技能影响审计

由 `raws/scripts/gate.py` 程序化追加，不由 LLM 自由叙述。

每条记录包含：迭代号、目标技能、完整提案内容、unified diff、验证分数、接受/拒绝结论。

被拒绝的提案**不得删除**——后续 Skill Proposer 必须能读到「上次为什么被拒」，避免重复踩坑。

`no_action` 也是合法结果：不跑验证，不改变 R_best。

### iter-01 — REJECTED (R_val=0.0, R_best=0.0)

Proposal: create `wiki-read-brief`

Full proposal content:

```json
{
  "action": "create",
  "name": "wiki-read-brief",
  "skill_md": "---\nname: wiki-read-brief\ndescription: Read a paper digest and write the one-sentence claim to raws/answers.\nrole: active\n---\n\n# Wiki read brief\n\nRead the assigned digest and write its 一句话 claim to the requested answer file.\n",
  "purpose_md": "Origin: scaffold smoke test. Patterns Addressed: none. Evolution History: iter 1."
}
```

Validation: R_val <= R_best, skills rolled back; wiki retained.
