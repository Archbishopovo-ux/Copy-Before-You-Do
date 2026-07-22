# Copy Before You Do

> 简称 CBD。全称 Copy Before You Do。  
> 翻译成人话：**先抄，再造。**

> 这里没有标准答案。  
> 你会不会把它用成自己的东西？

---

## 这东西哪来的

CBD 最早真的只有一句：

> **有人做过吗？**

先去 GitHub、论坛、文档、案例库和自己过去的项目里看一眼。能抄就别重造，能改就别从零开始。

CBD 没有一张先画好的总蓝图。参考地图、方法拆解、Adopt / Extend / Compose / Rekreate / Build、参考合约、Rerun Inputs、Evals 和宿主适配，都是它先拿自己去 CBD，再从看见的东西和翻过的车里长出来的。

它起初只是“先看看”。后来它学会了记住看过什么、承认哪里看错了、把现实结果塞回下一轮。CBD 是 CBD 出来的。完整的起源过程还在：[CBD 自身的诞生](examples/cbd-origin-case-study.md)。

---

## 当前版本：0.6.4

`0.6.4` 增加 **CBD Friends**：少量与 CBD 高度互补、几乎不用反复重新论证的外部能力。

CBD 不把它们复制进仓库，也不伪装成自带模块。默认优先复用宿主已经拥有的能力；真正缺能力时，才推荐原项目，并在用户授权后安装或调用。能力补完以后，控制权回到 CBD。

MCP 是默认优先形态。它通常只补搜索、记忆、文档、项目或浏览器能力，不会把另一套方法论塞进 CBD 的驾驶座。Skill 只保留极少数特殊例外。

首批 Friends 包括：

- 搜索 MCP 分层：AnySearch 做轻量免费入口；OneSearch 做中文和多引擎聚合；SearXNG 做长期自建；Exa、Tavily、智谱和博查留给严肃研究
- Basic Memory：持久知识与记忆
- Context7：当前版本的技术文档
- GitHub MCP Server：仓库、Issue、PR 和项目操作
- Playwright MCP：真实网页交互与验证
- Pi Grill Me：大型任务深层意图澄清的特殊 Skill 例外

搜索不默认一次装一排。优先宿主已有能力，再用最低成本且足够的路线；只有轻量路线留下关键证据缺口，或用户明确要求认真研究时，才升级到付费深搜、抓取和爬取。

完整说明、来源和边界见：[CBD Friends](CBD-FRIENDS.md)。

这是一颗种子，没打算做制服。

它留下了一条能被追问的链：真正要做什么、看过什么、为什么选这条路、现实最后怎样、下一次继承了什么。

文件名可以改，目录可以拆，模板可以消失。有人会把它嵌进项目记忆，有人会把它炼成一条短短的心跳。半年以后还和基础版一模一样，反而有点可惜。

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

不是先让用户填一张偏好表。先让用户看到真实结果，他才知道哪里顺、哪里烦、哪里越权、哪里应该更主动。

短案例见：[首次使用适配](examples/first-use-adaptation.md)。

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

## Evals：001 到 009

这里放着九组实证：有对照、有翻车、有重审，也有模型把模板填得漂漂亮亮却依然没懂的时刻。

它们不证明 CBD 永远正确，更不替谁给模型排座次。它们只把过程留下来：哪些输入真的改变了决定，哪些看起来像努力，最后却只是仪式。

从 [evals/](evals/) 进去。别只挑结论读。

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
| `INSTALL.md` / `INSTALL.zh-CN.md` | 安装说明 |
| `reference-map-template.md` | 参考地图 |
| `method-breakdown-template.md` | 方法拆解 |
| `contract-template.md` | 参考合约 |
| `host-adaptation-template.md` | 宿主适配记录 |
| `global-local-profile-template.md` | 全局提纯 Profile 模板 |
| `project-local-profile-template.md` | 项目级提纯 Profile 模板 |
| `evals/` | 001–009 的实验材料 |
| `examples/` | 起源、首次适配和其他短案例 |

安装见 [INSTALL.zh-CN.md](INSTALL.zh-CN.md) / [INSTALL.md](INSTALL.md)。

---

## License

MIT。拿走去玩。改坏了别找我，改好了记得回来留个痕。
