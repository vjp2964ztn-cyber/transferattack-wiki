# 变更历史

按日期倒序。`@` 后为操作者，与 frontmatter 里 `generated.by` / `verified[].by` 使用同一套 Actor 约定。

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
