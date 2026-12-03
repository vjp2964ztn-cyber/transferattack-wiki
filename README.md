# TransferAttack 论文知识库

收录对抗样本论文、原文图表和个人阅读思考。知识库采用 OKF 0.2，目前覆盖梯度、输入变换、目标函数、模型、集成和生成式六个子方向。[对抗样本目录](wiki/adversarial-examples/index.md) · [OKF 0.2 规范](https://github.com/GoogleCloudPlatform/open-knowledge-format/blob/main/SPEC.md)

每篇论文有独立目录，收录原始 PDF、带页码的章节页和图表附件。读者可以从所需章节开始，再沿 `related` 补充上下文。用户和 agent 的判断放在子方向的 `thoughts/`，并关联相关证据。[MI-FGSM 论文示例](wiki/adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum/index.md)

每篇论文目录还有一份 `digest.md` 速览页，是给 agent 的入口：一句话主张、设定表、方法要点、带定位的结果、局限与待核。读论文先读它，通常不必立刻翻章节页。[MI-FGSM 速览](wiki/adversarial-examples/gradient-based/papers/boosting-adversarial-attacks-with-momentum/digest.md)

- 按论文 `type` 浏览各方向的论文、思考、术语和模板。[Wiki 首页](wiki/index.md)
- 读任何内容前先读所在层的 `spec.md`，判断规则的根在[知识库宪法](wiki/spec.md)。
- 按章节阅读由归档会话的 LLM 生成的简体中文译本。[中文译本目录](human/zh-CN/index.md)
- 安装工具、投喂论文、记录思考并运行校验。[操作手册](AGENTS.md)
- 查看目录结构、页面格式和链接规则。[架构说明](ARCHITECTURE.md)

## 许可证

本仓库的原创代码、配置和文档采用 MIT 许可证。归档论文 PDF、原文图表、论文译文及其他第三方资料适用原权利人的条款。[MIT 许可证](LICENSE)
