# 安装

## 当前版本

CBD **0.6.5** 增加主动自动化：Agent 可以在真实工作中留下未来复查的信号，在提纯阶段判断未来证据是否真的会出现、运行时是否拿得到、结果是否可能改变行动，再向用户提出一个低打扰任务。安装 CBD 不会自动创建任务，也不会获得长期权限。

完整 Agent Skill 基础包包括：

```text
SKILL.md
CBD-FRIENDS.md
CBD-AUTOMATIONS.md
host-adaptation-template.md
global-local-profile-template.md
project-local-profile-template.md
reference-map-template.md
method-breakdown-template.md
contract-template.md
```

`CBD-FRIENDS.md` 保存外部能力推荐，`CBD-AUTOMATIONS.md` 保存 Automation Root、证据访问、沉默策略、授权和任务生命周期规则。两者都不会复制第三方代码，也不会自行改变外部状态。

请把整个文件夹放到目标宿主真正读取的 Skill 目录中。父文件夹名称应为：

```text
copy-before-you-do
```

仓库只被下载到电脑上，不代表 Skill 已经注册。

## 推荐：Agent Skills CLI

```bash
# 查看仓库里可安装的 Skills
npx skills add Archbishopovo-ux/Copy-Before-You-Do --list

# 全局安装示例
npx skills add Archbishopovo-ux/Copy-Before-You-Do --agent trae-cn --global --copy --yes
npx skills add Archbishopovo-ux/Copy-Before-You-Do --agent trae --global --copy --yes
npx skills add Archbishopovo-ux/Copy-Before-You-Do --agent claude-code --global --copy --yes
npx skills add Archbishopovo-ux/Copy-Before-You-Do --agent codex --global --copy --yes
npx skills add Archbishopovo-ux/Copy-Before-You-Do --agent cursor --global --copy --yes
```

只安装到当前项目时，去掉 `--global` 并在项目根目录运行。私有仓库需要本机 Git 已登录 GitHub。

## 各宿主原生目录

| 宿主 | 项目级 | 全局 |
|---|---|---|
| Trae CN | `.trae/skills/copy-before-you-do/` | `~/.trae-cn/skills/copy-before-you-do/` |
| Trae | `.trae/skills/copy-before-you-do/` | `~/.trae/skills/copy-before-you-do/` |
| Claude Code | `.claude/skills/copy-before-you-do/` | `~/.claude/skills/copy-before-you-do/` |
| Codex | `.agents/skills/copy-before-you-do/` | `~/.agents/skills/copy-before-you-do/` |
| Cursor | `.cursor/skills/copy-before-you-do/` | `~/.cursor/skills/copy-before-you-do/` |

`.codex/instructions/` 不是当前 Codex 的 Agent Skills 目录，`.cursor/rules/` 也不是 Cursor 的 Agent Skills 目录。

## Trae CN

不要把第三方用户 Skill 放进 `~/.trae-cn/builtin_skills/`。

在仓库根目录运行：

```powershell
# 全局安装
powershell -ExecutionPolicy Bypass -File .\install-trae-cn.ps1 -Scope global

# 当前项目
powershell -ExecutionPolicy Bypass -File .\install-trae-cn.ps1 -Scope project
```

全局安装后应存在：

```text
C:\Users\<你的用户名>\.trae-cn\skills\copy-before-you-do\SKILL.md
```

脚本会复制完整的九个基础文件，不会写入 `builtin_skills`。

也可以从下面的位置导入 `SKILL.md` 或 ZIP：

```text
设置 → Rules & Skills → Skills → Create
```

新 Skill 没有立刻出现时，重启或刷新 Skills 页面。

## 手动复制

Claude Code、Codex 和 Cursor 都使用同一组九个文件。Claude Code 个人安装示例：

```bash
mkdir -p ~/.claude/skills/copy-before-you-do/
cp SKILL.md CBD-FRIENDS.md CBD-AUTOMATIONS.md \
   host-adaptation-template.md global-local-profile-template.md \
   project-local-profile-template.md reference-map-template.md \
   method-breakdown-template.md contract-template.md \
   ~/.claude/skills/copy-before-you-do/
```

把目标目录替换为：

- Claude Code 项目级：`.claude/skills/copy-before-you-do/`
- Codex 全局或项目级：`~/.agents/skills/copy-before-you-do/`、`.agents/skills/copy-before-you-do/`
- Cursor 全局或项目级：`~/.cursor/skills/copy-before-you-do/`、`.cursor/skills/copy-before-you-do/`

优先复用宿主已有的持久指令、Profile、项目真相、证据归档和任务系统，不要默认创建平行 CBD 目录。

## 最小持久化规则

```markdown
## Copy Before You Do 0.6.5

安装后主动带用户完成一次真实、低风险的首次使用。明显执行前，锁定真实意图、恢复本地现实、搜索并打开可追溯的外部参考、复用已有经验，并在推荐 Friend 前检查宿主已有能力。

执行后验证并提纯真正变化的内容。收尾时检查未来是否会出现新证据、运行时是否能访问、结果是否可能改变行动。值得以后回来时最多留一根 Automation Root，但创建长期任务必须获得用户授权。没有 meaningful delta 就不要通知。
```

## 触发条件

CBD 应用于：

- 明确要求 CBD、调研、比较或寻找现成方案
- 架构、实现路线、产品方向或工具选择
- 复杂、高风险、昂贵、不可逆、陌生或跨模块任务
- 相似方法再次失败
- 重复且总是太晚的检查、等待未来数据、容易过期的结论、项目阶段后的复验

## 验证安装

确认 `SKILL.md`、`CBD-FRIENDS.md` 和 `CBD-AUTOMATIONS.md` 位于宿主原生目录，然后验证：

```text
宿主发现 Skill
→ Agent 主动跑一次真实首次使用
→ 用户能纠正可观察结果
→ 适配被写回并在下一轮继承
→ 完整 CBD 实际打开并披露外部参考
→ 推荐 Friend 前检查已有能力
→ 有未来价值的事项能在提纯时留根
→ 未经授权不会创建长期任务
```

文件安装、本地适配、Friend 安装和自动化创建是四个不同状态，不能互相冒充。

## 改它

可以改名、合并文件、用宿主原生记忆替换 Markdown、删除已有能力覆盖的产物，并接入其他工具。无论外形如何变化，都要保留证据、权限、提纯、未来返回与下一轮继承的完整性。