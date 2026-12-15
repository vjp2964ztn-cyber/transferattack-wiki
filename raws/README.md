# WikiSkill 演化工作区

三个顶层目录的分工：

- `raws/`：原始轨迹、冻结任务集、引擎提示词和运行脚本。轨迹只写不改。
- `skills/`：仓库原有的静态技能。`role: read` 用于查库，`role: build` 用于入库，禁止把 build 技能当作读取技能的替代品。`skills/active/` 是唯一被门控的技能集，有自己的 git 仓库，不并入主仓库。
- `wiki/agent/`：演化知识区（patterns、log、skill-impact）。不是 OKF bundle，`wiki/scripts/` 已跳过它；这里不放 `index.md`。

## 运行

```bash
python raws/scripts/evolve.py baseline
python raws/scripts/evolve.py run-iter --iter 1 --proposal proposal.json
python raws/scripts/evolve.py status
```

不给 `--agent-cmd` 时只跑评分器，不调用模型，也不会伪造分数。接入真实 agent 时用带 `{prompt}` 占位符的命令模板，例如：

```bash
python raws/scripts/evolve.py run-iter --iter 1 --proposal proposal.json \
  --agent-cmd 'claude -p {prompt}'
```

Windows 上需要先打开 Git 长路径支持，否则 worktree 快照会因路径过长失败：

```bash
git config core.longpaths true
```

## 门控语义

只有 `R_val > R_best` 才保留技能，否则回滚 `skills/active/`；`wiki/agent/` 和 `raws/traces/` 永不回滚。每次 rollout 都使用全新 worktree，避免上轮遗留交付物伪造分数。提案与结论由 `gate.py` 程序化写入 `skill-impact.md`，包括被拒绝的完整提案。
