<p align="center">
  <img src="docs/assets/the-archbishop-logo.svg" alt="The Archbishop Nathaniel" width="360" />
</p>

<h1 align="center">Copy Before You Do</h1>

<p align="center">
  <strong>有人做过吗？</strong><br/>
  <strong>先抄，再造。</strong>
</p>

<p align="center">
  <a href="README.en.md">English</a>
  ·
  <strong>简体中文</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-0.6.5-111111?style=flat-square" alt="version 0.6.5" />
  <img src="https://img.shields.io/badge/license-MITNC--1.1-111111?style=flat-square" alt="MITNC-1.1 license" />
  <img src="https://img.shields.io/badge/type-Agent%20Skill%20Seed-111111?style=flat-square" alt="Agent Skill Seed" />
  <img src="https://img.shields.io/badge/adaptation-host--adaptive-111111?style=flat-square" alt="host adaptive" />
</p>

> **Copy Before You Do，简称 CBD**，是一颗可由宿主自行适配的 Agent Skill 种子。  
> 它让 Agent 在开始复杂、陌生、高风险、昂贵或跨模块任务前，先恢复真正目标与本地现实，查看内部和外部已有经验，再决定 **Adopt / Extend / Compose / Rekreate / Build**，执行并验证，最后把真正有效的变化留给下一轮。

## 一眼看懂

| 你关心什么 | CBD 怎么回答 |
| --- | --- |
| 它是什么？ | 一颗让 Agent **先看已有成果、再决定怎么做** 的 Skill 种子 |
| 怎么开始？ | 安装后，把它交给你的 Agent，让它**结合自己的宿主完成适配** |
| 需要学新命令吗？ | **不需要。** 继续正常使用你的 Agent |
| 每次都跑完整流程吗？ | **不。** 小事应该小做，复杂任务才进入更深的 CBD |
| 它是标准答案吗？ | **不是。** 它是种子，不是制服，可以压缩、删改、替换与废止 |

## 直接开始

### 1）先看仓库里有哪些可安装内容

```bash
npx skills add Archbishopovo-ux/Copy-Before-You-Do --list
```

### 2）安装

按 [INSTALL.zh-CN.md](INSTALL.zh-CN.md) 安装，或者把整个种子文件夹交给你的 Agent。

### 3）只说这一句就够

> 读取这颗种子，结合你自己的宿主、身份、记忆、权限和工作方式完成适配，不要覆盖已有机制，然后正常使用。

这就是预期用法。你不需要先学一套命令，也不需要专门拿项目做测试。  
**CBD 不该变成每个任务前额外举行的一套仪式。**

---

## 它到底改变了什么

### 没有 CBD 时

- Agent 直接开工
- 从零设计本可复用的东西
- 晚一点才发现本地现实、已有能力或外部约束没接住
- 返工、重搜、重构、重解释

### 有 CBD 时

Agent 会先问：

1. **你现在真正要做什么？**
2. **本地已经有什么？**
3. **别人或过去的自己做过吗？**
4. **应该 Adopt、Extend、Compose、Rekreate，还是只能 Build？**
5. **做完后什么值得被下一轮继承？**

它不是为了让模型多想一轮，而是为了：

> **少白想、少白做、少返工。**

---

## CBD 怎么工作

```text
intent lock
→ local reality
→ traceable existing experience
→ locally adapted decision
→ execution
→ verification
→ explicit distillation
→ future-return check
→ profile writeback or authorized automation
→ better next reuse
```

你可以把它理解成一条持续演化的工作回路：

- **先锁定真正目标**
- **先恢复本地现实**
- **先找已有经验**
- **再决定怎么做**
- **做完一定验证**
- **只把真的有用的变化留给下一轮**

---

## CBD 不是这些东西

- 不是“每次都必须完整跑一遍”的流程仪式
- 不是“搜三篇文章再干活”的搜索 KPI
- 不是固定提示词模板包
- 不是要求所有 Agent 都变成同一种人格
- 不是禁止原创，而是反对**无必要的从零开始**

---

## 这是一颗种子，不是制服

> 这里没有标准答案。  
> 你会不会把它用成自己的东西？

CBD 公开的是一颗可以继续长的种子，而不是最终答案。你可以：

- 重命名文件
- 合并到原生记忆系统
- 删除已经被宿主覆盖的部分
- 缩短成更轻的版本
- 加入新的验证方式
- 用证据推翻旧规则

如果半年后它还和基础版一模一样，反而有点可惜。

---

## 适用于哪些宿主

当前安装与文档直接覆盖：

- Claude Code
- Codex
- Cursor
- Trae
- Trae CN
- 以及其他兼容 Agent Skills 的宿主

安装路径与方式见：

- [INSTALL.zh-CN.md](INSTALL.zh-CN.md)
- [INSTALL.md](INSTALL.md)

---

## 第一次怎么用

```text
有正在做的真实任务
→ 直接 CBD 这个任务

没有任务，但有 MCP / Skills / 工具
→ 自组合一条低风险工作流并跑一次

没有合适工具组合，但有长期关注主题
→ 搜索前置 + CBD 对照 + 知识库写回

什么都没有，也不知道要什么
→ CBD 整个 Agent setup
→ 建立最小用户理解、记忆落点、项目落点和第一条工作流
```

短案例见：[首次使用适配](examples/first-use-adaptation.md)。

---

## 这东西哪来的

CBD 最早真的只有一句：

> **有人做过吗？**

先去 GitHub、论坛、文档、案例库和自己过去的项目里看一眼。能抄就别重造，能改就别从零开始。

CBD 没有一张先画好的总蓝图。参考地图、方法拆解、Adopt / Extend / Compose / Rekreate / Build、参考合约、Rerun Inputs、Evals 和宿主适配，都是它先拿自己去 CBD，再从看见的东西和翻过的车里长出来的。

