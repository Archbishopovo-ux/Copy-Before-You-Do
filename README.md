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

## 当前版本：0.6.2.2

`0.6.2.2` 是流程兼容性修复：完整 CBD 必须交付“你都搜了啥”，列出本轮实际打开过的外部参考与真实链接。内部资料和用户反馈仍用于恢复本地现实与适配，但不能单独冒充 Copy。

CBD 不保证参考一定正确，也不保证最后判断一定正确。它至少保证：完整 CBD 不是空手回来，Copy 真实发生过，而且能被追溯。

这是一颗种子，没打算做制服。

它留下了一条能被追问的链：真正要做什么、看过什么、为什么选这条路、现实最后怎样、下一次继承了什么。

文件名可以改，目录可以拆，模板可以消失。有人会把它嵌进项目记忆，有人会把它炼成一条短短的心跳。半年以后还和基础版一模一样，反而有点可惜。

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
| `INSTALL.md` / `INSTALL.zh-CN.md` | 安装说明 |
| `reference-map-template.md` | 参考地图 |
| `method-breakdown-template.md` | 方法拆解 |
| `contract-template.md` | 参考合约 |
| `host-adaptation-template.md` | 宿主适配记录 |
| `global-local-profile-template.md` | 全局提纯 Profile 模板 |
| `project-local-profile-template.md` | 项目级提纯 Profile 模板 |
| `evals/` | 001–009 的实验材料 |
| `examples/` | 从实验材料里提纯出的短案例 |

安装见 [INSTALL.zh-CN.md](INSTALL.zh-CN.md) / [INSTALL.md](INSTALL.md)。

---

## License

MIT。拿走去玩。改坏了别找我，改好了记得回来留个痕。