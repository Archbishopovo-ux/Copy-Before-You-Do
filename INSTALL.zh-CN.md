# 安装

## 当前版本

CBD **0.6.2.2** 是流程兼容性修复版：完整 CBD 必须交付本轮实际打开过的外部参考与真实链接；内部资料和用户反馈不能单独冒充 Copy。

CBD 是一个 Agent Skill 包。完整基础包包括：

```text
SKILL.md
host-adaptation-template.md
global-local-profile-template.md
project-local-profile-template.md
reference-map-template.md
method-breakdown-template.md
contract-template.md
```

请把整个文件夹放到目标宿主真正读取的 Skill 目录中。安装后的父文件夹名称应为：

```text
copy-before-you-do
```

仓库只是被下载到电脑上，不代表 Skill 已经被宿主注册。

## 推荐：Agent Skills CLI

这套跨宿主安装方式可用于 Trae CN、Trae、Claude Code、Codex、Cursor 等支持 Agent Skills 的客户端。

```bash
# 先查看仓库里可安装的 Skill
npx skills add Archbishopovo-ux/Copy-Before-You-Do --list

# Trae CN，全局安装
npx skills add Archbishopovo-ux/Copy-Before-You-Do \
  --agent trae-cn --global --copy --yes

# Trae 国际版，全局安装
npx skills add Archbishopovo-ux/Copy-Before-You-Do \
  --agent trae --global --copy --yes

# Claude Code，全局安装
npx skills add Archbishopovo-ux/Copy-Before-You-Do \
  --agent claude-code --global --copy --yes

# Codex，全局安装
npx skills add Archbishopovo-ux/Copy-Before-You-Do \
  --agent codex --global --copy --yes

# Cursor，全局安装
npx skills add Archbishopovo-ux/Copy-Before-You-Do \
  --agent cursor --global --copy --yes
```

如果只想安装到当前项目，去掉 `--global`，并在项目根目录运行。

私有仓库需要先确保本机 Git 已经登录 GitHub。

## 各宿主的原生 Skill 目录

| 宿主 | 项目级 | 全局 |
|---|---|---|
| Trae CN | `.trae/skills/copy-before-you-do/` | `~/.trae-cn/skills/copy-before-you-do/` |
| Trae | `.trae/skills/copy-before-you-do/` | `~/.trae/skills/copy-before-you-do/` |
| Claude Code | `.claude/skills/copy-before-you-do/` | `~/.claude/skills/copy-before-you-do/` |
| Codex | `.agents/skills/copy-before-you-do/` | `~/.agents/skills/copy-before-you-do/` |
| Cursor | `.cursor/skills/copy-before-you-do/` | `~/.cursor/skills/copy-before-you-do/` |

下面两个旧路径不要再当成 Skill 注册目录：

- `.codex/instructions/` 不是当前 Codex 的 Agent Skills 目录。
- `.cursor/rules/` 是 Cursor 规则目录，不是 Agent Skills 目录。

## Trae CN

Trae CN 的用户 Skill 必须安装到全局或项目 Skill 目录。

不要把第三方用户 Skill 放到：

```text
~/.trae-cn/builtin_skills/
```

文件出现在 `builtin_skills` 里，只能证明仓库被放进去了，不能证明 Trae 已经注册并能发现它。

### Windows PowerShell 安装器

在仓库根目录运行：

```powershell
# Trae CN 全局安装
powershell -ExecutionPolicy Bypass -File .\install-trae-cn.ps1 -Scope global

# 只安装到当前项目
powershell -ExecutionPolicy Bypass -File .\install-trae-cn.ps1 -Scope project
```

全局安装后应存在：

```text
C:\Users\<你的用户名>\.trae-cn\skills\copy-before-you-do\SKILL.md
```

脚本会复制完整的七个基础文件，不会写入 `builtin_skills`。

### Trae 界面导入

也可以从下面的位置导入 `SKILL.md` 或 ZIP：

```text
设置 → Rules & Skills → Skills → Create
```

安装后如果没有立刻出现，重启 Trae CN 或刷新 Skills 页面。

## Claude Code

个人全局安装：

```bash
mkdir -p ~/.claude/skills/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   ~/.claude/skills/copy-before-you-do/
```

项目级安装：

```bash
mkdir -p .claude/skills/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   .claude/skills/copy-before-you-do/
```

Claude Code 会原生发现这两个位置。Skill 被发现不需要再从 `CLAUDE.md` 手动引用，但项目仍可使用 `CLAUDE.md` 保存长期指令。

## Codex

Codex 当前从项目的 `.agents/skills` 和用户的 `~/.agents/skills` 发现 Skill。

个人全局安装：

```bash
mkdir -p ~/.agents/skills/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   ~/.agents/skills/copy-before-you-do/
```

项目级安装：

```bash
mkdir -p .agents/skills/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   .agents/skills/copy-before-you-do/
```

Codex 通常会自动识别修改。如果新建顶层目录后没有出现，再重启。

## Cursor

Cursor 的 Agent Skills 使用 `.cursor/skills`，不是 `.cursor/rules`。

个人全局安装：

```bash
mkdir -p ~/.cursor/skills/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   ~/.cursor/skills/copy-before-you-do/
```

项目级安装：

```bash
mkdir -p .cursor/skills/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   .cursor/skills/copy-before-you-do/
```

发现后可从 Cursor 的斜杠菜单选择该 Skill。

## 其他 Agent

使用宿主原生的 Agent Skills 目录，或使用 `npx skills add` 并填写对应的 `--agent` 名称。

不要把某一个宿主的安装路径写进通用 Skill，再让所有宿主照抄。安装位置属于宿主和安装器，不属于 CBD 方法本身。

## 两层逻辑 Profile

```text
全局 LOCAL_PROFILE
→ 跨项目用户、宿主、方法与 CBD 认知

项目 LOCAL_PROFILE
→ 当前项目目标、决定、现役方案与条件
```

这不要求真的创建两个同名文件。优先复用宿主已有位置；没有可靠位置时，再把模板放到启动时会读取的位置。保持短、提纯，原始参考、拆解、合约和执行记录继续留在原有归档里。

## 最小持久化规则

宿主支持持久化指令时，可以加入一条精简规则：

```markdown
## Copy Before You Do 0.6.2.2

遇到复杂、高风险、陌生、架构或跨模块工作时，在明显执行前运行 CBD。

先锁定用户真正要做什么；读取原生全局 Profile、项目 Profile 和项目当前真相。完整 CBD 必须实际搜索并打开外部参考，在结论中交付“你都搜了啥”和真实链接；没找到必须说明，不能把内部资料或用户反馈单独冒充 Copy。

执行后验证结果，保留原始证据，应用 Distillation Delta，更新对应的全局和/或项目 Profile。下一轮前先检查目标还是不是同一个。
```

## 验证安装

先确认 `SKILL.md` 确实位于宿主原生 Skill 目录，再用一个真实任务验证：

```text
宿主发现 Skill
→ 模型读取 Skill
→ CBD 被触发
→ 外部参考链接可核验，或明确报告 Copy 未完成
→ 执行与验证
→ 下一轮继承结果
```

安装成功不靠模型说“我懂了”。必须真的能被发现、能触发，并让下一次运行继承结果。

## 改它

基础版可以改文件、合并结构、删掉宿主已覆盖的产物、换成原生记忆或数据库，也可以接入别的工具。最好的 CBD，永远贴着真实的用户、宿主、项目和工作流长。