# LEE的skill

以 `chinese-expression` 3.1.1 为基础，融合 Humanizer、Humanizer-zh、Stop Slop、No AI Slop、Unslop、Avoid AI Writing、Writing Shape、Sepia 和说人话中的可用方法，形成一个中文写作入口：`lee-expression`。

核心仍是“想法驱动，信息支撑”。新版把直接起草、素材组织、最小改稿、检查与风格学习放到同一套决策中，按任务选择规则。第三方来源和取舍见 [SOURCES.md](SOURCES.md)，许可证见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 三步交互式准备

写作或改稿前，默认先明确：

1. 有无初稿，以及基于初稿润色还是由 agent 新写。意图已经明确时直接沿用。
2. 展示简短大纲，询问是否调整，并接收调整内容。
3. 按大纲编号询问每部分是否加入指定实例、材料或观点，支持一次填写多个部分。

宿主提供可用的交互式提问工具时，使用问题界面、选择项和自由文本回答栏；不支持时在聊天中提问。技能指令本身不能强制宿主显示弹窗。依赖用户答案的后续步骤会等待回复，已回答的问题不重复询问；明确要求“直接写，不用问”时可跳过。只检查或解释不启动写稿问答。

具体交互规则见 [interaction.md](skills/lee-expression/references/interaction.md)。

## 用法

```text
使用 $lee-expression 写一篇 Jev 判断模型介绍推文，面向开发者，约 600 字。
```

```text
使用 $lee-expression 整理以下笔记，写成文章。只使用给定材料。
```

```text
使用 $lee-expression 润色这段文字，保留结构、数字和判断强度。
```

```text
使用 $lee-expression 只检查这篇文章的推理和事实支撑，不改正文。
```

```text
使用 $lee-expression 参考这些样本的节奏与语气写稿，不借用样本里的个人经历。
```

## 安装

把 `skills/lee-expression` 整个目录复制到用户技能目录，例如 Windows 的 `%USERPROFILE%\.agents\skills\lee-expression`。保留 `references` 和 `agents`，无需额外安装十个来源技能。宿主重新发现技能后使用 `$lee-expression`。

若使用 Codex 的 skill-installer，可指定本仓库的 `skills/lee-expression` 路径。项目不需要外部 API、Node 或 Python 才能写作；资料核实和文件交付使用宿主已有工具。

## 设计取舍

- 新写请求采用新写流程，不要求先交初稿；完成未明确跳过的准备交互后起草。
- 保留原技能的组织、逐句支撑和修改后复验；短文不强制创建额外大纲文件。
- 去套话依赖上下文，不实施全局禁词、禁否定句或固定段落数。
- 允许不修改已经合适的文字，保持作者的事实、条件和声音。
- 样本少时做有限风格学习；完整作者画像需要足够覆盖面的样本。
- 默认一个 agent 完成；只有明确启用严格校验模式才考虑一个独立验收角色。

## 验证状态

`evals/cases.json` 是可复用的行为验收案例，不是已运行的模型成绩。运行 `python scripts/validate_package.py` 检查入口、引用与资源完整性；它不能证明写作质量、语义保真或优于原版。模型效果仍需用相同模型、材料和任务做独立重复比较。

## 目录

```text
skills/lee-expression/
  SKILL.md
  agents/openai.yaml
  references/
    composition.md
    interaction.md
    editing.md
    review.md
    voice.md
    examples.md
```

版本：1.1.0。新增与改写内容采用 MIT；第三方原有权利及声明保留。
