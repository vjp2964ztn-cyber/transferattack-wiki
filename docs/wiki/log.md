# 变更历史

按日期倒序。`@` 后为操作者，与 frontmatter 里 `generated.by` / `verified[].by` 使用同一套 Actor 约定。

## 2026-12-02

- @human:owner 评审意见：加模板、按方向分文件夹、文件夹里按论文名区分、论文不再标方向。@workbuddy/agent 据此改造论文层——删除 `also_relevant_to`（目录即方向，E22 拒绝该字段）、删除 `inbox/`、文件名改为论文名（`dong-2018-momentum.md` → `boosting-adversarial-attacks-with-momentum.md`，W7 拦「作者-年份」式命名）、`papers_index.py` 新增 `new` 子命令按模板生成页面、删除总目录里的全量论文表以去重。
- @workbuddy/agent `/papers/` 改为按研究方向分二级目录，方向集合注册在 `papers/directions.yaml`；新增 `also_relevant_to` 表达跨方向，禁止一稿两份；索引表改由 `scripts/papers_index.py` 生成。检查器新增 E19（保留页断链）、E20（论文路径/未注册方向）、E21（方向缺 index.md）、E22（跨方向字段非法）、W6（inbox 积压）、W7（文件名不合规）。
- @workbuddy/agent 按 OKF v0.2 重建 bundle。frontmatter 从自拟字段迁移到 `generated` / `verified` / `sources` / `stale_after`；每个目录补 `index.md`（渐进式披露）；新增 `/papers/`、`/notes/`、`/hypotheses/` 三棵子树承载论文与感悟。
- @workbuddy/agent 写入方法页 4 篇（FGSM / I-FGSM / MI-FGSM / TIM），模型页 1 篇（ResNet-50），其余为占位页。
- @workbuddy/agent 建立问题台账，开 P-0001（覆盖不足）、P-0002（方法↔代码未映射）。
- @human:owner 提出改用 OKF v0.2 规范，并要求支持个人论文笔记与感悟。
