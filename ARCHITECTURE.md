# 架构

`wiki/` 是 bundle 根目录，首页声明 `okf_version: "0.2"`。全局 `index.md` 按领域列出论文 `type`，直达各方向的论文清单和思考索引。方向与论文的索引继续导航到下一层，`log.md` 按日期倒序记录变更。[OKF 0.2 规范](https://github.com/GoogleCloudPlatform/open-knowledge-format/blob/main/SPEC.md)

```text
wiki/
├── index.md
├── log.md
├── glossary.md
├── template/                        公共模板
├── schema/                          方向配置与共用校验规则
├── scripts/                         投喂、思考、索引与校验入口
├── paper-reading.md                 公共阅读与引用约定
└── adversarial-examples/
    ├── index.md
    ├── glossary.md
    ├── thoughts/                    跨方向思考与评测资料
    │   ├── notes/
    │   ├── hypotheses/
    │   ├── problems/
    │   └── template/
    ├── gradient-based/
    ├── input-transformation-based/
    ├── advanced-objective/
    ├── model-related/
    ├── ensemble-based/
    └── generation-based/
        ├── index.md
        ├── glossary.md
        ├── schema.yaml
        ├── template/
        ├── papers/
        │   └── <论文标题>/
        │       ├── index.md
        │       ├── digest.md
        │       ├── spec.md
        │       ├── paper.pdf
        │       ├── extraction.json
        │       ├── <章节名>.md
        │       └── assets/
        └── thoughts/
```

每个子方向使用这套内部结构。`wiki/schema/catalog.yaml` 登记领域、方向、显示名和范围，也是首页论文类型导航的来源。论文目录表达主要研究方向，原文只登记一次。Model-related 侧重单个模型及其性质，Ensemble-based 侧重多模型组合。跨方向的评测协议和研究笔记放在领域的 `thoughts/`。

脚本按所在位置定位 `wiki/` 和共用 schema。操作手册中的命令以仓库根目录为起点。[操作手册](AGENTS.md)

## 模板与论文

模板也是 OKF 概念，带有 `type: Template`、目标类型 `for_type`、初始 `defaults` 和正文提纲。论文模板的 `for_type` 填子方向名称。公共论文提纲用 `for_type: direction` 标记待填写的方向。个人思考和研究记录可用公共模板，方向模板优先。

每篇论文用标题的连字符形式建目录。章名依次为 `abstract`、`introduction`、`related-work`、`method`、`experiment`、`acknowledge`、`conclusion`、`reference`、`appendix`。按原文创建实际存在的章节，致谢和附录可省略。每个章节用 `section` 标明章名，`type` 填子方向名称，`resource` 指向同目录的 PDF，可附 `#page=N`。来源写入 `sources`，论文标题写入 `paper_title`，供索引展示。

`wiki/scripts/paper_pdf.py` 按标题和页行位置切分 PDF 的文本层，并提取嵌入图或渲染指定裁切区域。`wiki.py ingest` 和 `wiki.py extract` 写入章节原文、图表及 `extraction.json`。清单记录 PDF SHA-256、章节范围、图表来源和所用参数。原文件保留公式、跨栏排版和图表布局。

每篇论文的 `assets/` 保存生成的图表和附加材料。章节用相对路径引用图片，附件索引随论文索引更新。

## 论文速览

每篇论文目录有一份 `digest.md`，`type: Digest`，是给 agent 的入口页而不是给人看的摘要。六节固定：`一句话`（主张 + 条件 + 幅度）、`设定`（模型、数据、预算表）、`方法`（只列改变更新方向的机制）、`结果`（带表号与可比性）、`局限`（作者承认的与读出来的分开）、`待核`（PDF 里确认不了的）。`schema/entities.yaml` 按字面校验这六个标题，缺一节即失败。

它解决的是检索成本：章节页忠实但冗长，agent 读一篇要遍历八九个页面；速览给的是「这篇能不能用、能用在哪、哪里不能信」。正文区分三类标记——`[作者]` 是论文自己的说法，`[我的]` 是读出来的判断，`[待核]` 是确认不了的。混写会让下一个读者分不清哪句能引用。

`wiki.py ingest` 自动生成骨架，`digest.py scaffold` 可按 `extraction.json` 重生成（章节、页码、图表数由脚本数，判断留空），`digest.py check` 报未填槽位，`digest.py prompt` 输出填写指令。速览不算收录完成之前必须填完——这条写在[根宪法的 R9](wiki/spec.md)。

## 中文译本

`human/zh-CN/<领域>/<子方向>/<论文 slug>/` 保存供人阅读的简体中文译本，由投喂论文时的 LLM 根据 PDF 和英文抽取章节生成。译本按原文章节提供 Markdown 和索引，链接复用归档 PDF 与原图。投喂和重抽脚本输出 `wiki.py translation-prompt` 命令，将仓库内的提示词与该论文的文件路径一起交给当前会话。[公共论文模板](wiki/template/paper.md#中文译本) · [中文译本目录](human/zh-CN/index.md)

OKF bundle 和 agent 检索的范围为 `wiki/`。`human/zh-CN/` 位于 bundle 之外，其导航入口设在 README。独立的 `translation_check.py` 核对译本的章节覆盖与链接。

## 个人思考

子方向的 `thoughts/` 保存用户和 agent 的个人思考。跨方向内容在领域的 `thoughts/` 按笔记、假设与待核问题归档，对应提纲存于该目录的 `template/`。页面用 `related` 关联论文章节，用 `generated.by` 记录生成者。

## 关联检索

`related` 是本库的 OKF frontmatter 扩展。它列出可继续检索的章节、个人思考和研究假设。条目可以是从 bundle 根出发的 `/路径/页面.md` 或相对当前页的路径。每篇论文的所有章节都须能沿 `related` 互相到达。

```yaml
related:
  - experiment.md
  - /adversarial-examples/thoughts/notes/dim-confound.md
```

## 分层宪法

每个目录有一份 `spec.md`，由外向内逐层继承，根是 [知识库宪法](wiki/spec.md)。它只写 `schema/` 和本文件表达不了的东西：**什么算证据、什么不算、什么禁止、什么页面配存在**。

**为什么必须分层**：全库规则写在一处，方向特有的判据就只能塞进全局文件。塞进去之后，读别的方向也要先过一遍无关条款；条款越多，agent 越容易「挑一条顺手的遵守」，而你不会知道它挑了哪条。

**为什么不把 `spec.md` 做成概念文档**：它一旦带 `type` 进入文档集合，就会被所有按目录推断的逻辑当成内容——在论文目录里被当章节页、在 `thoughts/` 里被当思考页，并连带把 PDF 提取清单的核对搞错。所以它与 `index.md`、`log.md` 同属保留文件名，走独立的 `spec` 校验层。

`digest.md` 也在保留名单里，理由不同：它是内容页，有 `type` 与正文，只是不能让「按文件名推断页面角色」的代码把它算成章节或译文章节。所以校验上它走概念页路径——`okf` 层查 frontmatter，`schema` 层按 `Digest` 的条件查六节齐全。保留名单解决的是「它是不是内容」，校验分支解决的是「它是哪种内容」，两者不能混。

**编号是槽位，不是段落序号**。同一编号在全库指同一件事：`R2` 在根宪法是「证据门槛」，在方向层仍是「证据门槛」，只是收窄到该方向。这样 `overrides R2` 在哪一层都不产生歧义。

早先的设计让每层从 `R1` 重新编号，结果根宪法的 `R1` 是「内容分级」、方向层的 `R1` 是「归属」，`overrides R1` 到底覆盖哪条无法判断。改为槽位制后，新增主题取下一个未占用编号（当前自 `R11` 起），首次引入处给出定义，其后各层沿用同义。`R9「完成度」`起初只在 `<方向>/papers/spec.md` 出现，因六个方向重复同一段，已按「三层重复即上升」收归根宪法，论文层现在只写本层的三项是什么。

机器能查的是链是否成立、编号是否在父链上存在、覆盖是否写了理由；**同一编号是否仍指同一件事只能人看**，这是每份 spec 需由 `human:` 定稿的直接原因。

**确认是一个可查的事实**。草案写 `status: draft`，确认后由 `spec.py --confirm` 写入 `confirmed.by: human:<标识>` 并升 `stable`。`wiki_check.py` 拒绝「`stable` 但没有人类确认记录」的 spec，也拒绝把 `confirmed.by` 写成 agent 名。理由很直接：**agent 自己写规则自己遵守，等于没有约束**——它会把规则写成自己本来就在做的事，看上去全都符合。

**被否决的方案**：

1. **单一全局宪法加附录**。附录会无限膨胀，而且没人会在读某一篇论文时想起来翻附录。
2. **用脚本为每个目录生成规则正文**。第一版就是这么做的，结果是 26 份几乎同文的模板：六个方向的「不算证据」逐字相同，只有标题里的方向名不同。这种文本看起来齐全，实际没有判断力——它拦不住任何一篇不该收的论文。生成器已改为只补骨架（`--scaffold`，正文写 TODO），规则正文必须人写。
3. **让 agent 自行确认宪法**。会在 `confirmed.by` 上留下 agent 名字，此后无人知道哪些条款真的被人看过。

## 校验层

| 层 | 检查对象 |
|---|---|
| `okf` | 可解析的 YAML frontmatter、非空 `type`、保留索引和日期日志。OKF 中的来源、生成和核验字段可选。 |
| `schema` | 检查 frontmatter、各类型必填字段、Markdown 章节、方向布局、论文重复登记及索引同步。[页面 JSON Schema](wiki/schema/entities.yaml) |
| `links` | 正文、引用式 Markdown 链接、图片、`resource`、`sources[].resource` 和 `related`。本地路径须在 bundle 内且可解析，`related` 须指向其他概念页，Markdown 锚点须存在。脚注须同时有正文定义和相应来源 ID。外部 HTTP(S) 链接检查格式。 |
| `spec` | 每份 `spec.md` 的继承链：`extends` 可达根宪法、不成环、`overrides` 编号在父链上存在且写了理由、同一文件编号不重复、`review_after` 未过期、有禁止段。 |

每个子方向的 `schema.yaml` 约束该方向的章节页。独立的 `wiki_check.py` 从归档 PDF 重跑解析，核对原文区块、章节起始页及图片内容，同时检查章节间的可达性。

推荐用相对 Markdown 链接，方便直接在 GitHub 浏览。以 `/` 开头时按 OKF 从 bundle 根解析。外部链接和本地路径都可作来源。格式检查独立于本库的实体和链接要求。
