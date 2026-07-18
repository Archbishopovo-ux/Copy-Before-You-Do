# 安装

## 当前版本

CBD **0.6.2** 是当前公开的宿主适配与早期使用种子。

## 需要什么

- 支持自定义 Skill 或持久化指令的 AI Agent
- 从仓库安装时需要 Git

## 复制前先看一眼

CBD 是底层循环，不是目录宗教。先找宿主已经把这些东西放在哪：

- 跨项目的用户 / 宿主 / 方法认知
- 项目决定与当前真相
- 原始参考与执行证据
- 验证结果
- 留给下一次的提纯写回

已有可用的 `user.md`、项目记忆、决策日志、数据库或归档，就复用它。仓库里的模板是后备方案。

## 基础包

```text
SKILL.md
host-adaptation-template.md
global-local-profile-template.md
project-local-profile-template.md
reference-map-template.md
method-breakdown-template.md
contract-template.md
```

## Claude Code

```bash
git clone https://github.com/Archbishopovo-ux/Copy-Before-You-Do.git \
  .claude/skills/copy-before-you-do/
```

也可以手动复制基础包到 `.claude/skills/copy-before-you-do/`，再从项目的 `CLAUDE.md` 或等价指令引用 `SKILL.md`。

## Codex

```bash
mkdir -p .codex/instructions/copy-before-you-do/
cp SKILL.md host-adaptation-template.md \
   global-local-profile-template.md project-local-profile-template.md \
   reference-map-template.md method-breakdown-template.md \
   contract-template.md \
   .codex/instructions/copy-before-you-do/
```

从 `AGENTS.md`、`CODEX.md` 或宿主原生启动文件引用它。

## Cursor 与其他 Agent

Cursor 可以放在 `.cursor/rules/copy-before-you-do/`。其他 Agent 放到其读取 Skills、指令与持久化上下文的位置即可；文件名和目录都可以变。

## 两层逻辑 Profile

```text
全局 LOCAL_PROFILE
→ 跨项目用户、宿主、方法与 CBD 认知

项目 LOCAL_PROFILE
→ 当前项目目标、决定、现役方案与条件
```

这不要求真的创建两个同名文件。优先复用宿主已有位置；没有可靠位置时，再把模板放到启动时会读取的位置。保持短、提纯，原始三件套与执行记录仍留在原来的归档里。

## 最小持久化规则

放进宿主原生持久化指令文件，并按你的路径调整：

```markdown
## Copy Before You Do 0.6.2

遇到复杂、高风险、陌生、架构或跨模块工作时，在明显执行前运行 CBD。

先锁定用户真正要做什么；读取原生全局 Profile、项目 Profile 和项目当前真相；先复用内部实现、决定、失败和已验证经验，再考虑外部参考。

执行后验证结果，保留原始证据，应用 Distillation Delta，更新对应的全局和/或项目 Profile。下一轮前先检查目标还是不是同一个。
```

## 验证安装

安装成功不靠模型说“我懂了”。当下一次运行真的继承了已经提纯的结果，才算它在这儿活过一次。

## 改它

基础版可以改文件、合并结构、删掉宿主已覆盖的产物、换成原生记忆或数据库，也可以接入别的工具。最好的 CBD，永远贴着真实的用户、宿主、项目和工作流长。
