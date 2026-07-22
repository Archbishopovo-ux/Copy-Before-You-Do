# 安装

## 当前版本

CBD **0.6.4** 增加 CBD Friends：一份少量、高兼容外部 MCP 与一个特殊 Skill 例外的推荐目录。CBD 优先复用宿主已经拥有的能力，只在真实能力缺口存在时推荐一个原项目，并且不会在没有单独授权时安装任何 Friend。

CBD 是一个 Agent Skill 包。完整基础包包括：

```text
SKILL.md
CBD-FRIENDS.md
host-adaptation-template.md
global-local-profile-template.md
project-local-profile-template.md
reference-map-template.md
method-breakdown-template.md
contract-template.md
```

`CBD-FRIENDS.md` 只包含推荐、来源链接和调用边界，不复制任何第三方代码，也不会把 Friend 变成 CBD 的强制依赖。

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

脚本会复制完整的八个基础文件，不会写入 `builtin_skills`。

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
cp SKILL.md CBD-FRIENDS.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   ~/.claude/skills/copy-before-you-do/
```

项目级安装：

```bash
mkdir -p .claude/skills/copy-before-you-do/
cp SKILL.md CBD-FRIENDS.md host-adaptation-template.md \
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
cp SKILL.md CBD-FRIENDS.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   ~/.agents/skills/copy-before-you-do/
```

项目级安装：

```bash
mkdir -p .agents/skills/copy-before-you-do/
cp SKILL.md CBD-FRIENDS.md host-adaptation-template.md \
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
cp SKILL.md CBD-FRIENDS.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   ~/.cursor/skills/copy-before-you-do/
```

项目级安装：

```bash
mkdir -p .cursor/skills/copy-before-you-do/
cp SKILL.md CBD-FRIENDS.md host-adaptation-template.md \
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
## Copy Before You Do 0.6.4

首次安装后，主动带用户跑一次真实、低风险的 CBD。优先使用当前任务；没有任务就组合现有 MCP 或 Skills，再没有就运行“搜索前置 + 知识对照”，最后才 CBD 整个 Agent 工作环境。不要先扔给用户一张大问卷或菜单。

搜索或行动前，先锁定用户真正要做什么。完整 CBD 必须实际搜索并打开外部参考，在结论中交付“你都搜了啥”和真实链接；没找到必须说明，不能把内部资料或用户反馈单独冒充 Copy。

推荐 CBD Friend 前，先检查已有 MCP、Skills、连接器和宿主原生工具。搜索 MCP 是最先检查的通用能力缺口。只有当前或反复出现的真实工作被明显阻塞时，才推荐一个原项目，并且不能在没有单独授权时安装。

第一次产生真实结果后，留下简短适配记录：用户纠正了什么、以后何时主动触发、权限边界在哪里、下一轮必须改变什么。复杂任务继续保留完整三件套。执行后验证、提纯并写回真正变化的内容。
```

## 验证安装

先确认 `SKILL.md` 和 `CBD-FRIENDS.md` 确实位于宿主原生 Skill 目录，再分别验证安装和首次适配：

```text
宿主发现 Skill
→ 模型读取 Skill
→ Agent 主动选择一条真实的首次使用路径
→ 用户看到可观察结果，并有机会纠正
→ 轻量适配记录被写入
→ 外部参考链接可核验，或明确报告 Copy 未完成
→ 推荐 Friend 前先检查宿主已有能力
→ 下一轮读取记录，并在需要处改变行为
```

文件安装成功，指宿主确实发现 CBD。本地适配成功，必须满足：真实结果、用户纠正或接受、持久化写回，以及下一轮继承。

安装 CBD 不会安装任何 Friend。Friend 是独立的外部项目，使用前需要重新检查当前状态并获得单独授权。

## 改它

基础版可以改文件、合并结构、删掉宿主已覆盖的产物、换成原生记忆或数据库，也可以接入 Office Hour、Evals、Codegraph、Superpowers、MCP 或其他工具。最好的 CBD，永远贴着真实的用户、宿主、项目和工作流长。