它起初只是“先看看”。后来它学会了记住看过什么、承认哪里看错了、把现实结果塞回下一轮。CBD 是 CBD 出来的。完整的起源过程还在：[CBD 自身的诞生](examples/cbd-origin-case-study.md)。

---

## 当前版本：0.6.5

`0.6.5` 让 CBD 学会回来。

它会在真实工作中识别需要未来新证据才能继续判断的事项，但不会立刻打断当前任务。Agent 先留下一根轻量的 **Automation Root**，在正常提纯阶段检查未来证据是否真的会出现、运行时是否拿得到、结果是否可能改变行动，以及是否已有任务覆盖。

只有价值、证据、访问路径和时机都清楚时，CBD 才向用户提出一个可以直接批准、修改或拒绝的任务。创建长期任务仍需授权；没有 meaningful delta 时保持安静；原决定或项目结束后，任务应当停止。

CBD 自身有三个代表性自动化行为：

- **被验证的前沿知识吸收**：学习已经被实现或验证、并会改变当前方法或决定的新知识
- **内部锻造台**：重审已有经验的底层理由、尺度和适用条件
- **现实复验场**：回看过去的具体推荐在真实执行后是否仍然成立

用户不需要先学习如何设计自动化。模型从重复、等待、过期和阶段节点中识别候选，再在提纯阶段形成任务合同。

完整规则见：[CBD Automations](CBD-AUTOMATIONS.md)。设计理由见：[0.6.5 设计意图](design-intent/0.6.5.md)。

---

## Friends 怎么用

```text
先看宿主已经有什么
→ 有可靠等价能力就直接复用
→ 当前或反复出现的能力缺口确实影响任务
→ 推荐一个最合适的原项目
→ 用户授权后安装或调用
→ 缺口补完，回到 CBD
```

不递归找朋友，不为了显得强大一次装一排，不把第三方项目改名搬进 CBD。

---

## 自动化怎么长出来

```text
当前工作出现未来信号
→ 留下一根，不打断当前任务
→ 提纯阶段固定复查
→ 没有未来新证据就丢弃
→ 拿不到证据就不创建失明任务
→ 结果可能改变行动才提出候选
→ 用户授权后建立任务
→ 没有变化时保持安静
```

一个普通收尾默认最多提出一根。不是每个重复问题都值得自动化，也不是所有 unresolved 都应该定时重想。

案例见：[Automation Roots](examples/automation-roots.md)。

---

## Evals：001 到 009

这里放着九组实证：有对照、有翻车、有重审，也有模型把模板填得漂漂亮亮却依然没懂的时刻。

它们不证明 CBD 永远正确，更不替谁给模型排座次。它们只把过程留下来：哪些输入真的改变了决定，哪些看起来像努力，最后却只是仪式。

从 [evals/](evals/) 进去。别只挑结论读。

---

## 设计意图必须留下

每次版本更新都必须在 [`design-intent/`](design-intent/) 留下一份设计意图文档。它不是更新日志，而是保存这个版本解决什么问题、为什么这样解决、拒绝了什么路线、边界在哪里，以及后续 Evals 应该推翻什么。

实现变了，理由却只留在一次聊天里，版本就还没真正完成。

---

## 变体会比原版活得更久

基础 CBD 最好的结局，是后来的人已经看不出它原来长什么样。

如果你从它长出一个宿主适配、一套工作流、一份失败的 Eval，或者一条能把旧结论推翻的证据，带回来。我们留了 [贡献入口](CONTRIBUTING.zh-CN.md)，也给变体留了位置。

---

## 文件

| 文件 | 在这儿干什么 |
| --- | --- |
| `SKILL.md` | CBD 的技能本体 |
| `CBD-FRIENDS.md` | 外部 MCP / Skill 朋友、来源与调用边界 |
| `CBD-AUTOMATIONS.md` | 自动化根、任务判断、沉默与权限边界 |
| `INSTALL.md` / `INSTALL.zh-CN.md` | 安装说明 |
| `reference-map-template.md` | 参考地图 |
| `method-breakdown-template.md` | 方法拆解 |
| `contract-template.md` | 参考合约 |
| `host-adaptation-template.md` | 宿主适配记录 |
| `global-local-profile-template.md` | 全局提纯 Profile 模板 |
| `project-local-profile-template.md` | 项目级提纯 Profile 模板 |
| `evals/` | 001–009 的实验材料 |
| `examples/` | 起源、首次适配、自动化根和其他短案例 |
| `design-intent/` | 每个版本必须保留的设计意图 |

安装见 [INSTALL.zh-CN.md](INSTALL.zh-CN.md) / [INSTALL.md](INSTALL.md)。

---

## License

本仓库自本次许可变更起对有权重新授权的 CBD 内容采用 [MIT + No Capture（MITNC-1.1）](LICENSE)。一般独立使用、修改、分发与商用仍允许；第2节以实际行为界定排除方，包括不对称 AI 研究限制与 VIP 门控，并规定例外、独立用户使用及恢复授权条件。具体以许可证正文为准。

这是源代码可用（source-available）许可证，并非 OSI 认可的开源许可证。此前按 [MITNC-1.0 发布的版本](https://github.com/Archbishopovo-ux/Copy-Before-You-Do/blob/b1d302e5cda0bdfae2417b9fa518d2c64a22afa2/LICENSE) 和按 [MIT 发布的版本](https://github.com/Archbishopovo-ux/Copy-Before-You-Do/blob/698767c14a0e90a1676998f36d3b9c1e13f119b6/LICENSE) 已授出的权利不受追溯影响；第三方材料继续遵守其原有许可。
